
    
    create view main."mart_machine_error_summary" as
    SELECT
  machine_id,
  DATE(event_time) AS event_date,
  COUNT(*) AS total_events,
  COUNT(*) FILTER (WHERE is_error_event) AS error_events,
  COUNT(*) FILTER (WHERE normalized_status = 'fail') AS fail_status_count,
  AVG(temperature) AS avg_temperature,
  MAX(temperature) AS peak_temperature
FROM main."int_sensor_event_features"
GROUP BY machine_id, DATE(event_time);