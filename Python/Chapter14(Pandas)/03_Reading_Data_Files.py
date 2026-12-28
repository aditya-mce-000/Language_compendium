import pandas as pd

sample_df = pd.read_csv("C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\sample.csv", index_col = 0)

z = sample_df.shape # shape for How large
# head for first five rows content
y = sample_df.head()
print(y)
# The pd.read_csv() function is well-endowed, with over 30 optional parameters you can specify. For example, you can see in this dataset that the CSV file has a built-in index, which pandas did not pick up on automatically. To make pandas use that column for the index (instead of creating a new one from scratch), we can specify an index_col.