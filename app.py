
import streamlit as st

from risk_engine import calculate_risk, assess_mitigation
from mission_scenarios import MISSION_SCENARIOS


st.set_page_config(
    page_title="Space Mission Cybersecurity Simulator",
    page_icon="🚀",
    layout="wide"
)
from pathlib import Path

css = Path("style.css").read_text()

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)
# Mission command header
st.markdown("""
<div style="
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:12px 18px;
    background:#0b1725;
    border:1px solid #203247;
    border-radius:6px;
    margin-bottom:22px;
">
    <div>
        <div style="
            color:#65bfff;
            font-size:0.72rem;
            letter-spacing:0.18em;
            font-weight:700;
        ">ORBITAL DEFENSE // FLIGHT OPERATIONS</div>
        <div style="
            color:#e6edf5;
            font-size:1.25rem;
            font-weight:650;
            margin-top:5px;
        ">SPACECRAFT CYBERSECURITY CONSOLE</div>
    </div>
    <div style="text-align:right;">
        <div style="color:#59d6b0;font-size:0.75rem;">
            ● SIMULATION ACTIVE
        </div>
        <div style="
            color:#8496aa;
            font-size:0.75rem;
            margin-top:5px;
        ">MISSION ID: OD-07</div>
    </div>
</div>

<div style="
    display:flex;
    justify-content:space-between;
    flex-wrap:wrap;
    gap:12px;
    padding:10px 4px;
    border-bottom:1px solid #203247;
    margin-bottom:24px;
">
    <div>
        <div style="color:#8496aa;font-size:0.68rem;">MISSION PROFILE</div>
        <div style="color:#e6edf5;font-size:0.9rem;">ORBITAL RESEARCH</div>
    </div>
    <div>
        <div style="color:#8496aa;font-size:0.68rem;">FLIGHT PHASE</div>
        <div style="color:#e6edf5;font-size:0.9rem;">ORBITAL OPERATIONS</div>
    </div>
    <div>
        <div style="color:#8496aa;font-size:0.68rem;">SECURITY MODE</div>
        <div style="color:#65bfff;font-size:0.9rem;">THREAT ASSESSMENT</div>
    </div>
    <div>
        <div style="color:#8496aa;font-size:0.68rem;">ENVIRONMENT</div>
        <div style="color:#59d6b0;font-size:0.9rem;">SIMULATED</div>
    </div>
</div>
""", unsafe_allow_html=True)
# Spacecraft visual
st.image(
    "assets/spacecraft_earth.png",
    use_container_width=True
)

st.caption("OD-07 // ORBITAL OPERATIONS — SIMULATED ENVIRONMENT")
st.markdown("### Mission Systems Overview")
st.caption("Cybersecurity status across simulated spacecraft infrastructure.")

# Assess all mission scenarios
assessments = []

for scenario in MISSION_SCENARIOS:
    initial = calculate_risk(
        scenario["likelihood"],
        scenario["impact"]
    )

    residual = assess_mitigation(
        scenario["likelihood"],
        scenario["impact"],
        scenario["mitigation_factor"]
    )

    assessments.append({
        "System": scenario["system"],
        "Threat": scenario["threat"],
        "Initial Risk": initial["score"],
        "Initial Level": initial["level"],
        "Residual Risk": residual["score"],
        "Residual Level": residual["level"]
    })

# Mission overview
critical_count = sum(
    1 for item in assessments
    if item["Initial Level"] == "Critical"
)

high_count = sum(
    1 for item in assessments
    if item["Initial Level"] == "High"
)

average_risk = sum(
    item["Initial Risk"] for item in assessments
) / len(assessments)

col1, col2 = st.columns(2)

col1.metric("Mission Systems", len(assessments))
col2.metric("Critical Risks", critical_count)

col3, col4 = st.columns(2)

col3.metric("High Risks", high_count)
col4.metric("Average Risk", f"{average_risk:.1f}/25")

st.divider()

# Scenario selection
st.subheader("Mission Threat Assessment")

selected_system = st.selectbox(
    "Select a mission system:",
    [item["system"] for item in MISSION_SCENARIOS]
)

scenario = next(
    item for item in MISSION_SCENARIOS
    if item["system"] == selected_system
)

initial = calculate_risk(
    scenario["likelihood"],
    scenario["impact"]
)

residual = assess_mitigation(
    scenario["likelihood"],
    scenario["impact"],
    scenario["mitigation_factor"]
)

left, right = st.columns(2)

with left:
    with st.container(border=True):
        st.markdown("#### SYSTEM THREAT PROFILE")

        st.markdown(
            f"**SYSTEM IDENTIFIER**  \n{scenario['system']}"
        )

        st.markdown(
            f"**DETECTED THREAT**  \n{scenario['threat']}"
        )

        st.markdown(
            f"**THREAT DESCRIPTION**  \n{scenario['description']}"
        )

        st.divider()

        st.write(
            f"LIKELIHOOD: {scenario['likelihood']} / 5"
        )

        st.write(
            f"MISSION IMPACT: {scenario['impact']} / 5"
        )

with right:
    with st.container(border=True):
        st.markdown("#### CYBERSECURITY RISK STATUS")

        st.metric(
            "INITIAL RISK SCORE",
            f"{initial['score']} / 25",
            initial["level"]
        )

        st.metric(
            "RESIDUAL RISK SCORE",
            f"{residual['score']} / 25",
            residual["level"]
        )
# Mission systems status panel
st.markdown("### MISSION SYSTEMS STATUS")
st.caption("OD-07 // SUBSYSTEM HEALTH MONITOR")

status_col1, status_col2, status_col3, status_col4 = st.columns(4)

with status_col1:
    st.markdown("**POWER**")
    st.success("NOMINAL")

with status_col2:
    st.markdown("**COMMUNICATIONS**")
    st.success("CONNECTED")

with status_col3:
    st.markdown("**FLIGHT COMPUTER**")
    st.success("OPERATIONAL")

with status_col4:
    st.markdown("**CYBERSECURITY**")
    st.warning("ASSESSMENT ACTIVE")

st.caption(
    "SIMULATED SUBSYSTEM STATUS // NOT LIVE SPACECRAFT DATA"
)

st.divider()
# Simulated spacecraft telemetry
st.markdown("### SPACECRAFT TELEMETRY")
st.caption(
    "OD-07 // SIMULATED FLIGHT DATA — NOT LIVE SPACECRAFT TELEMETRY"
)

telemetry_left, telemetry_right = st.columns(2)

with telemetry_left:
    with st.container(border=True):
        st.markdown("#### POWER SUBSYSTEM")
        st.metric("Power Bus", "98.4%", "NOMINAL")
        st.metric("Battery Reserve", "87.2%", "STABLE")

with telemetry_right:
    with st.container(border=True):
        st.markdown("#### COMMUNICATIONS SUBSYSTEM")
        st.metric("Communication Link", "ACTIVE", "CONNECTED")
        st.metric("Signal Integrity", "99.1%", "NOMINAL")

telemetry_left, telemetry_right = st.columns(2)

with telemetry_left:
    with st.container(border=True):
        st.markdown("#### THERMAL CONTROL")
        st.metric("Operating Temperature", "21.6 °C", "NORMAL")

with telemetry_right:
    with st.container(border=True):
        st.markdown("#### FLIGHT COMPUTER")
        st.metric("System Availability", "99.8%", "NOMINAL")

st.caption("All telemetry values are fictional demonstration data.")
# Simulated mission event log
st.divider()

st.markdown("### MISSION EVENT LOG")
st.caption("OD-07 // SIMULATED OPERATIONS RECORD")

with st.container(border=True):

    events = [
        ("T+00:00:12", "FLIGHT COMPUTER", "System diagnostics completed", "NOMINAL"),
        ("T+00:02:45", "POWER SUBSYSTEM", "Power levels within operating range", "NORMAL"),
        ("T+00:04:18", "COMMUNICATIONS", "Communication link established", "ACTIVE"),
        ("T+00:06:32", "SECURITY MONITOR", "Unauthorized access scenario detected", "WARNING"),
        ("T+00:07:10", "SECURITY MONITOR", "Access control safeguard evaluated", "REVIEW"),
        ("T+00:09:25", "MISSION CONTROL", "Risk assessment cycle completed", "COMPLETE"),
    ]

    for timestamp, system, event, status in events:
        col1, col2, col3 = st.columns([1, 2, 3])

        col1.markdown(f"`{timestamp}`")
        col2.markdown(f"**{system}**")
        col3.markdown(f"{event} · **{status}**")

        st.divider() 

st.caption("Event records are fictional and generated for demonstration purposes.")
st.divider()

# Risk comparison
st.subheader("MISSION RISK ANALYSIS")
st.caption(
    "INITIAL EXPOSURE VS. RESIDUAL RISK AFTER SECURITY MITIGATION"
)

chart_data = {
    "Initial Risk": [
        item["Initial Risk"] for item in assessments
    ],
    "Residual Risk": [
        item["Residual Risk"] for item in assessments
    ]
}

st.bar_chart(chart_data)

# Complete assessment table
st.divider()
st.divider()

st.subheader("INTERACTIVE SECURITY CONTROL")

st.caption(
    "SIMULATE THE EFFECT OF A SECURITY SAFEGUARD ON MISSION RISK"
)

selected_scenario = st.selectbox(
    "SELECT MISSION SYSTEM",
    MISSION_SCENARIOS,
    format_func=lambda item: item["system"]
)

mitigation_strength = st.slider(
    "MITIGATION STRENGTH",
    min_value=0,
    max_value=4,
    value=selected_scenario["mitigation_factor"],
    help="Adjust the simulated effectiveness of the security safeguard."
)

interactive_initial = calculate_risk(
    selected_scenario["likelihood"],
    selected_scenario["impact"]
)

interactive_residual = assess_mitigation(
    selected_scenario["likelihood"],
    selected_scenario["impact"],
    mitigation_strength
)

control_col1, control_col2 = st.columns(2)

with control_col1:
    st.metric(
        "INITIAL RISK",
        f"{interactive_initial['score']} / 25",
        interactive_initial["level"]
    )

with control_col2:
    st.metric(
        "ADJUSTED RISK",
        f"{interactive_residual['score']} / 25",
        interactive_residual["level"]
    )

risk_reduction = (
    interactive_initial["score"] - interactive_residual["score"]
)

st.write(f"**SIMULATED RISK REDUCTION:** {risk_reduction} points")
st.divider()

st.subheader("MISSION RISK REDUCTION PROFILE")

st.caption(
    "COMPARISON OF INITIAL EXPOSURE AND RESIDUAL RISK ACROSS MISSION SYSTEMS"
)

reduction_data = {
    "Mission System": [item["System"] for item in assessments],
    "Initial Risk": [item["Initial Risk"] for item in assessments],
    "Residual Risk": [item["Residual Risk"] for item in assessments]
}

st.bar_chart(
    reduction_data,
    x="Mission System",
    y=["Initial Risk", "Residual Risk"],
    color=["#65bfff", "#59d6b0"]
)
st.subheader("MISSION-WIDE CYBERSECURITY RISK REGISTER")

st.caption(
    "CONSOLIDATED THREAT ASSESSMENT // OD-07"
)

risk_register = []

for scenario_item in MISSION_SCENARIOS:
    initial_risk = calculate_risk(
        scenario_item["likelihood"],
        scenario_item["impact"]
    )

    residual_risk = assess_mitigation(
        scenario_item["likelihood"],
        scenario_item["impact"],
        scenario_item["mitigation_factor"]
    )

    risk_register.append({
        "MISSION SYSTEM": scenario_item["system"],
        "THREAT CLASSIFICATION": scenario_item["threat"],
        "INITIAL SCORE": initial_risk["score"],
        "INITIAL LEVEL": initial_risk["level"],
        "RESIDUAL SCORE": residual_risk["score"],
        "RESIDUAL LEVEL": residual_risk["level"],
        "SECURITY SAFEGUARD": scenario_item["mitigation"]
    })

st.dataframe(
    risk_register,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "Training simulation only. All mission systems and "
    "scenarios are fictional."
)
