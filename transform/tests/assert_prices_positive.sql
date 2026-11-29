-- Singular test: fail if any daily close is not positive.
-- An empty price history returns no rows, so the test passes until data lands.

select
    ticker,
    trade_date,
    close
from {{ ref('fct_price_history') }}
where close <= 0
