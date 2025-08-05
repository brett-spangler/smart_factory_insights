
    
    create view main."stg_sensor_data" as
    WITH source AS (
    SELECT
        machine_id,
        timestamp,
        temperature,
        status,
        error_code
    FROM main."sensor_data"
)

SELECT
    machine_id,
    CAST(timestamp AS timestamp) AS event_time,
    CAST(temperature AS float) AS temperature,
    LOWER(TRIM(status)) AS normalized_status,
    CASE
        WHEN error_code LIKE 'E%' AND SUBSTR(error_code, 2) GLOB '[0-9]*' AND LENGTH(error_code) > 1 THEN error_code
        ELSE NULL
    END AS sanitized_error_code
FROM source;