-- Feature grain for training and the demo.
-- Keep this point-in-time: do not join a filing or a macro print with a date after trade_date.
-- The empty selects below compile today and get replaced when each source has rows.

select
    cast(null as varchar) as ticker,
    cast(null as date) as trade_date,
    cast(null as double) as close,
    cast(null as double) as fed_funds_rate,
    cast(null as varchar) as latest_10k_accession
where false
