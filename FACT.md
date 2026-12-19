# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
c={r['year']: int(r['pieces_of_mail']) for r in csv.DictReader(open('data/us-mail-volume.csv'))}
print(c['1900'], c['1950'], max(c.items(), key=lambda t: t[1]), c['2025'], c['2025']/c['2006'])
h=list(csv.DictReader(open('data/us-mail-history.csv')))
print(max(h, key=lambda x: int(x['post_offices']))['year'], max(int(x['post_offices']) for x in h), h[-1]['post_offices'])
print(sum(1 for x in h if int(x['year'])>=2007 and int(x['expenses_usd'])>int(x['income_usd'])))
r={x['year']: x for x in csv.DictReader(open('data/us-mail-recent.csv'))}; print(r['2016'], r['2025'])
PY
```

Expected: 1900 7.13 billion; 1950 45.1 billion; peak 2006 213.1 billion; 2025 108.7 billion (51%, "half"); post offices peak 76,945 (1901), 26,362 (2020); expenses > income in all 14 years 2007-2020. Postal Facts 2016 vs 2025: First-Class 61.2 -> 42; marketing 80.9 -> 56.8; packages 5.2 -> 6.8. Outside: 2006 Postal Accountability and Enhancement Act retiree health prefunding behind the 2012 loss.
