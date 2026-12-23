# PostgreSQL + Python CSV export

Compose starts PostgreSQL and a Python app. The app creates `app.products`, inserts sample rows, reads them back, and writes them to `data_op.csv`.

From this directory, run:

```bash
docker compose up --build
```

The app waits for PostgreSQL's health check, connects using the Compose service name `databasepg`, and writes to `/mt/data_op.csv`. The `.:/mt` bind mount makes that file appear in this directory on your host.

Key settings: `5432:5432` publishes PostgreSQL's port to the host; `depends_on` with `service_healthy` waits for the database health check; `op_path` sets the app's output file path; `sreejitnw` lets the services communicate on a shared network.

Stop and remove the containers with `docker compose down`. No database volume is configured, so removing the PostgreSQL container also removes its stored data.
