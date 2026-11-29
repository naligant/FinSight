-- Reported fundamentals. Column list is provisional until the XBRL concepts are chosen.
-- filed_date is the as-of date for point-in-time joins.

select
    ticker,
    fiscal_year,
    fiscal_period,
    filed_date,
    cast(null as double) as revenue,
    cast(null as double) as net_income
from {{ ref('stg_edgar_facts') }}
where false
