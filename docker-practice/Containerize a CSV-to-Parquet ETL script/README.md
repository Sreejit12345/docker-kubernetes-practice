# CSV-to-Parquet ETL

Runs a Python ETL script that reads `data.csv` and writes `data.parquet` using Pandas and PyArrow.

```bash
docker build -t csv-to-parquet .
docker run --rm -v "$PWD:/mnt" -e ip_path="/mnt/data.csv" -e op_path="/mnt/data.parquet" csv-to-parquet
```

- `-e ip_path=...` and `-e op_path=...` inject runtime environment variables used by `code.py` as the input and output paths.
- `-v "$PWD:/mnt"` mounts this directory into the container at `/mnt`, allowing it to read `data.csv` and write `data.parquet` back to the host.


Containerize a CSV-to-Parquet ETL script (Easy): Package a small pandas or polars script in a python:3.12-slim image, pass input and output paths via environment variables, and run it with docker.