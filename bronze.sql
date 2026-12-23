
CREATE TABLE airlines.bronze_flight_events_streaming (
  flight_id STRING,
  airline STRING,
  origin STRING,
  destination STRING,
  event_type STRING,
  delay_minutes INT64,
  event_ts TIMESTAMP
)
PARTITION BY DATE(event_ts);
