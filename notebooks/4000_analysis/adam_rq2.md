## **RQ2. How Does Seasonality Influence Travel Demand Across European Countries?**

This RQ asks whether European countries all follow the same seasonal tourism pattern, or whether distinct archetypes exist, and if so, what drives them. The answer is that there are three clearly distinguishable patterns rather than one, and the shape a country follows is partially but not entirely explained by its winter climate.

### **Datasets**

The main monthly dataset covers 37 European countries from 2017 to 2024, with monthly tourist arrivals per country. Six non-COVID years are used (2017–2019 and 2022–2024); 2020–2021 are excluded because lockdown timing and phased reopening distorted monthly shares in ways that reflect policy rather than seasonality. The dataset was extended for this RQ with monthly average temperature data at each country's capital city, sourced from the Open-Meteo historical weather archive (ERA5 reanalysis) and merged into the main panel by the 2998 pipeline step.

### **Approach**

Each country's monthly arrivals are converted to a share of its annual total, so every country's profile sums to 100% across the 12 months regardless of its absolute size. This normalisation means Germany and Montenegro are directly comparable in terms of seasonal shape. A perfectly unseasonal country would show 8.3% every month.

The analysis builds in four stages. First, the pooled European average is shown to confirm the overall summer peak established in RQ1. Second, a country × month heatmap sorts all 37 countries by their Dec–Mar share, making the three bands visible directly. Third, KMeans clustering (k=3) on the 12-month share vectors assigns every country to a cluster in a data-driven way, and the cluster mean profiles are plotted alongside individual country lines to show how tightly each archetype holds. Fourth, a scatter of winter temperature vs winter share and summer temperature vs summer share tests whether climate explains the observed groupings.

### **Results**

The pooled average reproduces the RQ1 finding: mean arrivals triple from ~1.5M in January to ~4.2M in August. But this curve is an average of very different shapes, not a universal pattern.

![][image1]

*Figure 1. Pooled mean monthly arrivals across all 37 countries (2017–2024, COVID excluded). The single summer peak is a feature of the average, not of every individual country.*

The heatmap in Figure 2 makes the country-level heterogeneity immediate. Sorting countries by their Dec–Mar share produces three visually distinct bands. At the top, Croatia, Greece, Montenegro, Albania, and Cyprus show a single incandescent July–August stripe with near-zero winter. In the middle, France, Germany, the UK, and Poland show a broad summer peak with meaningful shoulder seasons. At the bottom, Austria, Finland, Switzerland, and Slovakia show a winter band almost as warm as the summer peak.

![][image2]

*Figure 2. Country × month heatmap of arrival shares (% of annual total), sorted by Dec–Mar share low to high. Three bands are visible: Mediterranean summer-only at the top, city-break moderate in the middle, Alpine bimodal at the bottom.*

Figure 3 shows one country from each band as a profile plot. Croatia's curve is a single sharp spike. Germany's is a broad rounded hump. Austria's is clearly bimodal — a Jan–Mar plateau almost as high as the Jul–Aug peak, with dips in April–May and November separating the two seasons. The bimodality is the signature of a ski economy layered on top of ordinary summer tourism.

![][image3]

*Figure 3. Seasonal profiles for one example country per band: Croatia (Mediterranean), Germany (city-break), Austria (Alpine/bimodal). The dashed line marks the flat-year expectation of 8.3% per month.*

KMeans clustering on all 37 countries confirms the three groups without relying on hand-picked examples. Figure 4 shows each cluster's individual country lines (thin, semi-transparent) and bold cluster mean. The Alpine cluster is tightly grouped around a bimodal shape; the Coastal cluster is tight around a strong summer peak; the City-break cluster is the most internally varied, reflecting the range of moderate cases.

![][image4]

*Figure 4. Data-driven seasonality archetypes (KMeans, k=3). Each panel shows all member country profiles as thin lines and the cluster mean as a bold line. Coastal/Summer Peak (red), City Break/Year-Round (green), Alpine/Bimodal (purple).*

Ranking all countries by Dec–Mar share in Figure 5 makes Austria's position as a statistical outlier concrete. Austria sits at ~32%, almost the full flat-year share for that four-month window, and is more than two standard deviations above the European mean. Finland, Switzerland, and Norway follow. Croatia, Greece, and Montenegro sit below 10%.

![][image5]

*Figure 5. All 37 countries ranked by percentage of annual arrivals falling in Dec–Mar. The dashed line marks the flat-year expectation (33.3%). Austria is the clear outlier at the cold end; Croatia and Greece at the warm end.*

The climate scatter in Figure 6 tests whether these patterns follow from temperature. The winter panel shows a moderate negative correlation between capital-city winter temperature and winter share of arrivals (r = −0.33, p ≈ 0.04): colder-winter countries do tend to capture more winter arrivals. Austria sits well above the trend, Croatia well below it. The summer panel shows essentially no relationship (r = +0.11, p ≈ 0.5): summer-peaking tourism is near-universal regardless of how hot the country is.

![][image6]

*Figure 6. Left: winter temperature (Dec–Mar, capital city) vs winter share of arrivals — moderate negative correlation (r = −0.33, p ≈ 0.04). Right: summer temperature vs summer share — no significant relationship (r = +0.11, p ≈ 0.5). Notable countries labelled.*

A sensitivity check across five different window definitions (Oct–Dec, Nov–Jan, Dec–Feb, Dec–Mar, Jan–Mar) confirms the winter correlation is not specific to the Dec–Mar choice. Four of the five windows produce a negative r significant at p < 0.10, with Dec–Feb and Dec–Mar both clearing p < 0.05.

![][image7]

*Figure 7. Sensitivity of the winter temperature vs winter share correlation to window definition. The negative relationship holds across all five windows tested.*

### **Discussion**

European seasonality is better described by three archetypes than one curve. The groupings are consistent whether you use the heatmap, hand-picked examples, or unsupervised KMeans clustering: a Mediterranean summer-only pattern, a city-break moderate pattern, and an Alpine bimodal pattern.

Climate is a real but partial driver. Cold winter is apparently necessary for a substantial winter tourism season — there are no warm-winter countries with a high winter share — but it is not sufficient on its own. Austria's outlier position above the trend reflects ski infrastructure, rail connectivity, and an established winter-break market, not just temperature. Croatia's position below the trend reflects a product (Adriatic coast) that is aggressively summer-only despite a mild winter. Portugal sits near the European average in winter share despite a warm winter, because Lisbon and Porto run year-round city-break tourism independent of season. The findings suggest that infrastructure and destination type are at least as important as climate in determining seasonal shape.

The summer result is arguably more interesting: warmer summer temperatures do not predict a more summer-concentrated arrival pattern. The driver of summer peaks is institutional — the same June–August school holiday and paid-leave calendars operate across Europe regardless of latitude. This implies that policies targeting summer overcrowding (shoulder-season promotions, school-holiday staggering) would need to work against an entrenched cultural calendar, not just climate preferences.

Two limitations apply. First, capital-city temperature is a country-level proxy that understates coastal warmth for beach destinations and mountain cold for ski resort countries. A tourism-weighted destination temperature would be more accurate. Second, country-level aggregation masks intra-country heterogeneity: Austria's bimodal pattern is driven by a handful of alpine states, while Vienna's own curve would look much closer to Germany's.
