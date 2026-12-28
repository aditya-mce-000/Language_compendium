import pandas as pd

# A DataFrame is a table. It contains an array of individual entries, each of which has a certain value. Each entry corresponds to a row (or record) and a column.

# pd.DataFrame({'Yes': [50,21], 'No': [131,2]})

z = pd.DataFrame({'Bob':['I liked it.','It was awful.'], 'Sue': ['Pretty good.', 'Bland.']}, index = ['Product A', 'Product B']) # Generally when working on data we do not print the sentence since we are working on notebooks. 
# pd.Dataframe({dict:-> name:[list of column entries], addresss: [next column entries]}, index argument to index it as we want on row side.)