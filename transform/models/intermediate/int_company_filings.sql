-- One row per filing. Section text arrives from the Spark parser later.

select
    accession_number,
    ticker,
    cik,
    form_type,
    filed_date,
    fiscal_year,
    cast(null as varchar) as section,
    cast(null as varchar) as section_text
from {{ ref('stg_edgar_filings') }}
