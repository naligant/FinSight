-- Contract for daily bars. Replace with {{ source('raw', 'prices_daily') }}.

select
    cast(null as varchar) as ticker,
    cast(null as date) as trade_date,
    cast(null as double) as open,
    cast(null as double) as high,
    cast(null as double) as low,
    cast(null as double) as close,
    cast(null as bigint) as volume,
    cast(null as varchar) as raw_s3_key
where false
