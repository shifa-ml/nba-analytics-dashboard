# 🏀 NBA Analytics Dashboard (2004–Present)

### *Interactive Business-Driven Insights into Team & Player Performance*

Built for the **Statistella IIT BHU Hackathon**, this dashboard translates raw NBA statistics into actionable insights. It enables analysts, coaches, and decision-makers to explore what drives winning outcomes—moving beyond "box score" stats to true performance metrics.

---

## 🚀 Experience the App
* **Primary Experience:** `app.py` (Interactive Streamlit Dashboard)
* **Supplementary Views:** `dashboard.html` (Static) & `dashboard.ipynb` (Analysis)

> **Note to Judges:** You are strongly encouraged to run the **Streamlit app** for full interactivity and insight depth.

---

## 📈 Problem Context (Business Lens)
Modern sports organizations rely heavily on data-driven insights to:
* **Optimize** team strategies.
* **Evaluate** player efficiency beyond raw scoring.
* **Understand** long-term performance consistency.
* **Compare** competitive dynamics across conferences.

### Objective
To build an insight-first platform that allows users to identify efficient performers, analyze Home vs. Away impacts, and evaluate Eastern vs. Western Conference dynamics across two decades of play.

---

## 💡 Key Insights (What to Notice)

| Insight | Description |
| :--- | :--- |
| **Efficiency Beats Volume** | High-scoring teams/players aren't always the most efficient. This dashboard surfaces where win percentage diverges from raw points. |
| **Home Advantage** | While common, the magnitude varies. The dashboard identifies teams with minimal "away drop-off," indicating high adaptability. |
| **Consistency vs. Peaks** | Stable performance across games often predicts long-term success better than high-variance "outlier" performances. |
| **Conference Imbalance** | Visualizes macro-level scoring and win-percentage differences between the East and West. |
| **Multi-Dimensional Impact** | Maps Scoring vs. Efficiency vs. Games Played to avoid misleading "top scorer" narratives. |

---

## 🛠 Core Features

### 1. Global Interactive Filters
Dynamically update all visuals and KPIs by:
* **Season** (2004–Present)
* **Conference** (East / West / All)
* **Team & Player** selection

### 2. Analytical Visualizations
* **Team Efficiency Comparison:** How effectively teams convert possessions into performance.
* **Season-Wise Scoring Trend:** Tracking the league-wide evolution of scoring patterns.
* **Home vs. Away Performance:** Evaluating location-based performance dependency.
* **Player Scoring vs. Efficiency (Bubble Chart):** * **X-axis:** Average Points | **Y-axis:** Efficiency | **Size:** Games Played.
* **Team Consistency Analysis:** Identifying teams with reliable, repeatable performance.
* **East vs. West Comparison:** Side-by-side performance benchmarking at the conference level.

---

## 💻 Technology Stack
* **Python**: Core logic and data processing
* **Streamlit**: Interactive web interface
* **Plotly**: Dynamic, publication-quality visualizations
* **Pandas**: Data cleaning and transformation

---

## 📁 Project Structure
```text
NBA_Analytics_Dashboard/
│
├── app.py                # Interactive Streamlit dashboard (Recommended)
├── dashboard.ipynb       # Exploratory analysis & visuals
├── dashboard.html        # Static visualization snapshot
├── requirements.txt      # Dependencies
├── README.md             # Documentation
└── data/
    └── processed/
        ├── player_master.csv
        └── team_master.csv
