import pandas as pd

df = pd.read_csv("C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\sample.csv") 

# df = df.set_index("first_name") # must assign it otherwise the return value is thrown off
df.set_index("first_name", inplace = True) # other method
print(df) # This is useful if you can come up with an index for the dataset which is better than the current one.