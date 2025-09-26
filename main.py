import os
import tweepy
import pandas as pd
from textblob import TextBlob
from dotenv import load_dotenv

# ==== Load environment variables ====
load_dotenv()
bearer_token = os.getenv("BEARER_TOKEN")

if not bearer_token:
    raise ValueError("No BEARER_TOKEN found. Make sure it's set in your .env file.")

# ==== Authenticate ====
client = tweepy.Client(bearer_token=bearer_token)

# ==== Settings ====
username = "dreynolds5412"  # change this to any handle you want
max_results = 20            # number of tweets to fetch

# ==== Get user info ====
user = client.get_user(username=username, user_fields=["public_metrics"]).data

# ==== Fetch tweets ====
tweets = client.get_users_tweets(
    id=user.id,
    tweet_fields=["created_at", "public_metrics"],
    max_results=max_results
)

# ==== Process tweets ====
data = []
for tweet in tweets.data:
    text = tweet.text
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    subjectivity = analysis.sentiment.subjectivity
    
    row = {
        "username": username,
        "text": text,
        "polarity": polarity,
        "subjectivity": subjectivity,
        "followers": user.public_metrics["followers_count"],
        "retweets": tweet.public_metrics["retweet_count"],
        "likes": tweet.public_metrics["like_count"],
        "replies": tweet.public_metrics["reply_count"],
        "date_time": tweet.created_at
    }
    data.append(row)

# ==== Save results ====
df = pd.DataFrame(data)
print(df.head())  # preview in console

# Save to Excel file
df.to_excel("tweets_analysis.xlsx", index=False)
print("✅ Data saved to tweets_analysis.xlsx")
