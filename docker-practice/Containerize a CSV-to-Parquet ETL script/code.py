import pandas as pd
import os
from dotenv import load_dotenv


load_dotenv()

ip_path=os.getenv("ip_path")
op_path=os.getenv("op_path")

print(ip_path)

df=pd.read_csv(ip_path)

print(df)

df.to_parquet(op_path)