"""Point-in-time feature reads from the warehouse marts.

Training must use fct_company_day (and the marts it is built from) so a feature
observed on day T never includes filings or prices from after T.
"""


def build_training_frame() -> None:
    raise NotImplementedError(
        "Feature frame is not implemented yet. Source it from the dbt marts, not from raw JSON."
    )
