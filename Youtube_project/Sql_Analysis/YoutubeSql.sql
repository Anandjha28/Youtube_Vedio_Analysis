CREATE DATABASE youtube_analytics;

USE youtube_analytics;
SHOW DATABASES;
SHOW TABLES;

-- Q1 Who are the top 10 YouTubers by subscriber count?
SELECT
    Youtuber,
    subscribers,
    `video views`,
    category,
    Country
FROM youtube_analytics.`global youtube statistics`
ORDER BY subscribers DESC
LIMIT 10;

-- Q2 Which categories have the highest average video views
SELECT
    category,
    COUNT(*) AS total_channels,
    ROUND(AVG(`video views`) / 1000000000, 2) AS avg_views_billions
FROM youtube_analytics.`global youtube statistics`
WHERE category IS NOT NULL
  AND `video views` > 0
GROUP BY category
ORDER BY avg_views_billions DESC;

-- Q3 — Which countries have the most YouTube channels?
SELECT
    Country,
    COUNT(*) AS total_channels
FROM youtube_analytics.`global youtube statistics`
WHERE Country IS NOT NULL
GROUP BY Country
ORDER BY total_channels DESC;

-- Q5 Which YouTubers have the highest estimated yearly earnings?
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

-- Q5 — Rank YouTubers by Subscribers.
SELECT
    Youtuber,
    subscribers,
    category,
    Country,
    RANK() OVER (ORDER BY subscribers DESC) AS subscriber_rank
FROM youtube_analytics.`global youtube statistics`
ORDER BY subscriber_rank;

-- Q6 Who are the top 3 YouTubers by subscribers within each category?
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

-- Q7 — High Subscribers but Comparatively Low Views
SELECT
    Youtuber,
    subscribers,
    `video views`,
    category,
    Country,
    ROUND(`video views` / subscribers, 2) AS views_per_subscriber
FROM youtube_analytics.`global youtube statistics`
WHERE subscribers > 0
  AND `video views` > 0
ORDER BY views_per_subscriber ASC
LIMIT 10;