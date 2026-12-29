import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Employee Experience Diagnostics", page_icon="📊", layout="wide")

st.markdown("""
<style>
:root { --forest:#154c3b; --deep:#103a2e; --mint:#dce9dc; --cream:#f6f4eb; --ink:#20352d; --gold:#c8a96b; }
.stApp { background:var(--cream); color:var(--ink); }
[data-testid="stHeader"] { background:transparent; height:0; }
[data-testid="stMainBlockContainer"] { padding-top:1.05rem; padding-bottom:1.25rem; max-width:1600px; }
[data-testid="stImage"] img { border-radius:18px; box-shadow:0 8px 24px rgba(16,58,46,.12); }
[data-testid="stVerticalBlock"] { gap:1.05rem; }
[data-testid="stSidebar"] { background:linear-gradient(175deg,#123e31,#0c2f26); }
[data-testid="stSidebar"] * { color:#f5f3e9; }
[data-testid="stSidebar"] [data-baseweb="select"] div { color:#20352d; }
h1,h2,h3 { color:var(--forest) !important; letter-spacing:-.025em; }
[data-testid="stMetric"] { background:#fffdf7; border:1px solid #e8e4d7; border-radius:18px; padding:17px 19px; box-shadow:0 5px 18px rgba(29,62,48,.07); min-height:112px; }
[data-testid="stMetricLabel"] { color:#587366 !important; font-size:.73rem; white-space:normal; }
[data-testid="stMultiSelect"] [data-baseweb="tag"] { background:#dce9dc !important; color:#154c3b !important; }
[data-testid="stMultiSelect"] [data-baseweb="tag"] span { color:#154c3b !important; }
[data-testid="stSlider"] [role="slider"] { background:#17644b !important; }
[data-testid="stRadio"] [data-testid="stMarkdownContainer"] p { color:#f6f4eb; }
[data-testid="stMetricValue"] { color:var(--forest) !important; font-size:1.65rem; }
[data-testid="stTabs"] [role="tablist"],
.stTabs [data-baseweb="tab-list"] { background:transparent !important; border:0 !important; border-radius:14px; padding:7px 0 12px; gap:14px !important; }
[data-testid="stTabs"] button[role="tab"],
.stTabs [data-baseweb="tab"] { background:#fffdf7 !important; border:1px solid #d9e1d6 !important; border-radius:12px !important; color:#315b49 !important; font-weight:650; padding:.68rem 1.15rem !important; margin-right:8px !important; box-shadow:0 3px 10px rgba(29,62,48,.07); }
[data-testid="stTabs"] button[role="tab"][aria-selected="true"],
.stTabs [data-baseweb="tab"][aria-selected="true"],
[role="tab"][aria-selected="true"] { background:var(--forest) !important; border-color:var(--forest) !important; color:#fff !important; box-shadow:0 5px 13px rgba(21,76,59,.2); }
[role="tablist"] { display:flex !important; gap:14px !important; }
[role="tab"] { display:inline-flex !important; align-items:center; background:#fffdf7 !important; border:1px solid #d9e1d6 !important; border-radius:12px !important; padding:.68rem 1.15rem !important; margin-right:8px !important; color:#315b49 !important; box-shadow:0 3px 10px rgba(29,62,48,.07); }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display:none !important; }
[data-testid="stPlotlyChart"] { background:#fffdf8; border:1px solid #e9e5d9; border-radius:17px; padding:7px; box-shadow:0 5px 18px rgba(29,62,48,.055); }
[data-testid="stDataFrame"] { border:1px solid #e9e5d9; border-radius:14px; overflow:hidden; }
[data-testid="stCaptionContainer"] { color:#718277; }
hr { border-color:#e1e4d9; }
@media (min-width: 1000px) { [data-testid="stMainBlockContainer"] { padding-top:1rem; } }
</style>
""", unsafe_allow_html=True)

import plotly.graph_objects as go
px.defaults.template = "plotly_white"
px.defaults.color_discrete_sequence = ["#17644b", "#c8a96b", "#7eaa8c", "#d98561", "#62849b", "#b7c9ae"]

SOURCE = "data/Palo Alto Networks.csv"
SATISFACTION = ["JobInvolvement", "JobSatisfaction", "EnvironmentSatisfaction", "RelationshipSatisfaction"]

@st.cache_data
def load_data():
    df = pd.read_csv(SOURCE)
    for col in SATISFACTION + ["WorkLifeBalance"]:
        df[col] = pd.to_numeric(df[col], errors="coerce").where(lambda s: s.between(1, 4))
    # Composite is the mean of four 1–4 dimensions, linearly scaled to 0–100.
    df["Engagement_Score"] = df[SATISFACTION].mean(axis=1) / 4 * 100
    df["Burnout_Risk_Score"] = df["OverTime"].eq("Yes").astype(int) + df["WorkLifeBalance"].le(2).astype(int)
    df["Burnout_Risk_Level"] = df["Burnout_Risk_Score"].map({0: "Low", 1: "Medium", 2: "High"})
    df["WorkLifeBalance_Index"] = df["WorkLifeBalance"] / 4 * 100
    # Stability is 100 minus within-person dispersion, scaled to the 1–4 range.
    spread = df[SATISFACTION].std(axis=1, ddof=0)
    df["Satisfaction_Stability"] = (100 * (1 - spread / 1.5)).clip(0, 100)
    df["Workload_Stress"] = (df["OverTime"].eq("Yes").astype(int) + df["BusinessTravel"].eq("Travel_Frequently").astype(int)) / 2 * 100
    df["Company_Tenure_Group"] = pd.cut(df["YearsAtCompany"], [-1, 2, 5, 10, 100], labels=["0–2 years", "3–5 years", "6–10 years", "11+ years"])
    return df

df = load_data()
hero_left, hero_right = st.columns([1.35, 1], vertical_alignment="center")
with hero_left:
    st.markdown("""
    <div style="background:linear-gradient(115deg,#103a2e,#1b6048);border-radius:20px;padding:24px 28px;color:#f6f4eb;box-shadow:0 8px 24px rgba(16,58,46,.16);min-height:168px;display:flex;flex-direction:column;justify-content:center">
      <div style="font-size:.72rem;letter-spacing:.17em;text-transform:uppercase;color:#c9d9bf;font-weight:700">People experience · early signals</div>
      <div style="font-size:1.75rem;font-weight:750;line-height:1.12;margin:.25rem 0;color:#fff">Employee Engagement<br>&amp; Wellbeing</div>
      <div style="font-size:.83rem;color:#e5ebdf">A clearer view of where teams may need support.</div>
    </div>
    """, unsafe_allow_html=True)
with hero_right:
    st.image("assets/hero_employees.png", width="stretch", alt="Three employees collaborating around a laptop in an office.")

with st.sidebar:
    st.header("Filters")
    departments = sorted(df.Department.dropna().unique())
    roles = sorted(df.JobRole.dropna().unique())
    chosen_depts = st.multiselect("Department", departments, default=departments)
    chosen_roles = st.multiselect("Job role", roles, default=roles)
    overtime = st.radio("Overtime", ["Any", "Yes", "No"], horizontal=True)
    threshold = st.slider("Low engagement threshold", 0, 100, 60)
    tenure_max = int(df.YearsAtCompany.max())
    tenure = st.slider("Years at company", 0, tenure_max, (0, tenure_max))

f = df[df.Department.isin(chosen_depts) & df.JobRole.isin(chosen_roles) & df.YearsAtCompany.between(*tenure)]
if overtime != "Any":
    f = f[f.OverTime.eq(overtime)]

if f.empty:
    st.info("No employees match these filters. Adjust the sidebar selections.")
    st.stop()

n = len(f)
low = f.Engagement_Score.lt(threshold).sum()
highrisk = f.Burnout_Risk_Level.eq("High").sum()
cols = st.columns(4)
cols[0].metric("Team size", f"{n:,}")
cols[1].metric("Engagement", f"{f.Engagement_Score.mean():.1f}/100")
cols[2].metric("Low engagement", f"{low:,}")
cols[3].metric("High risk", f"{highrisk:,}")

def section_banner(title, subtitle, image_path, image_alt):
    copy, image = st.columns([1.65, 1], vertical_alignment="center")
    with copy:
        st.markdown(f"""
        <div style="padding:9px 4px 9px 2px">
          <div style="font-size:.7rem;letter-spacing:.16em;text-transform:uppercase;color:#7c927e;font-weight:750">Diagnostic view</div>
          <div style="font-size:1.55rem;line-height:1.2;font-weight:750;color:#154c3b;margin:.2rem 0">{title}</div>
          <div style="font-size:.9rem;color:#65786b">{subtitle}</div>
        </div>
        """, unsafe_allow_html=True)
    with image:
        st.image(image_path, width="stretch", alt=image_alt)

health, burnout, career, actions = st.tabs(["🌿 Engagement health", "🫶 Burnout & workload", "📈 Role & career", "🤝 Manager action panel"])
with health:
    section_banner("Engagement health", "How connection and satisfaction vary across the workforce.", "assets/engagement_employees.png", "Colleagues working together at a table with a shared laptop.")
    left, right = st.columns(2)
    with left:
        bydept = f.groupby("Department", as_index=False).Engagement_Score.mean().sort_values("Engagement_Score")
        fig = px.bar(bydept, x="Engagement_Score", y="Department", orientation="h", title="Engagement by department", range_x=[0,100], height=360, color_discrete_sequence=["#17644b"], text=bydept.Engagement_Score.round(1))
        fig.update_traces(textposition="inside", textfont_color="white")
        fig.update_layout(xaxis_title=None, yaxis_title=None, margin=dict(l=8,r=10,t=48,b=12))
        st.plotly_chart(fig, width="stretch", theme=None, alt="Average engagement scores are close across departments.")
    with right:
        sat = f[SATISFACTION].mean().rename(index={"JobInvolvement":"Involvement", "JobSatisfaction":"Job", "EnvironmentSatisfaction":"Environment", "RelationshipSatisfaction":"Relationships"}).rename_axis("Dimension").reset_index(name="Mean rating")
        fig = px.bar(sat, x="Mean rating", y="Dimension", orientation="h", title="Satisfaction pulse", range_x=[0,4], height=360, color_discrete_sequence=["#7eaa8c"], text=sat["Mean rating"].round(1))
        fig.update_traces(textposition="inside", textfont_color="white")
        fig.update_layout(xaxis_title=None, yaxis_title=None, margin=dict(l=8,r=10,t=48,b=12))
        st.plotly_chart(fig, width="stretch", theme=None, alt="The four engagement dimensions average about 2.7 out of 4.")
    dist = f.assign(Band=pd.cut(f.Engagement_Score, [-1, 50, 60, 75, 100], labels=["≤50", "51–60", "61–75", "76–100"])).Band.value_counts(sort=False).rename_axis("Engagement band").reset_index(name="Employees")
    with st.expander("View engagement score distribution"):
        st.plotly_chart(px.bar(dist, x="Engagement band", y="Employees", title="Engagement score distribution", height=330, color="Engagement band"), width="stretch", theme=None, alt="Employee counts across engagement score bands.")
    st.caption("Engagement blends involvement and three satisfaction dimensions. Open the distribution for more detail.")
with burnout:
    section_banner("Burnout & workload", "Signals around overtime, recovery, travel and balance.", "assets/wellbeing_employees.png", "Colleagues taking time to talk and support one another.")
    left, right = st.columns(2)
    with left:
        risk = f.Burnout_Risk_Level.value_counts().reindex(["Low", "Medium", "High"], fill_value=0).rename_axis("Risk level").reset_index(name="Employees")
        st.plotly_chart(px.bar(risk, x="Risk level", y="Employees", title="Burnout signal distribution", color="Risk level", color_discrete_map={"Low":"#17644b","Medium":"#c8a96b","High":"#d98561"}, height=360), width="stretch", theme=None, alt="Employee counts by operational burnout signal level.")
    with right:
        stress = f.groupby(["OverTime", "BusinessTravel"], as_index=False).agg(Employees=("Age","size"), Engagement=("Engagement_Score","mean"))
        st.plotly_chart(px.density_heatmap(stress, x="BusinessTravel", y="OverTime", z="Engagement", title="Engagement by overtime and travel", text_auto=".1f", height=360, color_continuous_scale="Greens"), width="stretch", theme=None, alt="Average engagement across overtime and travel categories.")
    with st.expander("View engagement spread by overtime"):
        st.plotly_chart(px.box(f, x="OverTime", y="Engagement_Score", color="OverTime", title="Engagement distribution: overtime comparison", points=False, height=360, color_discrete_sequence=["#17644b","#c8a96b"]), width="stretch", theme=None, alt="Engagement score spread for employees with and without overtime.")
    st.caption("Risk combines overtime and work-life balance ≤2. It is a screening signal, not a clinical measure.")
with career:
    section_banner("Role & career stage", "Explore engagement alongside role scope and time in role.", "assets/career_employees.png", "Colleagues reviewing a rising career progress chart.")
    left, right = st.columns(2)
    with left:
        role = f.groupby("JobRole", as_index=False).agg(Engagement=("Engagement_Score","mean"), Employees=("Age","size")).sort_values("Engagement")
        st.plotly_chart(px.bar(role, x="Engagement", y="JobRole", orientation="h", hover_data=["Employees"], title="Engagement by job role", range_x=[0,100], height=360, color="Engagement", color_continuous_scale="Greens"), width="stretch", theme=None, alt="Average engagement by job role.")
    with right:
        level = f.groupby("JobLevel", as_index=False).agg(Engagement=("Engagement_Score","mean"), Employees=("Age","size"))
        st.plotly_chart(px.line(level, x="JobLevel", y="Engagement", markers=True, hover_data=["Employees"], title="Engagement by job level", range_y=[0,100], height=360, color_discrete_sequence=["#17644b"]), width="stretch", theme=None, alt="Average engagement across job levels.")
    tenure_data = f.groupby("Company_Tenure_Group", observed=False, as_index=False).agg(Engagement=("Engagement_Score","mean"), Employees=("Age","size"))
    with st.expander("View tenure trend"):
        st.plotly_chart(px.bar(tenure_data, x="Company_Tenure_Group", y="Engagement", title="Tenure and engagement", range_y=[0,100], hover_data=["Employees"], height=360, color="Engagement", color_continuous_scale="Greens"), width="stretch", theme=None, alt="Average engagement across company tenure groups.")
    st.caption("Tenure patterns are descriptive and do not establish cause.")
with actions:
    section_banner("Manager action panel", "Use team-level patterns to guide thoughtful follow-up.", "assets/manager_employees.png", "A manager and employee having a one-to-one conversation.")
    st.subheader("Priority segments")
    segment = f.groupby(["Department", "JobRole"], as_index=False).agg(Employees=("Age","size"), Mean_Engagement=("Engagement_Score","mean"), High_Risk=("Burnout_Risk_Level", lambda s: s.eq("High").sum()), Low_WLB=("WorkLifeBalance", lambda s: s.le(2).sum()))
    segment["High_Risk_Rate"] = segment.High_Risk / segment.Employees
    segment["Low_Engagement_Count"] = f[f.Engagement_Score.lt(threshold)].groupby(["Department","JobRole"]).size().reindex(pd.MultiIndex.from_frame(segment[["Department","JobRole"]]), fill_value=0).to_numpy()
    segment = segment.sort_values(["Mean_Engagement", "High_Risk_Rate"])
    st.dataframe(segment.style.format({"Mean_Engagement":"{:.1f}","High_Risk_Rate":"{:.1%}"}), width="stretch", hide_index=True, alt="Department and role aggregates for engagement and burnout review.")
    st.markdown("**Suggested review order**")
    st.write("1. Review segments with high burnout signal rates and low work-life balance; validate workload and staffing context with employees and managers.")
    st.write("2. For low-engagement segments, use confidential listening sessions to identify fixable role, environment, or relationship issues.")
    st.write("3. Recheck the same aggregate indicators over time before evaluating whether an intervention helped.")
    st.caption("The dataset has no employee identifier or manager field, so alerts are aggregate segment summaries rather than individual-level alerts.")

with st.expander("Definitions and data notes"):
    st.write("Work-life balance index = rating / 4 × 100. Satisfaction stability = 100 minus within-employee standard deviation across the four satisfaction dimensions, scaled to the 1–4 range. Workload stress indicator = equal-weight share of overtime and frequent travel signals (0–100). Missing or out-of-range ordinal ratings are excluded from that measure.")
    st.write("Attrition is shown only as contextual descriptive data in the source. Association does not imply prediction or causation; this dashboard does not make individual employment decisions.")
    attr = f.groupby("Attrition", as_index=False).agg(Employees=("Age","size"), Engagement=("Engagement_Score","mean"))
    attr["Status"] = attr.Attrition.map({0:"Stayed",1:"Left"})
    st.dataframe(attr[["Status","Employees","Engagement"]].round(1), hide_index=True, width="stretch", alt="Employee counts and average engagement by attrition status.")
st.caption("Employee experience diagnostics · supplied dataset · aggregate exploratory analysis")
