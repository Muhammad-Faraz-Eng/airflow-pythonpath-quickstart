# PYTHONPATH Mechanics: Airflow Quickstart

This project demonstrates Airflow running in Docker with a simple layout that emphasizes Python import mechanics (PYTHONPATH) for DAGs and helper modules.

## Overview
- Airflow runs in a single container using `apache/airflow:2.9.3` on port 8080.
- DAGs are mounted from `../dags` to `/opt/airflow/dags`.
- App code is mounted from `../app` to `/opt/airflow/app`.
- `PYTHONPATH` is set to `/opt/airflow` so imports can resolve modules under that path.
- The container starts with `airflow standalone` for a quick local setup.

See the compose file for exact settings: [docker-compose.yml](file:///d:/Data%20Engineering/Practice/Projects/_PYTHONPATH%20mechanics/docker/docker-compose.yml).

## Architecture
- Branded diagram with official-style icons:
- ![Architecture Diagram](architecture.svg)
- Editable source: [architecture.drawio](file:///d:/Data%20Engineering/Practice/Projects/_PYTHONPATH%20mechanics/architecture.drawio)

## Prerequisites
- Docker Desktop with Compose v2
- Windows PowerShell (commands below assume PowerShell)

## Quick Start
1. Create the local folders if they do not exist:
   - `dags` (will contain your DAG files)
   - `app` (optional helpers and shared modules)
2. From the project root, launch Airflow:

```powershell
cd .\docker
docker compose up -d
```

3. Open the Airflow UI at http://localhost:8080/

## Credentials
- Airflow standalone mode auto-creates an admin user:
  - Username: `admin`
  - Password: stored inside the container
- Retrieve the password:

```powershell
docker exec airflow cat /opt/airflow/standalone_admin_password.txt
```

## Developing DAGs
- Place DAG Python files in `dags`. Example:
  - `dags/example_dag.py`
- With `PYTHONPATH=/opt/airflow`, you can structure imports like:
  - `from app.lib.utils import helper_func`
- Ensure your modules under `app` are importable without relative paths due to PYTHONPATH.

## Common Commands
- Start services:

```powershell
cd .\docker
docker compose up -d
```

- Stop services:

```powershell
cd .\docker
docker compose down
```

- Inspect Airflow logs:

```powershell
docker logs airflow
```

- Enter the container shell:

```powershell
docker exec -it airflow bash
```

## Metadata Database Notes
- Standalone uses SQLite by default; this is fine for quick experiments.
- To inspect tables in SQLite:

```powershell
docker exec -it airflow sqlite3 /opt/airflow/airflow.db
.tables
.schema dag
.exit
```

- If you want PostgreSQL and `psql` features like `\\d`, add a Postgres service and point Airflow to it via `AIRFLOW__DATABASE__SQL_ALCHEMY_CONN`.

## Troubleshooting
- If imports fail, confirm `PYTHONPATH` is set to `/opt/airflow` and that your modules live under `/opt/airflow/app` or `/opt/airflow`.
- Confirm that your mapped folders exist on the host:
  - `dags` → `/opt/airflow/dags`
  - `app` → `/opt/airflow/app`
- Check container logs for parse errors:

```powershell
docker logs airflow
```

