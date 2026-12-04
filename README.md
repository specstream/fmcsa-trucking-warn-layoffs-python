# FMCSA trucking carriers and WARN layoff notices in Python

Python recipes for the FMCSA motor carrier register and US WARN layoff notices, kept by [SpecStream](https://specstream.ai/data/carriers?src=gh-fmcsa-warn), the live web data engine. A carrier row has its USDOT number, fleet, drivers, cargo, roadside inspections, out of service orders and crashes over 24 months. A WARN row has the employer, place, notice and effective dates, workers affected and the state agency it was read from. Standard library only, no key for the free sample.

| Dataset | Rows on December 2, 2026 | Page |
|---|---|---|
| Active US motor carriers on the FMCSA register | 2,226,052 | [/data/carriers](https://specstream.ai/data/carriers) |
| For hire carriers with 5 or more power units | 122,955 | [/data/carriers/type/for-hire](https://specstream.ai/data/carriers/type/for-hire) |
| General freight carriers with 5 or more power units | 120,426 | [/data/carriers/cargo/general-freight](https://specstream.ai/data/carriers/cargo/general-freight) |
| Hazardous materials carriers with 5 or more power units | 34,096 | [/data/carriers/type/hazmat](https://specstream.ai/data/carriers/type/hazmat) |
| WARN layoff and closure notices, the first dated 1988 | 52,709 | [/data/layoffs](https://specstream.ai/data/layoffs) |
| WARN notices in California | 17,420 | [/data/layoffs/state/california](https://specstream.ai/data/layoffs/state/california) |
| WARN notices in Texas for 100 or more workers | 2,146 | [/data/layoffs/state/texas/100-plus-workers](https://specstream.ai/data/layoffs/state/texas/100-plus-workers) |

The carrier lists hold carriers with 5 or more power units on the FMCSA register of November 19, 2026, with inspections and crashes from November 19, 2024 to November 19, 2026. Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/fmcsa-trucking-warn-layoffs-python
cd fmcsa-trucking-warn-layoffs-python

python recipes/for_hire_carriers.py          # no key, no install
python recipes/hazmat_carriers.py
python recipes/general_freight_carriers.py
python recipes/warn_layoffs.py
python recipes/large_layoffs_by_state.py
```

```
Hazardous materials carriers in the US: 34,096 rows, carriers with 5 or more power units on the FMCSA register of November 19, 2026; ...
https://specstream.ai/data/carriers/type/hazmat

Legal name                      City          State  Power units  Drivers  Inspections, 24 months  Vehicle out of service orders, 24 months  Crashes, 24 months
CD2 Construction LLC            Pittsburgh    PA     8            4        0                       0                                         0
Ozer Group LLC                  Van Nuys      CA     6            4        0                       0                                         0
```

Without a key, each prints the 10 newest rows. Narrow any dataset by state, cargo, fleet size or year:

```bash
python find_lists.py "hazardous materials carriers texas" --family carriers
#     2,428  $   104.28  /data/carriers/type/hazmat/texas
#       862  $    43.10  /data/carriers/type/hazmat/texas/20-plus-power-units
#       397  $    19.85  /data/carriers/type/hazmat/texas/50-plus-power-units
python find_lists.py "warn notices california"
#    17,420  $   254.20  /data/layoffs/state/california
#     5,075  $   130.75  /data/layoffs/state/california/closures
#     3,962  $   119.62  /data/layoffs/state/california/100-plus-workers

python recipes/hazmat_carriers.py --list /data/carriers/type/hazmat/texas/50-plus-power-units
python recipes/general_freight_carriers.py --list /data/carriers/cargo/general-freight/texas/20-plus-power-units
python recipes/warn_layoffs.py --list /data/layoffs/state/california
python recipes/large_layoffs_by_state.py --list /data/layoffs/state/california/100-plus-workers
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/for_hire_carriers.py --rows --since 2026-11-01 --max-cents 0      # prices them, charges nothing
python recipes/for_hire_carriers.py --rows --since 2026-11-01 --max-cents 500 --csv carriers.csv
```

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/fmcsa-trucking-warn-layoffs-python && SPECSTREAM_API_KEY=... python recipes/for_hire_carriers.py --list /data/carriers/type/for-hire/texas --rows --new-only --max-cents 500 --csv new-carriers.csv
0 8 * * 1  cd /path/to/fmcsa-trucking-warn-layoffs-python && SPECSTREAM_API_KEY=... python recipes/warn_layoffs.py --list /data/layoffs/state/california --rows --new-only --max-cents 300 --csv new-layoffs.csv
```

Each run takes only the rows your key has not had. A truck insurer or a freight broker sees each newly registered carrier once, and a staffing firm, a lender or an outplacement team sees each new layoff notice once.

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/carriers/type/hazmat")                  # rows, columns, period, last update
sample("/data/layoffs")                                 # the 10 newest rows, free
find_lists("texas", family="carriers")                  # sub-lists by state, cargo and fleet size
rows("/data/carriers/type/hazmat", max_cents=0)         # prices the rows waiting, charges nothing
rows("/data/layoffs", max_cents=500, new_only=True)     # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file also has `web_search()` and `extract()` for the live web.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after, $15 at least |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit when you sign up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* Every carrier list: [specstream.ai/data/carriers](https://specstream.ai/data/carriers)
* Every WARN list: [specstream.ai/data/layoffs](https://specstream.ai/data/layoffs)
* For truck insurers and freight: [specstream.ai/for/trucking-freight-insurance](https://specstream.ai/for/trucking-freight-insurance)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* Open samples with DOIs: [global freight and logistics companies](https://zenodo.org/records/24810784) and [US WARN notices 2025 to 2026](https://zenodo.org/records/24814065)
* Shippers and sites: [global manufacturer data](https://specstream.ai/supply-chain-manufacturer-data) and [retail store locations](https://specstream.ai/retail-store-locations-data)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Live web search and page text inside Clay tables: [specstream.ai/integrations/clay](https://specstream.ai/integrations/clay)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
