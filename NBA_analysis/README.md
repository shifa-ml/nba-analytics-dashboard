🏀 NBA Analytics Dashboard
Business-Driven Insights into Team & Player Performance (2003–Present)

An interactive analytics dashboard designed to support data-driven decision-making in professional basketball — from team efficiency and player impact to conference-level trends.

🔹 Primary Experience: Interactive Streamlit Dashboard (app.py)
🔹 Supplementary Views: Static HTML & Jupyter Notebook

# Judges are strongly encouraged to run the Streamlit app for full interactivity and insight depth.

## Problem Context (Business Lens)

Modern sports organizations rely heavily on data-driven insights to:

Optimize team strategies

Evaluate player efficiency beyond raw scoring

Understand long-term performance consistency

Compare competitive dynamics across conferences

This dashboard translates raw NBA statistics into actionable insights, enabling analysts, coaches, and decision-makers to explore what drives winning outcomes — not just what looks impressive on paper.

## Objective of This Dashboard

To build an interactive, insight-first NBA analytics platform that enables users to:

Compare teams and players across seasons

Identify efficient and consistent performers

Analyze Home vs Away impact

Evaluate Eastern vs Western Conference dynamics

Move from descriptive stats → analytical insights

## Insights Summary (What Judges Should Notice)

🔹 1. Efficiency Beats Volume

High-scoring teams and players are not always the most efficient.
This dashboard highlights cases where efficiency and win percentage diverge from raw points, supporting smarter evaluations.

🔹 2. Home Advantage Is Not Universal

While most teams perform better at home, the magnitude varies significantly.
Some teams show minimal home-away drop-off, indicating stronger adaptability.

🔹 3. Consistency Separates Contenders from Outliers

Teams with stable performance across games often outperform teams with higher peaks but lower consistency — a critical insight for long-term success.

🔹 4. Conference-Level Competitive Imbalance

The East vs West comparison reveals differences in:

Average scoring

Win percentages
This enables macro-level evaluation of league competitiveness over time.

🔹 5. Player Impact Is Multi-Dimensional

By combining:

Scoring

Efficiency

Games played

the dashboard avoids misleading “top scorer” narratives and surfaces true impact players.

## Core Features
1. Interactive Filters (Global)

Season

Conference (East / West / All)

Team

Player

All visuals and KPIs update dynamically.

2. KPI ( Key Performance Indicators)

Average Team Points

Average Player Efficiency

Number of Active Teams

Designed for quick situational awareness.

## Analytical Visualizations

1️⃣ Team Efficiency Comparison

Compare how effectively teams convert possessions into performance.

2️⃣ Season-Wise Scoring Trend

Track league-wide evolution in scoring patterns.

3️⃣ Home vs Away Performance Analysis

Evaluate location-based performance dependency.

4️⃣ Player Scoring vs Efficiency (Bubble Chart)

X-axis: Average Points

Y-axis: Efficiency

Bubble Size: Games Played

Supports scalable player comparison using a dynamic slider.

5️⃣ Team Consistency Analysis

Identifies teams with reliable, repeatable performance.

6️⃣ East vs West Conference Comparison

Side-by-side performance benchmarking at the conference level.

## Technology Stack

Python

Streamlit – Interactive analytics layer

Plotly – Dynamic, publication-quality visualizations

Pandas – Data cleaning, aggregation, and transformation

## Project Structure
NBA_Analytics_Dashboard/
│
├── app.py                 # Interactive Streamlit dashboard (recommended)
├── dashboard.ipynb        # Exploratory analysis & visuals
├── dashboard.html         # Exploratory analysis & visuals
├── requirements.txt
├── README.md
└── data/
    └── processed/
        ├── player_master.csv
        └── team_master.csv

## How to Run the Dashboard (Recommended)
pip install -r requirements.txt
streamlit run app.py


✔ Opens in browser
✔ Fully interactive
✔ Filter-driven insights

##Viewing Alternatives (Non-Interactive)

dashboard.html → Static visualization snapshot

dashboard.ipynb → Code + visuals (analysis reference)

⚠️ These formats do not reflect full interactivity.


