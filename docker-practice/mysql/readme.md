# MySQL with persistent data

From this directory, start MySQL with the command from [`commands.txt`](commands.txt):

```bash
docker run --name sreejit-mysql \
  -e MYSQL_ROOT_PASSWORD=s2d3s2d3 \
  -v "$PWD/data:/var/lib/mysql" \
  -p 3306:3306 mysql:latest
```

This runs in the foreground; connect from another terminal:

```bash
mysql -h 127.0.0.1 -P 3306 -u root -p
```

Run the SQL in `commands.txt`, remove the container with `docker rm -f sreejit-mysql`, then repeat the `docker run` and connection commands. Check `SELECT * FROM shop_db.products;` to confirm the data remains.

Flags: `docker run` creates and starts a container; `--name` names it; `-e` sets the initial root password; `-v` bind-mounts the host `data/` directory at MySQL's data path; `-p` publishes container port 3306 on host port 3306. `mysql -h`, `-P`, and `-u` select the host, port, and user; `-p` prompts for the password. `docker rm -f` forcibly removes the container, not the mounted host data.
