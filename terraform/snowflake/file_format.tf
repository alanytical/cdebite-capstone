resource "snowflake_file_format_parquet" "parquet_format" {
  name             = "PARQUET_FORMAT"
  database         = snowflake_database.cdebite_database.name
  schema           = snowflake_schema.raw.name
  compression      = "AUTO"
  use_logical_type = "true"
}