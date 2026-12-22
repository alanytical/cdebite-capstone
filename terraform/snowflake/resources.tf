resource "snowflake_warehouse" "cdebite_warehouse" {
  name                = "CDEBITE_WH"
  warehouse_size      = "XSMALL"
  auto_suspend        = 60
  auto_resume         = "true"
  initially_suspended = true
  comment             = "CDEBite compute warehouse"
}

resource "snowflake_database" "cdebite_database" {
  name    = "CDEBITE_DB"
  comment = "CDEBite analytics database"
}

resource "snowflake_schema" "raw" {
  database = snowflake_database.cdebite_database.name
  name     = "RAW"
}

resource "snowflake_schema" "staging" {
  database = snowflake_database.cdebite_database.name
  name     = "STAGING"
}

resource "snowflake_schema" "intermediate" {
  database = snowflake_database.cdebite_database.name
  name     = "INTERMEDIATE"
}

resource "snowflake_schema" "marts" {
  database = snowflake_database.cdebite_database.name
  name     = "MARTS"
}