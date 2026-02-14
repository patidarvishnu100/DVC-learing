import pandas as pd
import os


data = {"name": ["yatharv", "vishnu", "aarzoo"], "age": [2, 32, 31], "city": ["pune", "mumbai", "delhi"], "country": ["india", "india", "india"]}
df = pd.DataFrame(data)

data_directory = "data"
os.makedirs(data_directory, exist_ok=True)










csv_file_path = os.path.join(data_directory, "data.csv")
df.to_csv(csv_file_path, index=False)

print(f"DataFrame saved to {csv_file_path}")
