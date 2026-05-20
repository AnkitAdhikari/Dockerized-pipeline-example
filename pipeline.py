import sys
import pandas as pd
month = sys.argv[1]
print(f"Hello user provided month{month}")

data = {
    "days":[1,3],
    "number_of_passanger":[23,11]
}

df = pd.DataFrame(data)
df['month'] = month

df.to_parquet('num_passanger.parquet')

print(df)