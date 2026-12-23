# MySQL initialization and persistence

From this directory, run the command in [`commands.txt`](commands.txt):

```bash
docker run --name sreejit-mysql \
  -e MYSQL_ROOT_PASSWORD=s2d3s2d3 \
  -v "$PWD/data:/var/lib/mysql" \
  --volume "$PWD:/docker-entrypoint-initdb.d" \
  -p 3306:3306 mysql:latest
```

This runs in the foreground. From another terminal, connect and check the seeded rows:

```bash
mysql -h 127.0.0.1 -P 3306 -u root -p
```

At the MySQL prompt, run `USE shop_db;` followed by `SELECT * FROM products;`. Remove the container with `docker rm -f sreejit-mysql`, rerun the same `docker run` command, reconnect, and verify with `SELECT * FROM shop_db.products;`. The `data/` bind mount preserves data when the container is removed. MySQL runs `startup.sql` from the mounted directory only when initializing an empty data directory.

Flags: `docker run` creates and starts a container; `--name` names it; `-e` sets the initial root password; `-v` bind-mounts `data/` to MySQL's data path; `--volume` is the long form of `-v` and mounts this exercise directory as the initialization-script directory; `-p` publishes container port 3306 on host port 3306. `mysql -h`, `-P`, and `-u` select the host, port, and user; `-p` prompts for the password. `docker rm -f` forcibly removes the container, not the mounted data.
