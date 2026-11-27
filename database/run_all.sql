-- ============================================================================
-- run_all.sql
-- Chạy toàn bộ script SQL/PL-SQL của PetCare từ đầu
-- ============================================================================
SET DEFINE OFF;
WHENEVER SQLERROR EXIT SQL.SQLCODE;

@@00_reset_schema.sql
@@01_schema_tables.sql
@@02_seed_data.sql
@@03_views_and_triggers.sql
@@04_plsql_packages.sql
@@05_json_queries.sql
@@06_property_graph.sql

PROMPT === HOAN TAT CAI DAT CSDL PETCARE ORACLE 23AI ===
