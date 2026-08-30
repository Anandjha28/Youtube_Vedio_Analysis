import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(
    "Global YouTube Statistics.csv",
    encoding="latin1"
)

df.head()

# print("Rows:", df.shape[0])
# print("Columns:", df.shape[1])

# df.info()

# df.isnull().sum()

# df.describe()

# df.duplicated().sum()
# print("Duplicate rows:", df.duplicated().sum())

# print("Duplicate YouTubers:", df['Youtuber'].duplicated().sum())

# missing = pd.DataFrame({
#     'Missing Values': df.isnull().sum(),
#     'Missing %': (df.isnull().sum() / len(df) * 100).round(2)
# })

# print(missing[missing['Missing Values'] > 0])

# Categorical missing values
# categorical_cols = [
#     'category',
#     'Country',
#     'Abbreviation',
#     'channel_type'
# ]

# for col in categorical_cols:
#     df[col] = df[col].fillna('Unknown')


# # Numerical ranking/performance columns
# numeric_fill_cols = [
#     'video_views_rank',
#     'country_rank',
#     'channel_type_rank',
#     'video_views_for_the_last_30_days'
# ]

# for col in numeric_fill_cols:
#     df[col] = df[col].fillna(df[col].median())

# print(
#     "Missing subscribers_for_last_30_days:",
#     df['subscribers_for_last_30_days'].isnull().sum()
# )

# top_subscribers = df.sort_values(
#     'subscribers',
#     ascending=False
# ).head(10)

# print(
#     top_subscribers[
#         ['Youtuber', 'subscribers', 'video views', 'category', 'Country']
#     ].to_string(index=False)
# )

# top_subscribers = df.sort_values(
#     'subscribers',
#     ascending=False
# ).head(10)

# plt.figure(figsize=(12, 7))

# sns.barplot(
#     data=top_subscribers,
#     x='subscribers',
#     y='Youtuber'
# )

# plt.title('Top 10 YouTube Channels by Subscribers')
# plt.xlabel('Subscribers')
# plt.ylabel('YouTuber')

# plt.tight_layout()
# plt.show()

# top_subscribers = df.sort_values(
#     'subscribers',
#     ascending=False
# ).head(10).copy()

# top_subscribers['subscribers_millions'] = (
#     top_subscribers['subscribers'] / 1_000_000
# )

# plt.figure(figsize=(12, 7))

# sns.barplot(
#     data=top_subscribers,
#     x='subscribers_millions',
#     y='Youtuber'
# )

# plt.title('Top 10 YouTube Channels by Subscribers')
# plt.xlabel('Subscribers (Millions)')
# plt.ylabel('YouTuber')

# plt.tight_layout()
# plt.show()
# category_counts = df['category'].value_counts()

# print(category_counts)
# plt.figure(figsize=(12, 7))

# sns.barplot(
#     x=category_counts.values,
#     y=category_counts.index
# )

# plt.title('Number of YouTube Channels by Category')
# plt.xlabel('Number of Channels')
# plt.ylabel('Category')

# plt.tight_layout()
# plt.show()

# category_counts = (
#     df[df['category'] != 'Unknown']['category']
#     .value_counts()
# )

# print(category_counts)

# plt.figure(figsize=(12, 7))

# sns.barplot(
#     x=category_counts.values,
#     y=category_counts.index
# )

# plt.title('YouTube Channels by Category')
# plt.xlabel('Number of Channels')
# plt.ylabel('Category')

# plt.tight_layout()
# plt.show()

# category_views = (
#     df[df['category'] != 'Unknown']
#     .groupby('category')['video views']
#     .mean()
#     .sort_values(ascending=False)
# )

# print(category_views)
# plt.figure(figsize=(12, 7))

# sns.barplot(
#     x=category_views.values / 1e9,
#     y=category_views.index
# )

# plt.title('Average Video Views by Category')
# plt.xlabel('Average Video Views (Billions)')
# plt.ylabel('Category')

# plt.tight_layout()
# plt.show()

# category_stats = (
#     df[
#         (df['category'] != 'Unknown') &
#         (df['video views'] > 0)
#     ]
#     .groupby('category')['video views']
#     .agg(['count', 'mean', 'median'])
#     .sort_values('mean', ascending=False)
# )

# print(category_stats)


# correlation = df[['subscribers', 'video views']].corr()

# print(correlation)
# plt.figure(figsize=(10, 6))

# sns.scatterplot(
#     data=df,
#     x='subscribers',
#     y='video views'
# )

# plt.title('Subscribers vs Total Video Views')
# plt.xlabel('Subscribers')
# plt.ylabel('Total Video Views')

# plt.tight_layout()
# plt.show()

# country_counts = (
#     df[df['Country'] != 'Unknown']['Country']
#     .value_counts()
# )

# print(country_counts.head(15))
# plt.figure(figsize=(12, 7))

# sns.barplot(
#     x=country_counts.head(15).values,
#     y=country_counts.head(15).index
# )

# plt.title('Top 15 Countries by Number of YouTube Channels')
# plt.xlabel('Number of Channels')
# plt.ylabel('Country')

# plt.tight_layout()
# plt.show()

# country_subscribers = (
#     df[
#         (df['Country'] != 'Unknown') &
#         (df['subscribers'] > 0)
#     ]
#     .groupby('Country')['subscribers']
#     .mean()
#     .sort_values(ascending=False)
# )

# print(country_subscribers.head(15))
# plt.figure(figsize=(12, 7))

# sns.barplot(
#     x=country_subscribers.head(15).values / 1e6,
#     y=country_subscribers.head(15).index
# )

# plt.title('Top 15 Countries by Average Subscribers')
# plt.xlabel('Average Subscribers (Millions)')
# plt.ylabel('Country')

# plt.tight_layout()
# plt.show()

country_views = (
    df[
        (df['Country'] != 'Unknown') &
        (df['video views'] > 0)
    ]
    .groupby('Country')['video views']
    .mean()
    .sort_values(ascending=False)
)

print(country_views.head(15))
plt.figure(figsize=(12, 7))

sns.barplot(
    x=country_views.head(15).values / 1e9,
    y=country_views.head(15).index
)

plt.title('Top 15 Countries by Average Video Views')
plt.xlabel('Average Video Views (Billions)')
plt.ylabel('Country')

plt.tight_layout()
plt.show()