# Smart Meter Customer Segmentation & Demand Side Management

End-to-end data analytics project clustering household electricity consumption patterns to design targeted Demand Side Management (DSM) campaigns and TOU tariff recommendations.

## Dashboard Preview
![Dashboard Preview](dashboard_preview.png)

## Tech Stack & Workflow
1. **Data Cleaning (Python / Pandas):** Processed raw half-hourly smart meter readings (`block_0` from Smart Meters in London dataset), handling null values and standardizing timestamps.
2. **Feature Engineering (PostgreSQL):** Aggregated 550.96K kWh across 50 households into behavioral metrics:
   - `peak_to_offpeak_ratio` (09:00–21:59 vs. Off-Peak hours)
   - `midnight_share` (00:00–05:59 consumption ratio)
   - `weekend_surge_ratio` (Weekend vs. Weekday average usage)
3. **Customer Segmentation (Python / Scikit-learn):** Standardized features and applied **K-Means Clustering** to segment households into 4 distinct behavioral profiles:
   - **Daytime Peak Users (26 households):** High daytime consumption — recommended Solar Rooftop subsidies & afternoon cooling campaigns.
   - **Low & Steady (18 households):** Consistent low usage — recommended Energy Saver loyalty rewards.
   - **Weekend Spikers (4 households):** Sharp weekend surges — recommended automated mobile usage alerts.
   - **Heavy Consumers (2 households):** High overall load — recommended flat-rate packages & energy audits.
4. **Business Intelligence (Power BI):** Built an interactive dashboard visualizing cluster distributions and actionable campaign recommendations.
