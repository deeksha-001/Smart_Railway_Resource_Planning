# 🚆 Smart Railway Resource Planning System

## Overview

Railway systems handle multiple trains, platforms, and schedules every day. Manual planning often leads to inefficient resource allocation and overcrowding.

This project builds a **Smart Railway Resource Planning System** that uses historical railway data and machine learning to help planners make **data-driven decisions**.

The system predicts passenger demand and recommends better allocation of railway resources such as **coaches and trains**.

---

## Problem Statement

Design and develop a system that:

* Predicts passenger demand
* Assists in better train and coach allocation
* Improves platform usage
* Supports data-driven scheduling decisions

The goal is to help railways:

* Reduce overcrowding
* Improve passenger experience
* Maximize resource utilization
* Support proactive planning during peak travel periods

---

## Features

### 📊 Passenger Demand Analysis

Visualizes passenger demand across routes and time periods.

### 🔮 Passenger Demand Prediction

Uses a **Random Forest Regression model** to predict passenger demand based on:

* Route
* Hour of travel
* Weekend indicator
* Holiday indicator
* Train capacity

### 🚆 Resource Recommendation

Provides intelligent recommendations for railway planners:

* Suggest additional coaches when demand exceeds capacity
* Identify peak travel periods

### 🛤 Platform Usage Analysis

Analyzes platform utilization to detect congestion and improve scheduling.

---

## Tech Stack

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Plotly

---

## Project Structure

```
smart-railway-resource-planner
│
├── app.py
├── requirements.txt
├── README.md
│
├── data
│   └── railway_dataset_optimized_5000.csv
│
├── models
│   └── demand_model.pkl
│
└── notebooks
    └── railway_analysis.ipynb
```

---

## How to Run the Project

### 1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/smart-railway-resource-planner.git
cd smart-railway-resource-planner
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the Streamlit app

```
streamlit run app.py
```

The application will open in your browser.

---

## Example Workflow

1. Select route and travel time
2. Enter train capacity
3. System predicts passenger demand
4. Dashboard recommends additional coaches if needed

---

## Future Improvements

* Real-time railway data integration
* Advanced demand forecasting models
* Automated train scheduling recommendations
* Multi-station platform optimization

---

## Author

Deeksha Reddy
