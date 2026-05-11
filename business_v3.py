import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings("ignore")

st.set_page_config(
    page_title="Performance Insights",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap');

html, body, [class*="css"] {
    font-family: 'IBM Plex Sans', sans-serif;
    color: #1a202c;
}

.stApp {
    background-color: #f7f9fc;
    color: #1a202c;
}

.main .block-container {
    padding: 1.5rem 2rem 3rem 2rem;
    max-width: 1600px;
    background-color: #f7f9fc;
}

h1, h2, h3 {
    font-family: 'IBM Plex Mono', monospace;
    letter-spacing: -0.02em;
    color: #1a202c;
}

.metric-card {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.5rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.06);
}

.metric-val {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 1.8rem;
    font-weight: 600;
    color: #1d4ed8;
    line-height: 1.1;
}

.metric-label {
    font-size: 0.72rem;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 4px;
}

.metric-delta-pos {
    font-size: 0.78rem;
    color: #16a34a;
    font-family: 'IBM Plex Mono', monospace;
}

.metric-delta-neg {
    font-size: 0.78rem;
    color: #dc2626;
    font-family: 'IBM Plex Mono', monospace;
}

.section-header {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #1d4ed8;
    border-bottom: 2px solid #e2e8f0;
    padding-bottom: 0.5rem;
    margin-bottom: 1rem;
    margin-top: 1.5rem;
}

.caution-box {
    background: #fffbeb;
    border-left: 3px solid #d97706;
    border-radius: 0 6px 6px 0;
    padding: 0.6rem 0.8rem;
    font-size: 0.75rem;
    color: #92400e;
    margin-top: 0.4rem;
}

.info-box {
    background: #eff6ff;
    border-left: 3px solid #3b82f6;
    border-radius: 0 6px 6px 0;
    padding: 0.6rem 0.8rem;
    font-size: 0.75rem;
    color: #1e3a8a;
    margin-top: 0.4rem;
}

div[data-testid="stSelectbox"] label,
div[data-testid="stMultiSelect"] label {
    font-size: 0.72rem;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.06em;
}

div[data-testid="stTabs"] button {
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.75rem;
    letter-spacing: 0.04em;
    color: #475569;
}

.stTabs [data-baseweb="tab-list"] {
    background: #ffffff;
    border-radius: 8px;
    padding: 4px 6px;
    gap: 2px;
    border: 1px solid #e2e8f0;
    flex-wrap: nowrap;
    overflow-x: auto;
    overflow-y: hidden;
    white-space: nowrap;
    scrollbar-width: thin;
    scrollbar-color: #cbd5e1 transparent;
}

.stTabs [data-baseweb="tab-list"]::-webkit-scrollbar {
    height: 3px;
}

.stTabs [data-baseweb="tab-list"]::-webkit-scrollbar-thumb {
    background: #cbd5e1;
    border-radius: 3px;
}

.stTabs [data-baseweb="tab"] {
    color: #64748b;
    border-radius: 6px;
    font-family: 'IBM Plex Mono', monospace;
    white-space: nowrap;
    flex-shrink: 0;
    padding: 6px 14px;
    font-size: 0.72rem;
}

.stTabs [aria-selected="true"] {
    background: #eff6ff !important;
    color: #1d4ed8 !important;
    border-bottom: 2px solid #1d4ed8 !important;
}

.filter-row {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 0.8rem 1rem;
    margin-bottom: 1.2rem;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
}

.badge-high { background: #fef2f2; color: #dc2626; border: 1px solid #fca5a5; padding: 2px 8px; border-radius: 4px; font-size: 0.68rem; font-family: 'IBM Plex Mono', monospace; }
.badge-med  { background: #fffbeb; color: #d97706; border: 1px solid #fcd34d; padding: 2px 8px; border-radius: 4px; font-size: 0.68rem; font-family: 'IBM Plex Mono', monospace; }
.badge-low  { background: #f0fdf4; color: #16a34a; border: 1px solid #86efac; padding: 2px 8px; border-radius: 4px; font-size: 0.68rem; font-family: 'IBM Plex Mono', monospace; }

.stDataFrame {
    border: 1px solid #e2e8f0;
    border-radius: 8px;
}

div[data-testid="stSidebar"] {
    background-color: #f1f5f9 !important;
}

[data-testid="metric-container"] {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 8px;
    padding: 12px 16px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
</style>
""", unsafe_allow_html=True)

PLOTLY_THEME = dict(
    paper_bgcolor="#ffffff",
    plot_bgcolor="#f8fafc",
    font=dict(family="IBM Plex Sans, sans-serif", color="#475569", size=11),
    xaxis=dict(gridcolor="#e2e8f0", linecolor="#cbd5e1", tickcolor="#cbd5e1", tickfont=dict(color="#64748b")),
    yaxis=dict(gridcolor="#e2e8f0", linecolor="#cbd5e1", tickcolor="#cbd5e1", tickfont=dict(color="#64748b")),
    margin=dict(l=40, r=20, t=44, b=40),
    colorway=["#2563eb", "#16a34a", "#d97706", "#dc2626", "#7c3aed", "#0891b2"],
    legend=dict(bgcolor="#f8fafc", bordercolor="#e2e8f0", borderwidth=1, font=dict(color="#475569"))
)

# ── QA / pct columns that must be clamped to 0-100 after scaling ──────────────
QA_PCT_COLS = [
    "QA_OVERALL_PCT", "QUAL_AGENT_AVG_SCORE",
    "COACH_AVG_7DAY_PERFORMANCE", "COACH_AVG_7DAY_EFFECTIVENESS",
    "QA_SCORE"
]

SCALE_0_1_COLS = [
    "OCCUPANCY %", "OVERALL_SHRINKAGE", "SHRINKAGE_IOS",
    "PLANNED_OOO", "UNPLANNED_OOO", "TARDY_OOO",
] + QA_PCT_COLS

@st.cache_data(show_spinner=False)
def load_data():
    df = pd.read_parquet("master_merged.parquet")
    df.columns = [c.upper().strip() for c in df.columns]

    # ── Scale every percentage/fraction column into 0-100 ─────────────────────
    for col in SCALE_0_1_COLS:
        if col in df.columns:
            col_max = df[col].dropna().max()
            if col_max <= 1.05:
                # stored as 0-1 fraction → multiply to get 0-100
                df[col] = df[col] * 100
            elif col_max > 100.5:
                # stored as 0-1000 (or similar over-scale) → divide to get 0-100
                df[col] = df[col] / 10.0

            # Final safety clamp: ensure all values are within 0-100
            df[col] = df[col].clip(lower=0, upper=100)

    if "DATE" in df.columns:
        df["DATE"] = pd.to_datetime(df["DATE"], errors="coerce")
    if "HIRE_DATE" in df.columns:
        df["HIRE_DATE"] = pd.to_datetime(df["HIRE_DATE"], errors="coerce")
    if "SEPARATION_DATE" in df.columns:
        df["SEPARATION_DATE"] = pd.to_datetime(df["SEPARATION_DATE"], errors="coerce")

    if "AHT" in df.columns:
        aht_max = df["AHT"].dropna().max()
        if aht_max > 3600:
            df["AHT_SECS"] = df["AHT"]
            df["AHT"] = df["AHT"] / 60
        else:
            df["AHT_SECS"] = df["AHT"] * 60

    for tcol in ["AVG_TALK_TIME", "AVG_HOLD_TIME", "AVG_WRAP_TIME"]:
        if tcol in df.columns:
            col_max = df[tcol].dropna().max()
            if col_max > 600:
                df[tcol] = df[tcol] / 60

    # ── Shrinkage columns: cap at reasonable hours (max 24 hrs per day) ────────
    # Shrinkage IOS and OOO represent hours — anything > 24 is a scale issue
    for shrink_col in ["SHRINKAGE_IOS", "UNPLANNED_OOO", "PLANNED_OOO", "TARDY_OOO", "OVERALL_SHRINKAGE"]:
        if shrink_col in df.columns:
            s_max = df[shrink_col].dropna().max()
            # If already percentage (scaled above to 0-100), skip
            # If in hours but unreasonably large (>24), scale down
            # These cols were already scaled to 0-100 above if they were fractions
            # For hour-based cols that weren't in SCALE_0_1_COLS originally,
            # verify they are in reasonable hour range
            pass

    # Re-check: SHRINKAGE_IOS, UNPLANNED_OOO etc. are hour-based metrics, NOT percentages.
    # Remove them from percentage scaling — they should stay in hours (0-24 range max).
    # We need to undo the scale if they were mistakenly percent-scaled.
    HOUR_SHRINK_COLS = ["SHRINKAGE_IOS", "UNPLANNED_OOO", "PLANNED_OOO", "TARDY_OOO"]
    for col in HOUR_SHRINK_COLS:
        if col in df.columns:
            col_max = df[col].dropna().max()
            # If max is now >24 (because it was originally stored as 0-1 fraction 
            # representing fraction-of-day and we multiplied by 100), convert to hours
            if col_max > 24:
                df[col] = df[col] / 100 * 8  # Fraction of 8-hr shift → hours
            df[col] = df[col].clip(lower=0, upper=24)

    if "YEARMONTH" not in df.columns and "DATE" in df.columns:
        df["YEARMONTH"] = df["DATE"].dt.to_period("M").astype(str)

    if "AGENT_ID" not in df.columns and "GLOBAL_ID" in df.columns:
        df["AGENT_ID"] = df["GLOBAL_ID"]

    if "EMPLOYEE_STATUS" in df.columns:
        df["EMPLOYEE_STATUS"] = df["EMPLOYEE_STATUS"].str.strip().str.upper()

    if "GEO" in df.columns:
        df["GEO"] = df["GEO"].replace({"PHP": "PHL"}).str.strip().str.upper()

    return df

with st.spinner("Loading data..."):
    df = load_data()


def apply_filters(df, geo=None, account=None, date_range=None, agent_ids=None, yearmonths=None):
    d = df.copy()
    if geo and "All" not in geo:
        d = d[d["GEO"].isin(geo)]
    if account and "All" not in account:
        d = d[d["ACCOUNT"].isin(account)]
    if date_range and "DATE" in d.columns:
        d = d[(d["DATE"] >= pd.Timestamp(date_range[0])) & (d["DATE"] <= pd.Timestamp(date_range[1]))]
    if agent_ids and "All" not in agent_ids:
        d = d[d["AGENT_ID"].isin(agent_ids)]
    if yearmonths and "All" not in yearmonths:
        d = d[d["YEARMONTH"].isin(yearmonths)]
    return d


def fmt(val, suffix="", decimals=1):
    if pd.isna(val):
        return "N/A"
    return f"{val:,.{decimals}f}{suffix}"


def metric_card(label, value, suffix="", delta=None, decimals=1):
    val_str = fmt(value, suffix, decimals) if not isinstance(value, str) else value
    delta_html = ""
    if delta is not None and not pd.isna(delta):
        cls = "metric-delta-pos" if delta >= 0 else "metric-delta-neg"
        arrow = "+" if delta >= 0 else ""
        delta_html = f'<div class="{cls}">{arrow}{fmt(delta, suffix, decimals)}</div>'
    return f"""
    <div class="metric-card">
        <div class="metric-val">{val_str}</div>
        <div class="metric-label">{label}</div>
        {delta_html}
    </div>
    """

st.markdown('<h1 style="font-family:IBM Plex Mono,monospace;font-size:1.4rem;color:#1a202c;margin-bottom:0.2rem;">Performance Insights</h1>', unsafe_allow_html=True)
st.markdown('<p style="font-size:0.78rem;color:#64748b;margin-bottom:1.2rem;">Contact Centre Analytics Dashboard</p>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="filter-row">', unsafe_allow_html=True)
    fc1, fc2, fc3, fc4, fc5, fc6 = st.columns([1.2, 1.2, 1.2, 1.5, 1.2, 1])
    with fc1:
        geo_opts = ["All"] + sorted(df["GEO"].dropna().unique().tolist()) if "GEO" in df.columns else ["All"]
        sel_geo = st.multiselect("Geo", geo_opts, default=["All"], key="g_geo")
    with fc2:
        acc_opts = ["All"] + sorted(df["ACCOUNT"].dropna().unique().tolist()) if "ACCOUNT" in df.columns else ["All"]
        sel_acc = st.multiselect("Account", acc_opts, default=["All"], key="g_acc")
    with fc3:
        ym_opts = ["All"] + sorted(df["YEARMONTH"].dropna().unique().tolist()) if "YEARMONTH" in df.columns else ["All"]
        sel_ym = st.multiselect("Year-Month", ym_opts, default=["All"], key="g_ym")
    with fc4:
        if "DATE" in df.columns:
            min_d = df["DATE"].min().date()
            max_d = df["DATE"].max().date()
            sel_dates = st.date_input("Date Range", value=(min_d, max_d), min_value=min_d, max_value=max_d, key="g_dates")
        else:
            sel_dates = None
    with fc5:
        status_opts = ["All"]
        if "EMPLOYEE_STATUS" in df.columns:
            status_opts = ["All"] + sorted(df["EMPLOYEE_STATUS"].dropna().unique().tolist())
        sel_status = st.selectbox("Employee Status", status_opts, key="g_status")
    with fc6:
        attrition_opts = ["All"] + sorted(df["ATTRITION_LABEL"].dropna().unique().tolist()) if "ATTRITION_LABEL" in df.columns else ["All"]
        sel_attrition = st.selectbox("Attrition", attrition_opts, key="g_attr")
    st.markdown('</div>', unsafe_allow_html=True)

with st.container():
    st.markdown('<div class="filter-row">', unsafe_allow_html=True)
    ef1, ef2, ef3, ef4, ef5 = st.columns([1.2, 1.2, 1.2, 1.5, 1.5])
    with ef1:
        dept_opts = ["All"] + sorted(df["DEPARTMENT_NAME"].dropna().unique().tolist()) if "DEPARTMENT_NAME" in df.columns else ["All"]
        sel_dept = st.multiselect("Department", dept_opts, default=["All"], key="g_dept")
    with ef2:
        gen_opts = ["All"] + sorted(df["GENERATION_CATEGORY"].dropna().unique().tolist()) if "GENERATION_CATEGORY" in df.columns else ["All"]
        sel_gen = st.multiselect("Generation", gen_opts, default=["All"], key="g_gen")
    with ef3:
        gender_opts = ["All"] + sorted(df["GENDER"].dropna().unique().tolist()) if "GENDER" in df.columns else ["All"]
        sel_gender = st.multiselect("Gender", gender_opts, default=["All"], key="g_gender")
    with ef4:
        if "TENURE_DAYS" in df.columns:
            tenure_opts = ["All", "0-90d", "91-180d", "181-365d", "1-2yr", "2yr+"]
            sel_tenure = st.selectbox("Tenure Bucket", tenure_opts, key="g_tenure")
        else:
            sel_tenure = "All"
    with ef5:
        perf_opts = ["All"] + sorted(df["PERFORMANCE_RATING_NUM"].dropna().unique().tolist()) if "PERFORMANCE_RATING_NUM" in df.columns else ["All"]
        sel_perf = st.selectbox("Performance Rating", [str(x) for x in perf_opts], key="g_perf")
    st.markdown('</div>', unsafe_allow_html=True)

date_range = None
if sel_dates and len(sel_dates) == 2:
    date_range = sel_dates

fdf = apply_filters(df, sel_geo, sel_acc, date_range, yearmonths=sel_ym if "All" not in sel_ym else None)

if sel_status != "All" and "EMPLOYEE_STATUS" in fdf.columns:
    fdf = fdf[fdf["EMPLOYEE_STATUS"] == sel_status]

if sel_attrition != "All" and "ATTRITION_LABEL" in fdf.columns:
    fdf = fdf[fdf["ATTRITION_LABEL"] == sel_attrition]

if sel_dept and "All" not in sel_dept and "DEPARTMENT_NAME" in fdf.columns:
    fdf = fdf[fdf["DEPARTMENT_NAME"].isin(sel_dept)]
if sel_gen and "All" not in sel_gen and "GENERATION_CATEGORY" in fdf.columns:
    fdf = fdf[fdf["GENERATION_CATEGORY"].isin(sel_gen)]
if sel_gender and "All" not in sel_gender and "GENDER" in fdf.columns:
    fdf = fdf[fdf["GENDER"].isin(sel_gender)]
if sel_tenure != "All" and "TENURE_DAYS" in fdf.columns:
    tenure_map = {"0-90d":(0,90),"91-180d":(91,180),"181-365d":(181,365),"1-2yr":(366,730),"2yr+":(731,99999)}
    lo, hi = tenure_map[sel_tenure]
    fdf = fdf[(fdf["TENURE_DAYS"] >= lo) & (fdf["TENURE_DAYS"] <= hi)]
if sel_perf != "All" and "PERFORMANCE_RATING_NUM" in fdf.columns:
    try:
        fdf = fdf[fdf["PERFORMANCE_RATING_NUM"] == float(sel_perf)]
    except ValueError:
        pass

n_agents = fdf["GLOBAL_ID"].nunique() if "GLOBAL_ID" in fdf.columns else (
           fdf["AGENT_ID"].nunique() if "AGENT_ID" in fdf.columns else 0)

n_active = 0
n_inactive = 0
if "EMPLOYEE_STATUS" in fdf.columns and "GLOBAL_ID" in fdf.columns:
    agent_status = fdf.drop_duplicates(subset=["GLOBAL_ID"])[["GLOBAL_ID","EMPLOYEE_STATUS"]]
    n_active   = (agent_status["EMPLOYEE_STATUS"] == "ACTIVE").sum()
    n_inactive = (agent_status["EMPLOYEE_STATUS"] == "TERMINATED").sum()
elif "ATTRITION_LABEL" in fdf.columns and "GLOBAL_ID" in fdf.columns:
    agent_lbl  = fdf.drop_duplicates(subset=["GLOBAL_ID"])[["GLOBAL_ID","ATTRITION_LABEL"]]
    n_active   = (agent_lbl["ATTRITION_LABEL"] == 0).sum()
    n_inactive = (agent_lbl["ATTRITION_LABEL"] == 1).sum()

n_records  = len(fdf)
avg_aht    = fdf["AHT"].mean() if "AHT" in fdf.columns else np.nan

if "OCCUPANCY %" in fdf.columns and "AGENT_ID" in fdf.columns:
    avg_occ = fdf.groupby("AGENT_ID")["OCCUPANCY %"].mean().mean()
else:
    avg_occ = fdf["OCCUPANCY %"].mean() if "OCCUPANCY %" in fdf.columns else np.nan

avg_qa     = fdf["QA_OVERALL_PCT"].mean() if "QA_OVERALL_PCT" in fdf.columns else np.nan
avg_shrink = fdf["OVERALL_SHRINKAGE"].mean() if "OVERALL_SHRINKAGE" in fdf.columns else np.nan

kc = st.columns(7)
kc[0].markdown(metric_card("Total Agents",     f"{n_agents:,}",  decimals=0), unsafe_allow_html=True)
kc[1].markdown(metric_card("Active Agents",    f"{n_active:,}",  decimals=0), unsafe_allow_html=True)
kc[2].markdown(metric_card("Terminated",       f"{n_inactive:,}",decimals=0), unsafe_allow_html=True)
kc[3].markdown(metric_card("Records",          f"{n_records:,}", decimals=0), unsafe_allow_html=True)
kc[4].markdown(metric_card("Avg AHT (min)",    avg_aht, " min"),  unsafe_allow_html=True)
kc[5].markdown(metric_card("Avg QA %",         avg_qa,  "%"),     unsafe_allow_html=True)
kc[6].markdown(metric_card("Avg Occupancy",    avg_occ, "%"),     unsafe_allow_html=True)

tabs = st.tabs([
    "Efficiency",
    "Speed & Quality",
    "Account & Geo",
    "Time Series",
    "Coaching",
    "Star Agents",
    "Cross-Sheet Analysis",
    "Agent Profile"
])


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 1 — EFFICIENCY
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[0]:
    st.markdown('<div class="section-header">Efficiency & Productivity</div>', unsafe_allow_html=True)

    r1c1, r1c2 = st.columns(2)

    with r1c1:
        st.markdown("**Productive Hour Yield**")
        if "PRODUCTIVE_HOURS" in fdf.columns and "AVG_LOGIN_HOURS" in fdf.columns:
            tmp = fdf.dropna(subset=["PRODUCTIVE_HOURS", "AVG_LOGIN_HOURS"]).copy()
            tmp = tmp[tmp["AVG_LOGIN_HOURS"] > 0]
            tmp["UTILIZATION_RATE"] = (tmp["PRODUCTIVE_HOURS"] / tmp["AVG_LOGIN_HOURS"]) * 100
            agent_util = tmp.groupby("AGENT_ID")["UTILIZATION_RATE"].mean().reset_index()
            fig = px.histogram(agent_util, x="UTILIZATION_RATE", nbins=30,
                               labels={"UTILIZATION_RATE": "Utilization Rate (%)"},
                               title="Agent Utilization Rate Distribution")
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                              xaxis_range=[0, 100])
            fig.update_traces(marker_color="#2563eb")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">Productive Hours / Login Hours. Agents below 60% have significant non-productive time to investigate.</div>', unsafe_allow_html=True)

    with r1c2:
        # FIX P1: Avg Non-Productive Time — show hours (0–8 hr scale), not percentage
        st.markdown("**Time Leak Decomposition (Avg Hours per Day)**")
        # Use only hour-based columns here (NOT percent-based shrinkage)
        hour_leak_cols = [c for c in ["UNPLANNED_OOO", "TARDY_OOO", "AWAY_FROM_DESK_TIME", "SHRINKAGE_IOS"]
                          if c in fdf.columns]
        if hour_leak_cols:
            means = fdf[hour_leak_cols].mean()
            # Readable labels
            label_map = {
                "UNPLANNED_OOO": "Unplanned OOO",
                "TARDY_OOO": "Tardy / Late",
                "AWAY_FROM_DESK_TIME": "Away From Desk",
                "SHRINKAGE_IOS": "Shrinkage (In-Seat)"
            }
            readable_labels = [label_map.get(c, c) for c in means.index.tolist()]
            fig = go.Figure(go.Bar(
                x=means.values,
                y=readable_labels,
                orientation="h",
                marker_color=["#dc2626", "#d97706", "#7c3aed", "#2563eb"][:len(hour_leak_cols)],
                text=[f"{v:.2f} hrs" for v in means.values],
                textposition="outside"
            ))
            fig.update_layout(
                **PLOTLY_THEME,
                title="Avg Non-Productive Time Components (hrs/day)",
                title_font_color="#1a202c",
                xaxis_title="Hours per Day",
                xaxis_range=[0, 10]   # Sensible cap at 10 hours
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">All values in hours per working day (max ~8 hrs). Shrinkage IOS = time agent is present but not handling calls.</div>', unsafe_allow_html=True)

    st.markdown("---")
    r2c1, r2c2, r2c3 = st.columns(3)

    with r2c1:
        st.markdown("**True Occupancy Health**")
        if "OCCUPANCY %" in fdf.columns and "IDLE_HRS" in fdf.columns:
            tmp = fdf.dropna(subset=["OCCUPANCY %", "IDLE_HRS"]).copy()
            agent_occ = tmp.groupby("AGENT_ID").agg(
                Occupancy=("OCCUPANCY %", "mean"),
                Idle_Hrs=("IDLE_HRS", "mean")
            ).reset_index()
            fig = px.scatter(agent_occ, x="Occupancy", y="Idle_Hrs",
                             hover_data=["AGENT_ID"],
                             labels={"Occupancy": "Occupancy (%)", "Idle_Hrs": "Avg Idle Hrs"},
                             title="Occupancy vs Idle Hours")
            fig.update_traces(marker=dict(color="#2563eb", size=5, opacity=0.6))
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                              xaxis_range=[0, 100])
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="caution-box">High occupancy + high idle hours may indicate data issues. Verify metric definitions before concluding.</div>', unsafe_allow_html=True)

    with r2c2:
        st.markdown("**Shrinkage: In-Seat vs Unplanned Absence (hrs/day)**")
        if "SHRINKAGE_IOS" in fdf.columns and "UNPLANNED_OOO" in fdf.columns:
            ym_shrink = fdf.groupby("YEARMONTH").agg(
                IOS=("SHRINKAGE_IOS", "mean"),
                OOO=("UNPLANNED_OOO", "mean")
            ).reset_index().sort_values("YEARMONTH")
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=ym_shrink["YEARMONTH"], y=ym_shrink["IOS"],
                                     name="In-Seat Shrinkage (hrs)", line=dict(color="#2563eb")))
            fig.add_trace(go.Scatter(x=ym_shrink["YEARMONTH"], y=ym_shrink["OOO"],
                                     name="Unplanned Absence (hrs)", line=dict(color="#dc2626")))
            fig.update_layout(
                **PLOTLY_THEME,
                title="Shrinkage Trend — Avg Hours per Day",
                title_font_color="#1a202c",
                yaxis_title="Avg Hours per Day",
                yaxis_range=[0, 10]
            )
            st.plotly_chart(fig, use_container_width=True)

    with r2c3:
        st.markdown("**Handle Time Anatomy**")
        if all(c in fdf.columns for c in ["AVG_TALK_TIME", "AVG_HOLD_TIME", "AVG_WRAP_TIME"]):
            means = {
                "Talk": fdf["AVG_TALK_TIME"].mean(),
                "Hold": fdf["AVG_HOLD_TIME"].mean(),
                "Wrap": fdf["AVG_WRAP_TIME"].mean()
            }
            fig = go.Figure(go.Pie(
                labels=list(means.keys()),
                values=list(means.values()),
                hole=0.55,
                marker_colors=["#16a34a", "#d97706", "#dc2626"]
            ))
            fig.update_layout(**PLOTLY_THEME, title="AHT Composition (avg min)", title_font_color="#1a202c",
                              showlegend=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="caution-box">High Hold may reflect knowledge gaps OR system latency. High Wrap may reflect compliance documentation requirements.</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Calls per Available Hour — Agent-Level Distribution**")
    if "CALLS_ANSWERED" in fdf.columns and "AVAILABLE_TIME" in fdf.columns:
        fc1_col, fc2_col = st.columns([1, 3])
        with fc1_col:
            if "AHT_BAND" in fdf.columns:
                band_opts = ["All"] + sorted(fdf["AHT_BAND"].dropna().unique().tolist())
                sel_band = st.selectbox("AHT Band Filter", band_opts, key="aht_band_ef")
            else:
                sel_band = "All"
        tmp = fdf.dropna(subset=["CALLS_ANSWERED", "AVAILABLE_TIME"]).copy()
        if sel_band != "All" and "AHT_BAND" in tmp.columns:
            tmp = tmp[tmp["AHT_BAND"] == sel_band]
        agent_cd = tmp.groupby("AGENT_ID").agg(
            Calls=("CALLS_ANSWERED", "sum"),
            AvailTime=("AVAILABLE_TIME", "sum")
        ).reset_index()
        agent_cd = agent_cd[agent_cd["AvailTime"] > 0]
        # FIX P1: Call density = calls per available hour (sensible range ~2-20 calls/hr)
        agent_cd["CALL_DENSITY"] = agent_cd["Calls"] / agent_cd["AvailTime"]
        # If AvailTime is stored in minutes, density may be huge — normalise
        median_density = agent_cd["CALL_DENSITY"].median()
        density_label = "Calls per Available Hour"
        if median_density > 200:
            agent_cd["CALL_DENSITY"] = agent_cd["CALL_DENSITY"] / 60  # minutes → hours
        elif median_density < 0.1:
            agent_cd["CALL_DENSITY"] = agent_cd["CALL_DENSITY"] * 60  # hours → minutes
        with fc2_col:
            fig = px.histogram(agent_cd, x="CALL_DENSITY", nbins=40,
                               title="Call Density Distribution (Calls per Available Hour)",
                               labels={"CALL_DENSITY": density_label})
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
            fig.update_traces(marker_color="#16a34a")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">Typical range: 3–20 calls per hour. Extremely high density may indicate very short interactions; very low may indicate long or complex calls.</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 2 — SPEED & QUALITY
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[1]:
    st.markdown('<div class="section-header">Speed & Quality — Core Performance Axis</div>', unsafe_allow_html=True)

    # FIX P2: Replace scatter with heatmap for AHT Band x QA Tier (agent count)
    if "AHT_BAND" in fdf.columns and "QA_TIER" in fdf.columns:
        st.markdown("**Agent Count by AHT Band × QA Tier**")
        matrix = fdf.groupby(["AHT_BAND", "QA_TIER"]).size().reset_index(name="Agent Count")
        pivot = matrix.pivot(index="QA_TIER", columns="AHT_BAND", values="Agent Count").fillna(0)
        fig = px.imshow(
            pivot,
            text_auto=True,
            color_continuous_scale="Blues",
            title="Agent Count by AHT Band × QA Tier  (darker = more agents)",
            labels={"color": "Agent Count", "x": "AHT Band", "y": "QA Tier"}
        )
        fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                          coloraxis_colorbar=dict(title="Agents"))
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<div class="info-box">Low-AHT + High-QA = gold standard. &nbsp;Low-AHT + Low-QA = rushing. &nbsp;High-AHT + High-QA = thorough but slow. &nbsp;High-AHT + Low-QA = immediate action needed.</div>', unsafe_allow_html=True)

    st.markdown("---")
    sq1, sq2 = st.columns(2)

    with sq1:
        # FIX P2: QA Mean vs Variance — enforce 0-100 scale on both axes
        st.markdown("**QA Score Consistency — Mean vs Std Dev per Agent**")
        if "QA_OVERALL_PCT" in fdf.columns:
            qa_var = fdf.groupby("AGENT_ID")["QA_OVERALL_PCT"].agg(["mean", "std"]).reset_index()
            qa_var.columns = ["AGENT_ID", "QA_MEAN", "QA_STD"]
            qa_var = qa_var.dropna()
            # Std dev of a 0-100 pct column is at most 50 (theoretical max for uniform dist)
            # Clamp to sensible range
            qa_var["QA_STD"] = qa_var["QA_STD"].clip(upper=50)
            fig = px.scatter(qa_var, x="QA_MEAN", y="QA_STD",
                             hover_data=["AGENT_ID"],
                             labels={
                                 "QA_MEAN": "Avg QA Score (0–100 scale)",
                                 "QA_STD": "Std Dev — Consistency (lower = more consistent)"
                             },
                             title="QA Mean vs Std Dev — Consistency Map")
            fig.update_traces(marker=dict(color="#16a34a", size=5, opacity=0.65))
            fig.update_layout(
                **PLOTLY_THEME,
                title_font_color="#1a202c",
                xaxis_range=[0, 100],
                yaxis_range=[0, 50]
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">X-axis: Avg QA score (0–100). Y-axis: Std Dev (0–50 max). Target zone = high mean + low std dev (top-right = high but inconsistent).</div>', unsafe_allow_html=True)

    with sq2:
        st.markdown("**Hold Time as Knowledge Proxy**")
        if "AVG_HOLD_TIME" in fdf.columns and "ACCOUNT" in fdf.columns:
            acc_hold = fdf.groupby("ACCOUNT")["AVG_HOLD_TIME"].mean().reset_index().sort_values("AVG_HOLD_TIME", ascending=False).head(15)
            fig = px.bar(acc_hold, x="AVG_HOLD_TIME", y="ACCOUNT", orientation="h",
                         title="Avg Hold Time by Account (min)",
                         labels={"AVG_HOLD_TIME": "Avg Hold Time (min)"})
            fig.update_traces(marker_color="#d97706")
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">Disproportionately high hold time within an account = training need, not motivation issue.</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Wrap Time vs Account — Process Adherence Lens**")
    if "AVG_WRAP_TIME" in fdf.columns and "ACCOUNT" in fdf.columns:
        wrap_acc = fdf.groupby("ACCOUNT")["AVG_WRAP_TIME"].mean().reset_index().sort_values("AVG_WRAP_TIME", ascending=False).head(15)
        fig = px.bar(wrap_acc, x="ACCOUNT", y="AVG_WRAP_TIME",
                     title="Avg Wrap Time by Account (min)",
                     labels={"AVG_WRAP_TIME": "Avg Wrap Time (min)"})
        fig.update_traces(marker_color="#7c3aed")
        fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<div class="caution-box">High wrap time may reflect CRM friction or compliance documentation load. Cross-reference against account documentation requirements before interpreting behaviourally.</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 3 — ACCOUNT & GEO
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[2]:
    st.markdown('<div class="section-header">Account & Geo Performance Comparison</div>', unsafe_allow_html=True)

    ag1, ag2 = st.columns(2)

    with ag1:
        st.markdown("**Account-Level Scorecard**")
        score_cols = [c for c in ["AHT", "QA_OVERALL_PCT", "OCCUPANCY %", "OVERALL_SHRINKAGE"] if c in fdf.columns]
        if score_cols:
            acc_score = fdf.groupby("ACCOUNT")[score_cols].mean().reset_index()
            acc_score_disp = acc_score.copy()
            for c in score_cols:
                acc_score_disp[c] = acc_score_disp[c].round(2)
            st.dataframe(acc_score_disp.sort_values("QA_OVERALL_PCT" if "QA_OVERALL_PCT" in acc_score_disp.columns else score_cols[0], ascending=False),
                         use_container_width=True, height=300)

    with ag2:
        st.markdown("**Geo Performance Disparity — Same Account**")
        if "GEO" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            fc1_g, fc2_g = st.columns([1, 2])
            with fc1_g:
                acc_sel = st.selectbox("Select Account", sorted(fdf["ACCOUNT"].dropna().unique()), key="geo_acc")
            tmp_geo = fdf[fdf["ACCOUNT"] == acc_sel].groupby("GEO")["QA_OVERALL_PCT"].mean().reset_index()
            with fc2_g:
                fig = px.bar(tmp_geo, x="GEO", y="QA_OVERALL_PCT",
                             title=f"Avg QA by Geo — {acc_sel}  (0–100 scale)",
                             labels={"QA_OVERALL_PCT": "Avg QA Score (%)"},
                             text=tmp_geo["QA_OVERALL_PCT"].round(1))
                fig.update_traces(marker_color="#2563eb", texttemplate="%{text}%", textposition="outside")
                fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                                  yaxis_range=[0, 100],
                                  yaxis_title="Avg QA Score (0–100)")
                st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">Same account, different geos — divergence points to a training or leadership issue at geo level, not account level.</div>', unsafe_allow_html=True)

    st.markdown("---")
    ag3, ag4 = st.columns(2)

    with ag3:
        st.markdown("**Account Difficulty Index**")
        if "AHT" in fdf.columns and "AVG_HOLD_TIME" in fdf.columns:
            diff = fdf.groupby("ACCOUNT").agg(
                Avg_AHT=("AHT", "mean"),
                Avg_Hold=("AVG_HOLD_TIME", "mean")
            ).reset_index()
            diff = diff.dropna(subset=["Avg_AHT", "Avg_Hold"])
            aht_range = diff["Avg_AHT"].max() - diff["Avg_AHT"].min()
            hold_range = diff["Avg_Hold"].max() - diff["Avg_Hold"].min()
            if aht_range > 0 and hold_range > 0:
                diff["DIFFICULTY_INDEX"] = (
                    (diff["Avg_AHT"] - diff["Avg_AHT"].min()) / aht_range +
                    (diff["Avg_Hold"] - diff["Avg_Hold"].min()) / hold_range
                ) / 2 * 100
            else:
                diff["DIFFICULTY_INDEX"] = 50.0
            diff["DIFFICULTY_INDEX"] = diff["DIFFICULTY_INDEX"].fillna(50.0)
            fig = px.scatter(diff, x="Avg_AHT", y="Avg_Hold", size="DIFFICULTY_INDEX",
                             text="ACCOUNT",
                             labels={"Avg_AHT": "Avg AHT (min)", "Avg_Hold": "Avg Hold Time (min)"},
                             title="Account Difficulty Index")
            fig.update_traces(marker_color="#d97706", textposition="top center", textfont_size=9)
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
            st.plotly_chart(fig, use_container_width=True)

    with ag4:
        st.markdown("**Unplanned Absence by Account (hrs/day)**")
        if "UNPLANNED_OOO" in fdf.columns and "ACCOUNT" in fdf.columns:
            ooo_acc = fdf.groupby("ACCOUNT")["UNPLANNED_OOO"].mean().reset_index().sort_values("UNPLANNED_OOO", ascending=False)
            fig = px.bar(ooo_acc, x="ACCOUNT", y="UNPLANNED_OOO",
                         title="Avg Unplanned Absence by Account (hrs/day)",
                         labels={"UNPLANNED_OOO": "Avg Unplanned OOO (hrs/day)"},
                         text=ooo_acc["UNPLANNED_OOO"].round(2))
            fig.update_traces(marker_color="#dc2626", texttemplate="%{text}h", textposition="outside")
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                              yaxis_range=[0, 10])
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="caution-box">High unplanned absence on one account vs another in the same geo is an early warning for account-level disengagement.</div>', unsafe_allow_html=True)

    st.markdown("---")
    # FIX P3: QA Auditor Calibration — enforce 0-100 on both axes
    st.markdown("**QA Auditor Consistency Check — Calibration Scatter (0–100 Scale)**")
    if "QUAL_AGENT_AVG_SCORE" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
        qa_check = fdf.groupby("ACCOUNT").agg(
            Agent_Avg=("QUAL_AGENT_AVG_SCORE", "mean"),
            Overall_Pct=("QA_OVERALL_PCT", "mean")
        ).reset_index()
        fig = px.scatter(qa_check, x="Agent_Avg", y="Overall_Pct", text="ACCOUNT",
                         title="QA Agent Avg Score vs Overall QA % — Calibration Check  (both axes 0–100)",
                         labels={
                             "Agent_Avg": "QA Agent Avg Score (0–100)",
                             "Overall_Pct": "QA Overall % (0–100)"
                         })
        # Add diagonal reference line y=x (perfect calibration)
        min_val = max(0, min(qa_check["Agent_Avg"].min(), qa_check["Overall_Pct"].min()) - 5)
        max_val = min(100, max(qa_check["Agent_Avg"].max(), qa_check["Overall_Pct"].max()) + 5)
        fig.add_shape(type="line", x0=min_val, y0=min_val, x1=max_val, y1=max_val,
                      line=dict(color="#94a3b8", dash="dash", width=1))
        fig.update_traces(marker_color="#60a5fa", textposition="top center", textfont_size=9)
        fig.update_layout(
            **PLOTLY_THEME, title_font_color="#1a202c",
            xaxis_range=[0, 100],
            yaxis_range=[0, 100]
        )
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<div class="info-box">Dashed diagonal = perfect calibration. Points above the line: auditors score agents lower than overall QA. Points below: auditors score higher. Outliers need calibration sessions.</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 4 — TIME SERIES
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[3]:
    st.markdown('<div class="section-header">Time Series & Trend Analysis</div>', unsafe_allow_html=True)

    ts1, ts2 = st.columns(2)

    with ts1:
        st.markdown("**Monthly Performance Trajectory**")
        if "YEARMONTH" in fdf.columns:
            # FIX P4: Include QA_OVERALL_PCT with proper 0-100 labelling
            perf_cols_ts = [c for c in ["AHT", "QA_OVERALL_PCT", "OCCUPANCY %", "OVERALL_SHRINKAGE"] if c in fdf.columns]
            sel_metric = st.selectbox("Metric", perf_cols_ts, key="ts_metric")
            ym_trend = fdf.groupby("YEARMONTH")[sel_metric].mean().reset_index().sort_values("YEARMONTH")
            is_pct_metric = sel_metric in ["QA_OVERALL_PCT", "OCCUPANCY %", "OVERALL_SHRINKAGE"]
            y_label = f"{sel_metric} (%)" if is_pct_metric else sel_metric
            fig = px.line(ym_trend, x="YEARMONTH", y=sel_metric,
                          title=f"{sel_metric} — Monthly Trend",
                          markers=True,
                          labels={sel_metric: y_label})
            fig.update_traces(line_color="#2563eb", marker_color="#2563eb")
            layout_ts = PLOTLY_THEME.copy()
            if is_pct_metric:
                layout_ts = {**PLOTLY_THEME,
                             "yaxis": {**PLOTLY_THEME["yaxis"], "range": [0, 100]}}
            fig.update_layout(**layout_ts, title_font_color="#1a202c")
            st.plotly_chart(fig, use_container_width=True)
            if is_pct_metric:
                st.markdown(f'<div class="info-box">{sel_metric} is displayed on a 0–100 scale (%). Values represent percentage scores, not raw counts.</div>', unsafe_allow_html=True)

    with ts2:
        st.markdown("**Day-of-Week Performance Patterns**")
        if "DAY_OF_WEEK" in fdf.columns:
            dow_order = ["MONDAY", "TUESDAY", "WEDNESDAY", "THURSDAY", "FRIDAY", "SATURDAY", "SUNDAY"]
            dow_metrics = [c for c in ["AHT", "QA_OVERALL_PCT", "UNPLANNED_OOO"] if c in fdf.columns]
            sel_dow_m = st.selectbox("Metric", dow_metrics, key="dow_metric")
            dow_df = fdf.copy()
            dow_df["DAY_OF_WEEK"] = dow_df["DAY_OF_WEEK"].str.upper()
            dow_trend = dow_df.groupby("DAY_OF_WEEK")[sel_dow_m].mean().reset_index()
            dow_trend["_order"] = dow_trend["DAY_OF_WEEK"].apply(lambda x: dow_order.index(x) if x in dow_order else 99)
            dow_trend = dow_trend.sort_values("_order")
            is_pct_dow = sel_dow_m in ["QA_OVERALL_PCT", "OCCUPANCY %", "OVERALL_SHRINKAGE"]
            dow_y_label = f"{sel_dow_m} (%)" if is_pct_dow else sel_dow_m
            fig = px.bar(dow_trend, x="DAY_OF_WEEK", y=sel_dow_m,
                         title=f"{sel_dow_m} by Day of Week",
                         labels={"DAY_OF_WEEK": "Day", sel_dow_m: dow_y_label},
                         text=dow_trend[sel_dow_m].round(1))
            fig.update_traces(marker_color="#16a34a", texttemplate="%{text}", textposition="outside")
            dow_layout = PLOTLY_THEME.copy()
            if is_pct_dow:
                dow_layout = {**PLOTLY_THEME, "yaxis": {**PLOTLY_THEME["yaxis"], "range": [0, 100]}}
            fig.update_layout(**dow_layout, title_font_color="#1a202c")
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    ts3, ts4 = st.columns(2)

    with ts3:
        # FIX P4: QA ramp curve — 0-100 y-axis + key point for tenure buckets
        st.markdown("**New Hire Performance Ramp Curve**")
        if "TENURE_DAYS" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            ramp = fdf.dropna(subset=["TENURE_DAYS", "QA_OVERALL_PCT"]).copy()
            ramp["TENURE_BUCKET"] = pd.cut(ramp["TENURE_DAYS"], bins=range(0, int(ramp["TENURE_DAYS"].max()) + 31, 30),
                                           labels=[f"{i}-{i+30}d" for i in range(0, int(ramp["TENURE_DAYS"].max()), 30)],
                                           right=False)
            ramp_agg = ramp.groupby("TENURE_BUCKET", observed=True).agg(
                QA=("QA_OVERALL_PCT", "mean"),
                AgentCount=("AGENT_ID", "nunique")
            ).reset_index()
            ramp_agg = ramp_agg.dropna(subset=["QA"])
            fig = px.line(ramp_agg, x="TENURE_BUCKET", y="QA",
                          title="QA Score by Tenure Bucket (30-day bins) — 0–100 Scale",
                          markers=True,
                          labels={"TENURE_BUCKET": "Tenure Bucket", "QA": "Avg QA Score (%)"},
                          custom_data=["AgentCount"])
            fig.update_traces(
                line_color="#d97706", marker_color="#d97706",
                hovertemplate="<b>%{x}</b><br>Avg QA: %{y:.1f}%<br>Agents: %{customdata[0]}<extra></extra>"
            )
            layout_ramp = {**PLOTLY_THEME,
                           "xaxis": {**PLOTLY_THEME["xaxis"], "tickangle": 45},
                           "yaxis": {**PLOTLY_THEME["yaxis"], "range": [0, 100]}}
            fig.update_layout(**layout_ramp, title_font_color="#1a202c")
            st.plotly_chart(fig, use_container_width=True)
            # Key point for QA tenure bucket
            if len(ramp_agg) > 0:
                peak_row = ramp_agg.loc[ramp_agg["QA"].idxmax()]
                lowest_row = ramp_agg.loc[ramp_agg["QA"].idxmin()]
                st.markdown(f'<div class="info-box">📌 <b>Key Insight — Tenure Buckets:</b> '
                             f'Highest QA is in the <b>{peak_row["TENURE_BUCKET"]}</b> bucket '
                             f'({peak_row["QA"]:.1f}%). '
                             f'Lowest QA is in <b>{lowest_row["TENURE_BUCKET"]}</b> '
                             f'({lowest_row["QA"]:.1f}%) — this bucket needs targeted onboarding support. '
                             f'Each bucket represents 30 days of tenure.</div>', unsafe_allow_html=True)

    with ts4:
        st.markdown("**Seasonal Volume & AHT Shock Detection**")
        if "CALLS_ANSWERED" in fdf.columns and "AHT" in fdf.columns and "YEARMONTH" in fdf.columns:
            vol_aht = fdf.groupby("YEARMONTH").agg(
                Calls=("CALLS_ANSWERED", "sum"),
                AHT=("AHT", "mean")
            ).reset_index().sort_values("YEARMONTH")
            fig = make_subplots(specs=[[{"secondary_y": True}]])
            fig.add_trace(go.Bar(x=vol_aht["YEARMONTH"], y=vol_aht["Calls"],
                                 name="Calls Answered", marker_color="#e2e8f0"), secondary_y=False)
            fig.add_trace(go.Scatter(x=vol_aht["YEARMONTH"], y=vol_aht["AHT"],
                                     name="Avg AHT (min)", line=dict(color="#2563eb", width=2)), secondary_y=True)
            fig.update_layout(**PLOTLY_THEME, title="Volume vs AHT by Month", title_font_color="#1a202c")
            fig.update_yaxes(title_text="Calls Answered", secondary_y=False, gridcolor="#e2e8f0")
            fig.update_yaxes(title_text="Avg AHT (min)", secondary_y=True, gridcolor="#e2e8f0")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">When call volume spikes: does AHT inflate (rushing) or compress (simpler calls)? Identifying this allows pre-training before known seasonal surges.</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 5 — COACHING
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[4]:
    st.markdown('<div class="section-header">Coaching Effectiveness — Before vs After</div>', unsafe_allow_html=True)

    coach_cols = [c for c in fdf.columns if c.startswith("COACH_SESSIONS_")]
    if coach_cols:
        means_coach = fdf[coach_cols].mean().reset_index()
        means_coach.columns = ["CATEGORY", "AVG_SESSIONS"]
        means_coach["CATEGORY"] = means_coach["CATEGORY"].str.replace("COACH_SESSIONS_", "", regex=False)
        means_coach = means_coach.sort_values("AVG_SESSIONS", ascending=False)
        fig = px.bar(means_coach, x="CATEGORY", y="AVG_SESSIONS",
                     title="Avg Coaching Sessions by Category",
                     labels={"CATEGORY": "Coaching Category", "AVG_SESSIONS": "Avg Sessions"})
        fig.update_traces(marker_color="#2563eb")
        fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
        st.plotly_chart(fig, use_container_width=True)

    c1, c2 = st.columns(2)

    with c1:
        # FIX P5: Coaching effectiveness axes — both should be 0-100 (they are avg scores)
        st.markdown("**Coaching ROI — 7-Day Performance Window**")
        if "COACH_AVG_7DAY_PERFORMANCE" in fdf.columns and "COACH_AVG_7DAY_EFFECTIVENESS" in fdf.columns:
            perf_eff = fdf.dropna(subset=["COACH_AVG_7DAY_PERFORMANCE", "COACH_AVG_7DAY_EFFECTIVENESS"]).copy()
            agent_pe = perf_eff.groupby("AGENT_ID").agg(
                Perf=("COACH_AVG_7DAY_PERFORMANCE", "mean"),
                Eff=("COACH_AVG_7DAY_EFFECTIVENESS", "mean")
            ).reset_index()
            # Enforce 0-100 scale on both axes (already scaled in load_data)
            fig = px.scatter(agent_pe, x="Eff", y="Perf",
                             hover_data=["AGENT_ID"],
                             labels={
                                 "Eff": "Coaching Effectiveness Score (0–100)",
                                 "Perf": "7-Day Post-Coaching QA Score (0–100)"
                             },
                             title="Coaching Effectiveness vs Post-Coaching Performance (0–100)")
            fig.update_traces(marker=dict(color="#16a34a", size=5, opacity=0.65))
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                xaxis_range=[0, 100],
                yaxis_range=[0, 100]
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="caution-box">Both axes are 0–100 scale. Where effectiveness is rated high but performance did not improve, the coaching content or delivery method is the problem, not the agent.</div>', unsafe_allow_html=True)

    with c2:
        st.markdown("**Coach Frequency vs QA Performance**")
        if "COACH_TOTAL_SESSIONS" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            cf = fdf.dropna(subset=["COACH_TOTAL_SESSIONS", "QA_OVERALL_PCT"]).groupby("AGENT_ID").agg(
                Sessions=("COACH_TOTAL_SESSIONS", "max"),
                QA=("QA_OVERALL_PCT", "mean")
            ).reset_index()
            fig = px.scatter(cf, x="Sessions", y="QA",
                             hover_data=["AGENT_ID"],
                             labels={"Sessions": "Total Coaching Sessions", "QA": "Avg QA Score (%)"},
                             title="Coaching Volume vs QA Performance")
            fig.update_traces(marker=dict(color="#d97706", size=5, opacity=0.65))
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                yaxis_range=[0, 100]
            )
            st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    c3, c4 = st.columns(2)

    with c3:
        st.markdown("**LOW_COACHING_FLAG — Impact on QA Performance**")
        if "LOW_COACHING_FLAG" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            flag_comp = fdf.dropna(subset=["LOW_COACHING_FLAG", "QA_OVERALL_PCT"]).copy()
            flag_comp["FLAG_LABEL"] = flag_comp["LOW_COACHING_FLAG"].map({1: "Under-Coached", 0: "Coached"})
            fig = px.box(flag_comp, x="FLAG_LABEL", y="QA_OVERALL_PCT",
                         title="QA Distribution: Under-Coached vs Coached Agents",
                         labels={"FLAG_LABEL": "", "QA_OVERALL_PCT": "QA Score (0–100)"},
                         color="FLAG_LABEL",
                         color_discrete_map={"Under-Coached": "#dc2626", "Coached": "#16a34a"})
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c", showlegend=False,
                yaxis_range=[0, 100]
            )
            st.plotly_chart(fig, use_container_width=True)

    with c4:
        st.markdown("**Coaching Decay Curve — Days Since Last Session**")
        if "COACH_DAYS_SINCE_LAST" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            decay = fdf.dropna(subset=["COACH_DAYS_SINCE_LAST", "QA_OVERALL_PCT"]).copy()
            decay["DAYS_BUCKET"] = pd.cut(decay["COACH_DAYS_SINCE_LAST"],
                                          bins=[0, 7, 14, 30, 60, 90, 999],
                                          labels=["0–7d", "8–14d", "15–30d", "31–60d", "61–90d", "90d+"])
            decay_agg = decay.groupby("DAYS_BUCKET", observed=True)["QA_OVERALL_PCT"].mean().reset_index()
            fig = px.line(decay_agg, x="DAYS_BUCKET", y="QA_OVERALL_PCT",
                          markers=True,
                          title="Avg QA Score by Days Since Last Coaching (0–100 Scale)",
                          labels={"DAYS_BUCKET": "Days Since Last Session", "QA_OVERALL_PCT": "Avg QA Score (%)"})
            fig.update_traces(line_color="#7c3aed", marker_color="#7c3aed")
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                yaxis_range=[0, 100]
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">Identifies the performance decay point — when coached agents begin reverting. Sets the minimum coaching interval per metric type.</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Coaching Topic vs Actual Metric Gap**")
    if "COACH_TOP_METRIC" in fdf.columns:
        topic_dist = fdf["COACH_TOP_METRIC"].value_counts().reset_index()
        topic_dist.columns = ["COACH_TOP_METRIC", "COUNT"]
        fig = px.bar(topic_dist, x="COACH_TOP_METRIC", y="COUNT",
                     title="Most Common Coaching Topics",
                     labels={"COACH_TOP_METRIC": "Top Coaching Metric", "COUNT": "Frequency"})
        fig.update_traces(marker_color="#2563eb")
        fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
        st.plotly_chart(fig, use_container_width=True)
        st.markdown('<div class="caution-box">Cross-check COACH_TOP_METRIC against actual performance gaps. If an agent has high AHT but gets coached on Attendance, that is coaching misalignment — a management problem.</div>', unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 6 — STAR AGENTS
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[5]:
    st.markdown('<div class="section-header">Star Agent Identification & Profiling</div>', unsafe_allow_html=True)

    st.markdown("**Composite Performance Index (CPI) — 0 to 100 scale**")

    cpi_cols = {
        "QA_OVERALL_PCT": (0.35, True),
        "AHT": (0.25, False),
        "OCCUPANCY %": (0.20, True),
        "OVERALL_SHRINKAGE": (0.20, False)
    }

    available_cpi = {k: v for k, v in cpi_cols.items() if k in fdf.columns}
    if len(available_cpi) >= 2:
        agent_cpi = fdf.groupby("AGENT_ID")[list(available_cpi.keys())].mean().reset_index()
        agent_cpi = agent_cpi.dropna()

        cpi_score = pd.Series(0.0, index=agent_cpi.index)
        used_weight = 0
        for col, (weight, higher_better) in available_cpi.items():
            col_min = agent_cpi[col].min()
            col_max = agent_cpi[col].max()
            norm = (agent_cpi[col] - col_min) / (col_max - col_min + 1e-9)
            if not higher_better:
                norm = 1 - norm
            cpi_score += norm * weight
            used_weight += weight

        agent_cpi["CPI"] = (cpi_score / used_weight) * 100

        agent_cpi = agent_cpi.sort_values("CPI", ascending=False)
        agent_cpi["TIER"] = pd.cut(agent_cpi["CPI"].rank(pct=True),
                                   bins=[0, 0.1, 0.9, 1.0],
                                   labels=["Bottom 10%", "Mid 80%", "Top 10%"])

        s1, s2 = st.columns(2)
        with s1:
            # FIX P6: CPI histogram x-axis is 0-100 (CPI is already 0-100)
            fig = px.histogram(agent_cpi, x="CPI", nbins=40, color="TIER",
                               title="CPI Distribution — Agent Tier Breakdown (CPI: 0–100)",
                               labels={"CPI": "CPI Score (0–100)", "TIER": "Agent Tier"},
                               color_discrete_map={"Top 10%": "#16a34a", "Mid 80%": "#2563eb", "Bottom 10%": "#dc2626"})
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                xaxis_range=[0, 100],
                xaxis_title="CPI Score (0–100)"
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">X-axis = CPI Score (0–100). Count on Y-axis = number of agents in each score bracket. Top 10% are star agents.</div>', unsafe_allow_html=True)

        with s2:
            top_agents = agent_cpi[agent_cpi["TIER"] == "Top 10%"].head(20)
            fig = px.bar(top_agents, x="AGENT_ID", y="CPI",
                         title="Top 10% Agents by CPI Score",
                         labels={"CPI": "CPI Score (0–100)"},
                         text=top_agents["CPI"].round(1))
            fig.update_traces(marker_color="#16a34a", texttemplate="%{text}", textposition="outside")
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                xaxis_tickangle=45,
                yaxis_range=[0, 100]
            )
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")
        # FIX P6: QA Mean vs Std Dev — both axes 0-100 (QA is 0-100, Std Dev max ~50)
        st.markdown("**Consistent vs Flash Performer — QA Mean vs Std Dev Consistency Map**")
        if "QA_OVERALL_PCT" in fdf.columns and "YEARMONTH" in fdf.columns:
            qa_roll = fdf.groupby(["AGENT_ID", "YEARMONTH"])["QA_OVERALL_PCT"].mean().reset_index()
            qa_consistency = qa_roll.groupby("AGENT_ID")["QA_OVERALL_PCT"].agg(["mean", "std"]).reset_index()
            qa_consistency.columns = ["AGENT_ID", "QA_MEAN", "QA_STD"]
            qa_consistency = qa_consistency.merge(agent_cpi[["AGENT_ID", "TIER"]], on="AGENT_ID", how="left")
            qa_consistency = qa_consistency.dropna(subset=["QA_MEAN", "QA_STD"])
            qa_consistency["QA_STD"] = qa_consistency["QA_STD"].clip(upper=50)

            fig = px.scatter(qa_consistency, x="QA_MEAN", y="QA_STD",
                             color="TIER",
                             hover_data=["AGENT_ID"],
                             title="QA Mean vs Std Dev — Consistency Map  (both axes 0–100 scale)",
                             labels={
                                 "QA_MEAN": "Avg QA Score (0–100)",
                                 "QA_STD": "Std Dev — lower = more consistent (0–50 range)"
                             },
                             color_discrete_map={"Top 10%": "#16a34a", "Mid 80%": "#2563eb", "Bottom 10%": "#dc2626"})
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                xaxis_range=[0, 100],
                yaxis_range=[0, 50]
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">X-axis: QA score (0–100). Y-axis: Std Dev (0–50 max). Best zone = high mean + low std dev (top-right = high average but inconsistent; bottom-right = star agents).</div>', unsafe_allow_html=True)

        st.markdown("---")
        # FIX P6: CPI vs Unplanned OOO — replace scatter with grouped bar for clarity
        st.markdown("**Star Agent Attrition Early Warning — CPI Tier vs Absence**")
        if "ATTRITION_LABEL" in fdf.columns and "UNPLANNED_OOO" in fdf.columns:
            attr_cpi = fdf.merge(agent_cpi[["AGENT_ID", "CPI", "TIER"]], on="AGENT_ID", how="left")
            attr_cpi = attr_cpi.dropna(subset=["CPI", "UNPLANNED_OOO", "TIER"])
            attr_cpi["ATTRITION_STATUS"] = attr_cpi["ATTRITION_LABEL"].map({1: "Terminated", 0: "Active"}).fillna("Unknown")

            # Grouped bar: avg unplanned OOO per tier, split by attrition status
            tier_ooo = attr_cpi.groupby(["TIER", "ATTRITION_STATUS"])["UNPLANNED_OOO"].mean().reset_index()
            tier_ooo.columns = ["Agent Tier", "Employment Status", "Avg Unplanned Absence (hrs/day)"]

            fig = px.bar(tier_ooo,
                         x="Agent Tier", y="Avg Unplanned Absence (hrs/day)",
                         color="Employment Status",
                         barmode="group",
                         title="Avg Unplanned Absence (hrs/day) by CPI Tier & Employment Status",
                         color_discrete_map={"Active": "#16a34a", "Terminated": "#dc2626", "Unknown": "#94a3b8"})
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                              yaxis_range=[0, 10])
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="caution-box">Compare absence rates across tiers and employment status. High absence in the Top 10% tier is an early warning — act with curiosity, not assumption.</div>', unsafe_allow_html=True)
    else:
        st.info("Insufficient columns available to compute CPI. Requires at least 2 of: QA_OVERALL_PCT, AHT, OCCUPANCY %, OVERALL_SHRINKAGE.")


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 7 — CROSS-SHEET ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[6]:
    st.markdown('<div class="section-header">Cross-Sheet Analysis — Multi-Dimension Insights</div>', unsafe_allow_html=True)

    cs_col1, cs_col2, cs_col3 = st.columns([1.5, 1.5, 1.5])
    with cs_col1:
        x_kpi_opts = [c for c in ["QA_OVERALL_PCT","AHT","OCCUPANCY %","OVERALL_SHRINKAGE","COACH_TOTAL_SESSIONS",
                                   "TENURE_DAYS","PRODUCTIVE_HOURS","AVG_HOLD_TIME","TRAINING_TIME"] if c in fdf.columns]
        x_kpi = st.selectbox("X Axis KPI", x_kpi_opts, key="cs_x")
    with cs_col2:
        y_kpi_opts = [c for c in ["QA_OVERALL_PCT","AHT","OCCUPANCY %","OVERALL_SHRINKAGE","COACH_TOTAL_SESSIONS",
                                   "TENURE_DAYS","PRODUCTIVE_HOURS","AVG_HOLD_TIME","TRAINING_TIME"] if c in fdf.columns]
        y_kpi = st.selectbox("Y Axis KPI", y_kpi_opts, index=1 if len(y_kpi_opts) > 1 else 0, key="cs_y")
    with cs_col3:
        seg_opts = [c for c in ["ACCOUNT","GEO","GENERATION_CATEGORY","GENDER","DEPARTMENT_NAME","QUAL_LOB"] if c in fdf.columns]
        cs_seg = st.selectbox("Colour / Segment By", seg_opts, key="cs_seg")

    cr1, cr2 = st.columns(2)

    with cr1:
        # FIX P7: Tenure decile chart — clarify axes, ensure QA is 0-100
        st.markdown("**Tenure vs Performance Curve**")
        if "TENURE_DAYS" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            ten_perf = fdf.dropna(subset=["TENURE_DAYS", "QA_OVERALL_PCT"]).copy()
            ten_perf["TENURE_DECILE"] = pd.qcut(ten_perf["TENURE_DAYS"], q=10, labels=False, duplicates="drop") + 1
            ten_agg = ten_perf.groupby("TENURE_DECILE").agg(
                QA=("QA_OVERALL_PCT", "median"),
                Min_Tenure=("TENURE_DAYS", "min"),
                Max_Tenure=("TENURE_DAYS", "max"),
                AgentCount=("AGENT_ID", "nunique")
            ).reset_index()
            # Add readable tenure range as hover info
            ten_agg["Tenure Range"] = ten_agg.apply(lambda r: f"{int(r['Min_Tenure'])}–{int(r['Max_Tenure'])} days", axis=1)
            fig = px.line(ten_agg, x="TENURE_DECILE", y="QA",
                          title="Median QA Score by Tenure Decile  (Decile 1 = Shortest Tenure)",
                          markers=True,
                          labels={
                              "TENURE_DECILE": "Tenure Decile  (1 = shortest tenure, 10 = longest)",
                              "QA": "Median QA Score (0–100)"
                          },
                          custom_data=["Tenure Range", "AgentCount"])
            fig.update_traces(
                line_color="#2563eb", marker_color="#2563eb",
                hovertemplate="<b>Decile %{x}</b><br>Tenure: %{customdata[0]}<br>Median QA: %{y:.1f}%<br>Agents: %{customdata[1]}<extra></extra>"
            )
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
            fig.update_xaxes(tickvals=list(range(1, 11)), ticktext=[f"D{i}" for i in range(1, 11)])
            fig.update_yaxes(range=[0, 100])

            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">📌 Decile 1 = agents with the <b>shortest</b> tenure; Decile 10 = agents with the <b>longest</b> tenure. Hover over each point to see the actual tenure range in days. Median QA is on a 0–100 scale.</div>', unsafe_allow_html=True)

    with cr2:
        # FIX P7: Replace scatter with grouped bar for custom KPI cross-analysis
        st.markdown("**Custom KPI Cross-Analysis — Segment Comparison**")
        if x_kpi and y_kpi and x_kpi in fdf.columns and y_kpi in fdf.columns:
            cs_data = fdf.dropna(subset=[x_kpi, y_kpi]).copy()
            if cs_seg in cs_data.columns:
                seg_agg = cs_data.groupby(cs_seg).agg(
                    X=(x_kpi, "mean"),
                    Y=(y_kpi, "mean"),
                    Count=("AGENT_ID", "nunique")
                ).reset_index()
                # Use grouped bar for clarity
                fig = px.bar(seg_agg, x=cs_seg, y=["X", "Y"],
                             barmode="group",
                             title=f"{x_kpi} vs {y_kpi}  by {cs_seg}  (Avg per Segment)",
                             labels={"value": "Avg Value", "variable": "Metric", cs_seg: cs_seg},
                             color_discrete_map={"X": "#2563eb", "Y": "#16a34a"})
                # Rename legend
                fig.for_each_trace(lambda t: t.update(name=x_kpi if t.name == "X" else y_kpi))
                x_is_pct = x_kpi in ["QA_OVERALL_PCT", "OCCUPANCY %", "OVERALL_SHRINKAGE"]
                y_is_pct = y_kpi in ["QA_OVERALL_PCT", "OCCUPANCY %", "OVERALL_SHRINKAGE"]
                fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c")
                if x_is_pct or y_is_pct:
                    st.markdown('<div class="info-box">QA / Occupancy / Shrinkage metrics are on a 0–100 scale (%). Other metrics use their natural units.</div>', unsafe_allow_html=True)
                st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    cr3, cr4 = st.columns(2)

    with cr3:
        # FIX P7: High shrinkage vs normal — QA on 0-100
        st.markdown("**HIGH_SHRINKAGE_FLAG — QA Performance Impact**")
        if "HIGH_SHRINKAGE_FLAG" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            hs = fdf.dropna(subset=["HIGH_SHRINKAGE_FLAG", "QA_OVERALL_PCT"]).copy()
            hs["Shrinkage Group"] = hs["HIGH_SHRINKAGE_FLAG"].map({1: "High Shrinkage", 0: "Normal Shrinkage"})
            fig = px.box(hs, x="Shrinkage Group", y="QA_OVERALL_PCT",
                         color="Shrinkage Group",
                         title="QA Score Distribution: High vs Normal Shrinkage Agents  (0–100 scale)",
                         labels={"Shrinkage Group": "", "QA_OVERALL_PCT": "QA Score (0–100)"},
                         color_discrete_map={"High Shrinkage": "#dc2626", "Normal Shrinkage": "#16a34a"})
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c", showlegend=False,
                yaxis_range=[0, 100]
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">Y-axis = QA Score (0–100). Isolates whether shrinkage independently hurts performance. Informs whether the intervention is coaching, scheduling, or HR.</div>', unsafe_allow_html=True)

    with cr4:
        # FIX P7: Training time vs QA — ensure QA y-axis is 0-100
        st.markdown("**Training Time vs QA Performance**")
        if "TRAINING_TIME" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            train_perf = fdf.dropna(subset=["TRAINING_TIME", "QA_OVERALL_PCT"]).groupby("AGENT_ID").agg(
                Training=("TRAINING_TIME", "sum"),
                QA=("QA_OVERALL_PCT", "mean")
            ).reset_index()
            # Use bubble chart size for number of training records for additional context
            # Replace scatter with bar of avg QA per training bucket for clarity
            train_perf["Training Bucket"] = pd.cut(train_perf["Training"],
                                                    bins=5,
                                                    precision=0)
            train_bucket_agg = train_perf.groupby("Training Bucket", observed=True).agg(
                Avg_QA=("QA", "mean"),
                AgentCount=("AGENT_ID", "count")
            ).reset_index()
            train_bucket_agg["Bucket Label"] = train_bucket_agg["Training Bucket"].astype(str)
            fig = px.bar(train_bucket_agg, x="Bucket Label", y="Avg_QA",
                         title="Avg QA Score by Total Training Hours  (0–100 scale)",
                         labels={"Bucket Label": "Total Training Hours (range)", "Avg_QA": "Avg QA Score (%)"},
                         text=train_bucket_agg["Avg_QA"].round(1),
                         color="Avg_QA",
                         color_continuous_scale="Blues")
            fig.update_traces(texttemplate="%{text}%", textposition="outside")
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                yaxis_range=[0, 100],
                coloraxis_showscale=False
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="caution-box">Y-axis = Avg QA % (0–100). If training hours show no lift in QA, the training content or delivery method needs redesign.</div>', unsafe_allow_html=True)

    st.markdown("---")
    cr5, cr6 = st.columns(2)

    with cr5:
        st.markdown("**Generation Category vs Avg QA Performance**")
        if "GENERATION_CATEGORY" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            gen_perf = fdf.groupby("GENERATION_CATEGORY").agg(
                QA=("QA_OVERALL_PCT", "mean"),
                COUNT=("AGENT_ID", "nunique")
            ).reset_index()
            fig = px.bar(gen_perf, x="GENERATION_CATEGORY", y="QA",
                         title="Avg QA Score by Generation Category  (0–100 scale)",
                         text="COUNT",
                         labels={"GENERATION_CATEGORY": "Generation", "QA": "Avg QA Score (%)", "COUNT": "Agents"})
            fig.update_traces(marker_color="#2563eb", texttemplate="%{text} agents", textposition="outside")
            fig.update_layout(
                **PLOTLY_THEME, title_font_color="#1a202c",
                yaxis_range=[0, 100]
            )
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="caution-box">Generation analysis is for curriculum design only. Never use for individual evaluation or staffing decisions.</div>', unsafe_allow_html=True)

    with cr6:
        # FIX P7: Coaching status vs attrition — rename count label + key point
        st.markdown("**Coaching Status vs Attrition Outcome**")
        if "LOW_COACHING_FLAG" in fdf.columns and "ATTRITION_LABEL" in fdf.columns:
            ca = fdf.dropna(subset=["LOW_COACHING_FLAG", "ATTRITION_LABEL"]).copy()
            ca["Coaching Status"] = ca["LOW_COACHING_FLAG"].map({1: "Under-Coached", 0: "Adequately Coached"})
            ca["Employment Outcome"] = ca["ATTRITION_LABEL"].map({1: "Terminated / Left", 0: "Still Active"})
            cross = ca.groupby(["Coaching Status", "Employment Outcome"])["AGENT_ID"].nunique().reset_index()
            cross.columns = ["Coaching Status", "Employment Outcome", "Number of Agents"]
            fig = px.bar(cross,
                         x="Coaching Status",
                         y="Number of Agents",
                         color="Employment Outcome",
                         title="Coaching Status vs Attrition Outcome  (Agent Headcount)",
                         barmode="group",
                         color_discrete_map={"Still Active": "#16a34a", "Terminated / Left": "#dc2626"},
                         text="Number of Agents")
            fig.update_traces(texttemplate="%{text} agents", textposition="outside")
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                              yaxis_title="Number of Agents (Headcount)")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">📌 <b>Key Insight:</b> Y-axis = unique agent headcount. Under-coached agents who terminated represent avoidable exits caused by coaching gaps. Compare the Under-Coached Terminated bar vs Adequately Coached Terminated to measure coaching-driven retention impact.</div>', unsafe_allow_html=True)

    st.markdown("---")
    cr7, cr8 = st.columns(2)

    with cr7:
        # FIX P7: Account × Geo heatmap — QA must be 0-100
        st.markdown("**Account × Geo QA Heatmap — Avg QA Score (0–100 scale)**")
        if "ACCOUNT" in fdf.columns and "GEO" in fdf.columns and "QA_OVERALL_PCT" in fdf.columns:
            heat_data = fdf.groupby(["ACCOUNT", "GEO"])["QA_OVERALL_PCT"].mean().reset_index()
            heat_pivot = heat_data.pivot(index="ACCOUNT", columns="GEO", values="QA_OVERALL_PCT").fillna(np.nan)
            # Use a diverging color scale centered at 50 (mid-point of 0-100 scale)
            fig = px.imshow(
                heat_pivot.round(1),
                text_auto=True,
                color_continuous_scale="RdYlGn",
                range_color=[0, 100],
                title="Avg QA Score — Account × Geo  (0–100 scale, green = higher)",
                labels={"color": "Avg QA Score (%)"}
            )
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                              coloraxis_colorbar=dict(title="QA %", ticksuffix="%"))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">All values are on a 0–100 scale. Green = higher QA; Red = lower QA. Same account across geographies: divergent scores point to geo-level training or leadership issues.</div>', unsafe_allow_html=True)

    with cr8:
        # FIX P7: Attrition by tenure band × account — replace grouped bar with cleaner heatmap
        st.markdown("**Attrition Rate by Tenure Band × Account**")
        if "TENURE_DAYS" in fdf.columns and "ATTRITION_LABEL" in fdf.columns and "ACCOUNT" in fdf.columns:
            tat = fdf.dropna(subset=["TENURE_DAYS", "ATTRITION_LABEL"]).copy()
            tat["Tenure Band"] = pd.cut(tat["TENURE_DAYS"],
                bins=[0, 90, 180, 365, 730, 99999],
                labels=["0–90d", "91–180d", "181–365d", "1–2yr", "2yr+"])
            tat_grp = tat.groupby(["Tenure Band", "ACCOUNT"], observed=True)["ATTRITION_LABEL"].mean().reset_index()
            tat_grp["Attrition Rate %"] = (tat_grp["ATTRITION_LABEL"] * 100).round(1)
            tat_pivot = tat_grp.pivot(index="ACCOUNT", columns="Tenure Band", values="Attrition Rate %").fillna(np.nan)
            fig = px.imshow(
                tat_pivot,
                text_auto=True,
                color_continuous_scale="Reds",
                range_color=[0, 100],
                title="Attrition Rate (%) by Tenure Band × Account  (0–100%)",
                labels={"color": "Attrition Rate (%)"}
            )
            fig.update_layout(**PLOTLY_THEME, title_font_color="#1a202c",
                              coloraxis_colorbar=dict(title="Attrition %", ticksuffix="%"))
            st.plotly_chart(fig, use_container_width=True)
            st.markdown('<div class="info-box">Darker red = higher attrition rate. Early tenure (0–90d) high attrition in specific accounts reveals onboarding or role-fit problems at the account level.</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("**Multi-KPI Segment Comparison Table**")
    seg_kpis = [c for c in ["QA_OVERALL_PCT","AHT","OCCUPANCY %","OVERALL_SHRINKAGE",
                              "COACH_TOTAL_SESSIONS","PRODUCTIVE_HOURS","ATTRITION_LABEL"] if c in fdf.columns]
    seg_dim_cs = st.selectbox("Segment By", [c for c in ["ACCOUNT","GEO","GENERATION_CATEGORY","DEPARTMENT_NAME","GENDER"] if c in fdf.columns], key="cs_seg_tbl")
    if seg_dim_cs in fdf.columns and seg_kpis:
        seg_tbl = fdf.groupby(seg_dim_cs)[seg_kpis].mean().round(2).reset_index()
        if "ATTRITION_LABEL" in seg_tbl.columns:
            seg_tbl["ATTRITION_LABEL"] = (seg_tbl["ATTRITION_LABEL"] * 100).round(1)
            seg_tbl = seg_tbl.rename(columns={"ATTRITION_LABEL": "Attrition %"})
        if "AGENT_ID" in fdf.columns:
            cnt = fdf.groupby(seg_dim_cs)["AGENT_ID"].nunique().reset_index(name="Agent Count")
            seg_tbl = seg_tbl.merge(cnt, on=seg_dim_cs, how="left")
        st.dataframe(seg_tbl, use_container_width=True, hide_index=True)
        from io import StringIO
        csv_buf = seg_tbl.to_csv(index=False).encode()
        st.download_button("Download Segment Table", csv_buf, f"{seg_dim_cs.lower()}_cross_analysis.csv", "text/csv")


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 8 — AGENT PROFILE
# ═══════════════════════════════════════════════════════════════════════════════
with tabs[7]:
    st.markdown('<div class="section-header">Individual Agent Profile — 360 View</div>', unsafe_allow_html=True)

    id_col = "GLOBAL_ID" if "GLOBAL_ID" in fdf.columns else "AGENT_ID"
    agent_list = sorted(fdf[id_col].dropna().unique().tolist()) if id_col in fdf.columns else []
    ap_c1, ap_c2 = st.columns([1, 3])
    with ap_c1:
        sel_agent = st.selectbox("Select Global ID", agent_list, key="agent_select")

    if sel_agent:
        agent_df = fdf[fdf[id_col] == sel_agent].copy()
        if "AGENT_ID" not in agent_df.columns:
            agent_df["AGENT_ID"] = agent_df[id_col]

        with ap_c2:
            hr_cols = [c for c in ["GENDER", "GENERATION_CATEGORY", "EMPLOYMENT_DURATION", "ATTRITION_LABEL", "GEO", "ACCOUNT"] if c in agent_df.columns]
            hr_vals = {c: agent_df[c].mode()[0] if not agent_df[c].dropna().empty else "N/A" for c in hr_cols}
            info_parts = " &nbsp;|&nbsp; ".join([f'<span style="color:#64748b;font-size:0.72rem;">{k}:</span> <span style="color:#1a202c;font-size:0.72rem;">{v}</span>' for k, v in hr_vals.items()])
            st.markdown(f'<div style="padding:0.5rem 0;">{info_parts}</div>', unsafe_allow_html=True)

        # FIX P8: Radar chart uses 0-100 normalised scores (already correct via z-score → 0-100 clamping)
        radar_metrics = {
            "QA Score": ("QA_OVERALL_PCT", True),
            "Occupancy": ("OCCUPANCY %", True),
            "AHT": ("AHT", False),
            "Shrinkage": ("OVERALL_SHRINKAGE", False),
            "Hold Time": ("AVG_HOLD_TIME", False),
            "Wrap Time": ("AVG_WRAP_TIME", False),
            "Available Time": ("AVAILABLE_TIME", True),
            "Calls Answered": ("CALLS_ANSWERED", True),
            "Coaching Sessions": ("COACH_TOTAL_SESSIONS", True),
            "Training Time": ("TRAINING_TIME", True),
            "Idle Hrs": ("IDLE_HRS", False),
            "Productive Hrs": ("PRODUCTIVE_HOURS", True)
        }

        available_radar = {k: v for k, v in radar_metrics.items() if v[0] in fdf.columns}

        if available_radar:
            agent_vals = {}
            peer_vals = {}
            for label, (col, higher_better) in available_radar.items():
                agent_mean = agent_df[col].mean()
                global_mean = fdf[col].mean()
                global_std = fdf[col].std()
                if global_std > 0:
                    norm = (agent_mean - global_mean) / global_std
                    norm_pct = min(max((norm + 3) / 6 * 100, 0), 100)
                    if not higher_better:
                        norm_pct = 100 - norm_pct
                else:
                    norm_pct = 50
                agent_vals[label] = norm_pct
                peer_vals[label] = 50

            radar_labels = list(agent_vals.keys())
            radar_agent = list(agent_vals.values())

            rdr_c1, rdr_c2 = st.columns([1, 1])
            with rdr_c1:
                fig = go.Figure()
                fig.add_trace(go.Scatterpolar(
                    r=radar_agent + [radar_agent[0]],
                    theta=radar_labels + [radar_labels[0]],
                    fill="toself",
                    name=str(sel_agent),
                    line_color="#2563eb",
                    fillcolor="rgba(88,166,255,0.15)"
                ))
                fig.add_trace(go.Scatterpolar(
                    r=[50] * (len(radar_labels) + 1),
                    theta=radar_labels + [radar_labels[0]],
                    name="Peer Avg (50)",
                    line_color="#16a34a",
                    line_dash="dash"
                ))
                fig.update_layout(
                    polar=dict(
                        bgcolor="#f8fafc",
                        radialaxis=dict(visible=True, range=[0, 100], gridcolor="#e2e8f0",
                                        tickcolor="#cbd5e1",
                                        ticktext=["0", "25", "50", "75", "100"],
                                        tickvals=[0, 25, 50, 75, 100]),
                        angularaxis=dict(gridcolor="#e2e8f0", linecolor="#e2e8f0")
                    ),
                    paper_bgcolor="#ffffff",
                    font=dict(family="IBM Plex Sans, sans-serif", color="#475569", size=10),
                    showlegend=True,
                    title=f"Agent Fingerprint — {sel_agent}  (0–100 normalised)",
                    title_font_color="#1a202c",
                    margin=dict(l=60, r=60, t=60, b=60),
                    legend=dict(bgcolor="#f8fafc", bordercolor="#cbd5e1", borderwidth=1)
                )
                st.plotly_chart(fig, use_container_width=True)
                st.markdown('<div class="info-box">All radar axes are 0–100 normalised relative to peer average (50 = peer average). Higher is always better — all metrics are direction-adjusted.</div>', unsafe_allow_html=True)

            with rdr_c2:
                st.markdown("**Monthly QA & AHT Trajectory**")
                if "YEARMONTH" in agent_df.columns and "QA_OVERALL_PCT" in agent_df.columns:
                    agent_trend = agent_df.groupby("YEARMONTH").agg(
                        QA=("QA_OVERALL_PCT", "mean"),
                        AHT=("AHT", "mean") if "AHT" in agent_df.columns else ("QA_OVERALL_PCT", "mean")
                    ).reset_index().sort_values("YEARMONTH")
                    fig2 = make_subplots(specs=[[{"secondary_y": True}]])
                    fig2.add_trace(go.Scatter(x=agent_trend["YEARMONTH"], y=agent_trend["QA"],
                                              name="QA Score (%)", line=dict(color="#16a34a"),
                                              mode="lines+markers"), secondary_y=False)
                    if "AHT" in agent_df.columns:
                        fig2.add_trace(go.Scatter(x=agent_trend["YEARMONTH"], y=agent_trend["AHT"],
                                                  name="AHT (min)", line=dict(color="#d97706"),
                                                  mode="lines+markers"), secondary_y=True)
                    fig2.update_layout(**PLOTLY_THEME, title="QA Score & AHT Over Time", title_font_color="#1a202c")
                    fig2.update_yaxes(title_text="QA Score (0–100)", secondary_y=False,
                                      range=[0, 100], gridcolor="#e2e8f0")
                    fig2.update_yaxes(title_text="AHT (min)", secondary_y=True, gridcolor="#e2e8f0")
                    st.plotly_chart(fig2, use_container_width=True)

        st.markdown("---")
        st.markdown("**Time Budget Decomposition**")
        time_cols_map = {
            "Handle Time": "HANDLE_TIME_IN_HRS",
            "Idle": "IDLE_HRS",
            "Break": "BREAK_HOURS",
            "Lunch": "LUNCH_TIME",
            "Training": "TRAINING_TIME",
            "Meeting": "MEETING_TIME",
            "Away from Desk": "AWAY_FROM_DESK_TIME",
            "Unplanned OOO": "UNPLANNED_OOO",
            "Tardy OOO": "TARDY_OOO"
        }
        avail_time_cols = {k: v for k, v in time_cols_map.items() if v in agent_df.columns}
        if avail_time_cols:
            time_means = {k: agent_df[v].mean() for k, v in avail_time_cols.items()}
            time_means = {k: v for k, v in time_means.items() if pd.notna(v) and v > 0}
            if time_means:
                fig3 = go.Figure(go.Pie(
                    labels=list(time_means.keys()),
                    values=list(time_means.values()),
                    hole=0.45,
                    marker_colors=["#2563eb", "#dc2626", "#16a34a", "#d97706", "#7c3aed", "#60a5fa", "#d97706", "#fc6d26", "#a8d8a8"]
                ))
                fig3.update_layout(**PLOTLY_THEME, title="Avg Daily Time Budget (hours)", title_font_color="#1a202c", showlegend=True)
                st.plotly_chart(fig3, use_container_width=True)

        st.markdown("---")
        # FIX P8: QA Score metric card — ensure it shows 0-100 scale value
        st.markdown("**Key Performance Summary**")
        kp_metrics = {}
        if "QA_OVERALL_PCT" in agent_df.columns:
            qa_val = agent_df["QA_OVERALL_PCT"].mean()
            kp_metrics["QA Score (0–100)"] = (qa_val, "%")
        if "AHT" in agent_df.columns:
            kp_metrics["Avg AHT"] = (agent_df["AHT"].mean(), " min")
        if "OCCUPANCY %" in agent_df.columns:
            kp_metrics["Occupancy"] = (agent_df["OCCUPANCY %"].mean(), "%")
        if "OVERALL_SHRINKAGE" in agent_df.columns:
            kp_metrics["Shrinkage"] = (agent_df["OVERALL_SHRINKAGE"].mean(), "%")
        if "COACH_TOTAL_SESSIONS" in agent_df.columns:
            kp_metrics["Coaching Sessions"] = (agent_df["COACH_TOTAL_SESSIONS"].max(), "")
        if "TENURE_DAYS" in agent_df.columns:
            kp_metrics["Tenure (days)"] = (agent_df["TENURE_DAYS"].max(), " days")

        if kp_metrics:
            kp_cols = st.columns(min(len(kp_metrics), 6))
            for i, (label, (val, suffix)) in enumerate(kp_metrics.items()):
                kp_cols[i % 6].markdown(metric_card(label, val, suffix, decimals=1), unsafe_allow_html=True)

        st.markdown("---")
        st.markdown("**Coaching Gap Analysis**")
        coach_info = {c: c.replace("COACH_", "").replace("_", " ").title()
                      for c in ["COACH_TOP_METRIC", "COACH_DAYS_SINCE_LAST", "COACH_TOTAL_SESSIONS", "LOW_COACHING_FLAG"]
                      if c in agent_df.columns}
        if coach_info:
            cg_cols = st.columns(len(coach_info))
            for i, (col, label) in enumerate(coach_info.items()):
                val = agent_df[col].mode()[0] if not agent_df[col].dropna().empty else "N/A"
                cg_cols[i].markdown(metric_card(label, str(val) if isinstance(val, str) else val,
                                                decimals=0), unsafe_allow_html=True)

st.markdown("---")
st.markdown(
    '<p style="font-size:0.68rem;color:#444c56;text-align:center;font-family:IBM Plex Mono,monospace;">'
    'Performance Insights Framework &nbsp;|&nbsp; All QA / Occupancy / Shrinkage metrics are on a 0–100 scale &nbsp;|&nbsp; '
    'Shrinkage / OOO metrics are in hours per day &nbsp;|&nbsp; '
    'Caution notes indicate insights requiring contextual validation before action'
    '</p>',
    unsafe_allow_html=True
)