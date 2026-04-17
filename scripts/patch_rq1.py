import json

NB_PATH = 'notebooks/4000_analysis/adam_RQ1.ipynb'

with open(NB_PATH, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cells = nb['cells']

def md_cell(src):
    return {"cell_type": "markdown", "metadata": {}, "source": [src]}

def code_cell(src):
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [], "source": [src]}

def find_cell(needle):
    for i, c in enumerate(cells):
        if needle in ''.join(c['source']):
            return i
    raise ValueError(f'Cell not found: {needle!r}')

# ════════════════════════════════════════════════════
# 1. Fix Fig 2 markdown – clarify error bars
# ════════════════════════════════════════════════════
idx = find_cell('Mean Arrivals -- Event Months vs No-Event Months')
old = ''.join(cells[idx]['source'])
cells[idx]['source'] = [
    old
    + "\n\n**A note on the error bars:** The whiskers are 95% confidence intervals for "
    "the *group mean* (mean \u00b1 1.96 \u00d7 SEM), not the range of the underlying data. "
    "They answer: how precisely do we know where the true mean lies? "
    "They do *not* show data spread. A boxplot or violin plot would be needed for that."
]

# ════════════════════════════════════════════════════
# 2. Fix Fig 3 markdown – same clarification
# ════════════════════════════════════════════════════
idx = find_cell('Figure 3: Mean Arrivals by Event Type')
old = ''.join(cells[idx]['source'])
cells[idx]['source'] = [
    old
    + "\n\n**Error bars** show 95% CIs for the group mean (mean \u00b1 1.96 \u00d7 SEM): "
    "estimation uncertainty about the mean, not data variability."
]

# ════════════════════════════════════════════════════
# 3. Fix Fig 5 code – add month minor ticks to x-axis
# ════════════════════════════════════════════════════
idx = find_cell("france['time'], france['Arrivals'] / 1e6,")
src = ''.join(cells[idx]['source'])

old_snip = (
    "ax.set_xlabel('Year')\n"
    "ax.set_ylabel('Tourist Arrivals (millions)')\n"
    "ax.set_title('France: Monthly Tourist Arrivals with Event Highlights (2020-2024)')"
)
new_snip = (
    "# Year major ticks + month minor ticks\n"
    "year_ticks = list(range(2017, 2025))\n"
    "ax.set_xticks(year_ticks)\n"
    "ax.set_xticklabels([str(y) for y in year_ticks])\n"
    "month_minor = [y + (m - 1) / 12 for y in range(2017, 2025) for m in range(1, 13)]\n"
    "ax.set_xticks(month_minor, minor=True)\n"
    "minor_labels = ['Jul' if m == 7 else '' for y in range(2017, 2025) for m in range(1, 13)]\n"
    "ax.set_xticklabels(minor_labels, minor=True, fontsize=7, color='dimgray')\n"
    "ax.tick_params(axis='x', which='minor', length=4)\n"
    "ax.set_xlabel('Year / Month')\n"
    "ax.set_ylabel('Tourist Arrivals (millions)')\n"
    "ax.set_title('France: Monthly Tourist Arrivals with Event Highlights (2017\u20132024)')"
)
cells[idx]['source'] = [src.replace(old_snip, new_snip)]

# ════════════════════════════════════════════════════
# 4. Fix Section 7 markdown
# ════════════════════════════════════════════════════
idx = find_cell('Section 7: Yearly Trends')
cells[idx]['source'] = [
    "---\n\n"
    "# Section 7: Yearly Trends \u2014 The Pre/Post-COVID Arc (2016\u20132024)\n\n"
    "The monthly analyses above established that events are associated with higher arrivals. "
    "This final section zooms out to the yearly level and shows the full arc: a stable "
    "pre-COVID baseline (2016\u20132019), the COVID collapse (2020), and a recovery that by "
    "2024 has returned European arrivals to or above the 2019 peak.\n\n"
    "We use the full yearly dataset (2016\u20132024) and shade the COVID year. "
    "Each bar is annotated with the count of countries (out of 37) that recorded at least "
    "one positive event that year, giving a sense of how event activity tracked the travel "
    "recovery \u2014 without a second y-axis that would imply a direct causal reading.\n"
]

# ════════════════════════════════════════════════════
# 5. Fix Section 7 data cell
# ════════════════════════════════════════════════════
idx = find_cell("yearly_events = dy[dy['Has_Crisis'].notna()]")
cells[idx]['source'] = [
    "# Use the full yearly dataset (2016-2024; 2015 has NaN arrivals)\n"
    "yearly_all = dy[dy['Year'] >= 2016].copy()\n\n"
    "yearly_arrivals = yearly_all.groupby('Year')['Tourist_Arrivals'].mean()\n"
    "print('Mean yearly tourist arrivals (2016-2024):')\n"
    "print(yearly_arrivals.round(0))\n\n"
    "non_crisis_events_yr = [\n"
    "    'Has_Cultural_Festival', 'Has_Conflict', 'Has_Sporting_Event',\n"
    "    'Has_National_Holiday', 'Has_Natural_Disaster', 'Has_Cultural_Event'\n"
    "]\n"
    "yearly_all['Has_Any_Positive_Event'] = (\n"
    "    yearly_all[non_crisis_events_yr] == 1\n"
    ").any(axis=1).astype(int)\n"
    "event_countries_per_year = yearly_all.groupby('Year')['Has_Any_Positive_Event'].sum()\n"
    "print('\\nCountries with >=1 positive event per year (out of 37):')\n"
    "print(event_countries_per_year)\n"
]

# ════════════════════════════════════════════════════
# 6. Fix Section 7 chart
# ════════════════════════════════════════════════════
idx = find_cell("ax2 = ax.twinx()")
cells[idx]['source'] = [
    "fig, ax = plt.subplots(figsize=(fig_width * 2.5, fig_height * 2))\n\n"
    "bar_colours = [\n"
    "    'firebrick' if y == 2020 else 'steelblue'\n"
    "    for y in yearly_arrivals.index\n"
    "]\n\n"
    "bars = ax.bar(\n"
    "    yearly_arrivals.index,\n"
    "    yearly_arrivals.values / 1e6,\n"
    "    color=bar_colours, alpha=0.75, edgecolor='k', linewidth=0.7\n"
    ")\n\n"
    "# Annotate each bar with the country-with-event count (skip 2015/2016 where NaN)\n"
    "for bar, yr in zip(bars, yearly_arrivals.index):\n"
    "    n_evt = int(event_countries_per_year.get(yr, 0))\n"
    "    if n_evt > 0:\n"
    "        ax.text(\n"
    "            bar.get_x() + bar.get_width() / 2,\n"
    "            bar.get_height() + 0.4,\n"
    "            '{:d}/37\\nevents'.format(n_evt),\n"
    "            ha='center', va='bottom', fontsize=8, color='dimgray'\n"
    "        )\n\n"
    "ax.axvspan(2019.5, 2020.5, alpha=0.10, color='red', label='COVID-19 (2020)')\n"
    "ax.annotate(\n"
    "    'COVID-19\\ncollapse',\n"
    "    xy=(2020, yearly_arrivals.get(2020, 0) / 1e6),\n"
    "    xytext=(2021.2, yearly_arrivals.get(2020, 0) / 1e6 + 4),\n"
    "    arrowprops=dict(arrowstyle='->', color='firebrick', lw=1),\n"
    "    fontsize=9, color='firebrick'\n"
    ")\n\n"
    "ax.set_xlabel('Year')\n"
    "ax.set_ylabel('Mean Tourist Arrivals (millions)')\n"
    "ax.set_title('Yearly Mean Arrivals: Pre- and Post-COVID Arc (2016\u20132024)')\n"
    "ax.legend(loc='upper left', fontsize=9)\n\n"
    "fig.tight_layout()\n"
    "fig.savefig(f'{graphs_dir}/adam_RQ1_fig8_yearly_arrivals_and_events.png', dpi=300)\n"
    "plt.show()\n"
]

# ════════════════════════════════════════════════════
# 7. NEW – Eurovision z-score section
#    Insert after France interpretation cell (cell containing
#    "Pre-COVID baseline (2017-2019)")
# ════════════════════════════════════════════════════
anchor = find_cell("Pre-COVID baseline (2017-2019)")

new_cells_esc = [
    md_cell(
        "---\n\n"
        "# Section 4b: Eurovision Song Contest \u2014 Z-Score Analysis\n\n"
        "The France case study used a single well-documented country. Here we examine a "
        "specific, rotating event: **Eurovision Song Contest** (flagged under "
        "`Has_Cultural_Event`). Our data contains four host instances \u2014 "
        "Portugal (2018), Netherlands (2021), Italy (2022), Sweden (2024) \u2014 all in May.\n\n"
        "To test whether Eurovision produces an arrivals boost we use **z-scores**: each host "
        "country's May arrivals in the host year are standardised against that country's own "
        "historical May baseline (mean and SD across all years, de-duplicated to one "
        "observation per country-year).\n\n"
        "- z > 0 \u2192 May arrivals above the country's typical May\n"
        "- z \u2248 1 \u2192 one SD above baseline (a meaningful uplift)\n"
        "- z < 0 \u2192 below baseline\n\n"
        "*Caveat:* The 2021 Netherlands instance occurred during COVID recovery, so that "
        "result reflects the pandemic, not Eurovision's draw."
    ),
    code_cell(
        "# Deduplicate to one observation per country-year-month\n"
        "df_u = df.drop_duplicates(subset=['Country', 'Year', 'Month'])\n\n"
        "eurovision_hosts = {\n"
        "    2018: 'Portugal',\n"
        "    2021: 'Netherlands',\n"
        "    2022: 'Italy',\n"
        "    2024: 'Sweden',\n"
        "}\n\n"
        "esc_rows = []\n"
        "for host_year, country in eurovision_hosts.items():\n"
        "    may_all    = df_u[(df_u['Country'] == country) & (df_u['Month'] == 5)]['Arrivals'].dropna()\n"
        "    host_val_s = df_u[\n"
        "        (df_u['Country'] == country) &\n"
        "        (df_u['Year']    == host_year) &\n"
        "        (df_u['Month']   == 5)\n"
        "    ]['Arrivals']\n"
        "    if may_all.empty or host_val_s.empty:\n"
        "        continue\n"
        "    mean_may = may_all.mean()\n"
        "    std_may  = may_all.std(ddof=1)\n"
        "    host_val = host_val_s.values[0]\n"
        "    z = (host_val - mean_may) / std_may if std_may > 0 else float('nan')\n"
        "    esc_rows.append({\n"
        "        'label':    '{} ({})'.format(country, host_year),\n"
        "        'host_val': host_val,\n"
        "        'mean_may': mean_may,\n"
        "        'std_may':  std_may,\n"
        "        'z':        z,\n"
        "        'covid':    host_year == 2021,\n"
        "    })\n\n"
        "esc_df_local = pd.DataFrame(esc_rows)\n"
        "print(esc_df_local[['label', 'host_val', 'mean_may', 'z', 'covid']].round(2).to_string(index=False))\n"
    ),
    code_cell(
        "fig, ax = plt.subplots(figsize=(fig_width * 2.5, fig_height * 2))\n\n"
        "bar_cols_esc = [\n"
        "    'lightgray' if row['covid'] else festival_colour\n"
        "    for _, row in esc_df_local.iterrows()\n"
        "]\n\n"
        "esc_bars = ax.bar(\n"
        "    esc_df_local['label'], esc_df_local['z'],\n"
        "    color=bar_cols_esc, edgecolor='k', linewidth=0.7, alpha=0.85\n"
        ")\n\n"
        "ax.axhline(0,  color='k',    linewidth=1.2, linestyle='-')\n"
        "ax.axhline(1,  color='gray', linewidth=0.8, linestyle='--', alpha=0.6, label='\u00b11 SD')\n"
        "ax.axhline(-1, color='gray', linewidth=0.8, linestyle='--', alpha=0.6)\n\n"
        "for bar, (_, row) in zip(esc_bars, esc_df_local.iterrows()):\n"
        "    offset = 0.05 if row['z'] >= 0 else -0.10\n"
        "    va     = 'bottom' if row['z'] >= 0 else 'top'\n"
        "    ax.text(bar.get_x() + bar.get_width() / 2,\n"
        "            bar.get_height() + offset,\n"
        "            'z = {:.2f}'.format(row['z']),\n"
        "            ha='center', va=va, fontsize=10)\n\n"
        "for i, (_, row) in enumerate(esc_df_local.iterrows()):\n"
        "    if row['covid']:\n"
        "        ax.text(esc_bars[i].get_x() + esc_bars[i].get_width() / 2,\n"
        "                -0.08, '(COVID year)', ha='center', va='top', fontsize=8, color='dimgray')\n\n"
        "from matplotlib.patches import Patch\n"
        "legend_elements = [\n"
        "    Patch(facecolor=festival_colour, edgecolor='k', label='Eurovision host'),\n"
        "    Patch(facecolor='lightgray',     edgecolor='k', label='COVID-affected year'),\n"
        "]\n"
        "ax.legend(handles=legend_elements, fontsize=9, loc='upper right')\n\n"
        "ax.set_xlabel('Host Country (Year)')\n"
        "ax.set_ylabel('Z-Score of May Arrivals\\n(vs. own historical May baseline)')\n"
        "ax.set_title('Eurovision Song Contest: Host-Country May Arrivals Z-Score')\n\n"
        "fig.tight_layout()\n"
        "fig.savefig(f'{graphs_dir}/adam_RQ1_fig_eurovision_zscore.png', dpi=300)\n"
        "plt.show()\n"
    ),
    md_cell(
        "### Interpretation\n\n"
        "Z-scores for the three non-COVID host countries are all positive: "
        "Portugal 2018 (z\u2009=\u20090.32), Italy 2022 (z\u2009=\u20090.18), "
        "Sweden 2024 (z\u2009=\u20090.79). Each country saw May arrivals above its own "
        "historical May average in the Eurovision year. The effect is consistent in "
        "direction but modest in magnitude \u2014 all well below z\u2009=\u20091. "
        "This is plausible: Eurovision draws tens of thousands of fans and media "
        "personnel, a real but not dominant signal when spread across a whole country's "
        "monthly arrivals.\n\n"
        "The Netherlands 2021 (z\u2009=\u2009\u22120.67) is negative, driven entirely "
        "by COVID travel restrictions \u2014 the event cannot be blamed.\n\n"
        "*Limitation:* With only three valid data points, no statistical inference is "
        "possible. This is a descriptive consistency check: the direction supports a "
        "modest Eurovision uplift, but confirmation would require more host-country instances."
    ),
]

for i, cell in enumerate(new_cells_esc):
    cells.insert(anchor + 1 + i, cell)

# ════════════════════════════════════════════════════
# 8. NEW – Event month heatmap section
#    Insert after seasonal interpretation cell.
#    Re-find by content (indices shifted by 4 from Eurovision inserts).
# ════════════════════════════════════════════════════
anchor2 = find_cell("July and August are the peak months")

new_cells_heat = [
    md_cell(
        "---\n\n"
        "# Section 5b: When Do Events Happen? Monthly Concentration by Event Type\n\n"
        "The seasonal baseline (Section 5) shows when tourists come. But are events simply "
        "scheduled in the already-busy summer months? If so, the arrival uplifts in "
        "Section 2 could be seasonality in disguise.\n\n"
        "We plot a heatmap of how many country-months carry each positive event flag "
        "(excluding Crisis and Conflict) for each calendar month. This shows directly "
        "whether events cluster in summer or spread across the year."
    ),
    code_cell(
        "focus_for_heatmap = {\n"
        "    'Cultural Festival': 'Has_Cultural_Festival',\n"
        "    'Sporting Event':    'Has_Sporting_Event',\n"
        "    'National Holiday':  'Has_National_Holiday',\n"
        "    'Natural Disaster':  'Has_Natural_Disaster',\n"
        "    'Cultural Event':    'Has_Cultural_Event',\n"
        "}\n"
        "month_labels_hm = ['Jan','Feb','Mar','Apr','May','Jun',\n"
        "                   'Jul','Aug','Sep','Oct','Nov','Dec']\n\n"
        "matrix = {}\n"
        "for label, col in focus_for_heatmap.items():\n"
        "    matrix[label] = [\n"
        "        int((event_df[(event_df[col] == 1) & (event_df['Month'] == m)].shape[0]))\n"
        "        for m in range(1, 13)\n"
        "    ]\n\n"
        "heatmap_df = pd.DataFrame(matrix, index=month_labels_hm).T\n\n"
        "fig, ax = plt.subplots(figsize=(fig_width * 3.5, fig_height * 2))\n"
        "sns.heatmap(\n"
        "    heatmap_df,\n"
        "    ax=ax,\n"
        "    annot=True, fmt='d',\n"
        "    cmap='YlOrRd',\n"
        "    linewidths=0.5,\n"
        "    linecolor='white',\n"
        "    cbar_kws={'label': 'Country-Months with event'}\n"
        ")\n"
        "ax.set_title('Monthly Distribution of Event Types (excl. Crisis & Conflict)', fontsize=12)\n"
        "ax.set_xlabel('Month')\n"
        "ax.set_ylabel('Event Type')\n"
        "ax.tick_params(axis='x', rotation=0)\n"
        "ax.tick_params(axis='y', rotation=0)\n"
        "fig.tight_layout()\n"
        "fig.savefig(f'{graphs_dir}/adam_RQ1_fig_event_month_heatmap.png', dpi=300)\n"
        "plt.show()\n"
    ),
    md_cell(
        "### Interpretation\n\n"
        "The heatmap confirms that **not all events are summer events**, which is the "
        "key reassurance for the uplifts in Section 2:\n\n"
        "- **Cultural Festivals** spread year-round. August (74 country-months) is the peak "
        "(summer music festivals), but November\u2013December (58/60) is nearly as large "
        "\u2014 Christmas Markets in Germany, Austria, and France. February\u2013March (54/39) "
        "captures Carnival. These winter/spring clusters occur when the seasonal baseline "
        "is at its *lowest*, making those arrival uplifts the most credible evidence of a "
        "genuine event effect.\n\n"
        "- **Sporting Events** concentrate in May\u2013July (June: 26, July: 25). This "
        "coincides with the seasonal peak, so the Section 2 sporting-event uplift partly "
        "reflects summer. The France case study (Rugby World Cup in October, Olympics "
        "exceeding historical summer peaks) is the counter-evidence.\n\n"
        "- **National Holidays** are dominated by June (93 country-months) \u2014 Midsummer "
        "and national days \u2014 with secondary peaks in March\u2013April.\n\n"
        "- **Cultural Events** (Eurovision) fall entirely in May, as expected.\n\n"
        "**Takeaway:** The seasonal-confound concern is real for sporting events and national "
        "holidays. For cultural festivals it is substantially mitigated by the large "
        "winter cluster."
    ),
]

for i, cell in enumerate(new_cells_heat):
    cells.insert(anchor2 + 1 + i, cell)

# ────────────────────────────────────────────────────
nb['cells'] = cells
with open(NB_PATH, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

print(f'Done. Total cells: {len(nb["cells"])}')
