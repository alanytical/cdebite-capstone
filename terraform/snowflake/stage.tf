resource "snowflake_stage_internal" "raw_stage" {
  name     = "RAW_STAGE"
  database = snowflake_database.cdebite_database.name
  schema   = snowflake_schema.raw.name
  comment  = "Internal stage for raw Parquet files"
}