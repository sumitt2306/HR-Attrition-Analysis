import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="HR Attrition Dashboard", page_icon="👥", layout="wide")

TEAL, RED, AMBER, INDIGO = "#14B8A6", "#F43F5E", "#F59E0B", "#6366F1"
SCALE = [TEAL, AMBER, RED]  # low -> high attrition

# ---------- Custom styling ----------
st.markdown("""
<style>
.block-container {padding-top: 2rem;}
.hero {background: linear-gradient(90deg, #6366F1, #14B8A6); padding: 22px 28px;
       border-radius: 16px; margin-bottom: 22px;}
.hero h1 {color: white; margin: 0; font-size: 2rem;}
.hero p {color: rgba(255,255,255,0.85); margin: 4px 0 0 0;}
.kpi {background: #1E293B; padding: 18px 20px; border-radius: 14px;
      box-shadow: 0 4px 14px rgba(0,0,0,0.25);}
.kpi-label {color: #94A3B8; font-size: 0.85rem; text-transform: uppercase; letter-spacing: 1px;}
.kpi-value {color: white; font-size: 2.1rem; font-weight: 700;}
.insight {background: #1E293B; border-left: 5px solid #14B8A6; padding: 14px 18px;
          border-radius: 10px; margin-bottom: 12px; color: #E2E8F0;}
</style>
""", unsafe_allow_html=True)

# ---------- Load data ----------
@st.cache_data
def load():
    d = pd.read_csv("Data/WA_Fn-UseC_-HR-Employee-Attrition.csv")
    d["AttritionFlag"] = d["Attrition"].map({"Yes": 1, "No": 0})
    d["AgeGroup"] = pd.cut(d["Age"], [17, 25, 35, 45, 55, 70],
                           labels=["18-25", "26-35", "36-45", "46-55", "56+"])
    return d

df = load()

# ---------- Sidebar ----------
st.sidebar.title("🔎 Filters")
dept = st.sidebar.multiselect("Department", df["Department"].unique(),
                              default=list(df["Department"].unique()))
ot = st.sidebar.multiselect("OverTime", df["OverTime"].unique(),
                            default=list(df["OverTime"].unique()))
gender = st.sidebar.multiselect("Gender", df["Gender"].unique(),
                                default=list(df["Gender"].unique()))
data = df[df["Department"].isin(dept) & df["OverTime"].isin(ot) & df["Gender"].isin(gender)]

st.sidebar.download_button("⬇️ Download filtered data", data.to_csv(index=False),
                           "filtered_hr_data.csv", "text/csv")

# ---------- Header ----------
st.markdown("""<div class="hero"><h1>👥 HR Analytics: Employee Attrition Dashboard</h1>
<p>Why are employees leaving, and which factors are linked to attrition?</p></div>""",
            unsafe_allow_html=True)

if data.empty:
    st.warning("No data for the selected filters.")
    st.stop()

# ---------- Helpers ----------
def kpi(col, label, value):
    col.markdown(f'<div class="kpi"><div class="kpi-label">{label}</div>'
                 f'<div class="kpi-value">{value}</div></div>', unsafe_allow_html=True)

def rate(col):
    return (data.groupby(col, observed=True)["AttritionFlag"]
            .mean().mul(100).round(1).reset_index(name="Rate"))

def style(fig, h=380):
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      height=h, margin=dict(l=10, r=10, t=50, b=10),
                      title_font_size=18, showlegend=False, font_color="#E2E8F0")
    fig.update_xaxes(gridcolor="rgba(255,255,255,0.05)", title=None)
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.08)")
    return fig

def rate_bar(col, title, horizontal=False):
    r = rate(col)
    if horizontal:
        r = r.sort_values("Rate")
        fig = px.bar(r, x="Rate", y=col, orientation="h", text="Rate",
                     color="Rate", color_continuous_scale=SCALE, title=title)
    else:
        fig = px.bar(r, x=col, y="Rate", text="Rate",
                     color="Rate", color_continuous_scale=SCALE, title=title)
    fig.update_traces(texttemplate="%{text}%", textposition="outside", marker_line_width=0)
    fig.update_layout(coloraxis_showscale=False)
    fig.update_yaxes(title="Attrition Rate (%)") if not horizontal else fig.update_xaxes(title="Attrition Rate (%)")
    return style(fig, 420 if horizontal else 380)

# ---------- KPI cards ----------
k1, k2, k3, k4 = st.columns(4)
kpi(k1, "Employees", f"{len(data):,}")
kpi(k2, "Attrition Rate", f"{data['AttritionFlag'].mean() * 100:.1f}%")
kpi(k3, "Avg Monthly Income", f"${data['MonthlyIncome'].mean():,.0f}")
kpi(k4, "Avg Years at Company", f"{data['YearsAtCompany'].mean():.1f}")
st.write("")

# ---------- Tabs ----------
tab1, tab2, tab3 = st.tabs(["📊 Overview", "🔍 Deep Dive", "💡 Insights"])

with tab1:
    a, b, c = st.columns([1, 1.2, 1.2])
    counts = data["Attrition"].value_counts().reset_index()
    counts.columns = ["Attrition", "Count"]
    donut = px.pie(counts, names="Attrition", values="Count", hole=0.6,
                   color="Attrition", color_discrete_map={"No": TEAL, "Yes": RED},
                   title="Stayed vs Left")
    donut.update_layout(paper_bgcolor="rgba(0,0,0,0)", height=380, font_color="#E2E8F0",
                        margin=dict(l=10, r=10, t=50, b=10), title_font_size=18)
    a.plotly_chart(donut, width="stretch")
    b.plotly_chart(rate_bar("Department", "Attrition Rate by Department"), width="stretch")
    c.plotly_chart(rate_bar("OverTime", "Attrition Rate by Overtime"), width="stretch")

with tab2:
    a, b = st.columns(2)
    a.plotly_chart(rate_bar("AgeGroup", "Attrition Rate by Age Group"), width="stretch")
    box = px.box(data, x="Attrition", y="MonthlyIncome", color="Attrition",
                 color_discrete_map={"No": TEAL, "Yes": RED},
                 title="Monthly Income: Stayed vs Left")
    a_fig = style(box)
    b.plotly_chart(a_fig, width="stretch")
    st.plotly_chart(rate_bar("JobRole", "Attrition Rate by Job Role", horizontal=True),
                    width="stretch")

with tab3:
    st.subheader("Key findings (update with your filters)")
    top_dept = rate("Department").sort_values("Rate", ascending=False).iloc[0]
    st.markdown(f'<div class="insight">🏢 <b>{top_dept["Department"]}</b> has the highest '
                f'attrition rate at <b>{top_dept["Rate"]}%</b>.</div>', unsafe_allow_html=True)

    ot_rate = data.groupby("OverTime")["AttritionFlag"].mean() * 100
    if "Yes" in ot_rate and "No" in ot_rate and ot_rate["No"] > 0:
        st.markdown(f'<div class="insight">⏰ Employees working overtime leave at '
                    f'<b>{ot_rate["Yes"]:.1f}%</b> vs <b>{ot_rate["No"]:.1f}%</b> for those who '
                    f'don\'t, about <b>{ot_rate["Yes"] / ot_rate["No"]:.1f}x</b> higher.</div>',
                    unsafe_allow_html=True)

    top_role = rate("JobRole").sort_values("Rate", ascending=False).iloc[0]
    st.markdown(f'<div class="insight">👔 Highest-risk job role: <b>{top_role["JobRole"]}</b> '
                f'(<b>{top_role["Rate"]}%</b> attrition).</div>', unsafe_allow_html=True)

    inc = data.groupby("Attrition")["MonthlyIncome"].mean()
    if "Yes" in inc and "No" in inc:
        st.markdown(f'<div class="insight">💰 Average income of employees who left: '
                    f'<b>${inc["Yes"]:,.0f}</b> vs <b>${inc["No"]:,.0f}</b> for those who stayed.</div>',
                    unsafe_allow_html=True)