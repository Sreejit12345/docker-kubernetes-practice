import psycopg2
import pandas as pd
from dotenv import load_dotenv
import os

load_dotenv()


op_path=os.getenv("op_path")

# Connect
conn = psycopg2.connect(
    dbname="dev",
    user="dev",
    password="s2d3s2d3",
    host="databasepg",
    port=5432
)


with conn.cursor() as curs:

    sql_query="""

    CREATE SCHEMA app;

    CREATE TABLE app.products (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    in_stock BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );


    INSERT INTO app.products (name, price, in_stock)
    VALUES ('Mechanical Keyboard', 3499.00, TRUE);

    INSERT INTO app.products (name, price, in_stock)
    VALUES
        ('Wireless Mouse', 1299.50, TRUE),
        ('USB-C Hub', 1899.00, FALSE);

    SELECT * FROM app.products;

    """

    curs.execute(sql_query)

    conn.commit()

    data=curs.fetchall()


cols=["id","name","price","in_stock","created_at"]


df=pd.DataFrame(data,columns=cols)

df.to_csv(op_path,index=False)




