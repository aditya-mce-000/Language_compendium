import pandas as pd

df = pd.read_csv("C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\sample.csv") 

df.set_index("first_name")
print(df)