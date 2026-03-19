#netflix tiles data
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

df= pd.read_csv("netflix_titles.csv")
#print(df.head(5))
#print(df.describe(include='all'))
#print(df.shape)
#print(df.info)
#print(df.columns)
#print(df.isnull().sum())
#print(df.nunique())
#print(df.tail())
print (df.info())

print(df.isnull().sum())

df['director']=df['director'].fillna('Maanya')

df['cast']=df['cast'].fillna('cast not found')

df['country']=df['country'].fillna('not listed')
print (df.info())

print(df.isnull().sum())

df['year_added']=pd.to_datetime(df['date_added'],errors='coerce')

df['country']=df['country'].fillna('not listed')

print(df.isnull().sum())
df=df.dropna()
print(df.isnull().sum())
print (df.info())
print (df.shape)

df['release_on']=(df['release_year']//10*10)
df['is_movie']=df['type'].apply(lambda x: 1 if x=='Movie'else 0)
df[['type','is_movie','release_year','release_on','year_added']].head()
print(df.columns)                  
df[['date_added','year_added']].head()
df['release_decade']=(df['release_year']//10)*10
df['is_movie']=df['type'].apply(lambda x:1 if x=='Movie' else 0)
df[['type','is_movie','release_year','release_decade']].head()
df.info()
print(df.shape)
type_counts=df['type'].value_counts()
plt.figure(figsize=(5,5))
plt.pie(type_counts,labels=type_counts.index, autopct='%1.1f%%')
plt.title("MOVIES vs SHOWS")
plt.show()
year_counts=df['year_added'].value_counts().sort_index()
plt.figure(figsize=(8,5))
plt.plot(year_counts.index,year_counts.values)
plt.xlabel("year")
plt.ylabel("Number of Titles")
plt.show()
genres=df['listed_in'].str.split(',').explode()
top_genres=genres.value_counts().head(10)
plt.figure(figsize=(8,5))
top_genres.plot(kind='bar')
plt.title("Top 10 Genres on Netflix")
plt.xticks(rotation=45)
plt.show()
countries=df['country'].str.split(',').explode()
top_countries=countries.value_counts().head(10)
plt.figure(figsize=(8,5))
top_countries.plot(kind='bar')
plt.title("top 10 content producing countries")
plt.xticks(rotation=95)
plt.show()

year_counts = df['year_added'].value_counts().sort_index()

years = year_counts.index
values = year_counts.values
print(year_counts.head())
country_counts = df['country'].str.split(',').explode().value_counts().head(10)

sns.heatmap(country_counts.to_frame(), annot=True, cmap='coolwarm')
plt.title("Top Countries Heatmap")
plt.show()
sns.countplot(x='rating', data=df)
plt.title("Content Rating Distribution")
plt.xticks(rotation=45)
plt.show()
import numpy as np

# Prepare data
year_counts = df['year_added'].value_counts().sort_index()

years = year_counts.index.year
values = year_counts.values

# Fit linear trend
coeffs = np.polyfit(years, values, 1)

# Predict next 2 years
future_years = [years.max()+1, years.max()+2]
predictions = np.polyval(coeffs, future_years)

print("Future Predictions:")
for year, value in zip(future_years, predictions):
    print(f"{year}: {int(value)} titles")
