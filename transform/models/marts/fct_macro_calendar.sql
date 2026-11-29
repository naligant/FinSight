-- Macro prints. series_name is the warehouse label from ingestion.universe.FRED_SERIES.

select
    series_id,
    series_name,
    observation_date,
    value
from {{ ref('stg_fred_observations') }}
