-- One row per ticker. Company name is not in the raw contract yet.

select distinct
    ticker,
    cik,
    cast(null as varchar) as company_name
from {{ ref('stg_edgar_filings') }}
where ticker is not null
