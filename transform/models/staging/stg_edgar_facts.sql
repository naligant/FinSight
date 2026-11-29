-- Contract for XBRL company facts. Replace with {{ source('raw', 'edgar_facts') }}.

select
    cast(null as varchar) as ticker,
    cast(null as varchar) as cik,
    cast(null as varchar) as taxonomy,
    cast(null as varchar) as concept,
    cast(null as varchar) as unit,
    cast(null as int) as fiscal_year,
    cast(null as varchar) as fiscal_period,
    cast(null as date) as filed_date,
    cast(null as double) as value,
    cast(null as varchar) as raw_s3_key
where false
