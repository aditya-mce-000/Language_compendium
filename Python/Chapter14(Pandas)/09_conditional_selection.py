import pandas as pd
# • DataFrame. The primary class in pandas, representing a two-dimensional, labeled table (similar to an Excel spreadsheet or SQL table).
# • Series. A class representing a one-dimensional labeled array, which acts like a single column of a DataFrame.
# • Index. A class used to store axis labels and metadata for both Series and DataFrames
df = pd.read_csv(r"C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\winemag-data-130k-v2.csv",index_col = 0)
# print(df.first_name == "Ananya")
# print(df.loc[df.country == "Italy"])
# We also wanted to know which ones are better than average. Wines are reviewed on a 80-to-100 point scale, so this could mean wines that accrued at least 90 points.
# print(df.loc[(df.country == 'Italy') & (df.points >= 90)])
# print(df.loc[(df.country == 'Italy') | (df.points >= 90)])
# Pandas comes with a few built-in conditional selectors, two of which we will highlight here.

# The first is isin. isin is lets you select data whose value "is in" a list of values. For example, here's how we can use it to select wines only from Italy or France:
# print(df.loc[df.country.isin(['Italy', 'France'])])

# The second is isnull (and its companion notnull). These methods let you highlight values which are (or are not) empty (NaN).
print(df.loc[df.price.notnull()])