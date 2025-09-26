Twitter Sentiment Analysis

This project collects recent tweets from a Twitter/X username using the Twitter API v2. It analyzes each tweet with TextBlob to measure polarity and subjectivity, then saves the results in an Excel file along with engagement metrics such as followers, retweets, likes, and replies.

Project Structure

main.py – main script for fetching tweets and analyzing them

.env – stores your bearer token (not shared to GitHub)

.gitignore – ensures .env, venv/, and other local files are not pushed

requirements.txt – lists required Python packages

tweets_analysis.xlsx – output file created after running the script


How It Works

Loads your bearer token securely from .env.

Fetches tweets from the specified username.

Runs sentiment analysis (polarity and subjectivity).

Collects engagement data (followers, retweets, likes, replies).

Saves results into an Excel file for further use.


Requirements

Python 3.9+

Tweepy

TextBlob

python-dotenv

pandas

openpyxl


Security

The .env file stores your API key and should never be pushed to GitHub. The .gitignore file prevents this by ignoring sensitive files and your virtual environment.