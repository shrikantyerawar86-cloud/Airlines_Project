
CREATE OR REPLACE TABLE airlines.gold_delay_metrics AS
SELECT
  origin,
  destination,
  COUNT(*) AS total_flights,
  AVG(delay_minutes) AS avg_delay
FROM airlines.silver_flights
GROUP BY origin, destination;
