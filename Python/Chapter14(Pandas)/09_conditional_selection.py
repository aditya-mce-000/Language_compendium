import pandas as pd
# • DataFrame. The primary class in pandas, representing a two-dimensional, labeled table (similar to an Excel spreadsheet or SQL table).
# • Series. A class representing a one-dimensional labeled array, which acts like a single column of a DataFrame.
# • Index. A class used to store axis labels and metadata for both Series and DataFrames
df = pd.read_csv(r"C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\winemag-data-130k-v2.csv",index_col = 0)
# print(df.first_name == "Ananya")
print(df.loc[df.country == "Italy"])