import pandas as pd

df = pd.read_csv("data/ocean_temp_anomaly_2000_onwards.csv", nrows=5)
print(df.columns)
