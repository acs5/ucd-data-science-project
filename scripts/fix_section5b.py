import json

NB_PATH = 'notebooks/4000_analysis/adam_RQ1.ipynb'

with open(NB_PATH, 'r', encoding='utf-8') as f:
    nb = json.load(f)

cells = nb['cells']

def find_cell(needle):
    for i, c in enumerate(cells):
        if needle in ''.join(c['source']):
            return i
    raise ValueError(f'Cell not found: {needle!r}')

# ── replace the heatmap code cell ────────────────────────────────
idx_code = find_cell('focus_for_heatmap')

new_code_lines = [
    "# Drop Natural Disaster (n=11) and Cultural Event (n=12, all May) -- too sparse\n",
    "plot_events = [\n",
    "    ('Cultural Festival', 'Has_Cultural_Festival', festival_colour),\n",
    "    ('Sporting Event',    'Has_Sporting_Event',    sport_colour),\n",
    "    ('National Holiday',  'Has_National_Holiday',  holiday_colour),\n",
    "]\n",
    "month_labels_5b = ['Jan','Feb','Mar','Apr','May','Jun',\n",
    "                   'Jul','Aug','Sep','Oct','Nov','Dec']\n",
    "\n",
    "# Seasonal arrivals baseline -- normalised to 0-1 for overlay\n",
    "seasonal_5b = df.groupby('Month')['Arrivals'].mean()\n",
    "seasonal_norm = (seasonal_5b - seasonal_5b.min()) / (seasonal_5b.max() - seasonal_5b.min())\n",
    "\n",
    "fig, axes = plt.subplots(1, 3, figsize=(fig_width * 4.5, fig_height * 2), sharey=False)\n",
    "\n",
    "for ax, (label, col, colour) in zip(axes, plot_events):\n",
    "    total = int((event_df[col] == 1).sum())\n",
    "    pct   = [\n",
    "        int((event_df[(event_df[col] == 1) & (event_df['Month'] == m)].shape[0])) / total * 100\n",
    "        for m in range(1, 13)\n",
    "    ]\n",
    "\n",
    "    ax.bar(range(1, 13), pct, color=colour, alpha=0.75, edgecolor='k', linewidth=0.5)\n",
    "\n",
    "    # Overlay normalised seasonal arrivals as a dashed line (right axis)\n",
    "    ax2 = ax.twinx()\n",
    "    ax2.plot(range(1, 13), seasonal_norm.values, color='steelblue',\n",
    "             linewidth=1.5, linestyle='--', alpha=0.6, label='Seasonal baseline')\n",
    "    ax2.set_ylim(0, 1.6)\n",
    "    ax2.set_yticks([])\n",
    "\n",
    "    ax.set_title(f'{label}\\n(n={total})', fontsize=11)\n",
    "    ax.set_xticks(range(1, 13))\n",
    "    ax.set_xticklabels(month_labels_5b, rotation=45, ha='right', fontsize=8)\n",
    "    ax.set_ylabel('% of events' if ax == axes[0] else '')\n",
    "    ax.set_ylim(0, max(pct) * 1.25)\n",
    "\n",
    "# Shared legend\n",
    "from matplotlib.lines import Line2D\n",
    "from matplotlib.patches import Patch\n",
    "legend_elements = [\n",
    "    Patch(facecolor='dimgray', alpha=0.7, label='% of events (left axis)'),\n",
    "    Line2D([0], [0], color='steelblue', linewidth=1.5, linestyle='--',\n",
    "           alpha=0.7, label='Seasonal arrivals baseline (normalised)'),\n",
    "]\n",
    "fig.legend(handles=legend_elements, loc='lower center', ncol=2,\n",
    "           fontsize=9, bbox_to_anchor=(0.5, -0.02))\n",
    "\n",
    "fig.suptitle('Monthly Concentration of Event Types vs Seasonal Arrivals Baseline',\n",
    "             fontsize=12)\n",
    "fig.tight_layout(rect=[0, 0.06, 1, 1])\n",
    "fig.savefig(f'{graphs_dir}/adam_RQ1_fig_event_month_heatmap.png', dpi=300, bbox_inches='tight')\n",
    "plt.show()\n",
]

cells[idx_code]['source'] = new_code_lines

# ── replace the interpretation markdown ──────────────────────────
idx_interp = find_cell("The heatmap confirms")

cells[idx_interp]['source'] = [
    "### Interpretation\n\n"
    "Each panel shows what share of that event type's total occurrences falls in each month "
    "(bars), overlaid with the normalised seasonal arrivals baseline (dashed blue line). "
    "The baseline peaks in July\u2013August and troughs in January\u2013February.\n\n"
    "- **Cultural Festivals** are clearly *not* a summer phenomenon. The largest single month "
    "is August (16%), but November\u2013December (Christmas Markets, 13%/13%) and "
    "February\u2013March (Carnival, 12%/9%) together make up more than a quarter of all "
    "festival country-months \u2014 at exactly the time the seasonal baseline is at its "
    "lowest. This is the strongest evidence that festival-driven arrival uplifts are real "
    "and not just captured seasonality.\n\n"
    "- **Sporting Events** concentrate tightly in June\u2013July (77% combined), sitting "
    "squarely on top of the seasonal peak. The arrival uplift for sporting events in "
    "Section\u00a02 is therefore harder to disentangle from background seasonality without "
    "a within-country, year-on-year comparison (as in the France case study).\n\n"
    "- **National Holidays** are dominated by June (61%), which also coincides with the "
    "seasonal upswing. The March\u2013April cluster (St.\u00a0Patrick's Day, Easter) sits "
    "in the shoulder season and offers a cleaner signal.\n\n"
    "**Takeaway:** The seasonal-confound concern is most serious for sporting events. "
    "For cultural festivals it is substantially mitigated by the large winter cluster."
]

nb['cells'] = cells
with open(NB_PATH, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

src = ''.join(new_code_lines)
compile(src, '<section5b>', 'exec')
print('Syntax OK')
print(f'Modified cells {idx_code} (code) and {idx_interp} (interp)')
