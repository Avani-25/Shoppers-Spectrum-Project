import streamlit as st
from style import SEGMENTS, inject_css, hero

st.set_page_config(page_title="Shopper Spectrum", page_icon="🛒", layout="wide")
inject_css()

hero(
    "Shopper Spectrum",
    "Customer segmentation and product recommendations for e-commerce",
    "🛒",
)

# Key numbers
stats = [("4,338", "Customers"), ("18,532", "Transactions"),
         ("3,860", "Products"), ("37", "Countries")]
cols = st.columns(4)
for col, (num, label) in zip(cols, stats):
    col.markdown(
        f'<div class="stat-card"><div class="num">{num}</div>'
        f'<div class="lbl">{label}</div></div>',
        unsafe_allow_html=True,
    )

# Customer segments
st.markdown("### 🎯 Customer segments")
cols = st.columns(4)
for col, (name, s) in zip(cols, SEGMENTS.items()):
    col.markdown(
        f"""
        <div class="seg-card" style="background:{s['bg']}; border-color:{s['color']};">
            <h3 style="color:{s['color']};">{s['emoji']} {name}</h3>
            <p><b>Who:</b> {s['who']}</p>
            <p><b>Action:</b> {s['action']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Navigation
st.markdown("### 🚀 Get started")
c1, c2 = st.columns(2)
with c1:
    st.markdown("**👥 Clustering**: enter Recency, Frequency and Monetary values to find a customer's segment.")
    st.page_link("pages/1_Clustering.py", label="Open Customer Segmentation", icon="👥")
with c2:
    st.markdown("**🛍️ Recommendation**: pick a product and get 5 similar products.")
    st.page_link("pages/2_Recommendation.py", label="Open Product Recommender", icon="🛍️")

st.info("Models: KMeans clustering on log-scaled RFM features, and item-based "
        "collaborative filtering with cosine similarity.")

