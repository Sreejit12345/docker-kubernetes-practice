# MySQL with persistent data

Run MySQL in Docker, create a sample `shop_db` database, then remove and recreate the container to verify the data survives. The `data` directory is bind-mounted to MySQL's data directory.

```bash
docker run -d --name sreejit-mysql \
  -e MYSQL_ROOT_PASSWORD='choose-a-password' \
  -v "$PWD/data:/var/lib/mysql" \
  -p 3306:3306 mysql:latest

  
mysql -h 127.0.0.1 -P 3306 -u root -p
```

In the MySQL prompt, run the SQL in [`commands.txt`](commands.txt). Then verify persistence:

```bash
docker rm -f sreejit-mysql
# Repeat the docker run command above with the same data directory and password.
mysql -h 127.0.0.1 -P 3306 -u root -p
```

Run `SELECT * FROM shop_db.products;` to confirm the rows remain. Keep `data/`; removing the container does not remove this mounted data. Port `3306` is published for connections from the host.
