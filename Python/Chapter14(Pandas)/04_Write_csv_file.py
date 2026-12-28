import pandas as pd

animals = pd.DataFrame({'Goat': ['Milk', 'Meat'], 'Sheep':['Milk','Wool']}, index = ['First','Second'])

animals.to_csv("C:\\Users\\adity\\OneDrive\\Documents(1)\\Programming\\Language_compendium\\Python\\Chapter14(Pandas)\\to_csv_sample.csv")