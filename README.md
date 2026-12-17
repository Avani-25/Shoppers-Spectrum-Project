# 🛒 Shopper Spectrum
Customer segmentation and product recommendations for e-commerce, using RFM analysis, KMeans clustering and item-based collaborative filtering, delivered as a Streamlit app.

---
## ⬇Problem
Online retailers have large volumes of transaction data but need to know who their customers are and what to recommend to them. This project segments customers by Recency, Frequency and Monetary value, and recommends similar products from purchase history.

---
## 📃Dataset
Online retail transactions (541,909 rows, 8 columns).

---
| Step | Rows |
|---|---|
| Raw data | 541,909 |
| After removing missing CustomerID | 406,829 |
| After removing cancelled invoices | 397,924 |
| After removing invalid quantity/price | 397,884 |
| After removing duplicates | 392,692 |

Final data: 4,338 customers, 18,532 invoices, 37 countries.

---
## ⚙Project structure
```
Shopper Spectrum/
├── data/                         raw and processed data
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_eda.ipynb
│   ├── 04_rfm_feature_engineering.ipynb
│   ├── 05_customer_clustering.ipynb
│   └── 06_recommendation_system.ipynb
├── models/                       saved scaler, KMeans model, labels, product neighbours
├── app/
│   ├── Home.py
│   ├── style.py
│   └── pages/ (1_Clustering.py, 2_Recommendation.py)
├── screenshots/
├── requirements.txt
└── README.md
```

---
## 🖨Methodology
1. **Cleaning:** removed missing CustomerID, cancelled invoices, non-positive quantity or price, and duplicates; added TotalPrice.
2. **EDA:** country volume, top products, monthly and daily trends, spend per transaction and customer.
3. **RFM features:** Recency (days since last purchase), Frequency (unique invoices), Monetary (total spend). Log transform (`log1p`) then StandardScaler.
4. **Clustering:** compared KMeans, Hierarchical (Ward) and DBSCAN. Chose KMeans with k = 4 using the elbow method, silhouette score and Davies-Bouldin index.
5. **Recommendation:** customer–product quantity matrix, cosine similarity between products, top 5 most similar returned.

---
## 📎Results
**Clustering evaluation**

| Algorithm | Clusters | Silhouette |
|---|---|---|
| KMeans | 4 | <from notebook 05, Cell 3b> |
| Hierarchical | 4 | <from notebook 05, Cell 3b> |
| DBSCAN | <n> | <from notebook 05, Cell 3b> |

**Segments**

| Segment | Customers | Avg Recency (days) | Avg Frequency | Avg Monetary | Action |
|---|---|---|---|---|---|
| High-Value | <n> | <r> | <f> | <m> | Loyalty rewards, early access |
| Regular | <n> | <r> | <f> | <m> | Upsell and bundles |
| Occasional | <n> | <r> | <f> | <m> | Encourage a second purchase |
| At-Risk | <n> | <r> | <f> | <m> | Win-back campaigns |

(Values come from notebook 05, Cells 6 and 8.)

**Recommendation example:** `GREEN VINTAGE SPOT BEAKER` → Blue Vintage Spot Beaker, Pink Vintage Spot Beaker, Potting Shed Candle Citronella, Potting Shed Rose Candle, Pantry Chopping Board.

---
## 📑Project Report
(https://drive.google.com/drive/folders/1Z7c9y4YMo_HNC5GI9sRhuDXLV-UkSY70)

---
## 💻How to run
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Run notebooks 01 to 06 in order (they create the files in `data/processed/` and `models/`), then:
```bash
streamlit run app/Home.py
```

---
## 📌Limitations
- The data covers one retailer and about one year, and 90% of transactions are from the UK.
- Item-based similarity can be noisy for products bought by very few customers.
- Segments are static: they are not refreshed as new transactions arrive.

---
## 🛠Tech stack
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, SciPy, Joblib, Streamlit
