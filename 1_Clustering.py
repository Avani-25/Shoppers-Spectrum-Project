from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st

from style import SEGMENTS, inject_css, hero

st.set_page_config(page_title="Customer Segmentation", page_icon="👥", layout="wide")
inject_css()

ROOT = Path(__file__).resolve().parent.parent.parent
FEATURES = ["Recency", "Frequency", "Monetary"]


@st.cache_resource
def load_models():
    scaler = joblib.load(ROOT / "models" / "scaler.pkl")
    kmeans = joblib.load(ROOT / "models" / "kmeans_model.pkl")
    labels = joblib.load(ROOT / "models" / "cluster_labels.pkl")
    return scaler, kmeans, labels


@st.cache_data
def segment_averages():
    df = pd.read_csv(ROOT / "data" / "processed" / "rfm_clustered.csv")
    return df.groupby("Segment")[FEATURES].mean()


scaler, kmeans, labels = load_models()
averages = segment_averages()

# Default values
st.session_state.setdefault("rec", 30)
st.session_state.setdefault("freq", 5)
st.session_state.setdefault("mon", 1000.0)


def set_example(r, f, m):
    st.session_state.rec = r
    st.session_state.freq = f
    st.session_state.mon = m


hero("Customer Segmentation", "Find out which group a customer belongs to", "👥")

left, right = st.columns([1, 1.2], gap="large")

with left:
    st.markdown("#### ✏️ Enter customer details")
    recency = st.number_input("Recency (days since last purchase)", min_value=0, step=1, key="rec")
    frequency = st.number_input("Frequency (number of purchases)", min_value=1, step=1, key="freq")
    monetary = st.number_input("Monetary (total spend)", min_value=0.0, step=10.0, key="mon")

    st.caption("Not sure what to enter? Try an example:")
    b1, b2, b3 = st.columns(3)
    b1.button("💎 Big spender", on_click=set_example, args=(10, 20, 8000.0), use_container_width=True)
    b2.button("🛍️ New buyer", on_click=set_example, args=(20, 2, 500.0), use_container_width=True)
    b3.button("⚠️ Gone quiet", on_click=set_example, args=(300, 1, 200.0), use_container_width=True)

    predict = st.button("🔮 Predict Segment", use_container_width=True)

with right:
    st.markdown("#### 📊 Result")
    if predict:
        # Same steps as training: log1p, then the saved scaler
        x = pd.DataFrame([[recency, frequency, monetary]], columns=FEATURES)
        x_scaled = scaler.transform(np.log1p(x))
        cluster = int(kmeans.predict(x_scaled)[0])
        segment = labels[cluster]
        s = SEGMENTS[segment]

        st.markdown(
            f"""
            <div class="result-card" style="background:{s['bg']}; border-color:{s['color']};">
                <p style="margin:0;">This customer belongs to:</p>
                <p class="big" style="color:{s['color']};">{s['emoji']} {segment}</p>
                <p>{s['action']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption(f"Cluster number: {cluster}")

        # Compare with the segment's typical customer
        avg = averages.loc[segment]
        st.markdown(f"**Compared with the average {segment} customer**")
        m1, m2, m3 = st.columns(3)
        m1.metric("Recency", f"{recency} days", f"{recency - avg['Recency']:+.0f} vs avg", delta_color="inverse")
        m2.metric("Frequency", f"{frequency}", f"{frequency - avg['Frequency']:+.1f} vs avg")
        m3.metric("Monetary", f"{monetary:,.0f}", f"{monetary - avg['Monetary']:+,.0f} vs avg")
    else:
        st.info("Enter the values on the left, or click an example, then press **Predict Segment**.")

        