
import streamlit as st

st.set_page_config(
    page_title="Banking Intelligence Platform",
    page_icon="B",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------- GLOBAL STYLING --------------------

st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #0b1019;
    --panel: #131c29;
    --panel2: #182434;
    --border: rgba(190, 174, 139, 0.17);
    --gold: #c7ae7b;
    --gold-light: #e1cea4;
    --white: #f2f1ed;
    --muted: #929eae;
}

html {
    scroll-behavior: smooth;
}

.stApp {
    background:
        radial-gradient(ellipse at 80% 5%, rgba(46, 66, 91, .22), transparent 38%),
        radial-gradient(ellipse at 5% 60%, rgba(112, 91, 57, .08), transparent 35%),
        var(--bg);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: #0e1621;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: #dce1e7;
}

[data-testid="stSidebarNav"] {
    padding-top: 20px;
}

.block-container {
    max-width: 1450px;
    padding-top: 2.5rem;
    padding-bottom: 4rem;
}

/* SIDEBAR IDENTITY */

.sidebar-brand {
    padding: 20px 5px 28px 5px;
}

.sidebar-brand h3 {
    font-family: 'Manrope', sans-serif;
    font-size: 13px;
    font-weight: 700;
    letter-spacing: 2px;
    color: var(--white);
    margin: 0;
}

.sidebar-brand p {
    font-size: 9px;
    letter-spacing: 2px;
    color: #8996a5;
    margin-top: 7px;
}

/* HERO */

.hero {
    position: relative;
    overflow: hidden;
    min-height: 390px;
    padding: 58px 55px;
    border: 1px solid var(--border);
    border-radius: 18px;
    background:
        linear-gradient(110deg, #182638 0%, #111c2a 55%, #172435 100%);
    display: flex;
    align-items: center;
    animation: appear .8s ease both;
}

.hero:after {
    content: "";
    position: absolute;
    width: 430px;
    height: 430px;
    right: -110px;
    top: -170px;
    border-radius: 50%;
    border: 1px solid rgba(199,174,123,.12);
    box-shadow:
        0 0 0 45px rgba(199,174,123,.025),
        0 0 0 90px rgba(199,174,123,.018);
}

.eyebrow {
    color: var(--gold-light);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-bottom: 23px;
}

.hero h1 {
    font-family: 'Manrope', sans-serif;
    color: var(--white);
    font-size: clamp(36px, 4.2vw, 58px);
    font-weight: 700;
    line-height: 1.15;
    letter-spacing: -2px;
    margin: 0;
    max-width: 650px;
}

.hero h1 span {
    color: var(--gold-light);
}

.hero p {
    color: #aeb9c7;
    font-size: 15px;
    line-height: 1.9;
    max-width: 570px;
    margin-top: 23px;
}

.hero-art {
    position: absolute;
    right: 9%;
    top: 50%;
    transform: translateY(-50%);
    width: 260px;
    height: 260px;
    display: flex;
    align-items: center;
    justify-content: center;
}

.orbit {
    position: absolute;
    width: 230px;
    height: 230px;
    border: 1px solid rgba(199,174,123,.35);
    border-radius: 50%;
    animation: rotate 25s linear infinite;
}

.orbit:before {
    content: "";
    position: absolute;
    width: 9px;
    height: 9px;
    background: var(--gold);
    border-radius: 50%;
    top: 23px;
    left: 37px;
    box-shadow: 0 0 20px var(--gold);
}

.orbit.two {
    width: 165px;
    height: 165px;
    border-style: dashed;
    animation-direction: reverse;
    animation-duration: 35s;
}

.core {
    width: 90px;
    height: 90px;
    border: 1px solid rgba(225,206,164,.6);
    border-radius: 25px;
    display: flex;
    align-items: center;
    justify-content: center;
    color: var(--gold-light);
    font-size: 38px;
    background: rgba(199,174,123,.08);
    box-shadow: 0 0 55px rgba(199,174,123,.12);
}

/* SECTION HEADINGS */

.section-heading {
    margin-top: 42px;
    margin-bottom: 20px;
}

.section-heading span {
    color: var(--gold);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
}

.section-heading h2 {
    color: var(--white);
    font-family: 'Manrope', sans-serif;
    font-size: 23px;
    margin: 7px 0 0 0;
    font-weight: 600;
}

/* METRIC CARDS */

.metric-card {
    background: linear-gradient(145deg, #172332, #111b28);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 23px;
    min-height: 125px;
    transition: transform .3s ease, border-color .3s ease,
                background .3s ease;
    animation: appear .8s ease both;
}

.metric-card:hover {
    transform: translateY(-5px);
    border-color: rgba(199,174,123,.55);
    background: #1b2a3c;
}

.metric-label {
    color: #99a7b8;
    font-size: 12px;
    letter-spacing: .7px;
}

.metric-value {
    color: #f2f1ed;
    font-family: 'Manrope', sans-serif;
    font-size: 31px;
    font-weight: 700;
    margin-top: 12px;
}

.metric-line {
    width: 30px;
    height: 2px;
    background: var(--gold);
    margin-top: 12px;
}

/* MODULE CARDS */

.module-card {
    background: linear-gradient(145deg, #172434, #111a26);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 25px;
    min-height: 175px;
    transition: all .3s ease;
}

.module-card:hover {
    transform: translateY(-5px);
    border-color: rgba(199,174,123,.55);
    background: #1b2b3e;
}

.module-number {
    color: var(--gold);
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
}

.module-card h3 {
    color: var(--white);
    font-family: 'Manrope', sans-serif;
    font-size: 18px;
    margin: 19px 0 9px 0;
}

.module-card p {
    color: #98a6b6;
    font-size: 12px;
    line-height: 1.7;
    margin: 0;
}

[data-testid="stPageLink"] a {
    color: var(--gold-light) !important;
    font-size: 12px;
    font-weight: 600;
}

/* FOOTER */

.footer {
    border-top: 1px solid var(--border);
    margin-top: 60px;
    padding-top: 23px;
    display: flex;
    justify-content: space-between;
    color: #778596;
    font-size: 10px;
    letter-spacing: 1.7px;
}

/* ANIMATIONS */

@keyframes rotate {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

@keyframes appear {
    from { opacity: 0; transform: translateY(16px); }
    to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 850px) {
    .hero {
        padding: 38px 28px;
    }

    .hero-art {
        opacity: .16;
        right: -45px;
    }

    .hero h1 {
        font-size: 38px;
    }
}
</style>
""")

# -------------------- SIDEBAR IDENTITY --------------------

st.html("""
<div class="sidebar-brand">
    <h3>BANKING INTELLIGENCE</h3>
    <p>ANALYTICS PLATFORM</p>
</div>
""")

# -------------------- HERO SECTION --------------------

st.html("""
<div class="hero">
    <div style="position:relative;z-index:2;">
        <div class="eyebrow">BANKING · DATA · INTELLIGENCE</div>
        <h1>Clarity in every<br><span>financial decision.</span></h1>
        <p>
            An integrated banking analytics platform bringing together
            credit risk intelligence, customer behaviour analysis,
            predictive modelling and portfolio insights.
        </p>
    </div>

    <div class="hero-art">
        <div class="orbit"></div>
        <div class="orbit two"></div>
        <div class="core">◈</div>
    </div>
</div>
""")

# -------------------- DATASET OVERVIEW --------------------

st.html("""
<div class="section-heading">
    <span>01 / DATA OVERVIEW</span>
    <h2>Banking portfolio at a glance</h2>
</div>
""")

metrics = [
    ("TOTAL CUSTOMERS", "10,000"),
    ("BANK ACCOUNTS", "12,000"),
    ("TOTAL LOANS", "8,000"),
    ("TRANSACTIONS", "50,000")
]

cols = st.columns(4)

for col, (label, value) in zip(cols, metrics):
    with col:
        st.html(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-line"></div>
        </div>
        """)

# -------------------- PLATFORM MODULES --------------------

st.html("""
<div class="section-heading">
    <span>02 / INTELLIGENCE MODULES</span>
    <h2>Explore the platform</h2>
</div>
""")

modules = [
    {
        "number": "01",
        "title": "Loan Default Prediction",
        "description": "Predict potential loan defaults and evaluate borrower credit risk.",
        "page": "pages/1_Loan_Default_Prediction.py"
    },
    {
        "number": "02",
        "title": "Customer Churn Prediction",
        "description": "Identify customer churn patterns and understand retention risk.",
        "page": "pages/2_Customer_Churn_Prediction.py"
    },
    {
        "number": "03",
        "title": "Overview Dashboard",
        "description": "Explore banking performance, portfolio distribution and financial trends.",
        "page": "pages/4_Overview_Dashboard.py"
    },
    {
        "number": "04",
        "title": "Model Information",
        "description": "Review predictive model details, evaluation metrics and methodology.",
        "page": "pages/3_Model_Information.py"
    }
]

for start in range(0, 4, 2):
    cols = st.columns(2)

    for col, module in zip(cols, modules[start:start + 2]):
        with col:
            st.html(f"""
            <div class="module-card">
                <div class="module-number">MODULE / {module['number']}</div>
                <h3>{module['title']}</h3>
                <p>{module['description']}</p>
            </div>
            """)

            st.page_link(
                module["page"],
                label="Explore module →",
                icon=None
            )

# -------------------- FOOTER --------------------

st.html("""
<div class="footer">
    <span>BANKING INTELLIGENCE & ANALYTICS</span>
    <span>DATA-DRIVEN FINANCIAL INSIGHTS</span>
</div>
""")
