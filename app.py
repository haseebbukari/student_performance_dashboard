import streamlit as st
import pandas as pd
import numpy as np
from charts import (
    plot_pie_chart, plot_histogram, plot_line_chart, plot_bar_chart,
    plot_scatter_plot, plot_box_plot, plot_heatmap, plot_area_chart,
    plot_count_plot, plot_violin_plot
)
from filters import apply_filters

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Students Performance Dashboard",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&display=swap');

    html, body, [class*="css"] { font-family: 'Poppins', sans-serif; }

    .main { background-color: #0f1117; }

    .kpi-card {
        background: linear-gradient(135deg, #1e2130, #2a2f45);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        border-left: 4px solid #4f8bf9;
        box-shadow: 0 4px 15px rgba(79,139,249,0.15);
    }
    .kpi-title { color: #a0aec0; font-size: 13px; text-transform: uppercase; letter-spacing: 1px; }
    .kpi-value { color: #ffffff; font-size: 28px; font-weight: 700; margin-top: 6px; }

    .section-header {
        font-size: 20px;
        font-weight: 600;
        color: #4f8bf9;
        border-bottom: 2px solid #4f8bf9;
        padding-bottom: 8px;
        margin: 30px 0 15px 0;
    }

    .stSidebar { background-color: #161b2e !important; }
    .stSidebar .stSelectbox label, .stSidebar .stMultiSelect label,
    .stSidebar .stSlider label, .stSidebar .stTextInput label {
        color: #a0aec0 !important; font-size: 13px;
    }
</style>
""", unsafe_allow_html=True)

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    df = pd.read_csv("data/StudentsPerformance.csv")
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_").str.replace("/", "_")
    df.dropna(inplace=True)
    df["average_score"] = df[["math_score", "reading_score", "writing_score"]].mean(axis=1).round(2)
    df["total_score"] = df["math_score"] + df["reading_score"] + df["writing_score"]
    df["grade"] = pd.cut(
        df["average_score"],
        bins=[0, 40, 55, 70, 85, 100],
        labels=["F", "D", "C", "B", "A"]
    )
    return df

df_raw = load_data()

# ── Sidebar Filters ───────────────────────────────────────────────────────────
st.sidebar.markdown("## 🔧 Dashboard Filters")
st.sidebar.markdown("---")

# 1. Category Filter – Gender
gender_options = ["All"] + sorted(df_raw["gender"].unique().tolist())
selected_gender = st.sidebar.selectbox("👤 Gender", gender_options)

# 2. Multi-Select – Race/Ethnicity
ethnicity_options = sorted(df_raw["race_ethnicity"].unique().tolist())
selected_ethnicity = st.sidebar.multiselect("🌍 Race/Ethnicity", ethnicity_options, default=ethnicity_options)

# 3. Category Filter – Parental Education
edu_options = ["All"] + sorted(df_raw["parental_level_of_education"].unique().tolist())
selected_edu = st.sidebar.selectbox("🎓 Parental Education", edu_options)

# 4. Category Filter – Lunch
lunch_options = ["All"] + sorted(df_raw["lunch"].unique().tolist())
selected_lunch = st.sidebar.selectbox("🍱 Lunch Type", lunch_options)

# 5. Category Filter – Test Preparation
prep_options = ["All"] + sorted(df_raw["test_preparation_course"].unique().tolist())
selected_prep = st.sidebar.selectbox("📚 Test Preparation", prep_options)

# 6. Numerical Range Slider – Math Score
math_min, math_max = int(df_raw["math_score"].min()), int(df_raw["math_score"].max())
math_range = st.sidebar.slider("📐 Math Score Range", math_min, math_max, (math_min, math_max))

# 7. Numerical Range Slider – Average Score
avg_min, avg_max = float(df_raw["average_score"].min()), float(df_raw["average_score"].max())
avg_range = st.sidebar.slider("📊 Average Score Range", avg_min, avg_max, (avg_min, avg_max))

# 8. Search / Text Filter
search_text = st.sidebar.text_input("🔍 Search (Parental Education keyword)")

# 9. Reset Button
if st.sidebar.button("🔄 Reset All Filters"):
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.markdown("<small style='color:#666'>SAP ID: 70175650 | EDA Project</small>", unsafe_allow_html=True)

# ── Apply Filters ─────────────────────────────────────────────────────────────
df = apply_filters(
    df_raw,
    gender=selected_gender,
    ethnicity=selected_ethnicity,
    edu=selected_edu,
    lunch=selected_lunch,
    prep=selected_prep,
    math_range=math_range,
    avg_range=avg_range,
    search_text=search_text
)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='background: linear-gradient(135deg, #1a1f35 0%, #2d3561 100%);
            padding: 30px; border-radius: 16px; margin-bottom: 30px;
            border: 1px solid #4f8bf9;'>
    <h1 style='color:#ffffff; margin:0; font-size:32px;'>🎓 Students Performance Dashboard</h1>
    <p style='color:#a0aec0; margin-top:8px; font-size:15px;'>
        Exploratory Data Analysis · Students Performance in Exams Dataset ·
        <span style='color:#4f8bf9;'>SAP ID: 70175650</span>
    </p>
</div>
""", unsafe_allow_html=True)

# ── KPI Cards ─────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5 = st.columns(5)

with k1:
    st.markdown(f"""<div class='kpi-card'>
        <div class='kpi-title'>Total Students</div>
        <div class='kpi-value'>{len(df)}</div>
    </div>""", unsafe_allow_html=True)

with k2:
    st.markdown(f"""<div class='kpi-card' style='border-left-color:#48bb78;'>
        <div class='kpi-title'>Avg Math Score</div>
        <div class='kpi-value'>{df['math_score'].mean():.1f}</div>
    </div>""", unsafe_allow_html=True)

with k3:
    st.markdown(f"""<div class='kpi-card' style='border-left-color:#ed8936;'>
        <div class='kpi-title'>Avg Reading</div>
        <div class='kpi-value'>{df['reading_score'].mean():.1f}</div>
    </div>""", unsafe_allow_html=True)

with k4:
    st.markdown(f"""<div class='kpi-card' style='border-left-color:#9f7aea;'>
        <div class='kpi-title'>Avg Writing</div>
        <div class='kpi-value'>{df['writing_score'].mean():.1f}</div>
    </div>""", unsafe_allow_html=True)

with k5:
    top_scorers = len(df[df["average_score"] >= 80])
    st.markdown(f"""<div class='kpi-card' style='border-left-color:#fc8181;'>
        <div class='kpi-title'>Top Scorers (≥80)</div>
        <div class='kpi-value'>{top_scorers}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Section 1: Distribution Charts ───────────────────────────────────────────
st.markdown("<div class='section-header'>📊 Distribution Analysis</div>", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    fig = plot_pie_chart(df)
    st.pyplot(fig)

with col2:
    fig = plot_histogram(df)
    st.pyplot(fig)

with col3:
    fig = plot_count_plot(df)
    st.pyplot(fig)

# ── Section 2: Comparison Charts ─────────────────────────────────────────────
st.markdown("<div class='section-header'>📈 Comparative Analysis</div>", unsafe_allow_html=True)

col4, col5 = st.columns(2)

with col4:
    fig = plot_bar_chart(df)
    st.pyplot(fig)

with col5:
    fig = plot_line_chart(df)
    st.pyplot(fig)

# ── Section 3: Relationship Charts ───────────────────────────────────────────
st.markdown("<div class='section-header'>🔗 Relationship & Spread Analysis</div>", unsafe_allow_html=True)

col6, col7 = st.columns(2)

with col6:
    fig = plot_scatter_plot(df)
    st.pyplot(fig)

with col7:
    fig = plot_heatmap(df)
    st.pyplot(fig)

# ── Section 4: Statistical Charts ────────────────────────────────────────────
st.markdown("<div class='section-header'>📉 Statistical Analysis</div>", unsafe_allow_html=True)

col8, col9, col10 = st.columns(3)

with col8:
    fig = plot_box_plot(df)
    st.pyplot(fig)

with col9:
    fig = plot_violin_plot(df)
    st.pyplot(fig)

with col10:
    fig = plot_area_chart(df)
    st.pyplot(fig)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(f"""
<div style='text-align:center; color:#555; font-size:12px;'>
    Students Performance Dashboard · EDA Project · SAP ID: 70175650 · University of Lahore<br>
    Dataset: Students Performance in Exams · Filtered Records: <strong style='color:#4f8bf9'>{len(df)}</strong> of {len(df_raw)}
</div>
""", unsafe_allow_html=True)
