import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions
import json, config

PROJECT_ID = config.PROJECT_ID
REGION = "africa-south1"
TOPIC = f"projects/{PROJECT_ID}/topics/{config.TOPIC_ID}"
BQ_TABLE = f"{PROJECT_ID}:{config.DATA_SET}.{config.TABLE_NAME}"

class ParseEvent(beam.DoFn):
    def process(self, element):
        try:
            record = json.loads(element.decode("utf-8"))
            record["delay_minutes"] = int(record.get("delay_minutes", 0))
            yield record
        except Exception as e:
            # You can send this to dead-letter topic/logging
            return

options = PipelineOptions(
    streaming=True,
    project=PROJECT_ID,
    region=REGION,
    runner="DataflowRunner",
    temp_location=f"gs://{PROJECT_ID}-dataflow/temp",
    staging_location=f"gs://{PROJECT_ID}-dataflow/staging",
    experiments=["use_runner_v2"],
    save_main_session=True
)

with beam.Pipeline(options=options) as p:
    (
        p
        | "ReadFromPubSub" >> beam.io.ReadFromPubSub(topic=TOPIC)
        | "ParseJSON" >> beam.ParDo(ParseEvent())
        | "WriteToBigQuery"
        >> beam.io.WriteToBigQuery(
            table=BQ_TABLE,
            write_disposition=beam.io.BigQueryDisposition.WRITE_APPEND,
            create_disposition=beam.io.BigQueryDisposition.CREATE_NEVER,
            method="STREAMING_INSERTS"   # Important for real-time
        )
    )