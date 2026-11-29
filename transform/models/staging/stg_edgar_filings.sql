-- Contract for raw EDGAR submissions at raw/edgar/dt=YYYY-MM-DD/.
-- Replace this empty projection with a typed select from {{ source('raw', 'edgar_filings') }}
-- once the loader writes a queryable table.

select
    cast(null as varchar) as accession_number,
    cast(null as varchar) as ticker,
    cast(null as varchar) as cik,
    cast(null as varchar) as form_type,
    cast(null as date) as filed_date,
    cast(null as int) as fiscal_year,
    cast(null as varchar) as primary_document_url,
    cast(null as varchar) as raw_s3_key
where false
