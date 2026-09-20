"""watchbot: mean reversion on a single pair. paper trading only."""
import csv, statistics, sys

WINDOW = 20
BAND = 2.0

def signals(closes):
    for i in range(WINDOW, len(closes)):
        win = closes[i - WINDOW:i]
        mu, sd = statistics.mean(win), statistics.pstdev(win) or 1
        z = (closes[i] - mu) / sd
        yield i, ('SELL' if z > BAND else 'BUY' if z < -BAND else 'HOLD'), round(z, 2)

if __name__ == '__main__':
    rows = list(csv.DictReader(open(sys.argv[1] if len(sys.argv) > 1 else 'kurs.csv')))
    closes = [float(r['close']) for r in rows]
    for i, s, z in signals(closes):
        print(rows[i]['date'], s, z)
