# OrderPulse — Hyderabad Orders Analytics Dashboard

A full-stack data analytics and machine learning web application built with **Flask**, **scikit-learn**, and **Chart.js** that analyses 300 e-commerce orders from Hyderabad (Jan–Apr 2026) and predicts order cancellations in real time.

---

## Live Demo Preview

| Dashboard | Predictor |
|-----------|-----------|
| KPI cards, 9 interactive charts, order table | Random Forest model with cancellation probability bar |

---

## Features

- **Analytics Dashboard** — 8 KPI cards, 9 Chart.js charts (doughnut, bar, line, horizontal bar)
- **Revenue Analysis** — order value vs revenue loss by product category
- **Cancellation Analysis** — breakdown by customer segment, sales channel, payment method, and reason
- **Monthly Trends** — order volume and revenue trends across Jan–Apr 2026
- **Locality Insights** — order distribution across 18 Hyderabad localities
- **ML Predictor** — Random Forest model that predicts cancellation probability for a new order
- **Full Order Table** — all 300 raw orders with status pills

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3, Flask |
| ML | scikit-learn (Random Forest) |
| Data | SQLite (in-memory), Pandas |
| Frontend | HTML5, CSS3, Chart.js 4.4 |
| Fonts | DM Sans, DM Serif Display (Google Fonts) |

---

## Project Structure

```
Python_Project06/
│
├── app.py                  # Flask app — routes + prediction endpoint
├── may2_cleaned.py         # Data ingestion (SQL) + ML training script
├── model.pkl               # Trained Random Forest model
├── columns.pkl             # Feature column names for inference
│
├── templates/
│   └── index2.html         # Single-page dashboard + predictor UI
│
└── static/
    ├── style.css           # Font-face declarations
    └── chart.js            # Chart.js library (local copy)
```

---

## ML Model Details

| Metric | Value |
|--------|-------|
| Algorithm | Random Forest Classifier |
| Accuracy | 92.0% |
| ROC-AUC | 0.97 |
| F1 Score (Cancelled class) | 0.78 |
| Class balancing | `class_weight="balanced"` |
| Train / Test split | 80% / 20% (stratified) |

**Input features used (no data leakage):**
- `pincode`, `order_amount`, `discount_percent`
- `promised_delivery_days`, `actual_delivery_days`, `delivery_delay_days`
- `order_month`, `order_day`
- `locality`, `sales_channel`, `customer_segment`, `product_category`, `payment_method`

**Top predictors:** actual delivery days, delivery delay, order amount, discount %, promised delivery days.

---

## Dataset Summary

| Metric | Value |
|--------|-------|
| Total orders | 300 |
| Delivered | 195 (65%) |
| Cancelled | 53 (17.7%) |
| In Transit | 35 (11.7%) |
| Returned | 17 (5.7%) |
| Total order value | ₹17,23,033 |
| Revenue loss | ₹3,55,369 |
| Localities covered | 18 |
| Date range | Jan – Apr 2026 |

---

## Setup & Run

### Prerequisites

```bash
pip install flask pandas scikit-learn
```

### Running the app

```bash
cd Python_Project06
python app.py
```

Then open **http://127.0.0.1:5000** in your browser.

### Retraining the model

```bash
python may2_cleaned.py
```

This re-runs the SQL data load, retrains the Random Forest, and overwrites `model.pkl` and `columns.pkl`.

---

## API Reference

### `POST /predict`

Predicts whether an order will be cancelled.

**Request body (JSON):**
```json
{
  "pincode": 500003,
  "order_amount": 8500,
  "discount_percent": 15,
  "promised_delivery_days": 3,
  "actual_delivery_days": -1,
  "delivery_delay_days": -1,
  "order_month": 3,
  "order_day": 20,
  "sales_channel": "App",
  "customer_segment": "New",
  "product_category": "Electronics",
  "payment_method": "UPI",
  "locality": "Secunderabad"
}
```

**Response:**
```json
{
  "prediction": 1,
  "result": "Cancelled",
  "probability": 73.4
}
```

| Field | Type | Description |
|-------|------|-------------|
| `prediction` | int | 0 = Not Cancelled, 1 = Cancelled |
| `result` | string | Human-readable label |
| `probability` | float | Cancellation probability in % |

---

## Key Insights from Data

- **17.7% cancellation rate** caused ₹3,55,369 revenue loss (20.6% of gross potential)
- **Electronics** and **Appliances** are the highest-loss categories (₹1,56,511 and ₹79,036)
- **Premium** segment has the highest cancellation rate at **20%**
- **Debit Card** payments cancel most often at **21.9%**
- **Payment issues** are the #1 cancellation reason (8 occurrences)
- **March** saw the highest revenue loss (₹1,39,207) despite being the busiest month

---

## Screenshots

> Run the app locally and visit `http://127.0.0.1:5000` to see the full dashboard.

---

## Author

Built as a data analytics + ML project demonstrating end-to-end pipeline from raw SQL data to a deployed Flask web app with an interactive dashboard.
