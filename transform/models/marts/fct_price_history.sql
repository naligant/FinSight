-- Daily bars. The singular test assert_prices_positive enforces close > 0.

select
    ticker,
    trade_date,
    open,
    high,
    low,
    close,
    volume
from {{ ref('stg_prices_daily') }}
