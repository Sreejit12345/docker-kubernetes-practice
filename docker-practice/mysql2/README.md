# MySQL initialization and persistence

From this directory, run the MySQL container. The data directory stores database files; the second mount makes `startup.sql` available to MySQL during initialization.

```bash
docker run --name sreejit-mysql \
  -e MYSQL_ROOT_PASSWORD=s2d3s2d3 \
  -v "$PWD/data:/var/lib/mysql" \
  --volume "$PWD:/docker-entrypoint-initdb.d" \
  -p 3306:3306 mysql:latest
```

In another terminal, connect and check the seeded rows:

```bash
mysql -h 127.0.0.1 -P 3306 -u root -p
```

At the MySQL prompt, run `USE shop_db;` then `SELECT * FROM products;`. Remove the container with `docker rm -f sreejit-mysql`, rerun the same `docker run` command, reconnect, and verify with `SELECT * FROM shop_db.products;`. `startup.sql` runs only when MySQL initializes an empty data directory; the mounted `data` directory preserves rows when the container is removed.
