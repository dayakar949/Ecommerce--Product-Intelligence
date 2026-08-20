import streamlit as st
import pandas as pd
import ast

from evidence_rules import (
    calculate_evidence_score,
    is_valid_root_cause_evidence
)

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Product Intelligence",
    page_icon="🔎",
    layout="wide"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1400px;
}

.main-title {
    font-size: 44px;
    font-weight: 750;
    letter-spacing: -1px;
}

.subtitle {
    font-size: 18px;
    color: #667085;
    margin-bottom: 25px;
}

.builder-box {
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #E4E7EC;
    background: #F8FAFC;
    margin-bottom: 25px;
}

.section-title {
    font-size: 27px;
    font-weight: 700;
    margin-top: 15px;
    margin-bottom: 15px;
}

.info-card {
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E4E7EC;
    background: white;
    min-height: 130px;
}

.recommendation-card {
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E4E7EC;
    background: #FAFAFA;
    margin-bottom: 12px;
}

.evidence-card {
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #E4E7EC;
    background: #FFFFFF;
    margin-bottom: 12px;
}

.confidence-high {
    padding: 10px 16px;
    border-radius: 20px;
    background: #DCFCE7;
    color: #166534;
    font-weight: 700;
    display: inline-block;
}

.confidence-medium {
    padding: 10px 16px;
    border-radius: 20px;
    background: #FEF3C7;
    color: #92400E;
    font-weight: 700;
    display: inline-block;
}

.confidence-low {
    padding: 10px 16px;
    border-radius: 20px;
    background: #FEE2E2;
    color: #991B1B;
    font-weight: 700;
    display: inline-block;
}

.risk-high {
    color: #B42318;
    font-weight: 700;
}

.risk-medium {
    color: #B54708;
    font-weight: 700;
}

.risk-low {
    color: #027A48;
    font-weight: 700;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    products = pd.read_csv(
        "data/master_product_intelligence.csv"
    )

    reviews = pd.read_csv(
        "data/customer_reviews.csv"
    )

    return products, reviews


try:

    products, reviews = load_data()

except Exception as e:

    st.error("Unable to load project data.")
    st.exception(e)
    st.stop()


# ============================================================
# HELPERS
# ============================================================

def parse_list(value):

    if pd.isna(value):
        return []

    if isinstance(value, list):
        return value

    try:

        parsed = ast.literal_eval(str(value))

        if isinstance(parsed, list):
            return parsed

        return [str(parsed)]

    except Exception:

        return [
            x.strip()
            for x in str(value).split("\n")
            if x.strip()
        ]


def safe_int(value):

    try:
        return int(float(value))
    except:
        return 0


def safe_float(value):

    try:
        return float(value)
    except:
        return 0.0


# ============================================================
# HEADER
# ============================================================

st.markdown(
    '<div class="main-title">🔎 Product Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Turn customer feedback into product improvement decisions.'
    '</div>',
    unsafe_allow_html=True
)


st.success(
    f"✓ Intelligence engine loaded — "
    f"{len(products)} products analyzed"
)


# ============================================================
# PRODUCT BUILDER INPUT
# ============================================================

st.markdown(
    '<div class="section-title">🧩 Product Builder</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div class="builder-box">
    <b>What product are you working on?</b><br>
    Select a product to understand its customer problems,
    root causes, evidence and recommended improvements.
    </div>
    """,
    unsafe_allow_html=True
)


product_ids = sorted(
    products["product_id"]
    .dropna()
    .astype(str)
    .unique()
    .tolist()
)


selected_product = st.selectbox(
    "Select Product / ASIN",
    product_ids
)


# ============================================================
# SELECT PRODUCT
# ============================================================

product_data = products[
    products["product_id"].astype(str)
    == selected_product
].copy()


if product_data.empty:

    st.warning(
        "No analysis available for this product."
    )

    st.stop()


product = product_data.iloc[0]


# ============================================================
# PRODUCT VALUES
# ============================================================

product_id = product["product_id"]

problem = product["problem"]

risk_level = product["risk_level"]

root_cause = product["root_cause"]

problem_reviews = safe_int(
    product["problem_reviews"]
)

root_cause_reviews = safe_int(
    product["root_cause_reviews"]
)

helpful_votes = safe_int(
    product["evidence_helpful_votes"]
)

evidence_rating = safe_float(
    product["evidence_avg_rating"]
)

evidence_strength = str(
    product["evidence_strength"]
)

confidence_statement = str(
    product["confidence_statement"]
)

recommendations = parse_list(
    product["improvement_recommendations"]
)

actions = parse_list(
    product["final_actions"]
)


# ============================================================
# PRODUCT HEALTH
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">📊 Product Health</div>',
    unsafe_allow_html=True
)


c1, c2, c3, c4 = st.columns(4)


with c1:

    st.metric(
        "Product",
        product_id
    )


with c2:

    st.metric(
        "Problem Reviews",
        problem_reviews
    )


with c3:

    st.metric(
        "Root Cause Reviews",
        root_cause_reviews
    )


with c4:

    st.metric(
        "Evidence Rating",
        f"{evidence_rating:.2f}/5"
    )


risk_class = (
    "risk-high"
    if risk_level.lower() == "high"
    else
    "risk-medium"
    if risk_level.lower() == "medium"
    else
    "risk-low"
)


st.markdown(
    f"""
    **Product Risk:** 
    <span class="{risk_class}">
    {risk_level.upper()}
    </span>
    """,
    unsafe_allow_html=True
)


# ============================================================
# CUSTOMER PROBLEM + ROOT CAUSE
# ============================================================

st.divider()

c1, c2 = st.columns(2)


with c1:

    st.markdown(
        '<div class="section-title">'
        '🔴 Main Customer Problem'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"## {problem}"
    )

    st.write(
        f"{problem_reviews} customer reviews "
        f"were associated with this problem."
    )


with c2:

    st.markdown(
        '<div class="section-title">'
        '🔍 Dominant Root Cause'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f"## {root_cause}"
    )

    st.write(
        f"{root_cause_reviews} reviews support "
        f"this root cause."
    )

    st.write(
        f"Evidence strength: **{evidence_strength}**"
    )


# ============================================================
# ANALYSIS EXPLANATION
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '🧠 What Our Analysis Found'
    '</div>',
    unsafe_allow_html=True
)

st.info(
    confidence_statement
)


# ============================================================
# EVIDENCE SCORE
# ============================================================

st.markdown(
    '<div class="section-title">'
    '📈 Evidence Strength'
    '</div>',
    unsafe_allow_html=True
)


c1, c2, c3 = st.columns(3)


with c1:

    st.metric(
        "Root Cause Reviews",
        root_cause_reviews
    )


with c2:

    st.metric(
        "Helpful Votes",
        helpful_votes
    )


with c3:

    st.metric(
        "Average Evidence Rating",
        f"{evidence_rating:.2f}"
    )


# ============================================================
# RECOMMENDATION CONFIDENCE
# ============================================================

# Simple transparent confidence calculation.
# This is NOT retraining the ML model.
# It summarizes evidence supporting the recommendation.

if (
    evidence_strength.lower() == "strong"
    and root_cause_reviews >= 5
    and helpful_votes >= 3
):

    recommendation_confidence = "HIGH"

elif (
    evidence_strength.lower() in ["strong", "moderate"]
    and root_cause_reviews >= 2
):

    recommendation_confidence = "MEDIUM"

else:

    recommendation_confidence = "LOW"


if recommendation_confidence == "HIGH":

    confidence_class = "confidence-high"

elif recommendation_confidence == "MEDIUM":

    confidence_class = "confidence-medium"

else:

    confidence_class = "confidence-low"


st.markdown(
    '<div class="section-title">'
    '🎯 Recommendation Confidence'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    f"""
    <span class="{confidence_class}">
    {recommendation_confidence} CONFIDENCE
    </span>
    """,
    unsafe_allow_html=True
)


if recommendation_confidence == "HIGH":

    st.write(
        "The recommendation is supported by strong "
        "root-cause evidence and multiple customer reviews."
    )

elif recommendation_confidence == "MEDIUM":

    st.write(
        "The recommendation has meaningful evidence, "
        "but additional customer evidence would improve confidence."
    )

else:

    st.write(
        "Evidence is currently limited. "
        "Treat this recommendation as an investigation priority "
        "rather than a confirmed product issue."
    )


# ============================================================
# RECOMMENDATIONS
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '🛠 What Should the Product Builder Improve?'
    '</div>',
    unsafe_allow_html=True
)

st.write(
    "These recommendations are generated from the "
    "identified problem, root cause and customer evidence."
)


for i, recommendation in enumerate(
    recommendations,
    1
):

    st.markdown(
        f"""
        <div class="recommendation-card">
        <b>{i}. {recommendation}</b>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# ROOT-CAUSE-SPECIFIC CUSTOMER EVIDENCE
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '💬 Evidence Supporting the Root Cause'
    '</div>',
    unsafe_allow_html=True
)


# ------------------------------------------------------------
# Product reviews
# ------------------------------------------------------------

product_reviews = reviews[
    reviews["parent_asin"].astype(str)
    == selected_product
].copy()


# ------------------------------------------------------------
# Convert text columns safely
# ------------------------------------------------------------

if "text" in product_reviews.columns:

    product_reviews["search_text"] = (
        product_reviews["title"]
        .fillna("")
        .astype(str)
        + " "
        + product_reviews["text"]
        .fillna("")
        .astype(str)
    ).str.lower()

else:

    product_reviews["search_text"] = (
        product_reviews["title"]
        .fillna("")
        .astype(str)
    ).str.lower()


# ------------------------------------------------------------
# Root cause keywords
# ------------------------------------------------------------

root_cause_keywords = {

    "Speaker Problems": [
        "speaker",
        "sound",
        "audio",
        "volume",
        "voice",
        "noise",
        "distortion"
    ],

    "Distortion / Noise": [
        "distortion",
        "noise",
        "static",
        "crackling",
        "buzz",
        "sound"
    ],

    "Bluetooth Problems": [
        "bluetooth",
        "pair",
        "pairing",
        "connect",
        "connection",
        "wireless"
    ],

    "Poor Image Quality": [
        "image",
        "picture",
        "photo",
        "video quality",
        "blurry",
        "blur"
    ],

    "Early Failure": [
        "stopped working",
        "failed",
        "failure",
        "died",
        "broke",
        "offline",
        "month",
        "week",
        "days",
        "lasted"
    ],

    "Update Failure": [
        "update",
        "updated",
        "firmware",
        "software update"
    ],

    "Connectivity": [
        "connect",
        "connection",
        "offline",
        "wifi",
        "wireless"
    ]
}


keywords = root_cause_keywords.get(
    root_cause,
    str(root_cause).lower().split()
)


# ------------------------------------------------------------
# Find evidence
# ------------------------------------------------------------

if keywords:

    pattern = "|".join(
        [
            str(k).lower()
            for k in keywords
        ]
    )

    root_evidence = product_reviews[
        product_reviews["search_text"].str.contains(
            pattern,
            regex=True,
            na=False
        )
    ].copy()

else:

    root_evidence = pd.DataFrame()


# ------------------------------------------------------------
# Negative evidence preferred
# ------------------------------------------------------------

if "label" in root_evidence.columns:

    negative_evidence = root_evidence[
        root_evidence["label"] == 0
    ].copy()

    if not negative_evidence.empty:

        root_evidence = negative_evidence


# ------------------------------------------------------------
# Sort by helpful votes
# ------------------------------------------------------------

if "helpful_vote" in root_evidence.columns:

    root_evidence = root_evidence.sort_values(
        "helpful_vote",
        ascending=False
    )


root_evidence = root_evidence.head(5)


# ============================================================
# DISPLAY ROOT CAUSE EVIDENCE
# ============================================================

if root_evidence.empty:

    st.warning(
        "No customer review could be confidently matched "
        "to this root cause."
    )

else:

    st.success(
        f"{len(root_evidence)} customer reviews "
        f"were found containing evidence related to "
        f"'{root_cause}'."
    )

    for _, review in root_evidence.iterrows():

        title = str(
            review.get(
                "title",
                "Customer Review"
            )
        )

        rating = review.get(
            "rating",
            "N/A"
        )

        helpful = review.get(
            "helpful_vote",
            0
        )

        text = str(
            review.get(
                "text",
                ""
            )
        )

        with st.expander(
            f"⭐ {rating} — {title}"
        ):

            st.write(text)

            st.caption(
                f"Helpful votes: {helpful}"
            )


# ============================================================
# PRIORITY ACTIONS
# ============================================================

st.divider()

st.markdown(
    '<div class="section-title">'
    '🎯 Priority Actions'
    '</div>',
    unsafe_allow_html=True
)


for i, action in enumerate(
    actions,
    1
):

    st.markdown(
        f"**{i}.** {action}"
    )


# ============================================================
# ANALYTICAL RECORD
# ============================================================

st.divider()

with st.expander(
    "🔧 View analytical record"
):

    st.dataframe(
        product_data,
        use_container_width=True
    )


# ============================================================
# FOOTER
# ============================================================

st.divider()

st.caption(
    "Product Intelligence System | "
    "Sentiment Analysis • Root Cause Analysis • "
    "Evidence Validation • Recommendation Engine"
)