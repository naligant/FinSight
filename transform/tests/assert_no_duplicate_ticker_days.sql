-- Singular test: one row per ticker and session.

select
    ticker,
    trade_date,
    count(*) as row_count
from {{ ref('fct_price_history') }}
group by ticker, trade_date
having count(*) > 1
