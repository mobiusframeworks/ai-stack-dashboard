"""
AI Stack Investment Dashboard — Unified
Leopold's Portfolio vs Horton's Picks — Situational Awareness Thesis
Includes: Competitive Landscape, Capex Distribution, Fair Value, Moat Analysis
Run: streamlit run ai_stack_dashboard.py
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots

# ─── Page Config ───────────────────────────────────────────────
st.set_page_config(
    page_title="AI Stack Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { background-color: #0d1117; }
    [data-testid="stSidebar"] { background-color: #161b22; }
    .metric-card {
        background: #161b22; border: 1px solid #30363d; border-radius: 8px;
        padding: 1.2rem; text-align: center; margin-bottom: 1rem;
    }
    .metric-val { font-size: 2rem; font-weight: 700; color: #3fb950; }
    .metric-label { font-size: 0.85rem; color: #8b949e; }
    .tag-leo { background: rgba(88,166,255,0.2); color: #58a6ff; padding: 2px 8px; border-radius: 12px; font-size: 0.75rem; font-weight: 600; }
    .tag-hor { background: rgba(57,210,192,0.2); color: #39d2c0; padding: 2px 8px; border-radius: 12px; font-size: 0.75rem; font-weight: 600; }
    .tag-both { background: rgba(188,140,255,0.2); color: #bc8cff; padding: 2px 8px; border-radius: 12px; font-size: 0.75rem; font-weight: 600; }
    div[data-testid="stMetric"] { background: #161b22; border: 1px solid #30363d; border-radius: 8px; padding: 1rem; }
    .tier-crit { color: #f85149; font-weight: 700; }
    .tier-high { color: #d29922; font-weight: 700; }
    .tier-med { color: #58a6ff; font-weight: 700; }
    .tier-low { color: #3fb950; font-weight: 700; }
</style>
""", unsafe_allow_html=True)

# ─── Core Portfolio Data ──────────────────────────────────────

companies = pd.DataFrame([
    {"Ticker": "CRWV", "Company": "CoreWeave", "Owner": "Both", "Model": "A: GPU Cloud",
     "Mkt_Cap_B": 52.0, "Backlog_B": 88.2, "MW_Active": 850, "MW_Contracted": 3100,
     "Rev_2026E_B": 9.0, "Rev_2027E_B": 16.0, "EBITDA_Margin": 0.57, "FCF_Margin": 0.22,
     "Debt_B": 29.8, "Debt_Equity": 8.94, "Avg_Debt_Cost": 0.11,
     "Annual_Interest_B": 1.55, "Fwd_PS": 5.78, "Rev_Growth_YoY": 1.40,
     "Anchor": "Meta ($21B), OpenAI ($22.4B), MSFT", "Contract_Duration_Yr": 5,
     "Grid_Moat": "Leased", "BTC_Cash": False, "Price": 93.85,
     "FV_Low": 210, "FV_High": 260, "FV_Mid": 235,
     "FCF_2027E_Low": 2.8, "FCF_2027E_High": 4.5,
     "Scenario_A": 3.5, "Scenario_B": 0.85, "Scenario_C": 0.15},

    {"Ticker": "IREN", "Company": "IREN (Iris Energy)", "Owner": "Leopold", "Model": "A/B Hybrid",
     "Mkt_Cap_B": 9.0, "Backlog_B": 9.7, "MW_Active": 200, "MW_Contracted": 750,
     "Rev_2026E_B": 1.75, "Rev_2027E_B": 3.0, "EBITDA_Margin": 0.85, "FCF_Margin": 0.30,
     "Debt_B": 1.4, "Debt_Equity": 0.34, "Avg_Debt_Cost": 0.0,
     "Annual_Interest_B": 0.0, "Fwd_PS": 5.14, "Rev_Growth_YoY": 0.95,
     "Anchor": "Microsoft ($9.7B/5yr)", "Contract_Duration_Yr": 5,
     "Grid_Moat": "Owned", "BTC_Cash": True, "Price": 36.64,
     "FV_Low": 41, "FV_High": 53, "FV_Mid": 47,
     "FCF_2027E_Low": 0.6, "FCF_2027E_High": 1.2,
     "Scenario_A": 3.5, "Scenario_B": 1.5, "Scenario_C": 0.5},

    {"Ticker": "CORZ", "Company": "Core Scientific", "Owner": "Leopold", "Model": "B: Landlord",
     "Mkt_Cap_B": 5.0, "Backlog_B": 10.2, "MW_Active": 100, "MW_Contracted": 590,
     "Rev_2026E_B": 1.0, "Rev_2027E_B": 1.5, "EBITDA_Margin": 0.55, "FCF_Margin": 0.55,
     "Debt_B": 1.5, "Debt_Equity": 1.0, "Avg_Debt_Cost": 0.075,
     "Annual_Interest_B": 0.112, "Fwd_PS": 5.0, "Rev_Growth_YoY": 0.57,
     "Anchor": "CoreWeave ($10.2B/12yr)", "Contract_Duration_Yr": 12,
     "Grid_Moat": "Owned", "BTC_Cash": True, "Price": 16.35,
     "FV_Low": 19, "FV_High": 28, "FV_Mid": 23.5,
     "FCF_2027E_Low": 0.6, "FCF_2027E_High": 1.1,
     "Scenario_A": 3.0, "Scenario_B": 1.0, "Scenario_C": 0.35},

    {"Ticker": "CIFR", "Company": "Cipher Mining", "Owner": "Leopold", "Model": "B: Landlord",
     "Mkt_Cap_B": 4.0, "Backlog_B": 5.5, "MW_Active": 50, "MW_Contracted": 300,
     "Rev_2026E_B": 0.3, "Rev_2027E_B": 0.75, "EBITDA_Margin": 0.75, "FCF_Margin": 0.55,
     "Debt_B": 1.7, "Debt_Equity": 1.33, "Avg_Debt_Cost": 0.085,
     "Annual_Interest_B": 0.135, "Fwd_PS": 13.33, "Rev_Growth_YoY": 0.50,
     "Anchor": "AWS ($5.5B/15yr)", "Contract_Duration_Yr": 15,
     "Grid_Moat": "Owned", "BTC_Cash": True, "Price": 13.35,
     "FV_Low": 13, "FV_High": 22, "FV_Mid": 17.5,
     "FCF_2027E_Low": 0.25, "FCF_2027E_High": 0.6,
     "Scenario_A": 4.0, "Scenario_B": 1.2, "Scenario_C": 0.35},

    {"Ticker": "APLD", "Company": "Applied Digital", "Owner": "Leopold", "Model": "A: GPU Cloud",
     "Mkt_Cap_B": 8.0, "Backlog_B": 16.0, "MW_Active": 50, "MW_Contracted": 400,
     "Rev_2026E_B": 1.25, "Rev_2027E_B": 2.5, "EBITDA_Margin": 0.35, "FCF_Margin": 0.18,
     "Debt_B": 4.5, "Debt_Equity": 1.5, "Avg_Debt_Cost": 0.08,
     "Annual_Interest_B": 0.36, "Fwd_PS": 6.4, "Rev_Growth_YoY": 0.61,
     "Anchor": "CoreWeave + Macquarie ($5B)", "Contract_Duration_Yr": 5,
     "Grid_Moat": "Partial", "BTC_Cash": False, "Price": 30.0,
     "FV_Low": 19, "FV_High": 37, "FV_Mid": 28,
     "FCF_2027E_Low": 0.3, "FCF_2027E_High": 0.66,
     "Scenario_A": 2.5, "Scenario_B": 0.8, "Scenario_C": 0.3},

    {"Ticker": "WULF", "Company": "TeraWulf", "Owner": "Horton", "Model": "B: Landlord",
     "Mkt_Cap_B": 5.0, "Backlog_B": 5.0, "MW_Active": 100, "MW_Contracted": 300,
     "Rev_2026E_B": 0.4, "Rev_2027E_B": 0.75, "EBITDA_Margin": 0.78, "FCF_Margin": 0.60,
     "Debt_B": 2.0, "Debt_Equity": 0.8, "Avg_Debt_Cost": 0.07,
     "Annual_Interest_B": 0.14, "Fwd_PS": 12.5, "Rev_Growth_YoY": 1.32,
     "Anchor": "Nautilus nuclear-adjacent", "Contract_Duration_Yr": 10,
     "Grid_Moat": "Nuclear-adj.", "BTC_Cash": True, "Price": 17.90,
     "FV_Low": 26, "FV_High": 39, "FV_Mid": 32.5,
     "FCF_2027E_Low": 0.28, "FCF_2027E_High": 0.65,
     "Scenario_A": 5.0, "Scenario_B": 1.3, "Scenario_C": 0.35},

    {"Ticker": "CLSK", "Company": "CleanSpark", "Owner": "Horton", "Model": "C: Power Option",
     "Mkt_Cap_B": 4.0, "Backlog_B": 0.0, "MW_Active": 1300, "MW_Contracted": 1800,
     "Rev_2026E_B": 0.4, "Rev_2027E_B": 2.75, "EBITDA_Margin": 0.35, "FCF_Margin": 0.71,
     "Debt_B": 0.3, "Debt_Equity": 0.15, "Avg_Debt_Cost": 0.05,
     "Annual_Interest_B": 0.015, "Fwd_PS": 10.0, "Rev_Growth_YoY": 0.40,
     "Anchor": "None (uncontracted power)", "Contract_Duration_Yr": 0,
     "Grid_Moat": "Owned", "BTC_Cash": True, "Price": 9.0,
     "FV_Low": 82, "FV_High": 137, "FV_Mid": 109.5,
     "FCF_2027E_Low": 0.33, "FCF_2027E_High": 3.85,
     "Scenario_A": 7.5, "Scenario_B": 0.6, "Scenario_C": 0.5},

    {"Ticker": "SKM", "Company": "SK Telecom", "Owner": "Horton", "Model": "Telco-Infra",
     "Mkt_Cap_B": 8.0, "Backlog_B": 3.5, "MW_Active": 200, "MW_Contracted": 500,
     "Rev_2026E_B": 15.0, "Rev_2027E_B": 16.5, "EBITDA_Margin": 0.20, "FCF_Margin": 0.35,
     "Debt_B": 8.0, "Debt_Equity": 1.2, "Avg_Debt_Cost": 0.04,
     "Annual_Interest_B": 0.32, "Fwd_PS": 0.53, "Rev_Growth_YoY": 0.08,
     "Anchor": "Korean DC market", "Contract_Duration_Yr": 5,
     "Grid_Moat": "Korea", "BTC_Cash": False, "Price": 30.0,
     "FV_Low": 33, "FV_High": 39, "FV_Mid": 36,
     "FCF_2027E_Low": 0.18, "FCF_2027E_High": 0.40,
     "Scenario_A": 2.0, "Scenario_B": 1.1, "Scenario_C": 0.75},
])

# Computed columns
companies["Backlog_Per_Dollar"] = companies["Backlog_B"] / companies["Mkt_Cap_B"]
companies["Rev_Per_Dollar_2026"] = companies["Rev_2026E_B"] / companies["Mkt_Cap_B"]
companies["MW_Per_B"] = companies["MW_Contracted"] / companies["Mkt_Cap_B"]
companies["Interest_Pct_Rev"] = companies["Annual_Interest_B"] / companies["Rev_2026E_B"]
companies["Rev_After_Interest"] = companies["Rev_2026E_B"] - companies["Annual_Interest_B"]
companies["Upside_Pct"] = ((companies["FV_Mid"] / companies["Price"]) - 1) * 100
companies["EV_FCF_Low"] = companies["Mkt_Cap_B"] / companies["FCF_2027E_High"]
companies["EV_FCF_High"] = companies["Mkt_Cap_B"] / companies["FCF_2027E_Low"]

# ─── Competitor Data ──────────────────────────────────────────

competitors = pd.DataFrame([
    {"Ticker": "EQIX", "Company": "Equinix", "Tier": "Tier 1: REIT", "MW_Current": 415,
     "MW_Pipeline": 3000, "Capex_2026B": 4.5, "Key_Contracts": "12 xScale DCs, major hyperscalers",
     "Threat": "CRITICAL", "Notes": "Largest global colo; $10B+ rev; goal 2x capacity by 2029"},
    {"Ticker": "DLR", "Company": "Digital Realty", "Tier": "Tier 1: REIT", "MW_Current": 500,
     "MW_Pipeline": 5000, "Capex_2026B": 3.5, "Key_Contracts": "NVIDIA AI Factory, $3B US Hyperscale Fund",
     "Threat": "CRITICAL", "Notes": "$9B dev pipeline; 5 GW buildable globally"},
    {"Ticker": "VNTG", "Company": "Vantage DC", "Tier": "Tier 1: Private", "MW_Current": 1200,
     "MW_Pipeline": 3000, "Capex_2026B": 10.0, "Key_Contracts": "OpenAI; $25B TX + $15B WI",
     "Threat": "CRITICAL", "Notes": "Largest greenfield pipeline; 70% AI bookings"},
    {"Ticker": "CYRS", "Company": "CyrusOne (KKR/GIP)", "Tier": "Tier 1: PE", "MW_Current": 400,
     "MW_Pipeline": 2000, "Capex_2026B": 4.0, "Key_Contracts": "$9.7B debt for expansion; Intelliscale 300kW/rack",
     "Threat": "CRITICAL", "Notes": "KKR/GIP unlimited capital; military + commercial"},
    {"Ticker": "CRSO", "Company": "Crusoe Energy", "Tier": "Tier 2: Neo-Cloud", "MW_Current": 3400,
     "MW_Pipeline": 10000, "Capex_2026B": 5.0, "Key_Contracts": "Stargate (OpenAI/SoftBank), Oracle",
     "Threat": "CRITICAL", "Notes": "3.4 GW nat gas power; 10 GW Wyoming; energy-first model"},
    {"Ticker": "HUT", "Company": "Hut 8", "Tier": "Tier 2: BTC→AI", "MW_Current": 245,
     "MW_Pipeline": 2295, "Capex_2026B": 2.0, "Key_Contracts": "$7B/15yr Fluidstack (Google-backed), Anthropic",
     "Threat": "HIGH", "Notes": "15-year hyperscaler revenue locked; Google backstop"},
    {"Ticker": "RIOT", "Company": "Riot Platforms", "Tier": "Tier 2: BTC→HPC", "MW_Current": 112,
     "MW_Pipeline": 1700, "Capex_2026B": 1.0, "Key_Contracts": "Early stage; appointed Chief DC Officer",
     "Threat": "MEDIUM-HIGH", "Notes": "1.7 GW power pipeline; $180M Q3 2025 rev"},
    {"Ticker": "MARA", "Company": "Marathon Digital", "Tier": "Tier 2: BTC→AI", "MW_Current": 1100,
     "MW_Pipeline": 4000, "Capex_2026B": 1.5, "Key_Contracts": "Starwood Capital JV; Exaion (EDF)",
     "Threat": "MEDIUM-HIGH", "Notes": "1.1 GW owned @ $0.04/kWh; inference focus"},
    {"Ticker": "LNCM", "Company": "Lancium", "Tier": "Tier 2: Energy-first", "MW_Current": 0,
     "MW_Pipeline": 6000, "Capex_2026B": 3.0, "Key_Contracts": "Crusoe/Stargate anchor tenant; 1.2 GW Abilene",
     "Threat": "MEDIUM-HIGH", "Notes": "ERCOT-approved; on-site gas gen; 6 GW target"},
    {"Ticker": "STRMDC", "Company": "Stream Data (Apollo)", "Tier": "Tier 3: Private", "MW_Current": 0,
     "MW_Pipeline": 4000, "Capex_2026B": 2.0, "Key_Contracts": "Apollo-backed; 90%+ Fortune 100 tenants",
     "Threat": "MEDIUM-HIGH", "Notes": "4+ GW pipeline; 650 MW near-term"},
    {"Ticker": "EDGCX", "Company": "EdgeConneX", "Tier": "Tier 3: Private", "MW_Current": 350,
     "MW_Pipeline": 1000, "Capex_2026B": 1.5, "Key_Contracts": "Lambda 30+ MW; 1 GW Sweden",
     "Threat": "MEDIUM-HIGH", "Notes": "80+ DCs globally; 350 MW Japan platform"},
    {"Ticker": "CMPSS", "Company": "Compass DC", "Tier": "Tier 3: Private", "MW_Current": 0,
     "MW_Pipeline": 320, "Capex_2026B": 2.0, "Key_Contracts": "$10B Meridian campus; 500 MW MSP",
     "Threat": "MEDIUM", "Notes": "Hyperscale-exclusive; SE US focus"},
    {"Ticker": "DBNK", "Company": "DataBank", "Tier": "Tier 3: Private", "MW_Current": 544,
     "MW_Pipeline": 672, "Capex_2026B": 0.5, "Key_Contracts": "480 MW Red Oak TX; 74 US sites",
     "Threat": "MEDIUM", "Notes": "Distributed inference play; regional colo"},
    {"Ticker": "BTDR", "Company": "Bitdeer", "Tier": "Tier 2: GPU-aaS", "MW_Current": 200,
     "MW_Pipeline": 1658, "Capex_2026B": 0.5, "Key_Contracts": "GB200/GB300; 180 MW Norway",
     "Threat": "MEDIUM", "Notes": "1,152 GPUs deployed; global pipeline"},
])

# ─── Utility Data ─────────────────────────────────────────────

utilities = pd.DataFrame([
    {"Name": "NextEra Energy", "Power_GW": 6.0, "Key_Deals": "2.5 GW Meta (11 PPAs), Google campus co-dev",
     "Strategy": "10 GW gas-fired TX/PA; co-developing with Google"},
    {"Name": "Constellation Energy", "Power_GW": 30.0, "Key_Deals": "CyrusOne ownership (indirect); Calpine integration",
     "Strategy": "$26.85B rev; $6.5B capex nuclear upgrades; post-Calpine gas fleet"},
    {"Name": "Talen Energy", "Power_GW": 10.7, "Key_Deals": "1,920 MW Amazon PPA (Susquehanna nuclear)",
     "Strategy": "$20B Amazon DC campus co-located at nuclear plant"},
    {"Name": "Vistra Energy", "Power_GW": 8.0, "Key_Deals": "Implicit via power supply",
     "Strategy": "$5.9B adj EBITDA; nuclear fleet; TX retail + wholesale"},
])

# ─── Hyperscaler Data ─────────────────────────────────────────

hyperscalers = pd.DataFrame([
    {"Name": "Amazon (AWS)", "Capex_2024B": 75, "Capex_2025B": 131, "Capex_2026B": 200, "YoY_Growth": 0.53,
     "Self_Build_Pct": 0.32, "Key_SelfBuild": "Susquehanna nuclear campus ($20B, 2032)",
     "FCF_Impact": "-$17B to -$28B", "Debt_Trend": "Increasing"},
    {"Name": "Google (GCP)", "Capex_2024B": 52, "Capex_2025B": 91, "Capex_2026B": 180, "YoY_Growth": 0.98,
     "Self_Build_Pct": 0.27, "Key_SelfBuild": "Kairos nuclear 500MW (2030+), Fervo geothermal",
     "FCF_Impact": "FCF down ~90%", "Debt_Trend": "$90B+ issued"},
    {"Name": "Microsoft (Azure)", "Capex_2024B": 56, "Capex_2025B": 80, "Capex_2026B": 115, "YoY_Growth": 0.44,
     "Self_Build_Pct": 0.38, "Key_SelfBuild": "TMI nuclear restart (835MW, 2028)",
     "FCF_Impact": "FCF down ~28%", "Debt_Trend": "Not tapping debt"},
    {"Name": "Meta", "Capex_2024B": 38, "Capex_2025B": 70, "Capex_2026B": 125, "YoY_Growth": 0.79,
     "Self_Build_Pct": 0.22, "Key_SelfBuild": "Hyperion 5 GW Louisiana (2GW phase 1: 2030)",
     "FCF_Impact": "Significant compression", "Debt_Trend": "$30B+ new"},
    {"Name": "Oracle", "Capex_2024B": 12, "Capex_2025B": 21, "Capex_2026B": 42, "YoY_Growth": 1.0,
     "Self_Build_Pct": 0.17, "Key_SelfBuild": "Abilene TX campus; Oracle rapid builds",
     "FCF_Impact": "BBB- risk", "Debt_Trend": "Most leveraged"},
])
hyperscalers["Total_3P"] = hyperscalers["Capex_2026B"] * (1 - hyperscalers["Self_Build_Pct"])

# ─── Capex Waterfall Data ─────────────────────────────────────

capex_waterfall = pd.DataFrame([
    {"Category": "Chips / GPUs / ASICs", "Pct_Low": 0.25, "Pct_High": 0.30, "Who": "NVIDIA (~80%), AMD, custom"},
    {"Category": "Networking / Optical", "Pct_Low": 0.08, "Pct_High": 0.10, "Who": "Broadcom, Arista, Ciena"},
    {"Category": "Self-Built DC Construction", "Pct_Low": 0.15, "Pct_High": 0.20, "Who": "Internal + construction"},
    {"Category": "Third-Party DC Leases", "Pct_Low": 0.20, "Pct_High": 0.25, "Who": "REITs, Neo-clouds, Miners"},
    {"Category": "Power Infrastructure / PPAs", "Pct_Low": 0.10, "Pct_High": 0.12, "Who": "Utilities, PPAs"},
    {"Category": "Software / Services / Other", "Pct_Low": 0.08, "Pct_High": 0.10, "Who": "Cloud platforms, mgmt"},
])

# ─── Fair Value Data ──────────────────────────────────────────

frontier = pd.DataFrame([
    {"Lab": "Anthropic", "ARR_B": 30, "Growth": "~300%", "Compute_GW": 3.5,
     "Enterprise_Share": "32%", "Key_Partners": "Google/Broadcom TPUs, AWS"},
    {"Lab": "OpenAI", "ARR_B": 25, "Growth": "~150%", "Compute_GW": 7.0,
     "Enterprise_Share": "25%", "Key_Partners": "Microsoft Azure, Stargate/Oracle"},
    {"Lab": "Google DeepMind", "ARR_B": 0, "Growth": "Internal", "Compute_GW": 10.0,
     "Enterprise_Share": "Via GCP", "Key_Partners": "Internal TPU + $175B capex"},
])

# ─── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.title("⚡ AI Stack Dashboard")
    st.caption("OOM Thesis — Full Investment Platform")
    st.divider()

    section = st.radio("Section", [
        "📋 Portfolio",
        "🌍 Competitive Landscape",
        "💵 Capex & Distribution",
        "📊 Analysis",
    ])

    if section == "📋 Portfolio":
        view = st.radio("View", [
            "🏠 Overview",
            "📊 Head-to-Head",
            "💰 Dollar-for-Dollar",
            "🎯 Fair Value & Targets",
        ])
    elif section == "🌍 Competitive Landscape":
        view = st.radio("View", [
            "🗺️ Full Playing Field",
            "⚔️ Threat Matrix",
            "🛡️ Moat Analysis",
            "⛏️ Gold Rush: Bottleneck Map",
        ])
    elif section == "💵 Capex & Distribution":
        view = st.radio("View", [
            "🏦 Hyperscaler Capex",
            "🔀 Self-Build vs Lease",
            "💸 Capex Waterfall",
            "🔗 Contract Map & Cash Flow",
        ])
    elif section == "📊 Analysis":
        view = st.radio("View", [
            "🏗️ Capacity & Timeline",
            "📈 Margins & Debt",
            "🧠 Frontier Models",
            "⚠️ Risk Dashboard",
        ])

    st.divider()
    owner_filter = st.multiselect("Filter by Owner", ["Leopold", "Horton", "Both"], default=["Leopold", "Horton", "Both"])
    filtered = companies[companies["Owner"].isin(owner_filter)]

# ═══════════════════════════════════════════════════════════════
#  PORTFOLIO SECTION
# ═══════════════════════════════════════════════════════════════

if view == "🏠 Overview":
    st.header("The OOM Thesis → Full Stack Investment")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Combined Backlog", f"${filtered['Backlog_B'].sum():.1f}B")
    col2.metric("Combined Mkt Cap", f"${filtered['Mkt_Cap_B'].sum():.1f}B")
    col3.metric("2027E Revenue", f"${filtered['Rev_2027E_B'].sum():.1f}B")
    col4.metric("Combined Debt", f"${filtered['Debt_B'].sum():.1f}B")

    st.divider()
    col_l, col_r = st.columns(2)

    with col_l:
        st.subheader("Leopold's Core Thesis")
        st.markdown("""
        **~1 OOM/year** effective AI compute growth implies:
        - Bottleneck migrates: **Chips → Power → Land**
        - Value accrues to scarce physical resource controllers
        - 49 GW power gap through 2028
        - Bridge window 2025-2029: third-party infra is the only option
        """)

    with col_r:
        st.subheader("The Power Gap")
        gap_data = pd.DataFrame({
            "Period": ["H1 2026", "H2 2026", "2027", "2028"],
            "Demand_GW": [45, 50, 62, 74],
            "Supply_GW": [41, 44, 50, 55],
        })
        fig_gap = go.Figure()
        fig_gap.add_trace(go.Bar(x=gap_data["Period"], y=gap_data["Demand_GW"], name="Demand", marker_color="#f85149"))
        fig_gap.add_trace(go.Bar(x=gap_data["Period"], y=gap_data["Supply_GW"], name="Supply", marker_color="#3fb950"))
        fig_gap.update_layout(barmode="group", template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                             height=300, margin=dict(t=20, b=30), legend=dict(orientation="h", y=1.1))
        st.plotly_chart(fig_gap, use_container_width=True)

    # Backlog treemap
    st.subheader("Portfolio by Contracted Backlog")
    tree_data = filtered[filtered["Backlog_B"] > 0]
    if len(tree_data) > 0:
        fig_tree = px.treemap(tree_data, path=["Owner", "Ticker"], values="Backlog_B",
                              color="EBITDA_Margin", color_continuous_scale="Viridis",
                              hover_data=["Company", "Mkt_Cap_B", "Rev_2026E_B"])
        fig_tree.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", height=400, margin=dict(t=20, b=20))
        st.plotly_chart(fig_tree, use_container_width=True)


elif view == "📊 Head-to-Head":
    st.header("Head-to-Head: Leopold vs Horton")

    display_cols = ["Ticker", "Company", "Owner", "Model", "Mkt_Cap_B", "Backlog_B",
                    "MW_Contracted", "Rev_2026E_B", "Rev_2027E_B", "EBITDA_Margin",
                    "Debt_B", "Avg_Debt_Cost", "Anchor"]
    st.dataframe(
        filtered[display_cols].style.format({
            "Mkt_Cap_B": "${:.1f}B", "Backlog_B": "${:.1f}B",
            "Rev_2026E_B": "${:.2f}B", "Rev_2027E_B": "${:.2f}B",
            "EBITDA_Margin": "{:.0%}", "Debt_B": "${:.1f}B", "Avg_Debt_Cost": "{:.1%}",
            "MW_Contracted": "{:,.0f} MW",
        }),
        use_container_width=True, height=400,
    )

    st.subheader("Compare Two Companies")
    col1, col2 = st.columns(2)
    with col1:
        pick_a = st.selectbox("Company A", filtered["Ticker"].tolist(), index=0)
    with col2:
        default_b = min(1, len(filtered) - 1)
        pick_b = st.selectbox("Company B", filtered["Ticker"].tolist(), index=default_b)

    a = companies[companies["Ticker"] == pick_a].iloc[0]
    b = companies[companies["Ticker"] == pick_b].iloc[0]

    metrics = [
        ("Backlog / $1 Invested", "Backlog_Per_Dollar", "${:.2f}", True),
        ("2026E Rev / $1 Invested", "Rev_Per_Dollar_2026", "${:.2f}", True),
        ("EBITDA Margin", "EBITDA_Margin", "{:.0%}", True),
        ("Debt / Equity", "Debt_Equity", "{:.2f}x", False),
        ("Avg Debt Cost", "Avg_Debt_Cost", "{:.1%}", False),
        ("Interest as % of Rev", "Interest_Pct_Rev", "{:.1%}", False),
        ("MW Contracted", "MW_Contracted", "{:,.0f}", True),
        ("FV Upside %", "Upside_Pct", "{:.0f}%", True),
    ]

    comparison_data = []
    for label, col, fmt, higher_is_better in metrics:
        va, vb = a[col], b[col]
        winner = pick_a if (va > vb) == higher_is_better else pick_b
        comparison_data.append({"Metric": label, pick_a: fmt.format(va), pick_b: fmt.format(vb), "Edge": winner})
    st.dataframe(pd.DataFrame(comparison_data), use_container_width=True, height=350)


elif view == "💰 Dollar-for-Dollar":
    st.header("Dollar-for-Dollar Value Comparison")
    st.caption("For every $1 invested today, what do you get?")

    fig_bpd = px.bar(filtered.sort_values("Backlog_Per_Dollar", ascending=True),
                     x="Backlog_Per_Dollar", y="Ticker", orientation="h",
                     color="Owner", color_discrete_map={"Leopold": "#58a6ff", "Horton": "#39d2c0", "Both": "#bc8cff"},
                     title="Backlog per $1 Invested")
    fig_bpd.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117", height=400)
    st.plotly_chart(fig_bpd, use_container_width=True)

    fig_rpd = px.bar(filtered.sort_values("Rev_Per_Dollar_2026", ascending=True),
                     x="Rev_Per_Dollar_2026", y="Ticker", orientation="h",
                     color="Owner", color_discrete_map={"Leopold": "#58a6ff", "Horton": "#39d2c0", "Both": "#bc8cff"},
                     title="2026E Revenue per $1 Invested")
    fig_rpd.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117", height=400)
    st.plotly_chart(fig_rpd, use_container_width=True)

    fig_mw = px.bar(filtered.sort_values("MW_Per_B", ascending=True),
                    x="MW_Per_B", y="Ticker", orientation="h",
                    color="Owner", color_discrete_map={"Leopold": "#58a6ff", "Horton": "#39d2c0", "Both": "#bc8cff"},
                    title="Contracted MW per $1B Market Cap")
    fig_mw.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117", height=400)
    st.plotly_chart(fig_mw, use_container_width=True)


elif view == "🎯 Fair Value & Targets":
    st.header("Fair Value Estimates — EOY 2027 (OOM Thesis)")
    st.caption("Blended: Revenue Multiple + Backlog Yield + NOI Capitalization")

    fv_cols = ["Ticker", "Company", "Model", "Price", "FV_Low", "FV_Mid", "FV_High", "Upside_Pct"]
    fv_display = filtered[fv_cols].copy()
    fv_display = fv_display.sort_values("Upside_Pct", ascending=False)

    st.dataframe(fv_display.style.format({
        "Price": "${:.2f}", "FV_Low": "${:.0f}", "FV_Mid": "${:.0f}", "FV_High": "${:.0f}",
        "Upside_Pct": "+{:.0f}%",
    }), use_container_width=True, height=380)

    # Visual comparison
    fig_fv = go.Figure()
    for _, row in fv_display.iterrows():
        fig_fv.add_trace(go.Bar(x=[row["Ticker"]], y=[row["Price"]], name="Current", marker_color="#f85149",
                                showlegend=(_ == 0)))
        fig_fv.add_trace(go.Bar(x=[row["Ticker"]], y=[row["FV_Mid"]], name="FV Mid", marker_color="#3fb950",
                                showlegend=(_ == 0)))
    fig_fv.update_layout(barmode="group", template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                         height=450, title="Current Price vs Fair Value Midpoint (EOY 2027)",
                         yaxis_title="Price ($)", legend=dict(orientation="h", y=1.1))
    st.plotly_chart(fig_fv, use_container_width=True)

    # EV/FCF comparison
    st.subheader("EV / 2027E FCF")
    fig_evfcf = go.Figure()
    for _, row in filtered.iterrows():
        fig_evfcf.add_trace(go.Bar(
            x=[row["Ticker"]], y=[(row["EV_FCF_Low"] + row["EV_FCF_High"]) / 2],
            error_y=dict(type="data", array=[(row["EV_FCF_High"] - row["EV_FCF_Low"]) / 2],
                        arrayminus=[(row["EV_FCF_High"] - row["EV_FCF_Low"]) / 2]),
            marker_color="#e3b341", showlegend=False,
        ))
    fig_evfcf.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                            height=400, yaxis_title="EV / 2027E FCF (lower = cheaper)")
    st.plotly_chart(fig_evfcf, use_container_width=True)
    st.caption("CLSK range is wide because AI pivot scenario creates massive FCF optionality")


# ═══════════════════════════════════════════════════════════════
#  COMPETITIVE LANDSCAPE SECTION
# ═══════════════════════════════════════════════════════════════

elif view == "🗺️ Full Playing Field":
    st.header("The Full Playing Field — All Competitors")
    st.caption("Your 8 companies vs. the rest of the market")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Tier 1 REITs", "4 players", "20+ GW pipeline")
    col2.metric("Tier 2 Neo/Miners", "7+ players", "25+ GW pipeline")
    col3.metric("Tier 3 Builders", "5+ players", "10+ GW pipeline")
    col4.metric("Tier 4 Utilities", "4 players", "55+ GW supply")

    st.divider()

    tier_filter = st.multiselect("Filter by Tier", competitors["Tier"].unique().tolist(),
                                  default=competitors["Tier"].unique().tolist())
    comp_filtered = competitors[competitors["Tier"].isin(tier_filter)]

    st.dataframe(comp_filtered[["Ticker", "Company", "Tier", "MW_Current", "MW_Pipeline", "Capex_2026B",
                                 "Key_Contracts", "Threat"]].style.format({
        "MW_Current": "{:,.0f} MW", "MW_Pipeline": "{:,.0f} MW", "Capex_2026B": "${:.1f}B",
    }), use_container_width=True, height=500)

    # Pipeline comparison chart
    st.subheader("MW Pipeline: Your 8 vs Competitors")
    your8_pipeline = companies["MW_Contracted"].sum()
    tier1_pipeline = competitors[competitors["Tier"].str.contains("Tier 1")]["MW_Pipeline"].sum()
    tier2_pipeline = competitors[competitors["Tier"].str.contains("Tier 2")]["MW_Pipeline"].sum()
    tier3_pipeline = competitors[competitors["Tier"].str.contains("Tier 3")]["MW_Pipeline"].sum()

    fig_pipe = go.Figure(data=[go.Bar(
        x=["Your 8 Portfolio", "Tier 1 REITs", "Tier 2 Neo/Miners", "Tier 3 Builders"],
        y=[your8_pipeline, tier1_pipeline, tier2_pipeline, tier3_pipeline],
        marker_color=["#bc8cff", "#f85149", "#d29922", "#58a6ff"],
        text=[f"{v:,.0f} MW" for v in [your8_pipeline, tier1_pipeline, tier2_pipeline, tier3_pipeline]],
        textposition="outside",
    )])
    fig_pipe.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                           height=400, title="Total MW Pipeline by Category", yaxis_title="MW")
    st.plotly_chart(fig_pipe, use_container_width=True)

    st.info("""
    **Why your 8 still win despite smaller pipeline:**
    The Tier 1 REITs have 13x your pipeline — but your 8 have $88.2B in *signed contracts*,
    existing grid interconnects (8+ year moat), and 6-18 month deploy times vs 3-7 years for greenfield.
    In the 2025-2029 bridge window, speed beats scale.
    """)

    # Utility gatekeepers
    st.subheader("Tier 4: Utility Gatekeepers")
    st.caption("They don't build DCs — but they control the power destiny of everyone who does")
    st.dataframe(utilities, use_container_width=True, hide_index=True)


elif view == "⚔️ Threat Matrix":
    st.header("Competitive Threat Matrix")
    st.caption("Impact assessment of each competitor tier on your portfolio")

    threat_colors = {"CRITICAL": "#f85149", "HIGH": "#d29922", "MEDIUM-HIGH": "#58a6ff", "MEDIUM": "#3fb950"}

    fig_threat = go.Figure()
    for _, comp in competitors.iterrows():
        color = threat_colors.get(comp["Threat"], "#8b949e")
        fig_threat.add_trace(go.Scatter(
            x=[comp["MW_Pipeline"]], y=[comp["Capex_2026B"]],
            mode="markers+text", text=[comp["Ticker"]], textposition="top center",
            marker=dict(size=max(15, comp["MW_Pipeline"] / 150), color=color, opacity=0.8),
            showlegend=False,
            hovertext=f"{comp['Company']}<br>Threat: {comp['Threat']}<br>Pipeline: {comp['MW_Pipeline']:,.0f} MW<br>Capex: ${comp['Capex_2026B']:.1f}B",
        ))

    # Add your 8
    for _, co in companies.iterrows():
        fig_threat.add_trace(go.Scatter(
            x=[co["MW_Contracted"]], y=[co["Mkt_Cap_B"] * 0.1],  # Rough capex proxy
            mode="markers+text", text=[co["Ticker"]], textposition="top center",
            marker=dict(size=20, color="#bc8cff", opacity=0.9, symbol="diamond"),
            showlegend=False,
            hovertext=f"{co['Company']} (YOUR PICK)<br>Contracted: {co['MW_Contracted']:,.0f} MW<br>Mkt Cap: ${co['Mkt_Cap_B']:.1f}B",
        ))

    fig_threat.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                              height=550, title="Threat Landscape: Pipeline MW vs 2026 Capex",
                              xaxis_title="MW Pipeline", yaxis_title="2026E Capex ($B)",
                              xaxis_type="log")
    st.plotly_chart(fig_threat, use_container_width=True)
    st.caption("Circles = competitors (color = threat level). Diamonds = your portfolio. Size = pipeline scale.")

    st.subheader("Threat Assessment Summary")
    st.error("""
    **CRITICAL threats:** Equinix, Digital Realty, Vantage, CyrusOne (REITs with unlimited capital),
    and Crusoe Energy (energy-first model, 3.4 GW power, Stargate relationship).
    These 5 entities could collectively capture 60%+ of the third-party DC lease pool.
    """)
    st.warning("""
    **HIGH threats:** Hut 8 ($7B/15yr Google-backed deal), Marathon ($0.04/kWh), Riot (1.7 GW pipeline).
    These BTC miners are doing exactly what WULF/CORZ/CIFR are doing — but some are further along.
    """)
    st.info("""
    **Mitigant:** Your 8 have $88.2B in *signed contracts*. Competitors can build pipeline, but they
    can't displace already-committed hyperscaler spend. The moat is time + existing infrastructure.
    """)


elif view == "🛡️ Moat Analysis":
    st.header("Moat Analysis — Why Your 8 Still Win")

    moat_data = pd.DataFrame([
        {"Ticker": "CRWV", "Grid": 2, "Backlog": 5, "Speed": 5, "Bridge": 5, "BTC_Cash": 1, "Total": 18},
        {"Ticker": "IREN", "Grid": 5, "Backlog": 4, "Speed": 5, "Bridge": 5, "BTC_Cash": 4, "Total": 23},
        {"Ticker": "CORZ", "Grid": 5, "Backlog": 4, "Speed": 5, "Bridge": 5, "BTC_Cash": 4, "Total": 23},
        {"Ticker": "CIFR", "Grid": 5, "Backlog": 3, "Speed": 5, "Bridge": 5, "BTC_Cash": 4, "Total": 22},
        {"Ticker": "APLD", "Grid": 3, "Backlog": 4, "Speed": 3, "Bridge": 4, "BTC_Cash": 1, "Total": 15},
        {"Ticker": "WULF", "Grid": 5, "Backlog": 3, "Speed": 5, "Bridge": 5, "BTC_Cash": 4, "Total": 22},
        {"Ticker": "CLSK", "Grid": 5, "Backlog": 1, "Speed": 3, "Bridge": 3, "BTC_Cash": 5, "Total": 17},
        {"Ticker": "SKM", "Grid": 2, "Backlog": 2, "Speed": 2, "Bridge": 2, "BTC_Cash": 1, "Total": 9},
    ])

    # Radar chart for each company
    categories = ["Grid Interconnect", "Backlog", "Speed-to-Deploy", "Bridge Window", "BTC Cash Flow"]

    fig_radar = go.Figure()
    colors = {"CRWV": "#bc8cff", "IREN": "#3fb950", "CORZ": "#58a6ff", "CIFR": "#39d2c0",
              "WULF": "#d29922", "CLSK": "#f85149", "APLD": "#e3b341", "SKM": "#8b949e"}

    selected_companies = st.multiselect("Select companies for radar", moat_data["Ticker"].tolist(),
                                         default=["IREN", "CORZ", "CRWV", "CLSK"])
    for ticker in selected_companies:
        row = moat_data[moat_data["Ticker"] == ticker].iloc[0]
        fig_radar.add_trace(go.Scatterpolar(
            r=[row["Grid"], row["Backlog"], row["Speed"], row["Bridge"], row["BTC_Cash"], row["Grid"]],
            theta=categories + [categories[0]],
            fill="toself", name=ticker, opacity=0.3,
            line=dict(color=colors.get(ticker, "#58a6ff")),
        ))

    fig_radar.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0, 5]),
                                        bgcolor="#161b22"),
                            template="plotly_dark", paper_bgcolor="#0d1117",
                            height=500, title="Moat Strength Radar (5 = strongest)")
    st.plotly_chart(fig_radar, use_container_width=True)

    # Moat ranking table
    st.subheader("Moat Score Rankings")
    moat_data = moat_data.sort_values("Total", ascending=False)
    st.dataframe(moat_data.style.format({"Total": "{}/25"}), use_container_width=True, hide_index=True)

    st.success("""
    **IREN and CORZ tie for strongest moat (23/25):**
    Both own their grid, have large contracted backlogs, deploy fast, are perfectly positioned for the bridge window,
    and have BTC mining cash flow for self-funding. CIFR (22/25) and WULF (22/25) are close behind.
    """)


elif view == "⛏️ Gold Rush: Bottleneck Map":
    st.header("The AI Gold Rush: Who Owns the Mine?")
    st.caption("Tokens = Gold. Operators = Miners. Inputs = Energy, Land, Water, Chips.")

    st.subheader("Bottleneck Migration Over Time")
    bottleneck_data = pd.DataFrame([
        {"Bottleneck": "Chips (GPUs)", "2023": 5, "2024": 4, "2025": 3, "2026": 2, "2027-28": 1},
        {"Bottleneck": "Power / Energy", "2023": 1, "2024": 2, "2025": 4, "2026": 5, "2027-28": 5},
        {"Bottleneck": "Land + Grid", "2023": 1, "2024": 1, "2025": 2, "2026": 4, "2027-28": 5},
        {"Bottleneck": "Regulatory", "2023": 1, "2024": 1, "2025": 2, "2026": 3, "2027-28": 4},
        {"Bottleneck": "Transformers/Switchgear", "2023": 1, "2024": 2, "2025": 4, "2026": 5, "2027-28": 4},
    ])
    fig_bn = go.Figure()
    colors = {"Chips (GPUs)": "#bc8cff", "Power / Energy": "#f85149", "Land + Grid": "#d29922",
              "Regulatory": "#8b949e", "Transformers/Switchgear": "#e3b341"}
    for _, row in bottleneck_data.iterrows():
        fig_bn.add_trace(go.Scatter(
            x=["2023", "2024", "2025", "2026", "2027-28"],
            y=[row["2023"], row["2024"], row["2025"], row["2026"], row["2027-28"]],
            name=row["Bottleneck"], mode="lines+markers",
            line=dict(width=3, color=colors.get(row["Bottleneck"], "#58a6ff")),
        ))
    fig_bn.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                          yaxis_title="Severity (1=low, 5=critical)", height=400)
    st.plotly_chart(fig_bn, use_container_width=True)

    st.subheader("Infrastructure Bottleneck Detail")
    bottleneck_detail = pd.DataFrame([
        {"Bottleneck": "Power Transformers", "Lead Time": "128-144 weeks", "Severity": "CRITICAL",
         "Mitigation": "GE Vernova NC facility (2x), Vietnam $200M", "Eases": "Late 2026-2027"},
        {"Bottleneck": "Grid Interconnect", "Lead Time": ">8 years (PJM)", "Severity": "CRITICAL",
         "Mitigation": "FERC Dec 2025 co-location order; 238 state bills", "Eases": "2027-2028"},
        {"Bottleneck": "Switchgear", "Lead Time": "~151 weeks", "Severity": "HIGH",
         "Mitigation": "Limited; competitive procurement", "Eases": "2027+"},
        {"Bottleneck": "Transmission Lines", "Lead Time": "3-5 years", "Severity": "HIGH",
         "Mitigation": "Dominion $50.1B plan (2025-29)", "Eases": "2028-2030"},
        {"Bottleneck": "Skilled Labor", "Lead Time": "Persistent", "Severity": "MODERATE",
         "Mitigation": "Training programs", "Eases": "Ongoing"},
    ])
    st.dataframe(bottleneck_detail, use_container_width=True, hide_index=True)

    st.subheader("Who Owns What — Apples to Apples")
    ownership_data = pd.DataFrame([
        {"Ticker": "IREN", "Land": "Owned", "Power": "Owned", "Grid": "Owned", "GPUs": "Owned", "Contracts": "$9.7B", "Model": "Full Vertical"},
        {"Ticker": "CIFR", "Land": "Owned", "Power": "Owned", "Grid": "Owned", "GPUs": "No (colo)", "Contracts": "$5.5B", "Model": "Landlord"},
        {"Ticker": "WULF", "Land": "80yr Lease", "Power": "Nuclear-adj.", "Grid": "Owned", "GPUs": "No (colo)", "Contracts": "Undisclosed", "Model": "Landlord"},
        {"Ticker": "CORZ", "Land": "Own/Lease", "Power": "Owned", "Grid": "Owned", "GPUs": "No (colo)", "Contracts": "$10.2B", "Model": "Landlord"},
        {"Ticker": "CLSK", "Land": "Owned", "Power": "Owned", "Grid": "Owned", "GPUs": "Mining rigs", "Contracts": "$0 AI", "Model": "Power Option"},
        {"Ticker": "CRWV", "Land": "Leased", "Power": "Via DC Lease", "Grid": "Via Landlords", "GPUs": "Owned", "Contracts": "$88.2B total", "Model": "GPU Cloud"},
        {"Ticker": "APLD", "Land": "Leased", "Power": "PPA", "Grid": "Partial", "GPUs": "No (colo)", "Contracts": "$16B", "Model": "Landlord"},
        {"Ticker": "SKM", "Land": "Korean sites", "Power": "Grid", "Grid": "Korea", "GPUs": "No", "Contracts": "Korean mkt", "Model": "Telco-DC"},
    ])
    st.dataframe(ownership_data, use_container_width=True, hide_index=True, height=350)


# ═══════════════════════════════════════════════════════════════
#  CAPEX & DISTRIBUTION SECTION
# ═══════════════════════════════════════════════════════════════

elif view == "🏦 Hyperscaler Capex":
    st.header("Hyperscaler Capex: ~$660B in 2026")

    col1, col2, col3 = st.columns(3)
    total_2026 = hyperscalers["Capex_2026B"].sum()
    total_3p = hyperscalers["Total_3P"].sum()
    col1.metric("Total 2026E Capex", f"${total_2026:.0f}B")
    col2.metric("Flowing to 3rd Parties", f"${total_3p:.0f}B", f"{total_3p/total_2026*100:.0f}%")
    col3.metric("Your 8's Est. Share", "$20-36B", "8-15% of 3P pool")

    # Capex growth by hyperscaler
    fig_capex = go.Figure()
    fig_capex.add_trace(go.Bar(x=hyperscalers["Name"], y=hyperscalers["Capex_2024B"],
                               name="2024", marker_color="#8b949e"))
    fig_capex.add_trace(go.Bar(x=hyperscalers["Name"], y=hyperscalers["Capex_2025B"],
                               name="2025", marker_color="#58a6ff"))
    fig_capex.add_trace(go.Bar(x=hyperscalers["Name"], y=hyperscalers["Capex_2026B"],
                               name="2026E", marker_color="#3fb950"))
    fig_capex.update_layout(barmode="group", template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                            height=450, title="Hyperscaler Capex Trajectory ($B)", yaxis_title="Capex ($B)")
    st.plotly_chart(fig_capex, use_container_width=True)

    st.subheader("Self-Build % and Third-Party Overflow")
    st.dataframe(hyperscalers[["Name", "Capex_2026B", "Self_Build_Pct", "Total_3P", "Key_SelfBuild", "FCF_Impact"]].style.format({
        "Capex_2026B": "${:.0f}B", "Self_Build_Pct": "{:.0%}", "Total_3P": "${:.1f}B",
    }), use_container_width=True, hide_index=True)

    st.warning("""
    **The $662B iceberg:** Moody's identified $662B in off-balance-sheet DC lease commitments across the 5 hyperscalers.
    These are obligations that haven't begun yet — equal to 113% of their combined adjusted debt.
    This is committed spend that *must* flow to third-party operators. Your 8 are among the recipients.
    """)


elif view == "🔀 Self-Build vs Lease":
    st.header("Self-Build vs Lease — Why 60-80% Must Flow Out")

    col_l, col_r = st.columns(2)
    with col_l:
        st.subheader("Why They Lease")
        st.markdown("""
        1. **Speed:** 6-18 months (lease) vs 3-7 years (build)
        2. **Balance sheet:** $662B off-balance-sheet keeps ratings clean
        3. **Flexibility:** AI hardware cycles (4-6yr) vs DC lifespan (15yr)
        4. **Risk transfer:** Construction, power, ops risk on the operator
        """)

    with col_r:
        st.subheader("Why They Self-Build")
        st.markdown("""
        1. **Cost:** 20-40% cheaper over 10+ years
        2. **Customization:** AI needs specific cooling, density, networking
        3. **Control:** No dependency on third parties for uptime
        4. **Strategic:** Nuclear PPAs require ownership
        """)

    # Self-build timeline
    st.subheader("Self-Build Project Timelines")
    selfbuild = pd.DataFrame([
        {"Project": "TMI Nuclear Restart (MSFT)", "Start": 2025, "Ready": 2028, "MW": 835},
        {"Project": "Susquehanna Campus (AMZN)", "Start": 2024, "Ready": 2032, "MW": 1920},
        {"Project": "Hyperion Phase 1 (META)", "Start": 2025, "Ready": 2030, "MW": 2000},
        {"Project": "Kairos Nuclear (GOOG)", "Start": 2024, "Ready": 2030, "MW": 500},
        {"Project": "Fervo Geothermal (GOOG)", "Start": 2024, "Ready": 2027, "MW": 400},
    ])

    fig_timeline = go.Figure()
    for i, row in selfbuild.iterrows():
        fig_timeline.add_trace(go.Bar(
            x=[row["Ready"] - row["Start"]], y=[row["Project"]], orientation="h",
            base=[row["Start"]], marker_color=["#f85149", "#d29922", "#bc8cff", "#3fb950", "#58a6ff"][i],
            text=f"{row['MW']} MW ({row['Ready']})", textposition="inside",
            showlegend=False,
        ))
    fig_timeline.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                                height=350, title="Years Until Self-Build Delivers",
                                xaxis_title="Year", xaxis=dict(range=[2024, 2033]))
    st.plotly_chart(fig_timeline, use_container_width=True)

    st.success("""
    **The bridge window is 2025-2029.** The earliest major self-build (Fervo geothermal at 400MW) delivers in 2027.
    TMI restart is 2028. Hyperion Phase 1 is 2030. Susquehanna is 2032.
    Your 8 companies fill the gap during this period. That's the entire investment thesis.
    """)


elif view == "💸 Capex Waterfall":
    st.header("Where Does $660B Go? The Capex Waterfall")

    total_capex = 660  # midpoint estimate
    capex_waterfall["Amt_Mid"] = capex_waterfall.apply(lambda r: total_capex * (r["Pct_Low"] + r["Pct_High"]) / 2, axis=1)

    fig_waterfall = go.Figure(go.Waterfall(
        x=capex_waterfall["Category"],
        y=capex_waterfall["Amt_Mid"],
        text=[f"${v:.0f}B" for v in capex_waterfall["Amt_Mid"]],
        textposition="outside",
        connector=dict(line=dict(color="#30363d")),
        increasing=dict(marker=dict(color="#58a6ff")),
    ))
    fig_waterfall.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                                 height=450, title="2026E Hyperscaler Capex Distribution ($B)",
                                 yaxis_title="$B", showlegend=False)
    st.plotly_chart(fig_waterfall, use_container_width=True)

    # Third-party DC pool breakdown
    st.subheader("Third-Party DC Lease Pool: ~$150B → Who Gets It?")
    pool_data = pd.DataFrame([
        {"Segment": "Tier 1 REITs (EQIX, DLR, Vantage, CyrusOne)", "Share": 0.575, "Amt": 86, "Color": "#f85149"},
        {"Segment": "Your 8 Portfolio", "Share": 0.175, "Amt": 26, "Color": "#bc8cff"},
        {"Segment": "Other Tier 2 (Crusoe, HUT, RIOT, MARA, Lancium)", "Share": 0.125, "Amt": 19, "Color": "#d29922"},
        {"Segment": "Tier 3 (Compass, Stream, EdgeConneX, etc.)", "Share": 0.125, "Amt": 19, "Color": "#58a6ff"},
    ])

    fig_pool = go.Figure(data=[go.Pie(
        labels=pool_data["Segment"], values=pool_data["Amt"],
        marker=dict(colors=pool_data["Color"].tolist()),
        textinfo="label+value+percent", textposition="outside",
        hole=0.4,
    )])
    fig_pool.update_layout(template="plotly_dark", paper_bgcolor="#0d1117",
                           height=450, title="Third-Party DC Lease Pool Distribution ($B)")
    st.plotly_chart(fig_pool, use_container_width=True)


elif view == "🔗 Contract Map & Cash Flow":
    st.header("Contract Map — Who Gets What")

    # Sankey diagram
    st.subheader("Capital Flow: Hyperscalers → Your 8")

    labels = ["Meta", "OpenAI", "Microsoft", "AWS", "CoreWeave",  # 0-4
              "CRWV", "IREN", "CORZ", "CIFR", "APLD", "WULF", "CLSK", "SKM"]  # 5-12

    fig_sankey = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15, thickness=20, label=labels,
            color=["#f85149"]*5 + ["#bc8cff"] + ["#3fb950"]*4 + ["#d29922", "#e3b341", "#8b949e"],
        ),
        link=dict(
            source=[0, 1, 2, 3, 4, 4, 2],
            target=[5, 5, 5, 8, 7, 9, 6],
            value=[21, 22.4, 5.0, 5.5, 10.2, 5.0, 9.7],
            color=["rgba(248,81,73,0.3)"] * 4 + ["rgba(88,166,255,0.3)"] * 2 + ["rgba(63,185,80,0.3)"],
        ),
    )])
    fig_sankey.update_layout(template="plotly_dark", paper_bgcolor="#0d1117",
                              title="Contract Value Flow ($B)", height=500, font=dict(size=12, color="#e6edf3"))
    st.plotly_chart(fig_sankey, use_container_width=True)

    # Revenue distribution table
    st.subheader("Implied Revenue Distribution (2026-2027)")
    rev_dist = companies[["Ticker", "Company", "Model", "Backlog_B", "Rev_2026E_B", "Rev_2027E_B",
                           "FCF_Margin", "FCF_2027E_Low", "FCF_2027E_High"]].copy()
    rev_dist = rev_dist.sort_values("Rev_2027E_B", ascending=False)

    st.dataframe(rev_dist.style.format({
        "Backlog_B": "${:.1f}B", "Rev_2026E_B": "${:.2f}B", "Rev_2027E_B": "${:.2f}B",
        "FCF_Margin": "{:.0%}", "FCF_2027E_Low": "${:.2f}B", "FCF_2027E_High": "${:.2f}B",
    }), use_container_width=True, hide_index=True)

    # Cash flow waterfall model
    st.subheader("Cash Flow Waterfall by Business Model")
    models = pd.DataFrame([
        {"Item": "Gross Revenue", "Model_A": 100, "Model_B": 100, "Model_C": 100},
        {"Item": "Power Cost", "Model_A": -30, "Model_B": -20, "Model_C": -12},
        {"Item": "GPU Depreciation", "Model_A": -18, "Model_B": 0, "Model_C": 0},
        {"Item": "Debt Service", "Model_A": -12, "Model_B": -10, "Model_C": -6},
        {"Item": "Operations / SGA", "Model_A": -10, "Model_B": -12, "Model_C": -10},
        {"Item": "Free Cash Flow", "Model_A": 30, "Model_B": 58, "Model_C": 72},
    ])

    fig_cf = go.Figure()
    fig_cf.add_trace(go.Bar(x=models["Item"], y=models["Model_A"], name="Model A: GPU Cloud (CRWV, IREN, APLD)",
                            marker_color="#bc8cff"))
    fig_cf.add_trace(go.Bar(x=models["Item"], y=models["Model_B"], name="Model B: Landlord (CORZ, CIFR, WULF)",
                            marker_color="#58a6ff"))
    fig_cf.add_trace(go.Bar(x=models["Item"], y=models["Model_C"], name="Model C: Power Option (CLSK)",
                            marker_color="#e3b341"))
    fig_cf.update_layout(barmode="group", template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                          height=450, title="Unit Economics per $100 Revenue by Model", yaxis_title="$")
    st.plotly_chart(fig_cf, use_container_width=True)


# ═══════════════════════════════════════════════════════════════
#  ANALYSIS SECTION
# ═══════════════════════════════════════════════════════════════

elif view == "🏗️ Capacity & Timeline":
    st.header("Capacity & Deployment Timeline")

    fig_cap = make_subplots(rows=1, cols=2, subplot_titles=("Active MW", "Contracted MW"))
    sorted_f = filtered.sort_values("MW_Active")
    fig_cap.add_trace(go.Bar(x=sorted_f["MW_Active"], y=sorted_f["Ticker"], orientation="h",
                              marker_color="#3fb950", name="Active"), row=1, col=1)
    sorted_f2 = filtered.sort_values("MW_Contracted")
    fig_cap.add_trace(go.Bar(x=sorted_f2["MW_Contracted"], y=sorted_f2["Ticker"], orientation="h",
                              marker_color="#58a6ff", name="Contracted"), row=1, col=2)
    fig_cap.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                           height=450, showlegend=False)
    st.plotly_chart(fig_cap, use_container_width=True)

    # Revenue growth trajectory
    st.subheader("Revenue Growth: 2026E → 2027E")
    fig_rev = go.Figure()
    for _, row in filtered.iterrows():
        fig_rev.add_trace(go.Scatter(
            x=["2026E", "2027E"], y=[row["Rev_2026E_B"], row["Rev_2027E_B"]],
            mode="lines+markers+text", name=row["Ticker"],
            text=[f"${row['Rev_2026E_B']:.1f}B", f"${row['Rev_2027E_B']:.1f}B"],
            textposition="top center",
        ))
    fig_rev.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                           height=400, yaxis_title="Revenue ($B)", yaxis_type="log")
    st.plotly_chart(fig_rev, use_container_width=True)


elif view == "📈 Margins & Debt":
    st.header("Margins & Debt Analysis")

    # Margin vs debt scatter
    fig_md = px.scatter(filtered, x="Debt_Equity", y="EBITDA_Margin", size="Mkt_Cap_B",
                         color="Model", text="Ticker",
                         color_discrete_map={"A: GPU Cloud": "#bc8cff", "A/B Hybrid": "#39d2c0",
                                             "B: Landlord": "#58a6ff", "C: Power Option": "#e3b341",
                                             "Telco-Infra": "#8b949e"},
                         title="EBITDA Margin vs Debt/Equity")
    fig_md.update_traces(textposition="top center")
    fig_md.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                          height=450, xaxis_title="Debt/Equity Ratio", yaxis_title="EBITDA Margin")
    st.plotly_chart(fig_md, use_container_width=True)

    # Interest burden
    st.subheader("Interest Burden as % of Revenue")
    fig_int = px.bar(filtered.sort_values("Interest_Pct_Rev"),
                      x="Interest_Pct_Rev", y="Ticker", orientation="h",
                      color="Interest_Pct_Rev", color_continuous_scale="RdYlGn_r",
                      title="Annual Interest / 2026E Revenue")
    fig_int.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                           height=400, xaxis=dict(tickformat=".0%"))
    st.plotly_chart(fig_int, use_container_width=True)

    st.info("""
    **Sweet spot:** IREN (0% debt cost — zero-coupon financing) and CLSK (0.15x D/E) have the cleanest
    balance sheets. APLD ($4.5B at 9.25%) and CRWV ($29.8B at ~11%) carry the heaviest interest burden.
    Model B landlords (CORZ, CIFR, WULF) are in the Goldilocks zone — moderate debt, high margins.
    """)


elif view == "🧠 Frontier Models":
    st.header("Frontier Model Economics")
    st.caption("The demand side — who's buying all this compute?")

    st.dataframe(frontier, use_container_width=True, hide_index=True)

    # Compute demand visualization
    fig_compute = go.Figure(data=[go.Bar(
        x=frontier["Lab"], y=frontier["Compute_GW"],
        marker_color=["#bc8cff", "#3fb950", "#58a6ff"],
        text=[f"{v} GW" for v in frontier["Compute_GW"]],
        textposition="outside",
    )])
    fig_compute.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                               height=350, title="Compute Demand by Frontier Lab (GW)",
                               yaxis_title="GW Demand")
    st.plotly_chart(fig_compute, use_container_width=True)

    st.subheader("Mythos: The OOM Thesis Validated")
    st.success("""
    **Claude Mythos** (April 7, 2026) — "by far the most powerful AI model we've ever developed."
    93.9% SWE-bench (vs Opus 4.6 at 72.0%). This is the recursive self-improvement loop Leopold predicted:
    better models → better researchers → better models → more compute demand → more power needed.
    Each OOM of capability improvement generates multiplicative demand for infrastructure.
    """)


elif view == "⚠️ Risk Dashboard":
    st.header("Risk Dashboard — What Could Kill the Thesis")

    risks = pd.DataFrame([
        {"Risk": "Hyperscaler Capex Pullback", "Probability": 0.12, "Impact": 5,
         "Description": "AI revenue disappoints → capex cut from $660B to $300B. Game theory mitigates (prisoner's dilemma)."},
        {"Risk": "REITs Eat the Lunch", "Probability": 0.22, "Impact": 3,
         "Description": "EQIX/DLR/Vantage execute faster than expected, redirect capex. Mitigant: signed contracts."},
        {"Risk": "Crusoe/Neo-Cloud Disruption", "Probability": 0.17, "Impact": 3,
         "Description": "Crusoe's $0.03/kWh model undercuts traditional operators. Watch for IPO."},
        {"Risk": "Algorithmic Efficiency", "Probability": 0.08, "Impact": 4,
         "Description": "Power-per-FLOP drops faster than demand grows. Jevons Paradox historically wins."},
        {"Risk": "Regulatory/ESG Backlash", "Probability": 0.17, "Impact": 2,
         "Description": "238 state bills in 2025; moratoriums in Virginia. Paradoxically helps existing operators."},
        {"Risk": "Customer Concentration", "Probability": 0.12, "Impact": 4,
         "Description": "CRWV 67% MSFT. Single-customer renegotiation or shift to self-build."},
    ])
    risks["Risk_Score"] = risks["Probability"] * risks["Impact"]

    fig_risk = px.scatter(risks, x="Probability", y="Impact", size="Risk_Score",
                           text="Risk", color="Risk_Score", color_continuous_scale="YlOrRd",
                           title="Risk Matrix: Probability vs Impact")
    fig_risk.update_traces(textposition="top center", textfont=dict(size=10))
    fig_risk.update_layout(template="plotly_dark", paper_bgcolor="#0d1117", plot_bgcolor="#0d1117",
                            height=500, xaxis=dict(tickformat=".0%", range=[0, 0.3]),
                            yaxis=dict(range=[0, 6], title="Impact (1-5)"))
    st.plotly_chart(fig_risk, use_container_width=True)

    st.dataframe(risks[["Risk", "Probability", "Impact", "Risk_Score", "Description"]].sort_values("Risk_Score", ascending=False).style.format({
        "Probability": "{:.0%}", "Risk_Score": "{:.2f}",
    }), use_container_width=True, hide_index=True)

    st.info("""
    **Highest risk score:** REITs Eat the Lunch (0.66) — this is the most probable material threat.
    **Highest impact:** Capex Pullback (5/5) — if it happens, everything drops. But 12% probability.
    **Net assessment:** The thesis holds if the OOM framework is correct and hyperscalers maintain spend.
    The bridge window (2025-2029) is the safety buffer.
    """)

# ─── Footer ────────────────────────────────────────────────────
st.divider()
st.caption("Situational Awareness Investment Dashboard | Data as of April 9, 2026 | Not financial advice")
