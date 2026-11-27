@echo off
echo === [1/4] Khoi dong hoac tao container Oracle 23ai (oracle-db) ===
docker ps -a --format "{{.Names}}" | findstr /x "oracle-db" >nul 2>&1
if %errorlevel%==0 (
  docker start oracle-db
) else (
  docker compose up -d
)

echo === [2/4] Cho 15s de Oracle 23ai san sang ===
timeout /t 15 /nobreak >nul

echo === [3/4] Tao user PETCARE va cap quyen tren FREEPDB1 ===
docker exec -i oracle-db sqlplus -s / as sysdba < nul
docker exec oracle-db bash -c "sqlplus -s / as sysdba << 'EOF'
ALTER SESSION SET CONTAINER = FREEPDB1;
DECLARE v_cnt NUMBER; BEGIN SELECT COUNT(*) INTO v_cnt FROM dba_users WHERE username = 'PETCARE'; IF v_cnt = 0 THEN EXECUTE IMMEDIATE 'CREATE USER petcare IDENTIFIED BY \"PetCare123\" DEFAULT TABLESPACE USERS QUOTA UNLIMITED ON USERS'; END IF; END;
/
GRANT CONNECT, RESOURCE, CREATE VIEW, CREATE PROPERTY GRAPH TO petcare;
EXIT;
EOF"

echo === [4/4] Nap toan bo 17 bang, du lieu mau, Trigger, Package, JSON & Graph ===
docker cp ./database oracle-db:/tmp/petcare_db
docker exec oracle-db bash -c "cd /tmp/petcare_db && sqlplus -s petcare/PetCare123@FREEPDB1 @run_all.sql"

echo === HOAN TAT! DB PETCARE DA SAN SANG TAI localhost:1521/FREEPDB1 (petcare / PetCare123) ===
pause
