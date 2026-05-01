## RQ2 — How Does Seasonality Influence Travel Demand Across European Countries?

RQ1 established that European tourism peaks in July-August and troughs in January, with mean arrivals roughly tripling across that range. But that was an average over 37 countries. This RQ asks whether that single curve is actually the right description, or whether different countries follow different seasonal patterns, and if so, what drives the differences.

### Datasets

The same main monthly dataset from RQ1 is used here, covering 37 European countries from 2017 to 2024. COVID years (2020-2021) are excluded because lockdown timing distorted monthly shares in ways that reflect policy, not seasonality. Temperature data comes from the Open-Meteo historical weather archive (ERA5 reanalysis), measured at each country's capital city and merged into the monthly panel.

### Approach

To compare countries that differ wildly in absolute tourist volume, each country's monthly arrivals are normalised to a share of its annual total. Each country's 12 monthly shares sum to 100%, so a country with perfectly flat tourism would show 8.3% every month. This makes the shape of seasonality comparable across countries regardless of size. The pooled European average, with arrivals peaking at ~4.0 million in August and troughing at ~1.4 million in January (a ratio of about 2.8x), serves as the starting point but turns out to hide a lot of variation.

### Results

Figure 1 shows every country's monthly arrival share as a heatmap, sorted by winter share (Dec-Mar). Three distinct bands are visible. At the top, Mediterranean countries like Croatia, Greece, and Montenegro show a single intense summer stripe, with Croatia putting roughly a quarter of its annual arrivals into August alone and almost nothing in winter. In the middle, city-break countries like Germany, France, and the UK show a broader summer hump with meaningful shoulder seasons. At the bottom, Alpine and winter-supported countries like Austria, Finland, and Switzerland show winter months almost as busy as summer, creating a bimodal pattern.

*[Figure X. Monthly share of annual arrivals by country, sorted by winter share. Three bands emerge: Mediterranean summer-only (top), city-break moderate (middle), and Alpine/winter-supported (bottom).]*

To check whether these three bands hold up beyond eyeballing, I ran a KMeans clustering (k=3) on each country's 12-dimensional vector of monthly arrival shares. KMeans assigns each country to a cluster by minimising the distance between its monthly profile and the cluster centroid. Figure 2 shows the result. The algorithm finds three groups that match the heatmap bands closely: a 14-country coastal/summer peak cluster, a 4-country extreme Mediterranean cluster (Albania, Croatia, Greece, Montenegro), and a 19-country Alpine/bimodal cluster. Each panel shows all member countries as thin lines with the bold cluster mean overlaid.

*[Figure X. KMeans (k=3) seasonality archetypes. Each panel shows member countries (thin lines) and the cluster mean (bold). The three clusters correspond to the bands visible in the heatmap.]*

The heatmap already hints at what separates these groups: countries at the top are warm in winter, countries at the bottom are cold. Figure 3 tests this directly. The left panel plots each country's mean winter temperature (capital city, Dec-Mar) against its winter share of arrivals. The correlation is negative and significant (Pearson r = -0.33, p = 0.04), meaning colder-winter countries do capture more winter arrivals. Austria sits well above the trend as the extreme Alpine outlier, while Croatia sits far below it, with a mild winter but almost no winter tourism because its product is entirely coastal. The right panel asks the same question for summer: does hotter weather predict a higher summer share? The answer is no (r = +0.11, p = 0.51). Even cool-summer countries like Norway put ~40-45% of their arrivals into June-August. Summer tourism across Europe is driven by institutional factors like school holidays and paid leave calendars, not by temperature.

*[Figure X. Left: winter temperature vs winter share (r = -0.33, p = 0.04). Right: summer temperature vs summer share (r = +0.11, p = 0.51). Climate predicts winter seasonality but not summer.]*

### Discussion

There isn't one European seasonality, there are three. The Mediterranean, city-break, and Alpine patterns each describe a genuinely different relationship between the time of year and travel demand. Cold winters are necessary for a major winter tourism season, but not sufficient on their own. Finland and Norway are cold but only reach moderate winter shares, likely because they lack the ski infrastructure and proximity to the European population centre that Austria has. Summer concentration, on the other hand, appears to be a cultural and institutional feature rather than a climatic one.

The main limitation is that capital-city temperature is a rough proxy. For countries where tourism concentrates on coasts or in mountain regions far from the capital, the temperature measure understates the variation tourists actually experience. A destination-weighted temperature would be more accurate but harder to construct. Country-level aggregation also hides within-country variation: Austria's bimodal pattern is really a Tyrol and Salzburg story, while Vienna on its own would look closer to Germany.