# What Factors Influence Tourist Travel Patterns and Behaviour Across Europe?
*A Data Science in Practice Group Project*

This repository contains the notebooks used in a group data science project exploring the question:

> **What factors influence tourist travel patterns and behaviour across Europe?**

The project investigates European tourism from four angles: what drives demand (events, seasonality, social media), what impact tourism has on host countries (housing, pollution, GDP), what constrains traveller choices (cost, affordability), and what determines route-level value (price, ratings, transport mode).

---

# Project Overview

The goal of this project is to analyse **European tourism** from multiple complementary perspectives, across 37 countries and approximately 10 years of data (2016–2026). The analysis is split across four team members, each addressing a different dimension of the question.

### Will — Why tourists choose certain destinations…  

**RQ0 — Exploratory Data Analysis of the Main (Tourism Overview) Datasets**
An exploratory sweep of the monthly and yearly tourism overview datasets covering distributions, correlations, data quality, and seasonality patterns.

**RQ1 — Are tourists more likely to visit countries with lower accommodation, food, and flight costs?**
Does the cost of living in a country predict how many tourists it receives? Are high-cost countries disadvantaged, or do other factors dominate?

**RQ2 — Why do some high-cost countries, especially Iceland, attract exceptionally high tourism per capita?**
A case study unpacking the apparent paradox of Iceland — very expensive, yet among the highest in tourists per resident in Europe.

---

### Adam — When and where tourists travel… 

**RQ1 — How do major events influence regional travel volumes as well as transportation and accommodation prices?**
Do the Olympics, Rugby World Cup, Eurovision, or St. Patrick's Day produce measurable arrival spikes? How does event impact vary by country?

**RQ2 — How does seasonality influence travel demand across European countries?**
Is there one European seasonality pattern, or several? What role does climate play in shaping a country's seasonal tourism profile?

**RQ3 — Is there a measurable correlation between social media activity and short-term increases in regional tourism?**
Do Google Trends, Wikipedia page views, or Reddit engagement lead or correlate with tourist arrivals at the country–month level?

---

### Alex — What tourism leads to…  

**RQ1 — What is the effect of high tourist activity on housing costs and living expenses for locals in European countries?**
Does a country with more tourists tend to have higher rents and cost of living, even after accounting for overall wealth?

**RQ2 — What is the relationship between tourism intensity and pollution levels in European countries?**
Do tourism peaks correlate with higher pollution levels? Is the relationship consistent across countries and pollutant types?

**RQ3 — How does tourism contribute to national and regional GDP across Europe?**
Is there a within-country relationship between arrivals and economic output? Is the relationship bidirectional?

---

### Emma — How tourists choose to travel…  

**RQ0 — Exploratory Analysis of European Transport Routes Dataset**
An exploratory analysis of 18,730 routes covering flights, ferries, and trains — costs, distances, travel times, ratings, and carrier profiles.

**RQ1 — Which airline routes in Europe offer the best value based on ticket price and customer review ratings?**
Using a combined price-and-rating value score, which routes and carriers stand out? How does value differ by traveller type and seat class?

**RQ2 — What factors determine tourists selection between flights, ferries, and trains across European routes?**
How do distance, cost, geography (island vs mainland), and travel time interact to shape mode selection?

---

To answer these questions we combine and analyse data from several sources:

- **Eurostat** (country-level travel volume and HICP airfare price index)
- **Numbeo** (cost-of-living and pollution indices)
- **Inside Airbnb / Hotels-Europe** (accommodation listings and pricing)
- **Open-Meteo / ERA5** (weather and temperature data)
- **Google Trends, Wikipedia, Reddit** (online interest proxies)
- **World Bank** (GDP data)
- **Kaggle** (major events, world holidays, and airline customer reviews & prices)
- **OpenFlights / FerryRoutes / EDJNet** (airline, ferry, and train route data)

---

# Project Workflow

This project follows a typical **end-to-end data science pipeline**.
The notebooks are organised to reflect this workflow.

```
DATA COLLECTION
───────────────
1000_travel_volume          1100_airline_routes
1001_travel_departures      1101_airline_pricing
1002_travel_arrivals        1102_airline_merge
                            1104_airline_reviews
1106_airfare_price_index    1106_airfare_price_index
1110_ferry_routes
1120_train_routes

1200_airbnb_listings        1300_events
1201_hotel_listings         1301_online_interest

1400_cost_of_living         1500_pollution
1401_cost_of_living_metric  1600_holidays
1402_gdp                    1750_tourist_arrivals
        │                   1850_weather_data
        ▼

DATA INTEGRATION & CLEANING
─────────────
2000_clean_travel_volume    2106_clean_airfare_price_index
2200_clean_airbnb           2201_clean_hotels
2300_clean_events           2301_clean_online_interest
2400_clean_cost_of_living   2401_clean_cost_of_living_metrics
2402_clean_gdp              2500_clean_pollution
2850_weather_cleaning       2875_joining_weather
2925_clean_tourist_arrivals 2950_clean_tourism_nights
        │
        ▼ 
2998_joining_monthly  ──►  data/final/2998_main_monthly.csv   (4,273 rows × 30 cols) 
2999_joining_yearly   ──►  data/final/2999_main_yearly.csv    (370 rows × 41 cols)
        │
        ▼

SECONDARY INTEGRATION & CLEANING (ROUTES PIPELINE)
─────────────────────────────────────
3100_clean_airline_routes   3101_clean_airline_flight_pricing
3104_clean_airline_reviews  3110_clean_ferry_routes
3120_clean_train_routes     3200_clean_airbnb_listings
3201_clean_hotel_listings   3401_clean_cost_of_living_metrics
        │
        ▼
3600_merge_routes
3700_merge_costs_time
3800_merge_ratings_accommodation  ──►  data/final/3800_routes_final.csv  (18,730 rows)
        │
        ▼

DATA ANALYSIS
─────────────
Will                      Adam
will_RQ0  (EDA)           adam_RQ1  (Events)
will_RQ1  (Affordability) adam_RQ2  (Seasonality)
will_RQ2  (Iceland)       adam_RQ3  (Social media)

Alex                      Emma
alex_RQ1  (Housing costs) emma_RQ0  (Routes EDA)
alex_RQ2  (Pollution)     emma_RQ1  (Route value)
alex_RQ3  (GDP)           emma_RQ2  (Mode choice)
```

---

# Repository Structure

```
group-2-comp30780-project/
│
├── notebooks/
│
│   1000_data/
│   Data acquisition notebooks — one per source
│
│   2000_cleaning/
│   Per-source cleaning notebooks, plus the two joining notebooks
│   that produce the final monthly and yearly panels
│
│   3000_secondary_cleaning/
│   Route-specific cleaning and merging notebooks
│   that produce the final routes dataset
│
│   4000_analysis/
│   Analysis notebooks — one per research question per person
│
├── data/
│
│   raw/
│   Raw files downloaded or scraped by the 1000-series notebooks
│
│   prep/
│   Cleaned single-source datasets produced by the 2000- and 3000-series notebooks
│
│   final/
│   The three analysis-ready datasets used by all 4000-series notebooks
│
└── graphs/
    Figures produced during analysis, organised by person and research question
    graphs/adam/rq1/, graphs/adam/rq2/, graphs/adam/rq3/
    graphs/Will/RQ0/, graphs/Will/RQ1/, graphs/Will/RQ2/
    graphs/alex/rq1/, graphs/alex/rq2/, graphs/alex/rq3/
    graphs/Emma/RQ0/, graphs/Emma/RQ1/, graphs/Emma/RQ2/
```

The numbering scheme reflects the **order in which the notebooks were originally executed**.

---

# Data Pipeline

The project produces three final analysis-ready datasets stored in `data/final/`.

| Dataset | Rows | Cols | Description |
|---------|------|------|-------------|
| `2998_main_monthly.csv` | 4,273 | 30 | Monthly panel: 37 European countries × months. Key variables: Tourist Arrivals, Airfare Index, Pollution (5 metrics), Temperature, Event flags (8 types), Online interest (Wikipedia, Google Trends, Reddit), Accommodation costs |
| `2999_main_yearly.csv` | 370 | 41 | Yearly panel: same 37 countries × years. Adds GDP, Cost-of-living indices (6 types), Outbound Trips, and aggregated versions of all monthly variables |
| `3800_routes_final.csv` | 18,730 | 15 | Route-level dataset: flights, ferries, and trains across Europe. Key variables: Origin, Destination, Distance (km), Ticket Cost, Travel Time, Carrier, Transport Mode, Customer Rating, Seat Class, Traveller Type, Island flags |

All intermediate per-source datasets are stored in `data/prep/`. Each file name begins with the notebook number that produced it.

| Dataset | Produced by | Description |
|---------|-------------|-------------|
| `2000_travel_volume_clean.csv` | 2000 | Cleaned monthly tourism volume by country |
| `2106_airfare_price_index_clean.csv` | 2106 | Cleaned airfare price index time series |
| `2200_airbnb_clean.csv` | 2200 | Cleaned Airbnb listing and pricing data |
| `2201_hotels_clean.csv` | 2201 | Cleaned hotel listing and pricing data |
| `2300_events_clean.csv` | 2300 | Cleaned event calendar with country–month flags |
| `2301_online_interest_clean.csv` | 2301 | Cleaned Wikipedia, Google Trends, and Reddit data |
| `2400_cost_of_living_clean.csv` | 2400 | Cleaned Numbeo cost-of-living indices |
| `2401_cost_of_living_metrics_clean.csv` | 2401 | Cleaned granular cost metrics (rent, groceries, restaurants) |
| `2402_gdp_clean.csv` | 2402 | Cleaned GDP per country per year |
| `2500_pollution_clean.csv` | 2500 | Cleaned pollution metrics (NO2, PM2.5, PM10, O3, SO2) |
| `2850_weather_cleaning.csv` | 2850 | Cleaned ERA5 temperature data |
| `2925_tourist_arrivals_clean.csv` | 2925 | Cleaned long-form tourist arrivals series |
| `3100_clean_airline_routes.csv` | 3100 | Cleaned airline route data |
| `3101_clean_airline_flight_pricing.csv` | 3101 | Cleaned flight pricing per route |
| `3104_clean_airline_reviews.csv` | 3104 | Cleaned airline customer reviews |
| `3110_clean_ferry_routes.csv` | 3110 | Cleaned ferry route data |
| `3120_clean_train_routes.csv` | 3120 | Cleaned train route data |
| `3200_clean_airbnb_listings.csv` | 3200 | Cleaned per-city Airbnb listings |
| `3201_clean_hotel_listings.csv` | 3201 | Cleaned per-city hotel listings |
| `3600_merged_routes.csv` | 3600 | All transport modes merged on origin–destination |
| `3700_routes_with_costs.csv` | 3700 | Routes dataset enriched with accommodation costs |

---

# Data Not Included in This Repository

Five data files are missing from this copy of the project because they are over GitHub's 50 MB recommended file size (two are over its 100 MB hard limit). They were removed from the whole commit history, not only the latest commit. Every other dataset, including the three final datasets in `data/final/`, is included, so all 4000-series analysis notebooks run as-is.

| File | Size | Source | To recreate it, run |
|------|------|--------|---------------------|
| `data/raw/1121_train_station_delays.csv` | 412 MB | [Railway network dataset (Figshare)](https://figshare.com/articles/dataset/_b_A_Railway_Network_Dataset_Incorporating_Multi-Type_Train_Operation_Records_and_Train_Scheduling_b_/28891607/2?file=58118854) | `notebooks/1000_data/1121_train_station_delays.ipynb` |
| `data/raw/1200_airbnb_listings.csv` | 116 MB | [Inside Airbnb](https://insideairbnb.com/get-the-data/) | `notebooks/1000_data/1200_airbnb_listings.ipynb` |
| `data/raw/1750_tourist_arrivals.csv` | 53 MB | [Eurostat `tour_occ_arm`](https://ec.europa.eu/eurostat/databrowser/view/tour_occ_arm/default/table?lang=en) | `notebooks/1000_data/1750_tourist_arrivals.ipynb` |
| `data/prep/2925_tourist_arrivals.csv` | 57 MB | Built from `1750_tourist_arrivals.csv` | `notebooks/2000_cleaning/2925_clean_tourist_arrivals.ipynb` |
| `data/prep/3121_clean_train_station_delays.csv` | 74 MB | Built from `1121_train_station_delays.csv` | `notebooks/3000_secondary_cleaning/3121_clean_train_station_delays.ipynb` |

To re-run the full pipeline, run the three 1000-series notebooks above first to download the raw files. The notebooks that read the missing files are `2200_clean_airbnb`, `2925_clean_tourist_arrivals`, `3121_clean_train_station_delays`, `3200_clean_airbnb_listings` and `3800_merge_ratings_accommodation`.

---

# Stage 1 — Data Collection

### 1000_travel_volume.ipynb / 1001_monthly_travel_departures.ipynb / 1002_monthly_travel_arrivals.ipynb

Download and process **Eurostat tourism statistics** covering monthly tourist arrivals and departures by country. These notebooks form the backbone of the main monthly panel.

---

### 1100_airline_routes.ipynb / 1101_airline_flight_pricing.ipynb / 1102_airline_merge.ipynb / 1104_airline_reviews.ipynb

Collect the **airline route network** for Europe including:

- route origin and destination
- ticket pricing by carrier
- customer review scores

These notebooks feed the routes pipeline separately from the main panel.

---

### 1106_airfare_price_index.ipynb

Constructs a monthly **airfare price index** for each country, used as a cost signal in the main monthly panel.

---

### 1110_ferry_routes.ipynb / 1120_train_routes.ipynb

Collect **ferry and train route** data covering major European services. Used alongside the airline data to build the multi-modal routes dataset.

---

### 1200_airbnb_listings.ipynb / 1201_hotel_listings.ipynb

Collect **accommodation pricing** from Inside Airbnb and a hotel listings dataset. Used to produce per-country accommodation cost estimates.

---

### 1300_events.ipynb

Collects **event calendar flags** by country and month, covering:

- sporting events (Olympics, Rugby World Cup, UEFA championships)
- cultural events (festivals, Eurovision)
- national holidays and commemorations

---

### 1301_online_interest.ipynb

Collects **online interest proxies** including Google Trends search indices, Wikipedia page view counts for country tourism pages, and Reddit subscriber counts for country subreddits.

---

### 1400_cost_of_living.ipynb / 1401_cost_of_living_metric.ipynb / 1402_gdp.ipynb

Collect **economic variables** from Numbeo (cost-of-living, rent, groceries) and World Bank / Eurostat (GDP by country and year).

---

### 1500_pollution.ipynb

Collects **air quality metrics** including NO2, PM2.5, PM10, O3, and SO2 from Numbeo pollution rankings.

---

### 1750_tourist_arrivals.ipynb / 1850_weather_data.ipynb

Collect long-form **annual tourist arrivals** and monthly **temperature data** from ERA5 reanalysis, completing the variable set for the main panels.

---

# Stage 2 — Data Cleaning and Integration

The 2000-series notebooks clean each data source individually. Each produces one or more files in `data/prep/` whose names begin with the notebook number.

Key steps common across all cleaning notebooks:

- Standardise country names to a consistent 37-country European list
- Parse and align date formats to a common monthly index
- Remove duplicates, filter outliers, and handle missing values
- Document any data quality issues found

---

### 2998_joining_monthly.ipynb

Joins all cleaned monthly-level sources into a single panel dataset:

**`data/final/2998_main_monthly.csv`** (4,273 rows × 30 columns)

This is the primary dataset used by Will's RQ0, Adam's RQ1–RQ3, and Alex's RQ2.

---

### 2999_joining_yearly.ipynb

Joins all cleaned yearly-level sources into a single panel dataset:

**`data/final/2999_main_yearly.csv`** (370 rows × 41 columns)

This is the primary dataset used by Will's RQ1–RQ2, Alex's RQ1 and RQ3.

---

# Stage 3 — Secondary Cleaning & Route Building

The 3000-series notebooks clean the route-level datasets and build the final merged routes file used by Emma's analysis.

---

### 3600_merge_routes.ipynb

Merges the cleaned airline, ferry, and train route datasets on a common origin–destination key.

---

### 3700_merge_costs_time.ipynb

Enriches the merged routes with per-destination accommodation costs, enabling cost comparisons that span both transport and lodging.

---

### 3800_merge_ratings_accommodation.ipynb

Joins airline customer reviews onto the route dataset and produces the final:

**`data/final/3800_routes_final.csv`** (18,730 routes × 15 columns)

---

# Stage 4 — Data Analysis

The analysis notebooks are in `notebooks/4000_analysis/`. Each notebook answers one research question using one of the three final datasets.

---

## Will — Why tourists choose certain destinations…  

---

### will_RQ0.ipynb — Exploratory Data Analysis of the Main (Tourism Overview) Datasets

**Input:** `data/final/2998_main_monthly.csv`, `data/final/2999_main_yearly.csv`

This notebook provides a thorough exploratory sweep of the main panel before any hypothesis-driven analysis. It covers:

- Distribution of tourist arrivals across countries (right-skewed; France, Spain, Italy dominate)
- Global arrivals trend over time (COVID shock 2020, recovery 2022+)
- Average monthly seasonality (July–August peak, January trough)
- Correlation heatmaps between arrivals and economic, cost, and online variables
- Data quality audit (online interest columns ~90% null; event flags sparse)

Key diagnostics: arrival volumes are heavily right-skewed; cost-of-living shows weak cross-country correlation with arrivals; GDP and outbound trips are the strongest correlates (cross-country wealth effect).

---

### will_RQ1.ipynb — Are tourists more likely to visit countries with lower accommodation, food, and flight costs?

**Input:** `data/final/2999_main_yearly.csv`, `data/prep/will_RQ1_population.csv`

Investigates whether cost of living predicts tourist flows, with a focus on why **Iceland** (one of the most expensive countries in Europe) attracts an exceptionally high number of tourists per resident.

Key analyses:

- Per-capita arrivals ranking vs cost-of-living ranking across all 37 countries
- Comparison of Iceland, Croatia, and Luxembourg across cost, seasonality, events, online interest, and growth trajectory
- Log-log scatter of population vs arrivals to isolate the population-denominator effect

---

### will_RQ2.ipynb — Why do some high-cost countries, especially Iceland, attract exceptionally high tourism per capita?

**Input:** `data/final/2999_main_yearly.csv`, `data/final/2998_main_monthly.csv`, `data/prep/will_RQ1_population.csv`

Extends RQ1 to fully explain Iceland's anomalous per-capita position. Analyses growth trajectories (pre-COVID CAGR), online visibility, seasonal profile (year-round appeal), temperature, and event activity to isolate the true drivers.

---

## Adam — When and where tourists travel… 

---

### adam_RQ1.ipynb — How do major events influence regional travel volumes as well as transportation and accommodation prices?

**Input:** `data/final/2998_main_monthly.csv`

Tests whether identifiable major events (Olympics, Rugby World Cup, St. Patrick's Day, Eurovision) produce measurable arrival spikes above a country's expected baseline.

Key analyses:

- Z-score ranking of event-month arrivals relative to country–month expectations
- Country-level comparison of event vs non-event months
- Heatmap of event type × country for arrival uplift magnitude

---

### adam_RQ2.ipynb — How does seasonality influence travel demand across European countries?

**Input:** `data/final/2998_main_monthly.csv`

Tests whether there is a single European seasonal pattern or multiple distinct archetypes. Uses k-means clustering on 37 countries' monthly arrival distributions.

Key analyses:

- Pooled monthly arrivals baseline (July–August peak, January trough)
- 37-country heatmap sorted by winter-share (Dec–Mar arrivals as fraction of annual)
- K-means clustering (k=3): Mediterranean summer-only, city-break moderate, Alpine/winter-supported
- Scatter of mean winter temperature vs winter-share (r = −0.33, p = 0.04)
- Robustness check across five alternative winter window definitions

---

### adam_RQ3.ipynb — Is there a measurable correlation between social media activity and short-term increases in regional tourism?

**Input:** `data/final/2998_main_monthly.csv`

Tests whether Google Trends search interest, Wikipedia page views, or Reddit engagement provide a measurable short-term signal ahead of tourist arrivals, after controlling for seasonality.

Key analyses:

- Pooled level correlations (log-log): Wikipedia r = +0.61, Google Trends r ≈ 0
- Cross-correlation function across lags −6 to +6: Google Trends peaks at lag −1 (r ≈ +0.35)
- De-seasonalised anomaly correlations: Trends r = +0.12 (p = 0.01), Wikipedia r = −0.02 (p = 0.66)
- Per-country leading-indicator test: Trends lag −1 outperforms same-month in 23 of 36 countries
- Cross-sectional Reddit analysis: subreddit size vs annual arrivals (log-log r ≈ +0.7)

---

## Alex — What tourism leads to… 

---

### alex_RQ1.ipynb — What is the effect of high tourist activity on housing costs and living expenses for locals in European countries?

**Input:** `data/final/2999_main_yearly.csv`

Tests whether high tourist activity is associated with higher housing and living costs for residents, using pooled cross-country analysis, country fixed effects, and a COVID natural experiment.

Key analyses:

- Pooled cross-country scatter: arrivals vs Rent Index, Cost Index, Groceries, Restaurants (positive but confounded by wealth)
- Country fixed-effects regression: removes wealth confound; within-country coefficient is near zero (coef = −1.65e-08, p = 0.391 for Rent)
- Lagged growth regression: lag-1 tourism growth predicts a small negative cost change (coef = −0.047, p = 0.011)
- COVID experiment: high-tourism countries did not show larger cost drops in 2020

---

### alex_RQ2.ipynb — What is the relationship between tourism intensity and pollution levels in European countries?

**Input:** `data/final/2998_main_monthly.csv`

Tests whether tourism peaks coincide with pollution peaks using within-country time series, seasonal decomposition, and a COVID natural experiment.

Key analyses:

- Normalised time-series overlays: Pollution Index vs Arrivals for 16 countries (4×4 grid)
- Bidirectional regression scatter (tourism → pollution and pollution → tourism, same-month and lagged)
- Percentage-change correlation heatmap across 16 countries
- Seasonal decomposition: pollution by season (Winter, Spring, Summer, Autumn)
- Per-pollutant breakdown: traffic-related (NO2, PM2.5, PM10) vs non-traffic (O3, SO2)

---

### alex_RQ3.ipynb — How does tourism contribute to national and regional GDP across Europe?

**Input:** `data/final/2999_main_yearly.csv`

Tests the within-country relationship between tourist arrivals and GDP using progressively controlled regression models.

Key analyses:

- Basic OLS: arrivals and GDP (r² = 0.73, cross-country wealth confounded)
- Country fixed effects: removes between-country differences (coef = 0.18 SD, r² = 0.97)
- Country + year fixed effects: removes global macro shocks (coef = 0.15 SD, r² = 0.997, p < 0.001)
- Bidirectional test: GDP → Tourism estimated with same model sequence
- COVID vulnerability scatter: 2019 tourism intensity vs 2019→2020 GDP change

---

## Emma — How tourists choose to travel…  

---

### emma_RQ0.ipynb — Exploratory Analysis of European Transport Routes Dataset

**Input:** `data/final/3800_routes_final.csv`

Provides a thorough exploratory analysis of the 18,730-route dataset before hypothesis-driven analysis. It covers:

- Correlation heatmap of all numeric variables
- Distribution plots for cost, distance, and travel time (all right-skewed)
- Cost and time by transport mode (Airplane, Ferry, Train)
- Hotel and Airbnb prices vs destination cost-of-living
- Rating vs cost (binned) and rating vs distance (binned)

Key summary statistics: dataset dominated by flights (17,963 of 18,730 routes); most routes are short-haul under 1,500 km; top carriers are Ryanair, easyJet, Lufthansa, Iberia, Norwegian; busiest routes connect London to Mediterranean beach destinations.

---

### emma_RQ1.ipynb — Which airline routes in Europe offer the best value based on ticket price and customer review ratings?

**Input:** `data/final/3800_routes_final.csv`

Constructs a **value score** for airline routes by z-score standardising ticket price and customer rating and computing:

`value_score = z_rating − z_cost`

Key analyses:

- 2×2 matrix of High/Low cost × High/Low rating with mean value scores per quadrant
- Top 10 and bottom 10 routes by value, cost, and rating
- Value scores segmented by seat class (Economy vs Business)
- Value scores segmented by traveller type (Solo, Couple, Family, Business)
- Statistical validation: t-test comparing high-value vs low-value route ratings (t = 28.7, p ≈ 0)

---

### emma_RQ2.ipynb — What factors determine tourists selection between flights, ferries, and trains across European routes?

**Input:** `data/final/3800_routes_final.csv`

Tests what structural factors predict whether a route is served by plane, ferry, or train.

Key analyses:

- Scatter of cost vs time, and distance vs time, coloured by transport mode
- Distance distribution by mode (jittered scatter)
- Island vs mainland route breakdown per mode
- Z-score comparison across modes for distance, time, and cost

---

# Key Findings

### 1. European seasonality is not uniform — there are three distinct archetypes

K-means clustering on monthly arrival distributions identifies three country types: Mediterranean summer-only (Croatia, Greece, Cyprus), moderate city-break (Germany, Netherlands, UK), and Alpine/winter-supported (Austria, Finland, Switzerland). Austria stands furthest from pure summer seasonality, with ~32% of arrivals in December–March. Climate is a partial driver (r = −0.33 between winter temperature and winter share, p = 0.04), but infrastructure and proximity to source markets matter equally.

---

### 2. Google Trends is a genuine leading indicator; Wikipedia is not

After de-seasonalisation, Google Trends search interest leads tourist arrivals by approximately one month (anomaly r ≈ +0.12, p = 0.01; lag −1 cross-correlation r ≈ +0.35). This is consistent with a booking-to-travel lead time. Wikipedia country-page traffic is dominated by news and current-affairs cycles and shows no tourism signal (de-seasonalised r ≈ −0.02, p = 0.66).

---

### 3. Tourism's GDP relationship survives all statistical controls

A basic OLS regression of arrivals on GDP shows r² = 0.73, but this is largely a cross-country wealth confound. After country fixed effects and country-plus-year fixed effects, the within-country coefficient remains significant (p < 0.001, r² = 0.997). The relationship is bidirectional: GDP also predicts arrivals with similar strength, suggesting a mutually reinforcing dynamic. The COVID natural experiment confirms materiality — tourism-intensive economies experienced larger GDP contractions in 2020.

---

### 4. Tourism does not obviously drive up national housing costs

Pooled cross-country regressions show a positive correlation between arrivals and rent indices, but this is driven by the wealth confound (rich countries attract more tourists and have higher rents). Within-country fixed effects find no significant effect of tourism on housing or living costs. A lagged growth regression finds a small negative effect (higher tourism growth precedes slightly lower cost growth), possibly reflecting supply-side investment. Notably, high-tourism countries did not see larger cost drops during COVID, further undermining the causal claim at national scale.

---

### 5. Iceland's per-capita tourism is an artefact of a small population — not exceptional pull

With 386,000 residents, Iceland registers 15.6 tourists per resident, placing it top in Europe on that metric. After controlling for population size, Iceland sits on the normal trend line. Its high absolute growth (pre-COVID) reflects a unique experiential niche (Northern Lights, midnight sun, adventure tourism) with no close substitutes, not an unusual response to cost or event activity.

---

### 6. Route value is real and measurable — but varies sharply by traveller profile

After z-score standardisation, the best-value routes are short-haul budget flights with above-average ratings (Aer Lingus, Vueling, easyJet). The worst-value routes are high-cost or persistently low-rated. Traveller type strongly segments findings: solo and couple travellers prioritise price; family travellers favour leisure destinations with mid-tier carriers; business travellers use hub-to-hub full-service connections.

---

### 7. Transport mode is determined by distance and geography, not cost alone

Distance is the primary predictor of mode: aircraft dominate long routes (mean 1,247 km, 2.2 hr), ferries serve short coastal crossings (mean 336 km, 11.7 hr), and trains occupy a middle ground (mean 1,081 km, 11.3 hr) with high variance from multi-modal outliers. Island geography constrains choice dramatically — island routes are overwhelmingly served by aircraft or ferry.

---

# Limitations

Several important limitations should be considered when interpreting the results:

- **National aggregation hides local effects.** Housing cost and pollution analyses use country-level data. Well-documented local overtourism effects in cities like Venice, Barcelona, and Lisbon occur at a sub-national scale not visible in this dataset.
- **Online interest data is sparse.** Google Trends, Wikipedia, and Reddit variables have approximately 90% null coverage in the monthly panel. Findings from RQ3 apply only to the subset of country–months with coverage, which may not be representative.
- **Event flags are incomplete.** The events dataset covers major identifiable events but misses many mid-tier festivals and regional events. This likely underestimates event-driven effects.
- **Cross-sectional vs longitudinal.** Reddit subscriber counts are a snapshot (cross-sectional), so RQ3's Reddit findings cannot test whether social media activity leads or lags tourism flows.
- **Routes dataset has sparse ratings.** Only ~10% of routes in the routes dataset have customer ratings. Emma's value analysis applies only to this rated subset, which skews towards higher-traffic, higher-visibility routes.
- **COVID distortion.** The period 2020–2021 is an extreme outlier in all time-series analyses. Notebooks handling seasonality and social media exclude these years where noted; GDP and housing cost analyses include them and treat COVID as a natural experiment.
- **Pollution causality.** The pollution analysis finds no consistent pan-European signal linking tourism to pollution levels, but this does not rule out local, transport-specific, or summer-specific effects that may be diluted in national aggregates.

---

# How to Read This Project

Read the notebooks **in numerical order** for the intended end-to-end experience.

Suggested approach by stage:

1. Start with **data collection** (`notebooks/1000_data/`) to understand what raw sources are used and their limitations
2. Skim the **cleaning notebooks** (`notebooks/2000_cleaning/`) to understand what transformations were applied
3. Read the **secondary cleaning** (`notebooks/3000_secondary_cleaning/`) for the routes pipeline
4. Work through the **analysis notebooks** (`notebooks/4000_analysis/`) — start with `will_RQ0` and `emma_RQ0` for the dataset overviews before reading hypothesis-driven notebooks

Within the analysis stage, the four strands are independent and can be read in any order. Cross-references between team members are noted where relevant (e.g., Adam's seasonality clusters are referenced in Will's Iceland analysis; Alex's GDP regression complements Adam's event uplift findings).

---

# What This Project Demonstrates

This project illustrates several realities of real-world data science:

- **Most effort is spent collecting and cleaning data.** Of the 65 notebooks in this repository, roughly 50 are dedicated to collection, cleaning, and joining. The 12 analysis notebooks are the visible output of a much larger pipeline.
- **Data rarely comes in a single ready-to-use form.** The main monthly panel combines more than a dozen separate sources, each with different granularity, coverage, and quality issues.
- **Correlation at one level of aggregation does not imply the same at another.** Tourism correlates with GDP nationally. Tourism does not obviously drive up rents nationally. Both findings are correct — they operate at different scales and timescales.
- **Natural experiments are powerful.** COVID-19 provides an exogenous shock that allows quasi-causal claims about GDP dependence and housing cost pass-through that observational time series alone cannot support.
- **Negative results are informative.** Wikipedia page traffic does not predict arrivals. National housing costs do not respond to tourism. Pollution does not peak in summer across Europe. These are genuine findings, not failures of analysis.

---

# Data Sources

| Source | Data |
|--------|------|
| Eurostat | Country-level travel volume and HICP airfare price index |
| Numbeo | Cost-of-living and pollution indices |
| Inside Airbnb / Hotels-Europe | Accommodation listings and pricing |
| Open-Meteo / ERA5 | Monthly weather an temperature data |
| World Bank | GDP by country and year |
| Google Trends | Search interest time series |
| Wikipedia | Page view counts for country tourism pages |
| Reddit | Subreddit subscriber counts |
| OpenFlights | Airport and route network data |
| EDJNet | Train route data |
| FerryRoutes | Ferry route data |
| Kaggle | Major events, world holidays, and airline customer reviews & prices |
