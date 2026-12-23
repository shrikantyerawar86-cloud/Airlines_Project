from google.cloud import bigquery
from google.cloud import storage

import config

# Set your project ID
project_id = config.PROJECT_ID

# Dataset & Table
dataset_name = config.DATA_SET
table_name = config.TABLE_NAME

client = bigquery.Client(project=project_id)

# Create Dataset
dataset_id = f"{project_id}.{dataset_name}"
dataset = bigquery.Dataset(dataset_id)
dataset.location = "us-east1"  

client.create_dataset(dataset, exists_ok=True)
print(f"Dataset '{dataset_name}' created successfully.")


# Define Table Schema
schema = [
    bigquery.SchemaField("flight_id", "STRING"),
    bigquery.SchemaField("airline", "STRING"),
    bigquery.SchemaField("origin", "STRING"),
    bigquery.SchemaField("destination", "STRING"),
    bigquery.SchemaField("event_type", "STRING"),
    bigquery.SchemaField("delay_minutes", "INT64"),
    bigquery.SchemaField("event_ts", "TIMESTAMP"),
]

table_id = f"{project_id}.{dataset_name}.{table_name}"
table = bigquery.Table(table_id, schema=schema)

# Partition by DATE(event_ts)
table.time_partitioning = bigquery.TimePartitioning(
    type_=bigquery.TimePartitioningType.DAY,
    field="event_ts"
)

# Create Table
client.create_table(table, exists_ok=True)

print(f"Table '{table_name}' created successfully with partitioning on event_ts.")