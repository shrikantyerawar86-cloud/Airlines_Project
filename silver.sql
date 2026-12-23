
CREATE OR REPLACE TABLE airlines.silver_flights AS
SELECT
  flight_id,
  airline,
  origin,
  destination,
  event_type,
  IFNULL(delay_minutes,0) AS delay_minutes,
  event_ts
FROM airlines.bronze_flight_events_streaming;
