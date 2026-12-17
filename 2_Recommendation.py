from pathlib import Path

import joblib
import streamlit as st

from style import inject_css, hero

st.set_page_config(page_title="Product Recommender", page_icon="🛍️", layout="wide")
inject_css()

ROOT = Path(__file__).resolve().parent.parent.parent
COLORS = ["#6C5CE7", "#EC4899", "#F59E0B", "#10B981", "#3B82F6"]


@st.cache_resource
def load_data():
    neighbors = joblib.load(ROOT / "models" / "product_neighbors.pkl")
    products = joblib.load(ROOT / "models" / "product_list.pkl")
    return neighbors, products


neighbors, products = load_data()


def pick(name):
    st.session_state.product = name


hero("Product Recommender", "Pick a product and discover what customers also buy", "🛍️")

st.markdown("#### 🔍 Enter Product Name")
product = st.selectbox(
    "Click the box and start typing to search",
    options=products,
    index=None,
    placeholder="e.g. GREEN VINTAGE SPOT BEAKER",
    key="product",
)

st.caption("Quick picks:")
examples = ["GREEN VINTAGE SPOT BEAKER", "WHITE HANGING HEART T-LIGHT HOLDER",
            "JUMBO BAG RED RETROSPOT", "REGENCY CAKESTAND 3 TIER"]
cols = st.columns(len(examples))
for col, name in zip(cols, examples):
    col.button(name.title(), on_click=pick, args=(name,), use_container_width=True, key=f"ex_{name}")

if st.button("✨ Recommend", use_container_width=True):
    if not product:
        st.warning("Please choose a product first.")
    else:
        st.markdown("#### 🎁 Recommended Products:")
        for i, item in enumerate(neighbors[product][:5], start=1):
            color = COLORS[(i - 1) % len(COLORS)]
            st.markdown(
                f'<div class="rec-card" style="border-color:{color};">'
                f'<div class="rank" style="background:{color};">{i}</div>{item}</div>',
                unsafe_allow_html=True,
            )

            