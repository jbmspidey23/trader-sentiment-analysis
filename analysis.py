import pandas as pd
import matplotlib.pyplot as plt
import os

print("part a - loading datasets")
sentiment_df = pd.read_csv('data/sentiment.csv')
trader_df = pd.read_csv('data/trader_data.csv')

print("sentiment nulls:")
print(sentiment_df.isnull().sum())
print("trader nulls:")
print(trader_df.isnull().sum())

# fix dates
sentiment_df['date'] = pd.to_datetime(sentiment_df['date'])
trader_df['date'] = pd.to_datetime(trader_df['Timestamp'], unit='ms').dt.date
trader_df['date'] = pd.to_datetime(trader_df['date'])

merged = pd.merge(trader_df, sentiment_df, on='date', how='inner')

merged['is_win'] = merged['Closed PnL'] > 0

metrics = merged.groupby(['date', 'classification', 'Account']).agg(
    daily_pnl=('Closed PnL', 'sum'),
    trades=('Trade ID', 'count'),
    wins=('is_win', 'sum')
).reset_index()

metrics['win_rate'] = metrics['wins'] / metrics['trades']

print("part b - analysis")
by_sentiment = metrics.groupby('classification').mean(numeric_only=True)
print(by_sentiment)

fear = metrics[metrics['classification'] == 'Fear']
greed = metrics[metrics['classification'] == 'Greed']

print("Fear PnL:", fear['daily_pnl'].mean())
print("Greed PnL:", greed['daily_pnl'].mean())

# make charts
os.makedirs('charts', exist_ok=True)

by_sentiment['daily_pnl'].plot(kind='bar')
plt.title('Average PnL by Sentiment')
plt.tight_layout()
plt.savefig('charts/pnl_by_sentiment.png')
plt.clf()

by_sentiment['win_rate'].plot(kind='bar')
plt.title('Win Rate by Sentiment')
plt.tight_layout()
plt.savefig('charts/winrate_by_sentiment.png')
plt.clf()

by_sentiment['trades'].plot(kind='bar')
plt.title('Average Trades per Day by Sentiment')
plt.tight_layout()
plt.savefig('charts/trades_by_sentiment.png')
plt.clf()

# segmentation
traders = merged.groupby('Account').agg(
    total_trades=('Trade ID', 'count'),
    total_pnl=('Closed PnL', 'sum')
).reset_index()

mid = traders['total_trades'].median()
traders['type'] = traders['total_trades'].apply(lambda x: 'High Vol' if x > mid else 'Low Vol')

print(traders.groupby('type')['total_pnl'].mean())

traders.groupby('type')['total_pnl'].mean().plot(kind='bar')
plt.title('PnL by Trader Type')
plt.tight_layout()
plt.savefig('charts/segment_pnl.png')
plt.clf()

print("done")
