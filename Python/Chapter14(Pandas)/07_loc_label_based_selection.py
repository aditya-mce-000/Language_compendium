import pandas as pd

df = pd.read_csv("C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\sample.csv")
# print(df)
# print(df.loc[0, 'id'])  
print(df.loc[:,['first_name','email']])