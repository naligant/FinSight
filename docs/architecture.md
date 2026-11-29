# Architecture

The current diagram is in the README under Architecture. Update that diagram when a boundary changes, and record why in [decisions.md](decisions.md).

Data moves in one direction: batch jobs and the trade stream land in the lake, dbt builds the warehouse models, and both AI features read those models only.
