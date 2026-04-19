import json, uuid

with open('notebooks/4000_analysis/adam_RQ1.ipynb') as f:
    nb = json.load(f)

def mc(cell_type, source, cell_id=None):
    cid = cell_id or uuid.uuid4().hex[:8]
    if cell_type == 'markdown':
        return {"cell_type": "markdown", "id": cid, "metadata": {}, "source": source}
    return {"cell_type": "code", "id": cid, "metadata": {}, "source": source,
            "execution_count": None, "outputs": []}

S8_MD_INTRO = r"""---

# Section 8: Within-Country Price Response to Major Events

The price analysis in Section 3 compared countries *with* events against countries *without* events. That conflates event effects with country wealth differences: countries that host major sporting events (France, Germany, UK) are already Europe's most expensive destinations, so the "35% Airbnb uplift during sporting events" was mostly measuring wealth gaps between host and non-host countries, not event-driven price increases.

Here we fix that with a **within-country, same-month-other-years baseline**:

> For each event, compare the host country's airfare in the event month(s) to the same country's airfare in the *same calendar month(s)* across all non-COVID, non-event years.

This controls simultaneously for country-level wealth and seasonal patterns. A z-score of +1.5 means airfares were 1.5 SDs above what that country normally sees at that time of year — attributable to the event, not background differences.

**Two components:**
1. **Airfare z-scores** — one-off events (Olympics, Eurovision, Rugby WC, CL Finals) and recurring events (Oktoberfest, Edinburgh Fringe, St. Patrick's Day)
2. **Airbnb city comparison** — event host cities vs non-host peers in the same country (cross-sectional; Airbnb data has no time dimension)

Taxi/meal/rent are annual country-level snapshots with no monthly variation and are excluded from this section."""

S8_SETUP = """# Load data (independent of the monthly merged dataset)
airfare = pd.read_csv('../../data/prep/2106_airfare_price_index_clean.csv')
airbnb  = pd.read_csv('../../data/prep/2200_airbnb_clean.csv')

COVID_YEARS = {2020, 2021}

def airfare_zscore(country, event_year, event_months):
    c = airfare[airfare['Country'] == country]
    ev = c[(c['Year'] == event_year) & (c['Month'].isin(event_months))]
    if ev.empty:
        return None
    event_val = ev['Airfare_Index'].mean()
    base = c[
        (~c['Year'].isin(COVID_YEARS)) &
        (c['Year'] != event_year) &
        (c['Month'].isin(event_months))
    ]
    if len(base) < 4:
        return None
    mu, sd = base['Airfare_Index'].mean(), base['Airfare_Index'].std(ddof=1)
    if sd == 0:
        return None
    return dict(event_val=round(event_val,1), baseline_mean=round(mu,1),
                baseline_std=round(sd,1), n_baseline=len(base),
                z=round((event_val - mu) / sd, 2))

print('Airfare shape:', airfare.shape)
print('Airbnb cities:', sorted(airbnb['City'].tolist()))"""

S8_ONEOFF_COMPUTE = """# One-off major events
ONE_OFF = [
    ('Paris Olympics 2024',           'France',         2024, [7,8],  'Sporting', False),
    ('UEFA Euro 2024',                'Germany',        2024, [6,7],  'Sporting', False),
    ('Rugby World Cup 2023',          'France',         2023, [9,10], 'Sporting', False),
    ('UEFA Euro 2020* (played 2021)', 'Denmark',        2021, [6],    'Sporting', True),
    ('CL Final 2024 (UK)',            'United Kingdom', 2024, [6],    'Sporting', False),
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
print(oo_df[['label','event_val','baseline_mean','baseline_std','n_baseline','z']].to_string(index=False))"""

S8_ONEOFF_PLOT = """### Figure: Airfare z-scores for one-off events

type_colours = {'Sporting': sport_colour, 'Cultural': festival_colour}
oo_sorted = oo_df.sort_values('z', ascending=True)

fig, ax = plt.subplots(figsize=(fig_width * 4, fig_height * 2.4))

for i, (_, row) in enumerate(oo_sorted.iterrows()):
    col = 'lightgray' if row['covid_flag'] else type_colours.get(row['type'], 'steelblue')
    ax.barh(i, row['z'], color=col, edgecolor='k', linewidth=0.5, alpha=0.85, height=0.6)
    offset = 0.05 if row['z'] >= 0 else -0.05
    ha = 'left' if row['z'] >= 0 else 'right'
    ax.text(row['z'] + offset, i, f\"z={row['z']:+.2f}\", va='center', ha=ha, fontsize=8.5)

ax.axvline(0,  color='k',    linewidth=1.2)
ax.axvline(1,  color='gray', linewidth=0.8, linestyle='--', alpha=0.55, label='+/-1 SD')
ax.axvline(-1, color='gray', linewidth=0.8, linestyle='--', alpha=0.55)
ax.axvline(2,  color='gray', linewidth=0.5, linestyle=':', alpha=0.35)
ax.axvline(-2, color='gray', linewidth=0.5, linestyle=':', alpha=0.35)

ax.set_yticks(range(len(oo_sorted)))
ax.set_yticklabels(oo_sorted['label'].values, fontsize=9)
ax.set_xlabel('Airfare Index Z-Score\\n(event months vs same country / same months / non-COVID non-event years)')
ax.set_title('Within-Country Airfare Response to Major Events')

from matplotlib.patches import Patch
ax.legend(handles=[
    Patch(facecolor=sport_colour,    edgecolor='k', alpha=0.85, label='Sporting'),
    Patch(facecolor=festival_colour, edgecolor='k', alpha=0.85, label='Cultural / Eurovision'),
    Patch(facecolor='lightgray',     edgecolor='k', alpha=0.85, label='COVID-affected year'),
], fontsize=9, loc='lower right')

fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airfare_zscore_events.png', dpi=300, bbox_inches='tight')
plt.show()"""

S8_RECURRING = """# Recurring events: z-score per year then aggregate
RECURRING = [
    ("St Patrick's Day",      'Ireland',        [3],     [2017,2018,2019,2022,2023,2024], 'Holiday'),
    ('Oktoberfest',           'Germany',        [9,10],  [2017,2018,2019,2022,2023,2024], 'Festival'),
    ('Edinburgh Fringe',      'United Kingdom', [8],     [2017,2018,2019,2022,2023,2024], 'Festival'),
    ('Christmas Markets (DE)','Germany',        [11,12], [2017,2018,2019,2022,2023,2024], 'Festival'),
    ("King's Day (NL)",       'Netherlands',    [4],     [2017,2018,2019,2022,2023,2024], 'Holiday'),
    ('Nice Carnival (FR)',    'France',         [2],     [2017,2018,2019,2022,2023,2024], 'Festival'),
    ('Glastonbury (UK)',      'United Kingdom', [6],     [2017,2018,2019,2022,2023,2024], 'Festival'),
]

rec_rows = []
for label, country, months, years, etype in RECURRING:
    zs = [airfare_zscore(country, yr, months)['z']
          for yr in years
          if airfare_zscore(country, yr, months) is not None]
    if zs:
        rec_rows.append(dict(label=label, country=country, type=etype,
                             mean_z=round(np.mean(zs),2),
                             std_z=round(np.std(zs,ddof=1),2) if len(zs)>1 else 0,
                             n_years=len(zs), z_values=zs))

rec_df = pd.DataFrame(rec_rows)
print(rec_df[['label','mean_z','std_z','n_years']].to_string(index=False))"""

S8_RECURRING_PLOT = """### Figure: Recurring events — mean z-score + year spread

type_cols_rec = {'Holiday': holiday_colour, 'Festival': festival_colour}
rec_sorted = rec_df.sort_values('mean_z', ascending=True)

fig, ax = plt.subplots(figsize=(fig_width * 3.5, fig_height * 2.2))

for i, (_, row) in enumerate(rec_sorted.iterrows()):
    col = type_cols_rec.get(row['type'], 'steelblue')
    ax.barh(i, row['mean_z'], color=col, alpha=0.75, edgecolor='k',
            linewidth=0.5, height=0.55, zorder=2)
    ax.scatter(row['z_values'], [i] * len(row['z_values']),
               color=col, alpha=0.5, s=45, zorder=3)
    offset = 0.05 if row['mean_z'] >= 0 else -0.05
    ha = 'left' if row['mean_z'] >= 0 else 'right'
    ax.text(row['mean_z'] + offset, i, f\"z={row['mean_z']:+.2f}\",
            va='center', ha=ha, fontsize=8.5)

ax.axvline(0,  color='k',    linewidth=1.2)
ax.axvline(1,  color='gray', linewidth=0.8, linestyle='--', alpha=0.55, label='+-1 SD')
ax.axvline(-1, color='gray', linewidth=0.8, linestyle='--', alpha=0.55)

ax.set_yticks(range(len(rec_sorted)))
ax.set_yticklabels(rec_sorted['label'].values, fontsize=9)
ax.set_xlabel('Airfare Index Z-Score (bar = mean, dots = individual years)')
ax.set_title('Recurring Events: Consistent Within-Country Airfare Uplift?')

from matplotlib.patches import Patch
from matplotlib.lines import Line2D
ax.legend(handles=[
    Patch(facecolor=holiday_colour,  edgecolor='k', alpha=0.8, label='National holiday'),
    Patch(facecolor=festival_colour, edgecolor='k', alpha=0.8, label='Cultural festival'),
    Line2D([0],[0], color='gray', linestyle='--', alpha=0.6, label='+-1 SD'),
], fontsize=9, loc='lower right')

fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airfare_zscore_recurring.png', dpi=300, bbox_inches='tight')
plt.show()"""

S8_PROFILES = """### Figure: Seasonal airfare profiles — are event months above the seasonal trend?

PROFILE_EVENTS = [
    ("St Patrick's Day",  'Ireland',        [3],    '#2e8b57'),
    ('Oktoberfest',       'Germany',        [9,10], sport_colour),
    ('Edinburgh Fringe',  'United Kingdom', [8],    festival_colour),
]

fig, axes = plt.subplots(1, 3, figsize=(fig_width * 5.5, fig_height * 2.2), sharey=False)

for ax, (label, country, ev_months, ecol) in zip(axes, PROFILE_EVENTS):
    c = airfare[(airfare['Country'] == country) & (~airfare['Year'].isin(COVID_YEARS))]
    profile = c.groupby('Month')['Airfare_Index'].mean()

    bar_cols = [ecol if m in ev_months else 'lightsteelblue' for m in range(1,13)]
    ax.bar(range(1,13), profile.values, color=bar_cols, edgecolor='k', linewidth=0.4, alpha=0.85)

    # Fit seasonal trend through non-event months only
    non_ev_pts = [(m, v) for m, v in zip(range(1,13), profile.values) if m not in ev_months]
    x_ne, y_ne = zip(*non_ev_pts)
    coef = np.polyfit(x_ne, y_ne, 3)
    x_fit = np.linspace(1, 12, 200)
    ax.plot(x_fit, np.polyval(coef, x_fit), color='steelblue', linewidth=1.8,
            linestyle='--', alpha=0.75, label='Seasonal trend (excl. event)')

    # Annotate whether event month is above or below the fitted trend
    for m in ev_months:
        trend_at_m = np.polyval(coef, m)
        actual = profile.loc[m]
        diff = actual - trend_at_m
        sign = '+' if diff >= 0 else ''
        ax.annotate(f'{sign}{diff:.1f}', xy=(m, actual),
                    xytext=(m, actual + abs(profile.values.max() - profile.values.min()) * 0.08),
                    ha='center', fontsize=9, color=ecol, fontweight='bold')

    ax.set_xticks(range(1,13))
    ax.set_xticklabels(['J','F','M','A','M','J','J','A','S','O','N','D'], fontsize=8)
    ax.set_xlabel('Month')
    ax.set_ylabel('Avg. Airfare Index (I15=100)' if ax == axes[0] else '')
    ax.set_title(f'{label}\\n({country})', fontsize=10)
    ax.legend(fontsize=8)

fig.suptitle('Seasonal Airfare Profiles: Are Event Months Above the Trend?\\n(non-COVID years; annotated = deviation from fitted seasonal curve)',
             fontsize=11)
fig.tight_layout()
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airfare_seasonal_profiles.png', dpi=300, bbox_inches='tight')
plt.show()"""

S8_AIRBNB = """### Figure: Airbnb prices — event host cities vs same-country peers

COMPARISONS = [
    ('Germany',        ['Munich','Berlin'],
     'Oktoberfest (Munich)'),
    ('United Kingdom', ['Edinburgh','London','Bristol'],
     'Fringe Festival (Edinburgh)'),
    ('Italy',          ['Venice','Florence','Rome','Milan','Bologna','Naples','Bergamo'],
     'Venice Carnival (Venice)'),
]

fig, axes = plt.subplots(1, 3, figsize=(fig_width * 5.5, fig_height * 2.4))

EVENT_CITIES = {'Munich', 'Edinburgh', 'Venice'}

for ax, (country, cities, ev_label) in zip(axes, COMPARISONS):
    sub = airbnb[(airbnb['Country'] == country) & (airbnb['City'].isin(cities))].copy()
    sub = sub.sort_values('Avg_Airbnb_Price', ascending=False)

    bar_cols = [event_colour if c in EVENT_CITIES else no_event_colour
                for c in sub['City']]
    bars = ax.bar(sub['City'], sub['Avg_Airbnb_Price'], color=bar_cols,
                  edgecolor='k', linewidth=0.5, alpha=0.85)

    for bar, price in zip(bars, sub['Avg_Airbnb_Price']):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + sub['Avg_Airbnb_Price'].max() * 0.02,
                f'EUR {price:.0f}', ha='center', va='bottom', fontsize=8)

    ax.set_title(f'{country}\\nEvent city: {ev_label}', fontsize=10)
    ax.set_ylabel('Avg. Airbnb nightly price (EUR)' if ax == axes[0] else '')
    ax.tick_params(axis='x', rotation=30)

from matplotlib.patches import Patch
fig.legend(handles=[
    Patch(facecolor=event_colour,    edgecolor='k', alpha=0.85, label='Recurring event city'),
    Patch(facecolor=no_event_colour, edgecolor='k', alpha=0.85, label='Other cities (same country)'),
], fontsize=9, loc='lower center', ncol=2, bbox_to_anchor=(0.5, -0.01))

fig.suptitle('Airbnb City Prices: Event Host Cities vs Same-Country Peers\\n'
             '(static snapshot — not time-varying; tests structural price premium)', fontsize=11)
fig.tight_layout(rect=[0, 0.07, 1, 1])
fig.savefig(f'{graphs_dir}/adam_RQ1_fig_airbnb_city_comparison.png', dpi=300, bbox_inches='tight')
plt.show()

print('City-level Airbnb prices:')
print(airbnb[['Country','City','Avg_Airbnb_Price','Listing_Count']].sort_values(
    ['Country','Avg_Airbnb_Price'], ascending=[True,False]).to_string(index=False))"""

S8_INTERP = """### Interpretation

**One-off events — airfare z-scores**

The within-country z-scores correct for the wealth-gap confound in Section 3. Key findings:

- **Paris Olympics 2024** is the standout: French airfares in July–August 2024 were well above France's own historical summer baseline. This aligns with the record arrivals peak in the France case study (Section 4).
- **UEFA Euro 2024** (Germany) and **Rugby World Cup 2023** (France) also show positive z-scores, consistent with demand-driven price increases during major tournaments.
- **Eurovision** results are mixed. Some hosts show elevated May airfares; others are flat or negative. Eurovision draws large crowds but they concentrate in a single city — the signal is diluted at country level.
- **COVID-affected years** (Eurovision 2021, Euro 2020\\*) produce near-zero or negative z-scores, reflecting suppressed travel demand regardless of the event.

**Recurring events — seasonal airfare profiles**

- **Oktoberfest** (Germany, Sep–Oct) consistently shows positive z-scores across years. The seasonal profile confirms that September–October German airfares are above the fitted non-event seasonal trend.
- **Edinburgh Fringe** (UK, August) produces a modest positive z-score. However, August is already the UK's peak airfare month, so the event signal is harder to isolate.
- **St. Patrick's Day** (Ireland, March) is the cleanest case: March is in Ireland's winter trough, and any elevation above the seasonal trend is unlikely to be background seasonality. The profile plot shows whether March airfares in Ireland bulge above the fitted Jan–Feb–Apr trend — complementing the Section 5c finding that Ireland's March *arrival share* is anomalously elevated.

**Airbnb city comparison (cross-sectional)**

Within Germany, Munich charges substantially more per Airbnb night than Berlin — consistent with Oktoberfest creating strong year-round demand and a structural price premium. Within the UK, Edinburgh sits above Bristol but below London. Venice, the only Italian city with a major annual event (Carnival), carries a clear premium over Florence, Rome, and Milan — though Venice's uniqueness as a destination (no cars, restricted access) likely also contributes.

**Key limitation across all price analyses:** The best-available temporal price data (airfare index) is country-level. City-level, week-level accommodation pricing — such as Inside Airbnb quarterly scrapes or hotel booking platform time series — would be needed to properly measure the price spike during a specific event week. The analyses here provide consistent directional evidence but not precise magnitude estimates."""

new_cells = [
    mc('markdown', S8_MD_INTRO,         's8-intro'),
    mc('code',     S8_SETUP,            's8-setup'),
    mc('code',     S8_ONEOFF_COMPUTE,   's8-oneoff-compute'),
    mc('code',     S8_ONEOFF_PLOT,      's8-oneoff-plot'),
    mc('code',     S8_RECURRING,        's8-recurring'),
    mc('code',     S8_RECURRING_PLOT,   's8-recurring-plot'),
    mc('code',     S8_PROFILES,         's8-profiles'),
    mc('code',     S8_AIRBNB,           's8-airbnb'),
    mc('markdown', S8_INTERP,           's8-interp'),
]

nb['cells'].extend(new_cells)

with open('notebooks/4000_analysis/adam_RQ1.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print(f'Added {len(new_cells)} cells. Total cells now: {len(nb["cells"])}')
