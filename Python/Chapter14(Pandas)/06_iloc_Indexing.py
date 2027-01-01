import pandas as pd

sampler = pd.read_csv("C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\sample.csv")

# print(sampler)
# print(sampler['id'][0])# normal way for rookie like me
# Index-based selection¶
# Pandas indexing works in one of two paradigms. The first is index-based selection: selecting data based on its numerical position in the data. iloc follows this paradigm.
# sampler_row_1 =  sampler.iloc[0]
# print(sampler_row_1)
# Both loc and iloc are row-first, column-second. This is the opposite of what we do in native Python, which is column-first, row-second.
# TO get a column with iloc
# print(sampler.iloc[:,0])
# # On its own, the : operator, which also comes from native Python, means "everything". When combined with other selectors, however, it can be used to indicate a range of values. For example, to select the country column from just the first, second, and third row, we would do:
# print(sampler.iloc[:3,0])
# print(sampler.iloc[1:3])
print(sampler.iloc[1:3,0])
# print(sampler.iloc[[0,1,2],0])
# Finally, it's worth knowing that negative numbers can be used in selection. This will start counting forwards from the end of the values. So for example here are the last five elements of the dataset.
# print(sampler.iloc[-3:])