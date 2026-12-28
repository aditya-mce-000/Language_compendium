import pandas as pd

# A series is a sequence of Daya Values. If a dataframe is a table, a series is a list.

# z = pd.Series([1,2,3,4,5])


# A Series is, in essence, a single column of a DataFrame. So you can assign row labels to the Series the same way as before, using an index parameter.However, a Series does not have a column name, it only has one overall name since column name has no significance since we only have single column

z = pd.Series([30,35,40], index = ['2015 Sales', '2016 Sales', '2017 Sales'], name = 'Product A')
print(z)
# The Series and the DataFrame are intimately related. It's helpful to think of a DataFrame as actually being just a bunch of Series "glued together".