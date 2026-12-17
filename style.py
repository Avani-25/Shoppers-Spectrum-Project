import streamlit as st

# Colours and text for each customer segment
SEGMENTS = {
    "High-Value": {
        "emoji": "💎", "color": "#16A34A", "bg": "#DCFCE7",
        "who": "Buy recently and often, and spend the most",
        "action": "Reward them with loyalty perks and early access to new products.",
    },
    "Regular": {
        "emoji": "👍", "color": "#2563EB", "bg": "#DBEAFE",
        "who": "Steady buyers with moderate spend",
        "action": "Try upsell and cross-sell offers or bundle deals.",
    },
    "Occasional": {
        "emoji": "🛍️", "color": "#D97706", "bg": "#FEF3C7",
        "who": "Recent customers with few, small orders",
        "action": "Encourage a second purchase with a small discount.",
    },
    "At-Risk": {
        "emoji": "⚠️", "color": "#DC2626", "bg": "#FEE2E2",
        "who": "Haven't bought for a long time",
        "action": "Send a win-back email with a special offer.",
    },
}


def inject_css():
    st.markdown(
        """
        <style>
        #MainMenu, footer {visibility: hidden;}

        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #F3F0FF 0%, #FDF2F8 100%);
        }

        .hero {
            background: linear-gradient(135deg, #6C5CE7 0%, #A855F7 50%, #EC4899 100%);
            padding: 2rem 2.2rem;
            border-radius: 20px;
            margin-bottom: 1.5rem;
            box-shadow: 0 8px 24px rgba(108, 92, 231, 0.25);
        }
        .hero h1, .hero p {color: #FFFFFF !important; margin: 0;}
        .hero h1 {font-size: 2.2rem;}
        .hero p {margin-top: 0.5rem; font-size: 1.1rem; opacity: 0.95;}

        .stat-card {
            background: #FFFFFF;
            border-radius: 16px;
            padding: 1.1rem 1rem;
            text-align: center;
            box-shadow: 0 2px 12px rgba(0, 0, 0, 0.08);
            border-top: 5px solid #6C5CE7;
        }
        .stat-card .num {font-size: 1.9rem; font-weight: 800; color: #6C5CE7;}
        .stat-card .lbl {font-size: 0.9rem; color: #636E72;}

        .seg-card {
            border-radius: 16px;
            padding: 1.1rem 1.2rem;
            border-left: 6px solid;
            min-height: 190px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
        }
        .seg-card h3 {margin: 0 0 0.4rem 0; font-size: 1.25rem;}
        .seg-card p {margin: 0.2rem 0; font-size: 0.92rem; color: #2D3436;}

        .result-card {
            border-radius: 20px;
            padding: 1.6rem 1.8rem;
            border: 2px solid;
            margin-bottom: 1rem;
        }
        .result-card .big {font-size: 2rem; font-weight: 800; margin: 0;}
        .result-card p {margin: 0.4rem 0 0 0; font-size: 1rem; color: #2D3436;}

        .rec-card {
            background: #FFFFFF;
            border-radius: 14px;
            padding: 0.9rem 1.2rem;
            margin-bottom: 0.7rem;
            border-left: 6px solid;
            display: flex;
            align-items: center;
            gap: 1rem;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.07);
            font-weight: 600;
            color: #2D3436;
        }
        .rec-card .rank {
            width: 2.1rem; height: 2.1rem; border-radius: 50%;
            color: #FFFFFF; display: flex; align-items: center;
            justify-content: center; font-weight: 800; flex-shrink: 0;
        }

        .stButton > button {
            background: linear-gradient(90deg, #6C5CE7, #EC4899);
            color: #FFFFFF;
            border: none;
            border-radius: 12px;
            font-weight: 600;
            padding: 0.55rem 1.4rem;
            transition: transform 0.1s ease;
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            color: #FFFFFF;
            border: none;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def hero(title, subtitle, emoji=""):
    st.markdown(
        f'<div class="hero"><h1>{emoji} {title}</h1><p>{subtitle}</p></div>',
        unsafe_allow_html=True,
    )

    