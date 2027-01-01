# Native Python objects provide good ways of indexing data. Pandas carries all of these over, which helps make it easy to start with.

import pandas as pd

animals = pd.read_csv("C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\to_csv_sample.csv")

# In Python, we can access the property of an object by accessing it as an attribute. A book object, for example, might have a title property, which we can access by calling book.title. Columns in a pandas DataFrame work in much the same way.

print(animals.Goat)# a specific series out of a dataframe
# print(animals['Goat'])# same
# print(animals.Goat[0])# A specific element of a specific column of a dataframe
# print(animals['Goat'][0])# same
# These are the two ways of selecting a specific Series out of a DataFrame. Neither of them is more or less syntactically valid than the other, but the indexing operator [] does have the advantage that it can handle column names with reserved characters in them (e.g. if we had a country providence column, reviews.country providence wouldn't work).