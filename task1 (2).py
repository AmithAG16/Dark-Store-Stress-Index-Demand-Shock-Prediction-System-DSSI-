import pandas as pd

# Peek at the first 1000 rows to understand the schema
df_preview = pd.read_csv('your_dataset.csv', nrows=1000)
print(df_preview.info())