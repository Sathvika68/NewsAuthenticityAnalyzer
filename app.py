import streamlit as st
import joblib

model = joblib.load("gbc_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

st.set_page_config(
    page_title="VeriNews - Fake News Detection",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500&display=swap');

        :root {
            --border: rgba(15, 23, 42, 0.10);
            --text: #0F172A;
            --muted: #64748B;
            --accent: #2563EB;
            --accent-2: #7C3AED;
            --accent-3: #EC4899;
        }

        html, body, [class*="css"], .stApp {
            font-family: 'Inter', -apple-system, sans-serif;
            color: var(--text);
        }

        .stApp {
            background:
                radial-gradient(1100px 550px at 8% -10%, rgba(37, 99, 235, 0.10), transparent 60%),
                radial-gradient(900px 500px at 105% 5%, rgba(236, 72, 153, 0.10), transparent 60%),
                radial-gradient(700px 400px at 50% 110%, rgba(245, 158, 11, 0.08), transparent 60%),
                #FFFFFF;
        }

        #MainMenu, header, footer {visibility: hidden;}
        .block-container {padding-top: 2.2rem; padding-bottom: 3rem; max-width: 980px;}

        .vn-title {display: flex; align-items: center; justify-content: center; gap: 14px; margin-bottom: 8px;}
        .vn-title .emoji {font-size: 2.6rem; line-height: 1; filter: drop-shadow(0 4px 10px rgba(124, 58, 237, 0.30));}
        .vn-title h1 {
            font-size: 2.6rem !important; font-weight: 800 !important;
            margin: 0 !important; padding: 0 !important;
            line-height: 1.1 !important; letter-spacing: -0.5px;
            color: var(--accent) !important;
        }

        .vn-hero {margin: 4px 0 22px; text-align: center;}
        .vn-hero h2 {font-size: 1.45rem; font-weight: 600; margin: 0 0 10px;}
        .vn-hero p {color: var(--muted); font-size: 1.02rem; max-width: 680px; margin: 0 auto;}

        .vn-label {
            font-size: 0.82rem; font-weight: 700; letter-spacing: 1.2px;
            text-transform: uppercase; margin-bottom: 10px;
            background: linear-gradient(90deg, var(--accent), var(--accent-2));
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        }

        .stTextArea textarea {
            background: #FFFFFF !important; color: var(--text) !important;
            border: 1.5px solid var(--border) !important; border-radius: 12px !important;
            font-size: 0.98rem !important; line-height: 1.55 !important;
            padding: 14px 16px !important;
            transition: border-color 0.2s, box-shadow 0.2s;
        }
        .stTextArea textarea:focus {
            border-color: var(--accent) !important;
            box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.12) !important;
        }
        .stTextArea textarea::placeholder {color: #94A3B8 !important;}

        .stButton > button {
            width: 100%; border: 0; border-radius: 12px;
            padding: 0.78rem 1rem; font-weight: 600; font-size: 1rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-2), var(--accent-3));
            color: #fff; box-shadow: 0 10px 24px rgba(124, 58, 237, 0.28);
            transition: transform 0.15s, box-shadow 0.2s, filter 0.2s;
        }
        .stButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 14px 30px rgba(236, 72, 153, 0.35);
            filter: brightness(1.05);
        }
        div[data-testid="column"]:nth-of-type(2) .stButton > button {
            background: #FFFFFF; color: var(--text);
            border: 1.5px solid var(--border); box-shadow: none;
        }
        div[data-testid="column"]:nth-of-type(2) .stButton > button:hover {
            background: #F8FAFC; border-color: var(--accent); color: var(--accent);
            filter: none;
        }

        .vn-result {
            margin-top: 18px; padding: 18px 20px; border-radius: 14px;
            display: flex; align-items: center; gap: 14px;
            border: 1.5px solid var(--border);
            animation: fadeIn 0.35s ease;
        }
        .vn-result .icon {
            width: 44px; height: 44px; border-radius: 12px;
            display: flex; align-items: center; justify-content: center;
            font-size: 1.5rem; font-weight: 700; color: #fff; flex-shrink: 0;
        }
        .vn-result .title {font-weight: 700; font-size: 1.05rem; margin: 0;}
        .vn-result .sub {color: var(--muted); font-size: 0.88rem; margin-top: 2px;}

        .vn-real {background: linear-gradient(180deg, rgba(22,163,74,0.10), rgba(22,163,74,0.03)); border-color: rgba(22,163,74,0.40);}
        .vn-real .icon {background: linear-gradient(135deg, #16A34A, #22C55E); box-shadow: 0 6px 16px rgba(22,163,74,0.35);}
        .vn-fake {background: linear-gradient(180deg, rgba(220,38,38,0.10), rgba(220,38,38,0.03)); border-color: rgba(220,38,38,0.40);}
        .vn-fake .icon {background: linear-gradient(135deg, #DC2626, #F43F5E); box-shadow: 0 6px 16px rgba(220,38,38,0.35);}
        .vn-warn {background: linear-gradient(180deg, rgba(245,158,11,0.10), rgba(245,158,11,0.03)); border-color: rgba(245,158,11,0.40);}
        .vn-warn .icon {background: linear-gradient(135deg, #F59E0B, #FBBF24); box-shadow: 0 6px 16px rgba(245,158,11,0.35);}

        .vn-meta {display: flex; gap: 18px; margin-top: 14px; color: var(--muted); font-size: 0.82rem;}
        .vn-chip {
            font-family: 'JetBrains Mono', monospace; font-weight: 600;
            font-size: 0.75rem; padding: 2px 8px; border-radius: 6px;
            background: linear-gradient(135deg, rgba(37,99,235,0.10), rgba(124,58,237,0.10));
            border: 1px solid rgba(124,58,237,0.20); color: var(--accent-2);
        }

        .vn-foot {text-align: center; color: var(--muted); font-size: 0.8rem; margin-top: 28px;}

        .vn-credit {
            display: flex; align-items: center; justify-content: center; gap: 10px;
            margin-top: 20px; padding-top: 18px;
            border-top: 1px solid var(--border);
            font-size: 0.85rem; color: var(--muted); font-weight: 500;
        }
        .vn-credit .dot {
            width: 8px; height: 8px; border-radius: 50%;
            background: linear-gradient(135deg, var(--accent), var(--accent-3));
            box-shadow: 0 0 10px rgba(124,58,237,0.55);
        }
        .vn-credit .author {
            font-weight: 700;
            background: linear-gradient(90deg, var(--accent), var(--accent-2), var(--accent-3));
            -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        }
        .vn-credit .pill {
            font-size: 0.7rem; font-weight: 600; color: var(--accent-2);
            padding: 3px 10px; border-radius: 999px;
            border: 1px solid rgba(124,58,237,0.25); background: rgba(124,58,237,0.06);
        }

        @keyframes fadeIn {
            from {opacity: 0; transform: translateY(4px);}
            to {opacity: 1; transform: translateY(0);}
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="vn-title">
        <span class="emoji">📰</span>
        <h1>VeriNews - Fake News Detection</h1>
    </div>
    <div class="vn-hero">
        <h2>Detect misinformation in seconds.</h2>
        <p>Paste any news article below. Our model analyzes the text and tells you whether it's likely real or fabricated, with 99% accuracy on benchmark data.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.session_state.setdefault("article_text", "")
st.session_state.setdefault("result", None)

st.markdown('<div class="vn-label">News Article</div>', unsafe_allow_html=True)
user_input = st.text_area(
    "Article",
    height=240,
    placeholder="e.g. Breaking: Scientists at MIT have announced a new breakthrough in...",
    label_visibility="collapsed",
    key="article_text",
)

st.markdown(
    f"""
    <div class="vn-meta">
        <span><span class="vn-chip">{len(user_input.split())}</span> words</span>
        <span><span class="vn-chip">{len(user_input)}</span> characters</span>
    </div>
    """,
    unsafe_allow_html=True,
)
st.write("")

def _clear():
    st.session_state.article_text = ""
    st.session_state.result = None

col_a, col_c = st.columns([3, 1])
analyze = col_a.button("Analyze Article")
col_c.button("Clear", on_click=_clear)

if analyze:
    if not user_input.strip():
        st.session_state.result = "empty"
    else:
        prediction = model.predict(vectorizer.transform([user_input]))[0]
        st.session_state.result = "real" if prediction == 1 else "fake"

RESULTS = {
    "empty": ("vn-warn", "!", "No content provided", "Please paste a news article above to run the analysis."),
    "real":  ("vn-real", "✓", "Likely Real News", "The model classifies this article as authentic based on its linguistic patterns."),
    "fake":  ("vn-fake", "✕", "Likely Fake News", "This article shows patterns consistent with misinformation. Verify with trusted sources."),
}
if st.session_state.result in RESULTS:
    cls, icon, title, sub = RESULTS[st.session_state.result]
    st.markdown(
        f"""
        <div class="vn-result {cls}">
            <div class="icon">{icon}</div>
            <div>
                <p class="title">{title}</p>
                <p class="sub">{sub}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown(
    """
    <div class="vn-foot">
        Predictions are probabilistic. Always cross-check critical news with reputable sources.
    </div>
    <div class="vn-credit">
        <div class="dot"></div>
        Built by <span class="author">Sathvika</span>
        <span class="pill">TF-IDF + Gradient Boosting</span>
    </div>
    """,
    unsafe_allow_html=True,
)
