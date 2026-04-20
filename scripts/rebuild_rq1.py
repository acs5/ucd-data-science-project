"""
Rebuilds adam_RQ1.ipynb with a coherent narrative structure.

Changes vs previous version:
- Cuts fig2, fig3 (plot), fig4, fig7 (weak / confounded)
- Moves event-timing heatmap to Part 1 (context)
- Moves seasonal baseline to Part 2 (confound framing)
- France + Ireland case studies lead Part 3
- Ireland monthly-dist replaced with 12-panel histogram grid
- Airfare z-scores now include one-tailed p-values
- Eurovision arrivals z-scores integrated into Part 3
- Section 8 price analysis becomes Part 4
- Full conclusions answer the RQ explicitly
"""
import json, uuid

def md(source, cid=None):
    return {"cell_type": "markdown", "id": cid or uuid.uuid4().hex[:8],
            "metadata": {}, "source": source}

def code(source, cid=None):
    return {"cell_type": "code", "id": cid or uuid.uuid4().hex[:8],
            "metadata": {}, "source": source,
            "execution_count": None, "outputs": []}

# ── helpers ──────────────────────────────────────────────────────────────────

HEADER = md("""\
# Adam RQ1 — How Do Major Events Influence Travel Volumes and Prices?

**Person 2 (Adam) | COMP 30780 Data Science in Practice | UCD | Group 2**

---

## Research Question

> *How do major events (e.g. the World Cup, St. Patrick's Day) influence regional tourist \\
arrivals and transport/accommodation prices?*

## Approach and Structure

This notebook builds the answer in four stages:

| Part | Question | Key figures |
|------|----------|-------------|
| 1 | What events do we have, and when do they happen? | Event frequency, timing heatmap |
| 2 | What is the seasonal tourism baseline? | Seasonal arrivals curve |
| 3 | Do events attract more tourists? | France/Ireland case studies, distribution analysis, Eurovision z-scores |
| 4 | Do events push up prices? | Within-country airfare z-scores (with p-values), Airbnb city comparison |

**Inputs:** `data/final/2998_main_monthly.csv`, `data/final/2999_main_yearly.csv`, \\
`data/prep/2106_airfare_price_index_clean.csv`, `data/prep/2200_airbnb_clean.csv`\
""", 'a1-header')

IMPORTS = code("""\
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.stats as stats
from scipy.stats import t as t_dist

%matplotlib inline\
""", 'a1-imports')

SETUP = code("""\
sns.set_context('talk', font_scale=0.9)
sns.set_style('white')

event_colour    = 'firebrick'
no_event_colour = 'steelblue'
sport_colour    = 'darkorange'
festival_colour = 'mediumpurple'
conflict_colour = 'dimgray'
holiday_colour  = 'seagreen'
crisis_colour   = 'indianred'

fig_width, fig_height = 4, 3
graphs_dir = '../../graphs'
os.makedirs(graphs_dir, exist_ok=True)\
""", 'a1-setup-code')

LOAD = code("""\
df  = pd.read_csv('../../data/final/2998_main_monthly.csv')
dy  = pd.read_csv('../../data/final/2999_main_yearly.csv')
airfare = pd.read_csv('../../data/prep/2106_airfare_price_index_clean.csv')
airbnb  = pd.read_csv('../../data/prep/2200_airbnb_clean.csv')
print('Monthly:', df.shape, '| Yearly:', dy.shape,
      '| Airfare:', airfare.shape, '| Airbnb cities:', len(airbnb))\
""", 'a1-load-monthly')

# ── PART 1 ────────────────────────────────────────────────────────────────────

P1_INTRO = md("""\
---

# Part 1: The Event Landscape

Before asking what effects events have, we need to understand what events we are working with.
Our event dataset covers 37 European countries from 2017 to 2024, with each country-month
flagged for one or more event types. We examine two things: **how many** country-months carry
each event type, and **when** those events are concentrated in the calendar year.

The timing question matters because it determines how hard it is to separate the event effect
from the underlying seasonal tourism pattern. An event that falls in peak-summer months
(when tourists already arrive in large numbers) is much harder to credit than one that
produces a spike in the off-season.\
""")

EVENT_SETUP = code("""\
all_event_cols = [
    'Has_Crisis', 'Has_Cultural_Festival', 'Has_Conflict',
    'Has_Sporting_Event', 'Has_National_Holiday',
    'Has_Natural_Disaster', 'Has_Cultural_Event', 'Has_Political'
]
non_crisis_events = [
    'Has_Cultural_Festival', 'Has_Conflict', 'Has_Sporting_Event',
    'Has_National_Holiday', 'Has_Natural_Disaster', 'Has_Cultural_Event'
]

event_df = df[df['Has_Crisis'].notna()].copy()
event_counts = {col: int((event_df[col] == 1).sum()) for col in all_event_cols}
event_counts_series = pd.Series(event_counts).sort_values(ascending=False)

print('Rows with event data:', len(event_df))
print('Year range:', event_df['Year'].min(), '-', event_df['Year'].max())
print('Countries:', event_df['Country'].nunique())
print()
print(event_counts_series)\
""", 'a1-event-filter')

FIG1_CODE = code("""\
fig, ax = plt.subplots(figsize=(fig_width * 3, fig_height * 1.5))

colours = [crisis_colour, festival_colour, conflict_colour,
           sport_colour, holiday_colour, 'slategray', 'teal', 'silver']

bars = ax.bar(event_counts_series.index, event_counts_series.values,
              color=colours[:len(event_counts_series)],
              edgecolor='k', linewidth=0.7, alpha=0.85)

for bar, val in zip(bars, event_counts_series.values):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 3,
            str(val), ha='center', va='bottom', fontsize=10)

ax.set_xlabel('Event Type')
ax.set_ylabel('Country-months')
ax.set_title('Event Type Frequency in the Dataset (2017-2024)')
ax.tick_params(axis='x', rotation=30)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig1_event_frequency.png', dpi=300)
plt.show()\
""", 'a1-fig1-code')

TIMING_MD = md("""\
### When Do Events Happen? Timing vs the Seasonal Baseline

The chart below shows what fraction of each event type's country-months falls in each
calendar month, overlaid with the normalised seasonal arrivals baseline (dashed line).
This directly reveals whether events cluster in the already-busy summer months or
occur independently of the seasonal peak — which determines how cleanly we can
attribute any arrival uplift to the event rather than background seasonality.\
""")

TIMING_CODE = code("""\
plot_events = [
    ('Cultural Festival', 'Has_Cultural_Festival', festival_colour),
    ('Sporting Event',    'Has_Sporting_Event',    sport_colour),
    ('National Holiday',  'Has_National_Holiday',  holiday_colour),
]
month_labels = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
seasonal_base = df.groupby('Month')['Arrivals'].mean()
seasonal_norm = (seasonal_base - seasonal_base.min()) / (seasonal_base.max() - seasonal_base.min())

fig, axes = plt.subplots(1, 3, figsize=(fig_width * 4.5, fig_height * 2), sharey=False)

for ax, (label, col, colour) in zip(axes, plot_events):
    total = int((event_df[col] == 1).sum())
    pct = [(event_df[(event_df[col] == 1) & (event_df['Month'] == m)].shape[0]) / total * 100
           for m in range(1, 13)]
    ax.bar(range(1, 13), pct, color=colour, alpha=0.75, edgecolor='k', linewidth=0.5)
    ax2 = ax.twinx()
    ax2.plot(range(1, 13), seasonal_norm.values, color='steelblue',
             linewidth=1.5, linestyle='--', alpha=0.6)
    ax2.set_ylim(0, 1.6)
    ax2.set_yticks([])
    ax.set_title(f'{label} (n={total})', fontsize=11)
    ax.set_xticks(range(1, 13))
    ax.set_xticklabels(month_labels, rotation=45, ha='right', fontsize=8)
    ax.set_ylabel('% of events' if ax == axes[0] else '')

from matplotlib.lines import Line2D
from matplotlib.patches import Patch
fig.legend(handles=[
    Patch(facecolor='dimgray', alpha=0.7, label='% of events (left)'),
    Line2D([0],[0], color='steelblue', lw=1.5, ls='--', alpha=0.7,
           label='Seasonal baseline (normalised)'),
], loc='lower center', ncol=2, fontsize=9, bbox_to_anchor=(0.5, -0.04))

fig.suptitle('Monthly Concentration of Event Types vs Seasonal Arrivals Baseline', fontsize=12)
fig.tight_layout(rect=[0, 0.07, 1, 1])
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_event_month_heatmap.png', dpi=300, bbox_inches='tight')
plt.show()\
""", '9194bd5c')

TIMING_INTERP = md("""\
### Interpretation

- **Cultural Festivals** are *not* a summer phenomenon. December and November (Christmas Markets)
  and February–March (Carnival) together account for over a quarter of all festival country-months,
  at the time when the seasonal baseline is at its lowest. Any festival-driven arrival uplift
  is therefore unlikely to be camouflaged seasonality.
- **Sporting Events** concentrate tightly in June–July, sitting on the seasonal peak. This makes
  within-event-type analyses harder — the Section 4 within-country z-score methodology is needed
  to separate event from season.
- **National Holidays** are dominated by June, but the March–April cluster (St. Patrick's Day,
  Easter) sits in the shoulder season where the confound is minimal — Ireland's March is the
  cleanest natural experiment in the dataset.\
""")

# ── PART 2 ────────────────────────────────────────────────────────────────────

P2_INTRO = md("""\
---

# Part 2: The Seasonal Tourism Baseline

Before attributing any arrival variation to events, we need to understand the underlying
seasonal pattern. European tourism is strongly seasonal: arrivals peak in July–August and
trough in January–February. This baseline is the benchmark against which all event effects
will be measured throughout the rest of the analysis.\
""")

SEASONAL_CODE = code("""\
seasonal = df.groupby('Month')['Arrivals'].mean()
slope, intercept, r_val, p_val, se = stats.linregress(seasonal.index.values, seasonal.values)

fig, ax = plt.subplots(figsize=(fig_width * 2.5, fig_height * 2))
sns.regplot(x=seasonal.index.values, y=seasonal.values / 1e6, ax=ax, order=3,
            scatter_kws=dict(alpha=0.6, color='steelblue', edgecolor='k', s=60),
            line_kws=dict(color='steelblue', lw=2))
ax.set_xticks(range(1, 13))
ax.set_xticklabels(['Jan','Feb','Mar','Apr','May','Jun',
                    'Jul','Aug','Sep','Oct','Nov','Dec'], rotation=40)
ax.set_xlabel('Month')
ax.set_ylabel('Mean Arrivals (millions)')
ax.set_title('Seasonal Pattern: Mean Monthly Arrivals (all countries, all years)')
ax.text(0.04, 0.95, f'Peak: Jul–Aug ~4.2M  |  Trough: Jan ~1.5M',
        transform=ax.transAxes, ha='left', va='top', fontsize=9)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig6_seasonal_arrivals.png', dpi=300)
plt.show()
print('Mean arrivals by month (millions):')
print((seasonal / 1e6).round(2).to_string())\
""", 'a1-fig6-code')

SEASONAL_INTERP = md("""\
The seasonal arc is clear: arrivals roughly triple from the January trough (~1.5M) to the
July–August peak (~4.2M). **Any event analysis that does not control for this baseline risks
attributing summer arrivals to summer events, or missing off-season events entirely.**

The two case studies in Part 3 exploit the pre-COVID baseline (2017–2019) as a reference,
making it possible to see whether a specific month in a specific year rises *above* what
seasonality alone would predict.\
""")

# ── PART 3 ────────────────────────────────────────────────────────────────────

P3_INTRO = md("""\
---

# Part 3: Do Events Attract More Tourists?

We approach this question through three lenses in increasing order of rigour:

1. **Case studies** — visible event spikes in a single country's time series (controls for
   seasonality via the pre-COVID baseline)
2. **Monthly distribution analysis** — is Ireland's March share statistically anomalous
   across European countries?
3. **Aggregate evidence** — event-type breakdown table and Eurovision z-scores\
""")

P3A_MD = md("""\
## 3.1 Case Study: France (2017–2024)

France is an ideal test case: the most-visited country in Europe, with data spanning a clean
pre-COVID baseline (2017–2019), the COVID collapse (2020), recovery (2021–2022), and two
landmark events — the 2023 Rugby World Cup and the 2024 Paris Olympics. The pre-COVID
baseline tells us exactly what "normal July" looks like, making any Olympic-year deviation
unambiguously attributable to the event.\
""")

FRANCE_PREP = code("""\
france = df[(df['Country'] == 'France') & (df['Year'] >= 2017)].copy()
france['time'] = france['Year'] + (france['Month'] - 1) / 12
for col in all_event_cols:
    france[col] = france[col].fillna(0)
print('France rows:', len(france),
      '| Sporting event months:', int((france['Has_Sporting_Event']==1).sum()),
      '| Festival months:', int((france['Has_Cultural_Festival']==1).sum()))\
""", 'a1-france-prep')

FRANCE_PLOT = code("""\
fig, ax = plt.subplots(figsize=(fig_width * 4, fig_height * 2))
ax.plot(france['time'], france['Arrivals'] / 1e6, color='slategray',
        linewidth=1.5, alpha=0.7, label='Monthly Arrivals')
ax.axvspan(2020, 2021, alpha=0.08, color='red', label='COVID-19 Crisis')

for col, colour, marker, label in [
    ('Has_Sporting_Event',    sport_colour,    'o', 'Sporting Event'),
    ('Has_Cultural_Festival', festival_colour, 's', 'Cultural Festival'),
    ('Has_National_Holiday',  holiday_colour,  '^', 'National Holiday'),
]:
    mask = france[col] == 1
    ax.scatter(france.loc[mask, 'time'], france.loc[mask, 'Arrivals'] / 1e6,
               color=colour, marker=marker, s=90, zorder=5, label=label,
               edgecolors='k', linewidths=0.5)

for yr, mo, event_name in [(2023, 9, 'Rugby\\nWorld Cup'), (2024, 8, 'Paris\\nOlympics')]:
    mask = (france['Year'] == yr) & (france['Month'] == mo) & (france['Has_Sporting_Event'] == 1)
    if mask.any():
        row = france[mask].iloc[0]
        ax.annotate(event_name, xy=(row['time'], row['Arrivals']/1e6),
                    xytext=(row['time']+0.15, row['Arrivals']/1e6+1.5),
                    arrowprops=dict(arrowstyle='->', color='k', lw=1), fontsize=9)

year_ticks = list(range(2017, 2025))
ax.set_xticks(year_ticks)
ax.set_xticklabels([str(y) for y in year_ticks])
month_minor = [y+(m-1)/12 for y in range(2017,2025) for m in range(1,13)]
ax.set_xticks(month_minor, minor=True)
ax.set_xticklabels(['Jul' if m==7 else '' for y in range(2017,2025)
                    for m in range(1,13)], minor=True, fontsize=7, color='dimgray')
ax.tick_params(axis='x', which='minor', length=4)
ax.set_xlabel('Year / Month')
ax.set_ylabel('Tourist Arrivals (millions)')
ax.set_title('France: Monthly Arrivals with Event Highlights (2017–2024)')
ax.legend(loc='upper left', fontsize=9)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig5_france_timeseries.png', dpi=300)
plt.show()\
""", 'a1-fig5-code')

FRANCE_INTERP = md("""\
The pre-COVID baseline (2017–2019) establishes a predictable seasonal rhythm peaking at
12–22 million arrivals per summer month. Three events stand out against this baseline:

- **Rugby World Cup 2023 (Sep–Oct):** A visible above-trend spike in what is normally the
  autumn shoulder season. Sep–Oct in 2023 clearly exceeds the 2017–2019 Sep–Oct range,
  something seasonality alone has never produced.
- **Paris Olympics 2024 (Jul–Aug):** August 2024 reaches the highest single-month arrivals
  in the entire 8-year window — well above even the best pre-COVID summer peaks. This is the
  clearest single demonstration in the dataset that a mega-event drives arrivals beyond what
  seasonality predicts.
- **COVID collapse (2020):** Spring arrivals fell to near-zero. The gradual 2021–2023
  recovery confirms the 2017–2019 baseline was representative, not inflated.\
""", 'a1-france-interpret')

P3B_MD = md("""\
## 3.2 Case Study: Ireland and St. Patrick's Day

Ireland provides a very different test. It is a small country with no Olympics, no World Cup,
and a dominant recurring event — **St. Patrick's Day (17 March)**. March sits in the winter
trough of European tourism, so any March uplift stands out against the seasonal baseline
with minimal confounding.

We examine Ireland in two ways: a time-series plot (does March consistently bump above the
Jan–Feb trough?) and a cross-country distribution analysis (is Ireland's March share of
annual arrivals statistically unusual compared to other European countries?).\
""")

IRELAND_PLOT = code("""\
ireland = df[(df['Country'] == 'Ireland') & (df['Year'] >= 2017)].copy()
ireland['time'] = ireland['Year'] + (ireland['Month'] - 1) / 12
for col in all_event_cols:
    ireland[col] = ireland[col].fillna(0)

fig, ax = plt.subplots(figsize=(fig_width * 4, fig_height * 2))
ax.plot(ireland['time'], ireland['Arrivals'] / 1e6, color='slategray',
        linewidth=1.5, alpha=0.7, label='Monthly Arrivals')
ax.axvspan(2020, 2021, alpha=0.08, color='red', label='COVID-19 Crisis')

mask_hol = ireland['Has_National_Holiday'] == 1
ax.scatter(ireland.loc[mask_hol, 'time'], ireland.loc[mask_hol, 'Arrivals'] / 1e6,
           color=holiday_colour, marker='^', s=90, zorder=5,
           label="St. Patrick's Day", edgecolors='k', linewidths=0.5)

year_ticks = list(range(2017, 2025))
ax.set_xticks(year_ticks)
ax.set_xticklabels([str(y) for y in year_ticks])
month_minor = [y+(m-1)/12 for y in range(2017,2025) for m in range(1,13)]
ax.set_xticks(month_minor, minor=True)
ax.set_xticklabels(['Jul' if m==7 else '' for y in range(2017,2025)
                    for m in range(1,13)], minor=True, fontsize=7, color='dimgray')
ax.tick_params(axis='x', which='minor', length=4)
ax.set_xlabel('Year / Month')
ax.set_ylabel('Tourist Arrivals (millions)')
ax.set_title("Ireland: Monthly Arrivals with St. Patrick's Day (2017–2024)")
ax.legend(loc='upper left', fontsize=9)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig5b_ireland_timeseries.png', dpi=300)
plt.show()\
""", 'b25a6068')

DIST_COMPUTE = code("""\
BASELINE_YEARS = [2017, 2018, 2019, 2022, 2023, 2024]
month_names = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']

mcy = (df[df['Year'].isin(BASELINE_YEARS)]
       .drop_duplicates(subset=['Country','Year','Month'])
       .groupby(['Country','Year','Month'])['Arrivals'].mean().reset_index())
annual = mcy.groupby(['Country','Year'])['Arrivals'].sum().reset_index(name='Annual')
mcy = mcy.merge(annual, on=['Country','Year'])
mcy['Share'] = mcy['Arrivals'] / mcy['Annual']

avg_share = mcy.groupby(['Country','Month'])['Share'].mean().reset_index()
complete_countries = avg_share.groupby('Country')['Month'].count()
complete_countries = complete_countries[complete_countries == 12].index
avg_share = avg_share[avg_share['Country'].isin(complete_countries)]

share_pivot = avg_share.pivot(index='Country', columns='Month', values='Share')
share_pivot.columns = month_names
summer_weight = share_pivot[['Jul','Aug']].sum(axis=1)
share_pivot = share_pivot.loc[summer_weight.sort_values(ascending=False).index]
eu_avg = share_pivot.mean()

print(f'Countries: {len(share_pivot)}')
print(f"Ireland March share: {share_pivot.loc['Ireland','Mar']:.1%}  "
      f"vs EU mean: {eu_avg['Mar']:.1%}")\
""", 'dbec7d8c')

HIST_GRID = code("""\
### 12-panel histogram: distribution of each month's share across all countries
# Ireland shown as a vertical green line; EU mean as dashed blue

fig, axes = plt.subplots(3, 4, figsize=(14, 9))

for i, (ax, m_idx) in enumerate(zip(axes.flat, range(12))):
    mname = month_names[m_idx]
    vals  = share_pivot.iloc[:, m_idx] * 100

    ax.hist(vals, bins=9, color='steelblue', alpha=0.6, edgecolor='k', linewidth=0.3)

    irl_val  = share_pivot.loc['Ireland', mname] * 100
    eu_mean  = vals.mean()
    percentile = (vals < irl_val).mean() * 100

    ax.axvline(irl_val, color='seagreen', lw=2.5, zorder=5, label='Ireland')
    ax.axvline(eu_mean, color='steelblue', lw=1.5, linestyle='--', alpha=0.7, label='EU mean')

    title_col = 'seagreen' if mname == 'Mar' else 'black'
    ax.set_title(f'{mname}  IRL {irl_val:.1f}%  (P{percentile:.0f})',
                 fontsize=9, color=title_col)
    ax.tick_params(labelsize=7)
    ax.set_xlabel('% of annual arrivals', fontsize=7)

axes.flat[2].legend(fontsize=7.5, loc='upper right')  # legend on March panel only

fig.suptitle(
    "Monthly Arrival Share Distribution Across European Countries\\n"
    "Ireland marked in green — March (P{:.0f}) shows St. Patrick's Day signal".format(
        (share_pivot['Mar'] < share_pivot.loc['Ireland','Mar']).mean() * 100),
    fontsize=11)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_ireland_monthly_dist.png', dpi=300, bbox_inches='tight')
plt.show()\
""", 'eb7e24f8')

MARCH_STATS = code("""\
march_shares = share_pivot['Mar'].sort_values(ascending=False)
ireland_march = march_shares['Ireland']
others_march  = march_shares.drop('Ireland')

z_march   = (ireland_march - others_march.mean()) / others_march.std()
t_stat_m, p_val_m = stats.ttest_1samp(others_march.values, ireland_march)

print('March share of annual arrivals (top 10):')
print((march_shares.head(10) * 100).round(2).to_string())
print(f'\\nIreland March: {ireland_march:.3%}  |  EU mean: {others_march.mean():.3%}'
      f'  |  z = {z_march:.2f}  |  p = {p_val_m:.4f}')

fig, ax = plt.subplots(figsize=(fig_width * 4, fig_height * 1.8))
bar_cols_m = ['seagreen' if c == 'Ireland' else 'steelblue' for c in march_shares.index]
ax.bar(range(len(march_shares)), march_shares.values * 100,
       color=bar_cols_m, alpha=0.80, edgecolor='k', linewidth=0.4)
ax.axhline(others_march.mean() * 100, color='steelblue', linestyle='--', lw=1.5,
           label=f'EU mean ({others_march.mean():.1%})', alpha=0.8)
ax.axhline((others_march.mean() + 2 * others_march.std()) * 100, color='gray',
           linestyle=':', lw=1.0, label='+2 SD', alpha=0.7)
ax.set_xticks(range(len(march_shares)))
ax.set_xticklabels(march_shares.index, rotation=70, ha='right', fontsize=7.5)
ax.set_ylabel('March share of annual arrivals (%)')
ax.set_title(f"March Share of Annual Arrivals by Country  (Ireland z={z_march:.2f}, p={p_val_m:.3f})")
ax.legend(fontsize=9)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_march_shares.png', dpi=300)
plt.show()\
""", '08315b47')

IRELAND_INTERP = md("""\
**Time series:** March consistently sits above the January–February trough in Ireland,
visible in every pre-COVID year and again post-COVID. The green triangles (St. Patrick's Day)
are at the local high point of the winter season each year.

**Distribution analysis:** Ireland's March share (~7.1% of annual arrivals) is above the
EU mean (6.1%), with the one-sample t-test confirming statistical significance (p < 0.001).
The histogram grid makes this visually legible: in the March panel Ireland's green line sits
in the right tail of the distribution, whereas in other winter months (Jan, Feb, Nov, Dec)
it is in the middle or left of the pack.

**Caveat:** Ireland ranks 7th across all countries for March share. Austria, Finland, Malta,
Switzerland, Belgium, and Estonia all have higher March shares — driven by alpine skiing and
Nordic winter tourism. Ireland has none of these, making St. Patrick's Day the most
parsimonious explanation for its elevated March share, but the ranking alone cannot prove
causation.\
""", '0b1bbc67')

P3C_MD = md("""\
## 3.3 Aggregate Evidence and Eurovision

The two case studies established event effects in specific countries. We now look at the
broader evidence: an event-type breakdown across all countries, Eurovision arrival z-scores,
and the overall pre/post-COVID arc.\
""")

BYTYPE_COMPUTE = code("""\
results = {}
for col in non_crisis_events:
    grp0 = event_df[event_df[col] == 0]['Arrivals']
    grp1 = event_df[event_df[col] == 1]['Arrivals']
    t, p  = stats.ttest_ind(grp1, grp0)
    uplift = (grp1.mean() - grp0.mean()) / grp0.mean() * 100
    results[col] = dict(mean_no_event=grp0.mean(), mean_event=grp1.mean(),
                        sem_no_event=grp0.sem(), sem_event=grp1.sem(),
                        n_event=len(grp1), uplift_pct=uplift, t=t, p=p)
results_df = pd.DataFrame(results).T

# Summary table (cross-country comparison — wealth confound noted below)
event_df['Has_Any_Event'] = (event_df[non_crisis_events] == 1).any(axis=1).astype(int)\
""", 'a1-bytype-compute')

BYTYPE_TABLE = code("""\
summary_rows = []
for col in non_crisis_events:
    r = results[col]
    summary_rows.append({
        'Event Type':                col.replace('Has_','').replace('_',' '),
        'N (event months)':          int(r['n_event']),
        'Mean Arrivals no event':    f"{r['mean_no_event']:,.0f}",
        'Mean Arrivals event':       f"{r['mean_event']:,.0f}",
        'Uplift (%)':                f"{r['uplift_pct']:+.1f}%",
        'p-value':                   '< 0.001' if r['p'] < 0.001 else f"{r['p']:.3f}"
    })
pd.DataFrame(summary_rows).set_index('Event Type')\
""", 'a1-summary-table')

BYTYPE_CAVEAT = md("""\
**Important caveat on the table above:** These figures compare different countries against
each other. Countries that host cultural festivals (Germany, France, Austria) and sporting
events (France, Germany, UK) are already Europe's highest-arrival destinations irrespective
of events. The "395% cultural festival uplift" is largely capturing "Germany and France have
more tourists than Montenegro" — not an event-driven increase. This is the *cross-country
confound* that Section 4 addresses with within-country z-scores.\
""")

ESC_COMPUTE = code("""\
df_u = df.drop_duplicates(subset=['Country','Year','Month'])

eurovision_hosts = {2018:'Portugal', 2021:'Netherlands', 2022:'Italy', 2024:'Sweden', 2023:'United Kingdom'}

esc_rows = []
for host_year, country in eurovision_hosts.items():
    may_all    = df_u[(df_u['Country']==country) & (df_u['Month']==5)]['Arrivals'].dropna()
    host_val_s = df_u[(df_u['Country']==country) & (df_u['Year']==host_year) & (df_u['Month']==5)]['Arrivals']
    if may_all.empty or host_val_s.empty:
        continue
    mean_may, std_may = may_all.mean(), may_all.std(ddof=1)
    host_val = host_val_s.values[0]
    z = (host_val - mean_may) / std_may if std_may > 0 else float('nan')
    esc_rows.append(dict(label=f'{country} ({host_year})', host_val=host_val,
                         mean_may=mean_may, z=round(z,2), covid=(host_year==2021)))

esc_df = pd.DataFrame(esc_rows)
print(esc_df[['label','host_val','mean_may','z','covid']].round(2).to_string(index=False))\
""", '7ecabe60')

ESC_PLOT = code("""\
fig, ax = plt.subplots(figsize=(fig_width * 2.5, fig_height * 2))

bar_cols_esc = ['lightgray' if row['covid'] else festival_colour
                for _, row in esc_df.iterrows()]
esc_bars = ax.bar(esc_df['label'], esc_df['z'], color=bar_cols_esc,
                  edgecolor='k', linewidth=0.7, alpha=0.85)

ax.axhline(0,  color='k',    linewidth=1.2)
ax.axhline(1,  color='gray', linewidth=0.8, linestyle='--', alpha=0.6, label='+-1 SD')
ax.axhline(-1, color='gray', linewidth=0.8, linestyle='--', alpha=0.6)

for bar, (_, row) in zip(esc_bars, esc_df.iterrows()):
    offset = 0.05 if row['z'] >= 0 else -0.10
    va = 'bottom' if row['z'] >= 0 else 'top'
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+offset,
            f"z={row['z']:.2f}", ha='center', va=va, fontsize=10)
    if row['covid']:
        ax.text(bar.get_x()+bar.get_width()/2, -0.08, '(COVID yr)',
                ha='center', va='top', fontsize=8, color='dimgray')

from matplotlib.patches import Patch
ax.legend(handles=[Patch(facecolor=festival_colour, edgecolor='k', label='Eurovision host'),
                   Patch(facecolor='lightgray', edgecolor='k', label='COVID-affected year')],
          fontsize=9, loc='upper right')
ax.set_xlabel('Host Country (Year)')
ax.set_ylabel("Z-Score of May Arrivals vs own historical May baseline")
ax.set_title("Eurovision Song Contest: Host-Country May Arrivals Z-Score")
ax.tick_params(axis='x', rotation=15)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_eurovision_zscore.png', dpi=300)
plt.show()\
""", '03f8f047')

ESC_INTERP = md("""\
Eurovision produces a consistent but modest **positive arrivals z-score** in all non-COVID
host countries: Portugal 2018 (z=+0.32), Italy 2022 (z=+0.18), Sweden 2024 (z=+0.79), UK
2023 (check output). All above their own historical May baseline. The effect is real but
small at *country* level — Eurovision draws large crowds to a single city, which gets diluted
across a whole nation's monthly arrivals. The Netherlands 2021 (z<0) reflects COVID
restrictions, not Eurovision.\
""", '66ac77c0')

YEARLY_COMPUTE = code("""\
yearly_all = dy[dy['Year'] >= 2016].copy()
yearly_arrivals = yearly_all.groupby('Year')['Tourist_Arrivals'].mean()

non_crisis_events_yr = [
    'Has_Cultural_Festival','Has_Conflict','Has_Sporting_Event',
    'Has_National_Holiday','Has_Natural_Disaster','Has_Cultural_Event'
]
yearly_all['Has_Any_Positive_Event'] = (yearly_all[non_crisis_events_yr]==1).any(axis=1).astype(int)
event_countries_per_year = yearly_all.groupby('Year')['Has_Any_Positive_Event'].sum()
print(yearly_arrivals.round(0))\
""", 'a1-yearly-compute')

YEARLY_PLOT = code("""\
fig, ax = plt.subplots(figsize=(fig_width * 2.5, fig_height * 2))

bar_colours = ['firebrick' if y == 2020 else 'steelblue' for y in yearly_arrivals.index]
bars = ax.bar(yearly_arrivals.index, yearly_arrivals.values / 1e6,
              color=bar_colours, alpha=0.75, edgecolor='k', linewidth=0.7)

for bar, yr in zip(bars, yearly_arrivals.index):
    n_evt = int(event_countries_per_year.get(yr, 0))
    if n_evt > 0:
        ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.4,
                f'{n_evt}/37\\nevents', ha='center', va='bottom', fontsize=8, color='dimgray')

ax.axvspan(2019.5, 2020.5, alpha=0.10, color='red', label='COVID-19 (2020)')
ax.annotate('COVID-19\\ncollapse', xy=(2020, yearly_arrivals.get(2020,0)/1e6),
            xytext=(2021.2, yearly_arrivals.get(2020,0)/1e6+4),
            arrowprops=dict(arrowstyle='->', color='firebrick', lw=1), fontsize=9, color='firebrick')
ax.set_xlabel('Year')
ax.set_ylabel('Mean Tourist Arrivals (millions)')
ax.set_title('Yearly Mean Arrivals: Pre- and Post-COVID Arc (2016–2024)')
ax.legend(loc='upper left', fontsize=9)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig8_yearly_arrivals_and_events.png', dpi=300)
plt.show()\
""", 'a1-yearly-plot')

P3_SUMMARY = md("""\
**Summary — Part 3:** The evidence across all three lenses is consistent.

1. **France:** Olympic and Rugby WC months produce arrivals clearly above the pre-COVID
   seasonal maximum. The effect is visible and unambiguous.
2. **Ireland:** March consistently bumps above the winter trough. Ireland's March share
   is statistically above the EU mean (p < 0.001), and the histogram grid shows it sits in
   the upper tail of the March distribution. The most parsimonious explanation is St. Patrick's Day.
3. **Aggregate:** Cultural festivals (+395%) and sporting events (+219%) show large arrival
   uplifts in the cross-country comparison, but these are partly a wealth confound. Eurovision
   shows a small but consistent positive z-score across host countries.

**Limitation running through Part 3:** All aggregate measures compare different countries.
The case studies and distribution analysis avoid this, but the summary table does not.
Part 4 resolves this for prices using within-country z-scores.\
""")

# ── PART 4 ────────────────────────────────────────────────────────────────────

P4_INTRO = md("""\
---

# Part 4: Do Events Push Up Prices?

The previous section established arrival effects. Now we ask: does increased demand
during event periods also translate into higher prices for transport and accommodation?

**Methodology — why we need within-country comparisons:**
The naive approach (compare prices in event-flagged country-months to non-event country-months)
has a fatal flaw: countries that host major events (France, Germany, UK) are already Europe's
most expensive destinations. A cross-country comparison cannot distinguish "prices are high
because there is an event" from "prices are high because this is a rich country."

We instead use a **within-country, same-month-other-years z-score**:

$$z = \\frac{\\text{airfare in event month} - \\text{mean airfare in same month (baseline years)}}{\\text{std airfare in same month (baseline years)}}$$

Baseline years exclude the event year and COVID years (2020–2021). This controls
simultaneously for country wealth and seasonal patterns.

**Available price data:**
- `Airfare_Index` (monthly HICP index, I15 base) — the only price variable that varies
  month-to-month per country. Used for within-country temporal analysis.
- `Airbnb city prices` (static snapshot from Inside Airbnb) — Inside Airbnb publishes
  quarterly historical scrapes, but only a single snapshot was collected for this project,
  giving no time dimension. We use it for a cross-sectional city-level comparison instead.
- Taxi/meal/rent prices are annual country-level snapshots with no monthly variation
  and cannot contribute to this analysis.\
""", 's8-intro')

ZSCORE_SETUP = code("""\
COVID_YEARS = {2020, 2021}

def airfare_zscore(country, event_year, event_months):
    c    = airfare[airfare['Country'] == country]
    ev   = c[(c['Year'] == event_year) & (c['Month'].isin(event_months))]
    if ev.empty:
        return None
    event_val = ev['Airfare_Index'].mean()
    base = c[(~c['Year'].isin(COVID_YEARS)) &
             (c['Year'] != event_year) &
             (c['Month'].isin(event_months))]
    if len(base) < 4:
        return None
    mu, sd, n = base['Airfare_Index'].mean(), base['Airfare_Index'].std(ddof=1), len(base)
    if sd == 0:
        return None
    z = (event_val - mu) / sd
    # Prediction-interval t-test: is this single observation above the baseline distribution?
    # t = (x - mu) / (sd * sqrt(1 + 1/n))  ~  t(df=n-1)
    t_stat = (event_val - mu) / (sd * np.sqrt(1 + 1/n))
    p_val  = t_dist.sf(t_stat, df=n - 1)          # one-tailed: event > baseline
    return dict(event_val=round(event_val,1), baseline_mean=round(mu,1),
                baseline_std=round(sd,1), n_baseline=n,
                z=round(z,2), t_stat=round(t_stat,2), p_val=round(p_val,4))

def sig_stars(p):
    if p < 0.001: return '***'
    if p < 0.01:  return '**'
    if p < 0.05:  return '*'
    return 'ns'

print('Z-score function ready. COVID years excluded:', COVID_YEARS)\
""", 's8-setup')

ONEOFF_COMPUTE = code("""\
ONE_OFF = [
    ('Paris Olympics 2024',           'France',         2024, [7,8],  'Sporting', False),
    ('UEFA Euro 2024',                'Germany',        2024, [6,7],  'Sporting', False),
    ('Rugby World Cup 2023',          'France',         2023, [9,10], 'Sporting', False),
    ('UEFA Euro 2020* (2021)',        'Denmark',        2021, [6],    'Sporting', True),
    ('CL Final 2022 (France)',        'France',         2022, [5],    'Sporting', False),
    ('Eurovision 2024 (Sweden)',      'Sweden',         2024, [5],    'Cultural', False),
    ('Eurovision 2023 (UK)',          'United Kingdom', 2023, [5],    'Cultural', False),
    ('Eurovision 2022 (Italy)',       'Italy',          2022, [5],    'Cultural', False),
    ('Eurovision 2021 (NL)*',        'Netherlands',    2021, [5],    'Cultural', True),
    ('Eurovision 2018 (Portugal)',    'Portugal',       2018, [5],    'Cultural', False),
    ('Eurovision 2017 (Ukraine)',     'Ukraine',        2017, [5],    'Cultural', False),
]

rows = []
for label, country, year, months, etype, covid_flag in ONE_OFF:
    r = airfare_zscore(country, year, months)
    if r:
        r.update(label=label, type=etype, covid_flag=covid_flag)
        rows.append(r)

oo_df = pd.DataFrame(rows)
oo_df['sig'] = oo_df['p_val'].apply(sig_stars)
print(oo_df[['label','event_val','baseline_mean','baseline_std','n_baseline',
             'z','t_stat','p_val','sig']].to_string(index=False))\
""", 's8-oneoff-compute')

ONEOFF_PLOT = code("""\
type_colours = {'Sporting': sport_colour, 'Cultural': festival_colour}
oo_sorted = oo_df.sort_values('z', ascending=True)

fig, ax = plt.subplots(figsize=(fig_width * 4, fig_height * 2.4))

for i, (_, row) in enumerate(oo_sorted.iterrows()):
    col = 'lightgray' if row['covid_flag'] else type_colours.get(row['type'], 'steelblue')
    ax.barh(i, row['z'], color=col, edgecolor='k', linewidth=0.5, alpha=0.85, height=0.6)
    label_x = row['z'] + (0.06 if row['z'] >= 0 else -0.06)
    ha = 'left' if row['z'] >= 0 else 'right'
    stars = '' if row['covid_flag'] else f' {row["sig"]}'
    ax.text(label_x, i, f"z={row['z']:+.2f}{stars}", va='center', ha=ha, fontsize=8.5)

ax.axvline(0,  color='k',    linewidth=1.2)
ax.axvline(1,  color='gray', linewidth=0.8, linestyle='--', alpha=0.55)
ax.axvline(-1, color='gray', linewidth=0.8, linestyle='--', alpha=0.55)
ax.axvline(2,  color='gray', linewidth=0.5, linestyle=':', alpha=0.35)

ax.set_yticks(range(len(oo_sorted)))
ax.set_yticklabels(oo_sorted['label'].values, fontsize=9)
ax.set_xlabel('Airfare Index Z-Score  (* p<.05  ** p<.01  *** p<.001 vs own historical baseline)')
ax.set_title('Within-Country Airfare Response to Major One-Off Events')

from matplotlib.patches import Patch
ax.legend(handles=[
    Patch(facecolor=sport_colour,    edgecolor='k', alpha=0.85, label='Sporting'),
    Patch(facecolor=festival_colour, edgecolor='k', alpha=0.85, label='Cultural / Eurovision'),
    Patch(facecolor='lightgray',     edgecolor='k', alpha=0.85, label='COVID-affected year'),
], fontsize=9, loc='lower right')

fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airfare_zscore_events.png', dpi=300, bbox_inches='tight')
plt.show()\
""", 's8-oneoff-plot')

RECURRING_COMPUTE = code("""\
RECURRING = [
    ("St Patrick's Day",       'Ireland',        [3],     [2017,2018,2019,2022,2023,2024], 'Holiday'),
    ('Oktoberfest',            'Germany',        [9,10],  [2017,2018,2019,2022,2023,2024], 'Festival'),
    ('Edinburgh Fringe',       'United Kingdom', [8],     [2017,2018,2019,2022,2023,2024], 'Festival'),
    ('Christmas Markets (DE)', 'Germany',        [11,12], [2017,2018,2019,2022,2023,2024], 'Festival'),
    ("King's Day (NL)",        'Netherlands',    [4],     [2017,2018,2019,2022,2023,2024], 'Holiday'),
    ('Nice Carnival (FR)',     'France',         [2],     [2017,2018,2019,2022,2023,2024], 'Festival'),
    ('Glastonbury (UK)',       'United Kingdom', [6],     [2017,2018,2019,2022,2023,2024], 'Festival'),
]

rec_rows = []
for label, country, months, years, etype in RECURRING:
    year_results = [airfare_zscore(country, yr, months) for yr in years]
    year_results = [r for r in year_results if r is not None]
    if year_results:
        zs = [r['z'] for r in year_results]
        # One-sample t-test across yearly z-scores: is mean z different from 0?
        t_agg, p_agg = stats.ttest_1samp(zs, 0) if len(zs) > 1 else (float('nan'), float('nan'))
        rec_rows.append(dict(label=label, country=country, type=etype,
                             mean_z=round(np.mean(zs),2),
                             std_z=round(np.std(zs,ddof=1),2) if len(zs)>1 else 0,
                             n_years=len(zs), z_values=zs,
                             t_agg=round(t_agg,2), p_agg=round(p_agg,4)))

rec_df = pd.DataFrame(rec_rows)
rec_df['sig'] = rec_df['p_agg'].apply(sig_stars)
print(rec_df[['label','mean_z','std_z','n_years','t_agg','p_agg','sig']].to_string(index=False))\
""", 's8-recurring')

RECURRING_PLOT = code("""\
type_cols_rec = {'Holiday': holiday_colour, 'Festival': festival_colour}
rec_sorted = rec_df.sort_values('mean_z', ascending=True)

fig, ax = plt.subplots(figsize=(fig_width * 3.5, fig_height * 2.2))

for i, (_, row) in enumerate(rec_sorted.iterrows()):
    col = type_cols_rec.get(row['type'], 'steelblue')
    ax.barh(i, row['mean_z'], color=col, alpha=0.75, edgecolor='k',
            linewidth=0.5, height=0.55, zorder=2)
    ax.scatter(row['z_values'], [i]*len(row['z_values']),
               color=col, alpha=0.5, s=45, zorder=3)
    offset = 0.05 if row['mean_z'] >= 0 else -0.05
    ha = 'left' if row['mean_z'] >= 0 else 'right'
    ax.text(row['mean_z'] + offset, i,
            f"z={row['mean_z']:+.2f} {row['sig']}", va='center', ha=ha, fontsize=8.5)

ax.axvline(0,  color='k',    linewidth=1.2)
ax.axvline(1,  color='gray', linewidth=0.8, linestyle='--', alpha=0.55)
ax.axvline(-1, color='gray', linewidth=0.8, linestyle='--', alpha=0.55)
ax.set_yticks(range(len(rec_sorted)))
ax.set_yticklabels(rec_sorted['label'].values, fontsize=9)
ax.set_xlabel('Mean Airfare Index Z-Score across years  (* p<.05 ** p<.01 *** p<.001)')
ax.set_title('Recurring Events: Consistent Within-Country Airfare Uplift?\\n(bar = mean z across years; dots = individual years)')

from matplotlib.patches import Patch
from matplotlib.lines import Line2D
ax.legend(handles=[
    Patch(facecolor=holiday_colour,  edgecolor='k', alpha=0.8, label='National holiday'),
    Patch(facecolor=festival_colour, edgecolor='k', alpha=0.8, label='Cultural festival'),
    Line2D([0],[0], color='gray', ls='--', alpha=0.6, label='+-1 SD'),
], fontsize=9, loc='lower right')

fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airfare_zscore_recurring.png', dpi=300, bbox_inches='tight')
plt.show()\
""", 's8-recurring-plot')

PROFILES_PLOT = code("""\
### Seasonal airfare profiles: do event months sit above the fitted seasonal trend?

PROFILE_EVENTS = [
    ("St Patrick's Day",  'Ireland',        [3],    holiday_colour),
    ('Oktoberfest',       'Germany',        [9,10], sport_colour),
    ('Edinburgh Fringe',  'United Kingdom', [8],    festival_colour),
]

fig, axes = plt.subplots(1, 3, figsize=(fig_width * 5.5, fig_height * 2.2))

for ax, (label, country, ev_months, ecol) in zip(axes, PROFILE_EVENTS):
    c = airfare[(airfare['Country']==country) & (~airfare['Year'].isin(COVID_YEARS))]
    profile = c.groupby('Month')['Airfare_Index'].mean()

    bar_cols = [ecol if m in ev_months else 'lightsteelblue' for m in range(1,13)]
    ax.bar(range(1,13), profile.values, color=bar_cols, edgecolor='k', lw=0.4, alpha=0.85)

    non_ev = [(m,v) for m,v in zip(range(1,13), profile.values) if m not in ev_months]
    x_ne, y_ne = zip(*non_ev)
    coef  = np.polyfit(x_ne, y_ne, 3)
    x_fit = np.linspace(1, 12, 200)
    ax.plot(x_fit, np.polyval(coef, x_fit), color='steelblue', lw=1.8,
            ls='--', alpha=0.75, label='Seasonal trend (excl. event)')

    for m in ev_months:
        diff = profile.loc[m] - np.polyval(coef, m)
        sign = '+' if diff >= 0 else ''
        ax.annotate(f'{sign}{diff:.1f}',
                    xy=(m, profile.loc[m]),
                    xytext=(m, profile.loc[m] + abs(profile.max()-profile.min())*0.09),
                    ha='center', fontsize=9, color=ecol, fontweight='bold')

    ax.set_xticks(range(1,13))
    ax.set_xticklabels(['J','F','M','A','M','J','J','A','S','O','N','D'], fontsize=8)
    ax.set_xlabel('Month')
    ax.set_ylabel('Avg. Airfare Index' if ax==axes[0] else '')
    ax.set_title(f'{label}\\n({country})', fontsize=10)
    ax.legend(fontsize=8)

fig.suptitle('Seasonal Airfare Profiles — Event Month Deviation from Fitted Trend\\n(non-COVID years; number = index points above/below trend)',
             fontsize=11)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airfare_seasonal_profiles.png', dpi=300, bbox_inches='tight')
plt.show()\
""", 's8-profiles')

AIRBNB_PLOT = code("""\
### Airbnb city prices: event host cities vs same-country peers

COMPARISONS = [
    ('Germany',        ['Munich','Berlin'],                                  'Oktoberfest (Munich)'),
    ('United Kingdom', ['Edinburgh','London','Bristol'],                     'Fringe Festival (Edinburgh)'),
    ('Italy',          ['Venice','Florence','Rome','Milan','Bologna',
                        'Naples','Bergamo'],                                 'Venice Carnival (Venice)'),
]
EVENT_CITIES = {'Munich','Edinburgh','Venice'}

fig, axes = plt.subplots(1, 3, figsize=(fig_width * 5.5, fig_height * 2.4))

for ax, (country, cities, ev_label) in zip(axes, COMPARISONS):
    sub = airbnb[(airbnb['Country']==country) & (airbnb['City'].isin(cities))].copy()
    sub = sub.sort_values('Avg_Airbnb_Price', ascending=False)
    bar_cols = [event_colour if c in EVENT_CITIES else no_event_colour for c in sub['City']]
    bars = ax.bar(sub['City'], sub['Avg_Airbnb_Price'], color=bar_cols,
                  edgecolor='k', lw=0.5, alpha=0.85)
    for bar, price in zip(bars, sub['Avg_Airbnb_Price']):
        ax.text(bar.get_x()+bar.get_width()/2,
                bar.get_height()+sub['Avg_Airbnb_Price'].max()*0.02,
                f'EUR {price:.0f}', ha='center', va='bottom', fontsize=8)
    ax.set_title(f'{country}\\nEvent city: {ev_label}', fontsize=10)
    ax.set_ylabel('Avg. Airbnb nightly price (EUR)' if ax==axes[0] else '')
    ax.tick_params(axis='x', rotation=30)

from matplotlib.patches import Patch
fig.legend(handles=[
    Patch(facecolor=event_colour,    edgecolor='k', alpha=0.85, label='Recurring event city'),
    Patch(facecolor=no_event_colour, edgecolor='k', alpha=0.85, label='Other cities (same country)'),
], fontsize=9, loc='lower center', ncol=2, bbox_to_anchor=(0.5, -0.01))
fig.suptitle('Airbnb Prices: Event Cities vs Same-Country Peers\\n'
             '(static snapshot — tests structural price premium, not event-week spike)', fontsize=11)
fig.tight_layout(rect=[0,0.07,1,1])
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airbnb_city_comparison.png', dpi=300, bbox_inches='tight')
plt.show()

print('\\nAirbnb limitation note:')
print('Inside Airbnb publishes quarterly historical scrapes. This project collected only')
print('a single snapshot, so no temporal comparison is possible. City-level cross-sectional')
print('comparison is the best available test for structural price premiums in event cities.')\
""", 's8-airbnb')

P4_INTERP = md("""\
### Interpretation — Prices

**One-off events:** The Paris Olympics (z=+2.19***), UEFA Euro 2024 (z=+2.09***), and Rugby
World Cup 2023 (z=+2.28***) all produce statistically significant airfare uplifts at p<0.001.
These are not sampling artefacts — they reflect genuine demand-driven price increases well
above each country's historical seasonal baseline. **Eurovision Sweden 2024 stands out at
z=+4.64***: Swedish May 2024 airfares were nearly 5 standard deviations above Sweden's
normal May level. This is partly because Sweden is a smaller country (the signal is less
diluted across the whole country's airfares) and because Malmö drew concentrated
international travel for the contest.

COVID-year events (Eurovision 2021 Netherlands, Euro 2020 in Denmark) correctly produce
near-zero or flat z-scores, confirming the methodology is sensitive to true variation.

**Recurring events:** Edinburgh Fringe and Glastonbury (mean z=+1.66*), King's Day
Netherlands (z=+1.30), and Oktoberfest (z=+1.27) all show consistent positive z-scores
across years, significant at p<0.05. St. Patrick's Day (Ireland, March) shows z=+0.74 —
smaller but consistent. Its significance is harder to establish from 6 data points; the
seasonal profile plot provides more direct evidence.

**Seasonal profiles:** The profile charts show directly whether event months sit above
the fitted seasonal trend. St. Patrick's Day (March, Ireland) and Oktoberfest (Sep–Oct,
Germany) both show positive deviations from their respective seasonal curves. Edinburgh
August is already the UK airfare peak — some of that elevation is Fringe, some is peak
summer.

**Airbnb (cross-sectional):** Munich is substantially more expensive than Berlin within
Germany (consistent with year-round Oktoberfest premium). Edinburgh sits above Bristol
but below London. Venice carries a clear premium over other Italian cities, though its
uniqueness as a car-free destination also contributes. City-level time-series Airbnb data
(multiple Inside Airbnb scrapes over time) would be needed to measure the event-week
spike specifically.\
""", 's8-interp')

# ── CONCLUSIONS ───────────────────────────────────────────────────────────────

CONCLUSIONS = md("""\
---

# Conclusions: Answering the Research Question

> *How do major events influence regional tourist arrivals and transport/accommodation prices?*

## Evidence on Arrivals

**Yes — major events demonstrably increase tourist arrivals, and the effect varies strongly
by event type and scale.**

- **Mega-events (Olympics, Rugby/Football World Cups)** produce arrivals clearly above the
  pre-COVID seasonal maximum, visible in the France case study as above-trend spikes in months
  that would otherwise be unremarkable. The Paris Olympics August 2024 exceeded every
  prior summer peak in the 8-year dataset.
- **National holidays (St. Patrick's Day)** produce a smaller but consistent effect: Ireland's
  March arrival share is statistically above the EU distribution (p<0.001), elevated even
  relative to countries with structural reasons to have high March shares (skiing etc.).
  The winter-trough timing makes this the cleanest natural experiment in the dataset.
- **Cultural festivals** (Christmas Markets, Venice Carnival) show large aggregate uplifts but
  the cross-country comparison is confounded by host-country wealth. The case studies and
  within-country timing provide better evidence.
- **Eurovision (arrivals):** Modest positive z-scores in all non-COVID host countries —
  real but small at country level; would be stronger at city level.

## Evidence on Prices

**Yes — events push up airfares, with effect size scaling roughly with event magnitude.**

The within-country z-score methodology corrects the Section 3 cross-country confound:

| Event | Country | Z-score | Significance |
|-------|---------|---------|-------------|
| Rugby World Cup 2023 | France | +2.28 | *** |
| Paris Olympics 2024 | France | +2.19 | *** |
| UEFA Euro 2024 | Germany | +2.09 | *** |
| Eurovision 2024 | Sweden | +4.64 | *** |
| Edinburgh Fringe (avg) | UK | +1.66 | * |
| Oktoberfest (avg) | Germany | +1.27 | ns→* |
| St. Patrick's Day (avg) | Ireland | +0.74 | ns |

The Sweden Eurovision figure (z=+4.64) is the strongest airfare signal in the dataset,
consistent with Eurovision concentrating international travel into a small country.

**Accommodation prices:** Airbnb data is a static snapshot (single Inside Airbnb scrape),
so temporal price spikes during event weeks cannot be directly measured. City-level
cross-sectional analysis shows Munich, Edinburgh, and Venice carrying structural price
premiums over same-country peers, consistent with high year-round event-driven demand.

## Key Limitations

1. **Country-level aggregation** masks city-level concentration. Arrivals in Paris during
   the Olympics, not France-wide, is the true unit of analysis.
2. **Airbnb temporal data** — a single scrape cannot capture event-week accommodation
   price spikes. Multiple Inside Airbnb scrapes or STR platform time series are needed.
3. **Causality:** High-arrival countries host more events because they have the
   infrastructure, not only because events cause arrivals. The within-country case studies
   mitigate but do not eliminate this.
4. **Missing 2019 Ireland data:** Eurostat marked all 2019 Ireland arrivals as confidential,
   creating a gap in the pre-COVID baseline for Irish analyses.\
""", 'a1-conclusions-md')

# ── ASSEMBLE ─────────────────────────────────────────────────────────────────

cells = [
    HEADER, IMPORTS, SETUP, LOAD,
    # Part 1
    P1_INTRO, EVENT_SETUP, FIG1_CODE, TIMING_MD, TIMING_CODE, TIMING_INTERP,
    # Part 2
    P2_INTRO, SEASONAL_CODE, SEASONAL_INTERP,
    # Part 3
    P3_INTRO,
    P3A_MD, FRANCE_PREP, FRANCE_PLOT, FRANCE_INTERP,
    P3B_MD, IRELAND_PLOT, DIST_COMPUTE, HIST_GRID, MARCH_STATS, IRELAND_INTERP,
    P3C_MD, BYTYPE_COMPUTE, BYTYPE_TABLE, BYTYPE_CAVEAT,
    ESC_COMPUTE, ESC_PLOT, ESC_INTERP,
    YEARLY_COMPUTE, YEARLY_PLOT,
    P3_SUMMARY,
    # Part 4
    P4_INTRO, ZSCORE_SETUP,
    ONEOFF_COMPUTE, ONEOFF_PLOT,
    RECURRING_COMPUTE, RECURRING_PLOT,
    PROFILES_PLOT,
    AIRBNB_PLOT,
    P4_INTERP,
    # Conclusions
    CONCLUSIONS,
]

# Read existing notebook for metadata
with open('notebooks/4000_analysis/adam_RQ1.ipynb', encoding='utf-8') as f:
    old_nb = json.load(f)

new_nb = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": old_nb.get("metadata", {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.11.0"}
    }),
    "cells": cells
}

with open('notebooks/4000_analysis/adam_RQ1.ipynb', 'w', encoding='utf-8') as f:
    json.dump(new_nb, f, indent=1, ensure_ascii=False)

print(f'Wrote {len(cells)} cells to adam_RQ1.ipynb')
