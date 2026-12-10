#!/bin/sh
psql -v ON_ERROR_STOP=1 \
  --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
  -v database="$POSTGRES_DB" \
  -v service_user="$DATABASE_SERVICE_USER" \
  -v loader_user="$DATABASE_LOADER_USER" <<'EOSQL'
\set service_password `cat /run/secrets/database/service-password`
\set loader_password `cat /run/secrets/database/loader-password`
CREATE ROLE :"service_user" WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD :'service_password';
CREATE ROLE :"loader_user" WITH LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS PASSWORD :'loader_password';
REVOKE ALL ON DATABASE :"database" FROM PUBLIC;
GRANT CONNECT ON DATABASE :"database" TO :"service_user", :"loader_user";
EOSQL
