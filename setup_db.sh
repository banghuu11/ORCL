#!/usr/bin/env bash
set -e

echo "=== [1/4] Khoi dong hoac tao container Oracle 23ai (oracle-db) ==="
if docker ps -a --format '{{.Names}}' | grep -q '^oracle-db$'; then
  docker start oracle-db >/dev/null
else
  docker compose up -d
fi

echo "=== [2/4] Cho Oracle 23ai san sang ket noi ==="
for i in {1..30}; do
  if docker exec oracle-db bash -c "echo 'SELECT 1 FROM DUAL;' | sqlplus -s / as sysdba" >/dev/null 2>&1; then
    break
  fi
  sleep 3
done

echo "=== [3/4] Tao user PETCARE va cap quyen tren FREEPDB1 ==="
docker exec oracle-db bash -c "sqlplus -s / as sysdba << 'EOF'
ALTER SESSION SET CONTAINER = FREEPDB1;
DECLARE
  v_cnt NUMBER;
BEGIN
  SELECT COUNT(*) INTO v_cnt FROM dba_users WHERE username = 'PETCARE';
  IF v_cnt = 0 THEN
    EXECUTE IMMEDIATE 'CREATE USER petcare IDENTIFIED BY \"PetCare123\" DEFAULT TABLESPACE USERS QUOTA UNLIMITED ON USERS';
  END IF;
END;
/
GRANT CONNECT, RESOURCE, CREATE VIEW, CREATE PROPERTY GRAPH TO petcare;
EXIT;
EOF"

echo "=== [4/4] Nap toan bo 17 bang, du lieu mau, Trigger, Package, JSON & Graph ==="
docker cp ./database oracle-db:/tmp/petcare_db
docker exec oracle-db bash -c "cd /tmp/petcare_db && sqlplus -s petcare/PetCare123@FREEPDB1 @run_all.sql"

echo "=== HOAN TAT! DB PETCARE DA SAN SANG TAI localhost:1521/FREEPDB1 (user: petcare / pass: PetCare123) ==="
