# CSV-to-Parquet ETL

From this directory, build the image and run the batch script using the commands in the Dockerfile comments:

```bash
docker build -f "$PWD/Dockerfile" --tag "localpythonscript:v2" .
docker run -v "$PWD:/mt" -e op_path="/mt/data.parquet" localpythonscript:v2
```

The Dockerfile sets `ip_path` to `/mt/data.csv`; `-e` supplies the output path at runtime. The volume makes the host directory available at `/mt`, so the script can read `data.csv` and write `data.parquet` back to the host.

Flags: `docker build -f` selects the Dockerfile, `--tag` names the image, and `.` is the build context (the current directory). In `docker run`, `-v` bind-mounts the current directory at `/mt`, and `-e` sets the `op_path` environment variable. `EXPOSE 5000` in the Dockerfile documents a port but does not publish it; this batch script does not provide a network service, so no port mapping is needed.
