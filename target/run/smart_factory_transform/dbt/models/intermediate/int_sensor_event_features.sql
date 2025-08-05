
    
    create view main."int_sensor_event_features" as
    SELECT
  machine_id,
  event_time,
  temperature,
  normalized_status,
  sanitized_error_code,
  CASE
    WHEN sanitized_error_code IS NOT NULL THEN TRUE
    ELSE FALSE
  END AS is_error_event,
  CASE
    WHEN temperature < 50 THEN 'normal'
    WHEN temperature < 70 THEN 'warning'
    ELSE 'critical'
  END AS temperature_bucket
FROM main."stg_sensor_data";