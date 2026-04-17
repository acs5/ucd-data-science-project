import json

NB_PATH = 'notebooks/4000_analysis/adam_RQ1.ipynb'

with open(NB_PATH, 'r', encoding='utf-8') as f:
    nb = json.load(f)

# The label needs a real \n escape sequence in the Python source,
# stored as \\n in JSON. We build the source as a list of lines
# so no shell escaping is involved.
src_lines = [
    "fig, ax = plt.subplots(figsize=(fig_width * 1.8, fig_height * 1.8))\n",
    "\n",
    "groups = {\n",
    "    'No Event': no_event_arrivals,\n",
    "    'Any Event\\n(excl. Crisis)': yes_event_arrivals\n",
    "}\n",
    "\n",
    "means  = [grp.mean() / 1e6 for grp in groups.values()]\n",
    "errors = [grp.sem() * 1.96 / 1e6 for grp in groups.values()]\n",
    "colours_bar = [no_event_colour, event_colour]\n",
    "\n",
    "bars = ax.bar(\n",
    "    list(groups.keys()), means,\n",
    "    yerr=errors, capsize=6,\n",
    "    color=colours_bar, edgecolor='k', linewidth=0.7, alpha=0.85\n",
    ")\n",
    "\n",
    "for bar, mean in zip(bars, means):\n",
    "    ax.text(\n",
    "        bar.get_x() + bar.get_width() / 2,\n",
    "        bar.get_height() + max(errors) * 0.2,\n",
    "        '{:.1f}M'.format(mean),\n",
    "        ha='center', va='bottom', fontsize=10\n",
    "    )\n",
    "\n",
    "ax.set_ylabel('Mean Tourist Arrivals (millions)')\n",
    "ax.set_title('Mean Arrivals: Event vs No-Event Months')\n",
    "\n",
    "fig.tight_layout()\n",
    "fig.savefig(f'{graphs_dir}/adam_RQ1_fig2_arrivals_event_vs_noevent.png', dpi=300)\n",
    "plt.show()\n",
]

nb['cells'][16]['source'] = src_lines

with open(NB_PATH, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)

# Verify syntax
src = ''.join(src_lines)
compile(src, '<cell16>', 'exec')
print('Syntax OK')
print(repr(src[src.find('Any Event') - 4 : src.find('Any Event') + 35]))
