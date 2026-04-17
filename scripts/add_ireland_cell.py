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

def code_cell(lines):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": lines,
    }

def md_cell(src):
    return {"cell_type": "markdown", "metadata": {}, "source": [src]}

# Insert after the France interpretation cell
anchor = find_cell("Pre-COVID baseline (2017-2019)")
print(f"Inserting after cell {anchor}")

ireland_md = md_cell(
    "---\n\n"
    "## Case Study: Ireland (2017\u20132024)\n\n"
    "We repeat the same time-series plot for Ireland. Ireland is a useful contrast to France:\n"
    "it is a much smaller country, its dominant flagged event is **St.\u00a0Patrick's Day** "
    "(March, `Has_National_Holiday`), and it has no major sporting events or cultural "
    "festivals in our dataset. This lets us see whether a single recurring national holiday "
    "produces a visible March spike above the seasonal baseline.\n"
)

ireland_code_lines = [
    "# Ireland: full monthly data from 2017 onwards\n",
    "ireland = df[(df['Country'] == 'Ireland') & (df['Year'] >= 2017)].copy()\n",
    "\n",
    "ireland['time'] = ireland['Year'] + (ireland['Month'] - 1) / 12\n",
    "\n",
    "for col in all_event_cols:\n",
    "    ireland[col] = ireland[col].fillna(0)\n",
    "\n",
    "print('Ireland rows (2017-2024):', len(ireland))\n",
    "print('Months with national holiday:', int((ireland['Has_National_Holiday'] == 1).sum()))\n",
    "\n",
    "fig, ax = plt.subplots(figsize=(fig_width * 4, fig_height * 2))\n",
    "\n",
    "ax.plot(\n",
    "    ireland['time'], ireland['Arrivals'] / 1e6,\n",
    "    color='slategray', linewidth=1.5, alpha=0.7, label='Monthly Arrivals'\n",
    ")\n",
    "\n",
    "ax.axvspan(2020, 2021, alpha=0.08, color='red', label='COVID-19 Crisis')\n",
    "\n",
    "# St. Patrick's Day markers (National Holiday = March)\n",
    "mask_hol = ireland['Has_National_Holiday'] == 1\n",
    "ax.scatter(\n",
    "    ireland.loc[mask_hol, 'time'],\n",
    "    ireland.loc[mask_hol, 'Arrivals'] / 1e6,\n",
    "    color=holiday_colour, marker='^',\n",
    "    s=90, zorder=5, label=\"St. Patrick's Day\", edgecolors='k', linewidths=0.5\n",
    ")\n",
    "\n",
    "# Year major ticks + month minor ticks\n",
    "year_ticks = list(range(2017, 2025))\n",
    "ax.set_xticks(year_ticks)\n",
    "ax.set_xticklabels([str(y) for y in year_ticks])\n",
    "month_minor = [y + (m - 1) / 12 for y in range(2017, 2025) for m in range(1, 13)]\n",
    "ax.set_xticks(month_minor, minor=True)\n",
    "minor_labels = ['Jul' if m == 7 else '' for y in range(2017, 2025) for m in range(1, 13)]\n",
    "ax.set_xticklabels(minor_labels, minor=True, fontsize=7, color='dimgray')\n",
    "ax.tick_params(axis='x', which='minor', length=4)\n",
    "\n",
    "ax.set_xlabel('Year / Month')\n",
    "ax.set_ylabel('Tourist Arrivals (millions)')\n",
    "ax.set_title('Ireland: Monthly Tourist Arrivals with Event Highlights (2017\u20132024)')\n",
    "ax.legend(loc='upper left', fontsize=9)\n",
    "\n",
    "fig.tight_layout()\n",
    "fig.savefig(f'{graphs_dir}/adam_RQ1_fig5b_ireland_timeseries.png', dpi=300)\n",
    "plt.show()\n",
]

ireland_interp = md_cell(
    "### Interpretation\n\n"
    "Ireland's arrivals are an order of magnitude smaller than France's (peak months "
    "reach roughly 2\u20133 million vs France's 20\u201325 million). The seasonal rhythm "
    "is similar: a summer peak and a winter trough. The COVID collapse in spring 2020 "
    "is just as sharp as in France.\n\n"
    "The St.\u00a0Patrick's Day markers (March) are worth examining carefully: March is "
    "not a naturally high-arrivals month \u2014 it sits in the winter trough. "
    "If the markers consistently sit above the surrounding February and April points, "
    "that is evidence the holiday pulls in visitors beyond what the seasonal baseline "
    "predicts. The pre-COVID years (2017\u20132019) provide the cleanest read of this, "
    "before COVID noise dominates."
)

# Insert the 3 new cells right after the France interpretation cell
for i, cell in enumerate([ireland_md, code_cell(ireland_code_lines), ireland_interp]):
    cells.insert(anchor + 1 + i, cell)

nb['cells'] = cells
with open(NB_PATH, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

# Syntax check
src = ''.join(ireland_code_lines)
compile(src, '<ireland_cell>', 'exec')
print('Syntax OK')
print(f'Total cells: {len(nb["cells"])}')
