import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
try:
    df = pd.read_csv('/content/Netflix Dataset.csv')
    print("Dataset loaded successfully!")
except FileNotFoundError:
    print("Error: 'Netflix Dataset.csv' not found. Please check the file path.")
    data = {'Show_Id': ['s1', 's2'],
            'Category': ['TV Show', 'Movie'],
            'Title': ['Title A', 'Title B'],
            'Director': [None, 'Director X'],
            'Cast': ['Actor A, Actor B', 'Actor C, Actor D'],
            'Country': ['United States', 'India'],
            'Release_Date': ['August 14, 2020', 'December 23, 2016'],
            'Rating': ['TV-MA', 'TV-14'],
            'Duration': ['4 Seasons', '93 min'],
            'Type': ['International TV Shows, TV Dramas', 'Dramas, International Movies'],
            'Description': ['Description A', 'Description B']}
    df = pd.DataFrame(data)

df['Release_Date'] = pd.to_datetime(df['Release_Date'], errors='coerce')

df.dropna(subset=['Release_Date'], inplace=True)


df['release_year'] = df['Release_Date'].dt.year

print("Data Preprocessing Complete.")
df.head()

content_distribution = df.groupby(['release_year', 'Category']).size().unstack().fillna(0)

plt.figure(figsize=(12, 6))
sns.lineplot(data=content_distribution, markers=True)
plt.title('Distribution of Movies vs. TV Shows Over the Years')
plt.xlabel('Year')
plt.ylabel('Number of Releases')
plt.legend(title='Category')
plt.grid(True)
df.dropna(subset=['Country'], inplace=True)
top_countries = df['Country'].str.split(', ').explode().value_counts().nlargest(10)

plt.figure(figsize=(12, 6))
sns.barplot(x=top_countries.values, y=top_countries.index, hue=top_countries.index, palette='mako', legend=False)
plt.title('Top 10 Countries Contributing Content to Netflix')
plt.xlabel('Number of Titles')
plt.ylabel('Country')
category_counts = df['Category'].value_counts()
colors = ['#005d5d', '#3ddbd9']

plt.figure(figsize=(5, 5))
plt.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%',
        startangle=140, colors=colors, wedgeprops=dict(width=0.4, edgecolor='w'))
plt.title('Netflix Content Proportion: Movies vs. TV Shows', fontsize=16, fontweight='bold')
plt.axis('equal')
plt.show()
df_genres = df.copy()
df_genres.dropna(subset=['Type'], inplace=True)
df_genres['genre'] = df_genres['Type'].str.split(', ')
df_genres = df_genres.explode('genre')

top_5_genres = df_genres['genre'].value_counts().nlargest(5).index

recent_years_df = df_genres[(df_genres['release_year'] >= 2010) & (df_genres['release_year'] <= 2024)]
top_genres_df = recent_years_df[recent_years_df['genre'].isin(top_5_genres)]

genre_heatmap_data = top_genres_df.groupby(['release_year', 'genre']).size().unstack(fill_value=0)

plt.figure(figsize=(12, 8))
sns.heatmap(genre_heatmap_data.T, annot=True, fmt="d", cmap="Reds", linewidths=.5)
plt.title('Evolution of Top 5 Genres on Netflix (2010-2024)', fontsize=16, fontweight='bold')
plt.xlabel('Year of Release', fontsize=12)
plt.ylabel('Genre', fontsize=12)
plt.xticks(rotation=45)
plt.yticks(rotation=0)
plt.show()
plt.figure(figsize=(12, 8))
rating_order = df['Rating'].value_counts().nlargest(10).index
custom_palette = ['#003f5c', '#a05195', '#d45087', '#2f4b7c', '#665191', '#ffa64a', '#fdb35b','#ffa600', '#ff7c43','#f95d6a']

sns.countplot(y=df['Rating'], order=rating_order, hue=df['Rating'], palette=custom_palette, legend=False)
plt.title('Top 10 Content Ratings on Netflix', fontsize=16, fontweight='bold')
plt.xlabel('Number of Titles', fontsize=12)
plt.ylabel('Rating', fontsize=12)
plt.grid(axis='x', linestyle='--', alpha=0.6)
plt.show()

custom_palette = ['#5c2456', '#80295d', '#a2305d', '#c23c58', '#dc4f4d', '#f0683e', '#fc8629', '#ffa600']
df_ratings = df.copy()
df_ratings.dropna(subset=['Rating'], inplace=True)

top_5_ratings = df_ratings['Rating'].value_counts().nlargest(5).index

recent_ratings_df = df_ratings[(df_ratings['release_year'] >= 2010) & (df_ratings['release_year'] <= 2024)]
top_ratings_df = recent_ratings_df[recent_ratings_df['Rating'].isin(top_5_ratings)]

rating_evolution = pd.crosstab(top_ratings_df['release_year'], top_ratings_df['Rating'], normalize='index') * 100
ax = rating_evolution.plot(kind='bar', stacked=True, color=custom_palette, figsize=(14, 8))

plt.title('Shifting Audience Focus: Ratings Over Time (2010-2024)', fontsize=16, fontweight='bold')
plt.xlabel('Year', fontsize=12)
plt.ylabel('Percentage of Content (%)', fontsize=12)
plt.xticks(rotation=45)
plt.legend(title='Rating', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()
df_movies = df[df['Category'] == 'Movie'].copy()
df_movies['runtime'] = df_movies['Duration'].str.replace(' min', '').astype(int)

plt.figure(figsize=(12, 7))
sns.histplot(df_movies['runtime'], bins=40, kde=True, color='#d4bbff')
plt.title("What's the Ideal Movie Length? Distribution of Runtimes", fontsize=16, fontweight='bold')
plt.xlabel('Movie Duration (Minutes)', fontsize=12)
plt.ylabel('Number of Movies', fontsize=12)
plt.axvline(df_movies['runtime'].median(), color='red', linestyle='--', linewidth=2)
plt.text(df_movies['runtime'].median() + 2, 200, f'Median: {df_movies["runtime"].median():.0f} min', color = 'red')

plt.show()
df_directors = df[df['Category'] == 'Movie'].copy()
df_directors.dropna(subset=['Director'], inplace=True)
top_10_directors = df_directors['Director'].value_counts().nlargest(10)

plt.figure(figsize=(12, 8))
sns.barplot(x=top_10_directors.values, y=top_10_directors.index,
            hue=top_10_directors.index, palette='plasma', legend=False)
plt.title("Netflix's Favorite Directors: A Top 10 List", fontsize=16, fontweight='bold')
plt.xlabel('Number of Movies', fontsize=12)
plt.ylabel('Director', fontsize=12)

plt.show()
df['release_month'] = df['Release_Date'].dt.month_name()

month_order = ['January', 'February', 'March', 'April', 'May', 'June',
               'July', 'August', 'September', 'October', 'November', 'December']
monthly_releases = df['release_month'].value_counts().reindex(month_order)

plt.figure(figsize=(12, 7))
monthly_releases.plot(kind='line', marker='o', color='#8a3ffc', linewidth=3)
plt.title('When Does Netflix Release New Content? A Monthly Breakdown', fontsize=16, fontweight='bold')
plt.xlabel('Month', fontsize=12)
plt.ylabel('Total Content Added', fontsize=12)
plt.xticks(rotation=45)
plt.grid(True, which='both', linestyle='--', linewidth=0.5)

plt.show()
df_actors = df.copy()
df_actors.dropna(subset=['Cast'], inplace=True)

df_cast_exploded = df_actors.assign(Actor=df_actors['Cast'].str.split(', ')).explode('Actor')
df_cast_exploded['Actor'] = df_cast_exploded['Actor'].str.strip()

top_15_actors = df_cast_exploded['Actor'].value_counts().nlargest(15)

plt.figure(figsize=(12, 10))

ax = sns.barplot(x=top_15_actors.values, y=top_15_actors.index,
                 hue=top_15_actors.index, palette='magma')

if ax.legend_ is not None:
    ax.legend_.remove()

plt.title("Netflix's Most Frequent Stars: Top 15 Actors", fontsize=16, fontweight='bold')
plt.xlabel('Number of Appearances', fontsize=12)
plt.ylabel('Actor', fontsize=12)

plt.show()
df_growth = df[df['release_year'] >= 2015].copy()

content_growth = df_growth.groupby(['release_year', 'Category']).size().unstack(fill_value=0)

plt.figure(figsize=(12, 7))
colors = ['#e60023', '#333333'] 
content_growth.plot(kind='area', stacked=True, color=colors, figsize=(12, 7))
plt.title('The Streaming Boom: Content Growth Since 2015', fontsize=16, fontweight='bold')
plt.xlabel('Year', fontsize=12)
plt.ylabel('Number of Titles Added', fontsize=12)
plt.legend(title='Category')
plt.xticks(rotation=0)
plt.show()
df_genres = df.copy()
df_genres.dropna(subset=['Type'], inplace=True)

df_genres_exploded = df_genres.assign(Genre=df_genres['Type'].str.split(', ')).explode('Genre')
df_genres_exploded['Genre'] = df_genres_exploded['Genre'].str.strip()

top_10_genres = df_genres_exploded['Genre'].value_counts().nlargest(10).sort_values()

plt.figure(figsize=(12, 8))

plt.hlines(y=top_10_genres.index, xmin=0, xmax=top_10_genres.values,
           color='#007d79', alpha=0.7, linewidth=2)

plt.plot(top_10_genres.values, top_10_genres.index, "o", markersize=10, color='#004144')

plt.title('Top 10 Genres at a Glance: A Lollipop Chart', fontsize=16, fontweight='bold')
plt.xlabel('Number of Titles', fontsize=12)
plt.ylabel('Genre', fontsize=12)

for i, (value, name) in enumerate(zip(top_10_genres.values, top_10_genres.index)):
    plt.text(value + 50, i, f' {value}', verticalalignment='center', color='#333333')

plt.show()