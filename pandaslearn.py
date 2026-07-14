import pandas as pd 

# df = pd.read_csv(r"C:\Users\Tadas\Documents\Projects\AlextheAnalyst\countries of the world.csv")

# print(df)


# df = pd.read_table(r"C:\Users\Tadas\Documents\Projects\AlextheAnalyst\countries of the world.txt",sep=',')

# df = pd.read_json(r"C:\Users\Tadas\Documents\Projects\AlextheAnalyst\json_sample.json")
# print(df)

# df = pd.read_excel(r"C:\Users\Tadas\Documents\Projects\AlextheAnalyst\world_population_excel_workbook.xlsx", sheet_name='Sheet1')
# pd.set_option('display.max.rows',235)
# print(df  )

## ===============================================================================================
# df = pd.read_csv(r"C:\Users\Tadas\Documents\Projects\AlextheAnalyst\world_population.csv")



# p = df[df['Rank'] < 10]

# specific_countries = ['Bangladesh','Brazil']
# p1= df[df['Country'].isin(specific_countries)]
# p2 = df[df['Country'].str.contains('United')]



# df2 = df.set_index('Country')

# a = df2.filter(items = ['Continent','CCA3'])

# a1 = df2.filter(like= 'United' , axis= 0 )

# aloc = df2.loc['United States']
# ailoc =  df2.iloc[3]


# sort1 = df[df['Rank'] < 10 ].sort_values(by=['Rank','Country'] , ascending = [False,True])

## ===============================================================================================

# indexing in pyhton 

# df = pd.read_csv(r"C:\Users\Tadas\Documents\Projects\AlextheAnalyst\world_population.csv",index_col= 'Country')

# df2 = df.set_index('Country' ,inplace = True)

# df.reset_index(inplace=True)


# p = df.loc['Albania']
# pi = df.iloc[1]



df = pd.read_csv(r"C:\Users\Tadas\Documents\Projects\AlextheAnalyst\world_population.csv")

df.set_index(['Continent','Country'],inplace=True)
df.sort_index()
# pd.set_option('display.max.rows',235)

p = df.loc['Africa','Angola']




print(p)