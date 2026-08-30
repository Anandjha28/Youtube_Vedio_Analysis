# YouTube Video Analytics --- Data Analysis Project

## Project Overview

This project analyzes global YouTube channel performance using **Python,
SQL, and Power BI**. The analysis focuses on subscribers, total video
views, content categories, countries, upload activity, estimated
earnings, and channel performance.

## Project Objective

The project answers these business questions:

1.  Which YouTubers have the largest subscriber bases?
2.  Which categories have the highest average video views?
3.  Which countries have the most YouTube channels?
4.  Which channels have the highest estimated yearly earnings?
5.  How are YouTubers ranked by subscribers?
6.  Who are the top 3 YouTubers within each category?
7.  Which channels have high subscribers but comparatively low views?

## Dataset

**File:** `Global YouTube Statistics.csv`

-   Rows: **995**
-   Columns: **28**

Important fields include `Youtuber`, `subscribers`, `video views`,
`category`, `uploads`, `Country`, `channel_type`, recent views,
estimated monthly/yearly earnings, creation date, and country-level
indicators.

## Python Analysis

### Tools

-   Python
-   Pandas
-   NumPy
-   Matplotlib
-   Seaborn

### Analysis Performed

-   Data inspection and quality checking
-   Missing-value analysis
-   Duplicate checking
-   Top YouTubers by subscribers
-   Channel distribution by category
-   Average views by category
-   Subscribers vs. total video views
-   Country-wise analysis

### Key Python Findings

-   **T-Series** has the largest subscriber base in the dataset with
    approximately **245 million subscribers**.
-   **Entertainment** is the most represented category by number of
    channels.
-   **Shows** has the highest average video views per channel in the
    Python analysis.
-   Subscriber count is an important KPI, but it does not by itself
    explain total video views.

## SQL Analysis

**Database:** `youtube_analytics`

**Table:** `global youtube statistics`

Because the table name contains spaces, SQL queries use backticks.

### Q1 --- Top 10 YouTubers by Subscribers

``` sql
SELECT
    Youtuber,
    subscribers,
    `video views`,
    category,
    Country
FROM youtube_analytics.`global youtube statistics`
ORDER BY subscribers DESC
LIMIT 10;
```

### Q2 --- Categories with Highest Average Views

``` sql
SELECT
    category,
    COUNT(*) AS total_channels,
    ROUND(AVG(`video views`) / 1000000000, 2) AS avg_views_billions
FROM youtube_analytics.`global youtube statistics`
WHERE category IS NOT NULL
  AND `video views` > 0
GROUP BY category
ORDER BY avg_views_billions DESC;
```

### Q3 --- Countries with the Most Channels

``` sql
SELECT
    Country,
    COUNT(*) AS total_channels
FROM youtube_analytics.`global youtube statistics`
WHERE Country IS NOT NULL
GROUP BY Country
ORDER BY total_channels DESC
LIMIT 10;
```

### Q4 --- Highest Estimated Yearly Earnings

``` sql
SELECT
    Youtuber,
    subscribers,
    `video views`,
    category,
    Country,
    lowest_yearly_earnings,
    highest_yearly_earnings
FROM youtube_analytics.`global youtube statistics`
ORDER BY highest_yearly_earnings DESC
LIMIT 10;
```

### Q5 --- Rank YouTubers by Subscribers

``` sql
SELECT
    Youtuber,
    subscribers,
    category,
    Country,
    RANK() OVER (ORDER BY subscribers DESC) AS subscriber_rank
FROM youtube_analytics.`global youtube statistics`
ORDER BY subscriber_rank;
```

### Q6 --- Top 3 YouTubers in Each Category

``` sql
SELECT
    Youtuber,
    category,
    subscribers,
    Country,
    category_rank
FROM (
    SELECT
        Youtuber,
        category,
        subscribers,
        Country,
        RANK() OVER (
            PARTITION BY category
            ORDER BY subscribers DESC
        ) AS category_rank
    FROM youtube_analytics.`global youtube statistics`
    WHERE category IS NOT NULL
) AS ranked_channels
WHERE category_rank <= 3
ORDER BY category, category_rank;
```

### Q7 --- High Subscribers but Comparatively Low Views

``` sql
SELECT
    Youtuber,
    subscribers,
    `video views`,
    category,
    Country,
    ROUND(`video views` / subscribers, 2) AS views_per_subscriber
FROM youtube_analytics.`global youtube statistics`
WHERE subscribers >= 10000000
  AND `video views` > 0
ORDER BY views_per_subscriber ASC
LIMIT 10;
```

## Power BI Dashboard

The Power BI dashboard provides an interactive view of:

-   Total YouTubers
-   Highest viewed channel
-   Highest subscriber channel
-   Most popular category
-   Top earning channel
-   Top 5 categories by views
-   Top 5 YouTubers by total views
-   Top 5 YouTubers by uploads
-   Top 5 YouTubers by subscribers
-   Top 5 YouTubers by estimated earnings
-   Country filtering

### Dashboard Highlights

-   **T-Series** is the leading channel across several major KPIs.
-   T-Series has approximately **245M subscribers** and **228B total
    views** in the dashboard.
-   **Music** contributes the highest overall category views in the
    Power BI dashboard.
-   Several leading-view and leading-earning channels are Indian
    channels.
-   News channels appear prominently among channels with high upload
    activity.

## Data Storytelling

### Story 1 --- A Small Number of Channels Dominate

A relatively small group of channels accounts for a large share of
subscribers, views, and estimated earnings. T-Series is the strongest
example.

### Story 2 --- Channel Count and Average Performance Are Different

Entertainment has the largest number of channels, but Shows has the
highest average views per channel in the Python analysis.

### Story 3 --- Music Has Massive Overall Reach

The Power BI dashboard shows Music as the largest category by total
views.

### Story 4 --- Indian Channels Have Strong Representation

T-Series, SET India, Sony SAB, Zee TV, and Colors TV appear prominently
among high-view and high-earning channels.

### Story 5 --- Subscribers Are Not the Only KPI

Subscriber count should be evaluated alongside total views, recent
views, upload activity, and estimated earnings.

## Business Recommendations

1.  Track multiple KPIs rather than subscribers alone.
2.  Study high-performing categories to understand audience demand.
3.  Maintain consistent publishing, particularly for time-sensitive
    content such as news.
4.  Compare total views and average views to avoid misleading
    conclusions.
5.  Use country-level analysis to understand geographic audience
    opportunities.

## Dataset Limitations

The initial project idea mentioned sentiment analysis, tags, and
trending duration. Those analyses were **not forced into the project**
because this dataset is channel-level and does not contain the required
fields.

Specifically:

-   No `tags` column is available.
-   No video-level `trending_date` is available.
-   The dataset is primarily channel-level rather than
    individual-video-level.
-   Estimated earnings are estimates, not verified revenue.
-   Some records contain missing country/category information.
-   Some channels contain zero recorded video views.

## Project Workflow

``` text
Raw Dataset
    ↓
Data Cleaning
    ↓
Python EDA
    ↓
Python Visualizations
    ↓
SQL Business Analysis
    ↓
Power BI Dashboard
    ↓
Data Storytelling
    ↓
Insights & Recommendations
```

## Technologies

**Python:** Pandas, NumPy, Matplotlib, Seaborn

**Database:** MySQL

**Visualization:** Microsoft Power BI

## Conclusion

This project demonstrates an end-to-end data analytics workflow. Python
was used for data cleaning and exploratory analysis, SQL was used for
structured business questions and advanced ranking, and Power BI was
used to communicate the results through an interactive dashboard.

The analysis shows that YouTube success is driven by multiple factors.
T-Series emerged as a leading channel across subscribers, views, and
estimated earnings. Entertainment had the largest number of channels,
while Music had the highest total category views in the Power BI
dashboard and Shows had the highest average views per channel in the
Python analysis.

Overall, the project demonstrates practical skills in **data cleaning,
EDA, SQL, visualization, dashboarding, and data storytelling**.

## Author

**Anand Jha**

**Project:** YouTube Video Analytics

**Tools:** Python \| SQL \| Power BI
