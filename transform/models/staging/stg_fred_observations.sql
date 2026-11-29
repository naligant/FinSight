-- Contract for FRED observations. Replace with {{ source('raw', 'fred_observations') }}.

select
    cast(null as varchar) as series_id,
    cast(null as varchar) as series_name,
    cast(null as date) as observation_date,
    cast(null as double) as value,
    cast(null as varchar) as raw_s3_key
where false
