# What factors influence tourist travel patterns and behavior across Europe?

**Module:** COMP 30780 — Data Science in Practice
**Institution:** University College Dublin
**Lecturer:** Barry Smyth
**Semester:** January 2026
**Group:** 2

---

## Team Members

| Person | Name | Research Focus |
|--------|------|----------------|
| Person 1 | Will | Budget constraints, travel costs, and destination affordability |
| Person 2 | Adam | Major events, social media, and seasonality |
| Person 3 | Alex | Tourism impacts on local communities and economies |
| Person 4 | Emma | Mode of transport choice (flights, ferries, trains) |

---

## Research Questions

### Will (Person 1) — Budget & Affordability
**"How do budget constraints, travel costs, and country affordability influence tourists' destination choices and travel distances in Europe?"**

- **RQ1:** Using only planes, what is the maximum distance a traveler can cover in Europe given a fixed budget and travel time?
  - Can be computed for different starting points (cities or countries).
- **RQ2:** Are tourists more likely to visit countries with lower accommodation, food, and flight costs?
  - Sub-question: Is there a correlation between the average price of a pint and the proportion of tourists visiting a country?

**Key columns:** Avg_Flight_Cost, Avg_Train_Cost, Avg_Ferry_Cost, Avg_Accommodation_Cost, Avg_Food_Cost, pint_price

---

### Adam (Person 2) — Events, Social Media & Seasonality
**"How do major events, social media activity, and seasonal weather affect travel demand, destination choice, and transport pricing across European countries?"**

- **RQ1:** How do major events (e.g., the World Cup, St. Patrick's Day) influence regional travel volumes as well as transportation and accommodation prices?
- **RQ2:** How does seasonality influence travel demand and pricing patterns across European countries?
- **RQ3:** Is there a measurable correlation between social media activity and short-term increases in regional tourism?

**Key columns:** Tourist_Arrivals, Event, Event_Impact_Index, Google_Trends_Interest, Reddit_Posts, Wikipedia_Views, Avg_Temperature_C, Avg_Flight_Cost, Avg_Transport_Cost, Avg_Accommodation_Cost, Avg_Taxi_Bus_Cost

---

### Alex (Person 3) — Local & Economic Impacts
**"How does tourism intensity affect local communities and economies, including housing costs, pollution, and GDP, across European destinations?"**

- **RQ1:** What is the effect of high tourist activity on housing costs and living expenses for locals in European countries? *(Collaboration with Adam — Person 2)*
- **RQ2:** What is the relationship between tourism intensity and environmental impact, such as pollution levels, in European countries?
- **RQ3:** How does tourism contribute to national and regional GDP across Europe?

**Key columns:** Housing_Cost_Index, Cost_of_Living_Index, GDP_Tourism_Percent, GDP, Tourist_Arrivals, Pollution_Index, Population_Trend

---

### Emma (Person 4) — Mode of Transport Choice
**"How do price, service quality, and route characteristics influence tourists' choice between flights, ferries, and trains across Europe?"**

- **RQ1:** How do airline ticket prices and customer review ratings jointly influence tourists' choice of destinations and flights in Europe? *(Collaboration with Will — Person 1)*
- **RQ2:** What factors determine tourists' selection between flights, ferries, and trains across European routes? (cost, duration, convenience, traveler demographics, scenic vs non-scenic routes, delays, and when each mode is most appropriate)

**Key columns:** mode_of_transport, avg_cost, travel_time_hours, customer_rating, distance_km, avg_departure_delay_min, avg_arrival_delay_min, scenic

---

## Collaboration Notes

| Collaboration | Topic |
|---------------|-------|
| Alex (RQ1) ↔ Adam | Effect of high tourist activity on housing/living costs — overlaps with Adam's event-driven demand analysis |
| Emma (RQ1) ↔ Will | Airline ticket prices and review ratings jointly influencing destination choice |

---

## Datasets

### Main Dataset
**Composite primary key:** (Country, City, Date)
**Granularity:** Top 3 cities per European country, monthly
**Time range:** 2020 (COVID era) through 2026

| Column | Description |
|--------|-------------|
| Country | European country |
| City | City within the country |
| Date | Month/year of observation |
| Avg_Flight_Cost | Average flight cost to/from city |
| Avg_Accommodation_Cost | Average accommodation cost (hotel/BnB/Airbnb) |
| Avg_Food_Cost | Average food/meal cost |
| Tourist_Arrivals | Number of tourist arrivals |
| Avg_Stay_Days | Average length of tourist stay (days) |
| Event | Name of major event (if any) |
| Event_Impact_Index | Quantified impact score of the event |
| Avg_Temperature_C | Median temperature in Celsius |
| Transport_Mode | Primary transport mode |
| Avg_Transport_Cost | Average transport cost |
| Housing_Cost_Index | Local housing cost index |
| Pollution_Index | Environmental pollution index |
| GDP_Tourism_Percent | Tourism as a percentage of national GDP |
| GDP | National GDP (billions) |
| Google_Trends_Interest | Google Trends interest score |
| Reddit_Posts | Number of Reddit posts mentioning the location |
| Wikipedia_Views | Wikipedia page views for the destination |

**Sample file:** `data/Copy_of_Group_2__Sample_Dataset__Idea.csv`

---

### Secondary Dataset
**Granularity:** Route-level data between European cities

| Column | Description |
|--------|-------------|
| origin_city | Departure city |
| destination_city | Arrival city |
| distance_km | Route distance in kilometres |
| avg_cost | Average ticket cost |
| travel_time_hours | Average travel time |
| mode_of_transport | Flight / Ferry / Train |
| budget | Traveler budget category |
| within_budget | Boolean — route within budget |
| transportation_company | Carrier/operator name |
| customer_rating | Average customer review rating |
| baggage_included | Boolean — baggage included in price |
| pint_price | Average pint price at destination |
| avg_departure_delay_min | Average departure delay (minutes) |
| avg_arrival_delay_min | Average arrival delay (minutes) |

---

## Data Sources

| Source | URL |
|--------|-----|
| Numbeo — Cost of Living | https://www.numbeo.com/cost-of-living/ |
| Numbeo — Pollution Rankings | https://www.numbeo.com/pollution/rankings_by_country.jsp?region=150 |
| Kaggle — Big Mac Index | https://www.kaggle.com/datasets/mrmorj/big-mac-index-data |
| Kaggle — European Flights Dataset | https://www.kaggle.com/datasets/umerhaddii/european-flights-dataset |
| Kaggle — Eurovision Song Contest | https://www.kaggle.com/datasets/evangower/eurovision-song-contest |
| Kaggle — World Holidays | https://www.kaggle.com/datasets/dhavalrupapara/world-countries-holidays-dataset-2023 |
| Eurocontrol — Aviation Data | https://www.eurocontrol.int/dashboard/aviation-data-research |
| Eurocontrol — Our Data | https://www.eurocontrol.int/our-data |
| ANS Performance — Delays & Traffic | https://ansperformance.eu/capacity/tot_dly/ |
| ANS Performance — CSV Data | https://ansperformance.eu/csv/ |
| Eurostat — Trips by Country/Age | https://ec.europa.eu/eurostat/databrowser/view/tour_dem_ttage/default/table?lang=en |
| Eurostat — Air Transport Monthly | https://ec.europa.eu/eurostat/databrowser/view/ttr00016/default/table?lang=en |
| Hotels-Europe (Gabors Data Analysis) | https://gabors-data-analysis.com/datasets/hotels-europe/ |
| Hotels-Europe Data Repository | https://osf.io/r6uqb/overview |
| Inside Airbnb | https://insideairbnb.com/get-the-data/ |
| OpenFlights (airports, routes) | https://openflights.org/data |
| Nager.at — Public Holidays API | https://date.nager.at/ |
| HuggingFace — Global Festivals Wiki | https://huggingface.co/datasets/ciol-research/global-festivals-wiki/viewer/default/train |
| Europa.eu Data Portal | https://data.europa.eu/data/datasets/gpvnummrbchhslovh9cuda?locale=en |
| Swiss Transport API | https://transport.opendata.ch/ |

---

## Repository Structure

```
/
├── README.md                                        # This file
├── requirements.txt                                 # Python dependencies
├── .gitignore
├── data/
│   ├── Copy_of_Group_2__Sample_Dataset__Idea.csv   # Sample dataset template
│   └── prep/                                        # Intermediate processed CSVs (git-tracked, contents ignored)
├── notebooks/
│   ├── 1000_data/                                   # Data collection notebooks
│   │   ├── 1000_data_source_1.ipynb
│   │   └── 1200_data_source_2.ipynb
│   ├── 2000_cleaning/                               # Data cleaning & integration
│   │   ├── 2100_combine_datasets.ipynb
│   │   ├── 2200_clean_dataset.ipynb
│   │   └── 2300_feature_engineering.ipynb
│   ├── 3000_analysis/                               # Analysis notebooks (placeholder names)
│   │   ├── 3100_RQ1a_placeholder.ipynb
│   │   ├── 3110_RQ1b_placeholder.ipynb
│   │   ├── 3200_RQ2a_placeholder.ipynb
│   │   ├── 3210_RQ2b_placeholder.ipynb
│   │   └── 3300_RQ3a_placeholder.ipynb
│   ├── Research_Question_1_Adam.ipynb               # Events & travel demand
│   ├── Research_Question_2_Adam.ipynb               # Seasonality
│   ├── Research_Question_3_Adam.ipynb               # Social media & tourism
│   ├── Research_Question_1_Emma.ipynb               # Airline prices & ratings
│   ├── Research_Question_2_Emma.ipynb               # Mode of transport choice
│   ├── Research_Question_1_Alex.ipynb               # Tourism & housing costs
│   ├── Research_Question_2_Alex.ipynb               # Tourism & pollution
│   ├── Research_Question_3_Alex.ipynb               # Tourism & GDP
│   ├── Research_Question_1_Will.ipynb               # Max distance on a budget
│   └── Research_Question_2_Will.ipynb               # Affordability & destination choice
└── docs/                                            # Reference materials
```

**Numbering convention for pipeline notebooks:**
- `1000s` — data collection
- `2000s` — cleaning & integration
- `3000s` — analysis (tens digit = sub-question: 3100 = RQ1a, 3110 = RQ1b, 3200 = RQ2a, …)

---

## Timeline & Milestones

| Date | Milestone |
|------|-----------|
| Weeks 1–4 (by Mar 27, 2026) | Project planning & dataset collection (bootcamp week Mar 23–27) |
| **Apr 2, 2026** | **Proposal Presentation** |
| Apr 10, 2026 | RQ1 status update |
| Apr 13–17, 2026 | RQ2 status update |
| Apr 20–24, 2026 | RQ3 status update |
| Apr 27, 2026 | Final Technical Week begins |
| **May 8, 2026** | **Final Presentation** |
| **May 15, 2026** | **Report Due** |

---

## Assessment

| Component | Weight |
|-----------|--------|
| Conduct & contribution (in-class / demonstrator meetings) | 10% |
| Project Proposal presentation | 20% |
| Project code | 25% |
| Final report | 25% |
| Final presentation | 20% |

---

## Setup & Running

```bash
# 1. Clone the repository
git clone <repo-url>
cd group-2-comp30780-project

# 2. Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch Jupyter
jupyter notebook
# or
jupyter lab
```

Notebooks are in `notebooks/`. Data files are in `data/`. Intermediate processed files are saved to `data/prep/` by the pipeline notebooks.
