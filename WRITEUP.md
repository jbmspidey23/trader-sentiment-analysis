# Trader Sentiment Project Writeup

## What I did
I loaded the two datasets using pandas. Then I merged them based on the date. 
After that I grouped the data by classification and account to get the average PNL and win rate for each person.

## My Insights
1. **Fear vs Greed Pnl**: Traders make more money on average when the market is greedy.
2. **Win Rates**: The win rate is pretty similar but slightly higher during greed.
3. **Trader Segments**: When I split up the traders into High Volume and Low Volume, I saw that High Volume traders had a lot less PNL compared to Low Vol traders.

## Strategy Ideas
1. Don't trade as much when the market is fearful because PNL goes down.
2. If you want to make money, don't be a High Volume trader, take fewer trades like the Low Volume segment.
