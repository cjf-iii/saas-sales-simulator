"""
SaaS Sales Cycle Simulator — Main Streamlit Application

An interactive simulation that walks users through a full enterprise SaaS
sales cycle across 5 stages: Discovery → Demo → POC → Negotiation → Close.

Each stage presents realistic scenarios with decision points drawn from
MEDDPICC, Challenger, and SPIN selling methodologies. Decisions are scored
deterministically (no LLM) and the user receives immediate feedback plus
a comprehensive scorecard at the end.

Built by CJ Fleming — 15+ years in enterprise media sales leadership.
"""

import streamlit as st
from data.scenarios import ALL_SCENARIOS, COMPETENCY_DIMENSIONS
from engine.scorer import score_decision, aggregate_scores, get_dimension_emoji, DIMENSION_WEIGHTS
from engine.advisor import generate_advice, generate_stage_feedback

# ---------------------------------------------------------------------------
# Page configuration — sets the browser tab title, icon, and layout.
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="SaaS Sales Cycle Simulator",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS to enhance the visual experience beyond Streamlit defaults.
# Includes styling for score badges, decision cards, and the scorecard.
# ---------------------------------------------------------------------------
st.markdown("""
<style>
    /* Overall app styling — clean, professional look for a sales tool */
    .main .block-container {
        padding-top: 2rem;
        max-width: 1000px;
    }

    /* Score badge styling — colored circles that appear next to dimension names */
    .score-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-weight: bold;
        font-size: 0.85rem;
        margin: 2px;
    }

    /* Tier-specific badge colors — visual feedback on decision quality */
    .tier-excellent { background-color: #d4edda; color: #155724; }
    .tier-good { background-color: #cce5ff; color: #004085; }
    .tier-average { background-color: #fff3cd; color: #856404; }
    .tier-poor { background-color: #f8d7da; color: #721c24; }

    /* Stage progress indicator — shows which of the 5 stages the user is on */
    .stage-indicator {
        display: flex;
        justify-content: space-between;
        margin: 1rem 0 2rem 0;
    }
    .stage-dot {
        flex: 1;
        text-align: center;
        padding: 8px 4px;
        font-size: 0.8rem;
        border-bottom: 3px solid #ddd;
    }
    .stage-dot.active {
        border-bottom: 3px solid #1f77b4;
        font-weight: bold;
        color: #1f77b4;
    }
    .stage-dot.completed {
        border-bottom: 3px solid #28a745;
        color: #28a745;
    }

    /* Compact info box for company/stakeholder context */
    .context-box {
        background-color: #f8f9fa;
        border-left: 4px solid #1f77b4;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 0 4px 4px 0;
    }

    /* Feedback card styling — used after each decision */
    .feedback-card {
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------------------------
# Stage names in order — used for the progress indicator and stage flow.
# These map to the keys in each scenario's "stages" dict.
# ---------------------------------------------------------------------------
STAGE_ORDER = ["discovery", "demo", "poc", "negotiation", "close"]
STAGE_LABELS = {
    "discovery": "Discovery",
    "demo": "Demo",
    "poc": "Proof of Concept",
    "negotiation": "Negotiation",
    "close": "Close",
}

# ---------------------------------------------------------------------------
# Session state initialization.
# Streamlit re-runs the entire script on every interaction, so we use
# session_state to persist data across reruns.
# ---------------------------------------------------------------------------
if "app_state" not in st.session_state:
    st.session_state.app_state = "select_scenario"  # Possible states: select_scenario, in_simulation, show_results
if "scenario_idx" not in st.session_state:
    st.session_state.scenario_idx = None  # Index into ALL_SCENARIOS
if "current_stage_idx" not in st.session_state:
    st.session_state.current_stage_idx = 0  # Index into STAGE_ORDER
if "current_decision_idx" not in st.session_state:
    st.session_state.current_decision_idx = 0  # Index into stage's decisions list
if "scored_decisions" not in st.session_state:
    st.session_state.scored_decisions = []  # Accumulates scored decisions across all stages
if "stage_feedback" not in st.session_state:
    st.session_state.stage_feedback = {}  # Per-stage feedback: {stage_key: [feedback_list]}
if "show_stage_review" not in st.session_state:
    st.session_state.show_stage_review = False  # Whether we're showing stage review vs. next decision


def reset_simulation():
    """Reset all session state to start fresh — called when user picks a new scenario."""
    st.session_state.app_state = "select_scenario"
    st.session_state.scenario_idx = None
    st.session_state.current_stage_idx = 0
    st.session_state.current_decision_idx = 0
    st.session_state.scored_decisions = []
    st.session_state.stage_feedback = {}
    st.session_state.show_stage_review = False


def render_stage_progress(current_stage_idx: int):
    """
    Render the 5-stage progress indicator at the top of the simulation.
    Completed stages show green, the active stage shows blue, and
    upcoming stages are gray.
    """
    cols = st.columns(5)
    for i, stage_key in enumerate(STAGE_ORDER):
        with cols[i]:
            if i < current_stage_idx:
                # Completed stage — green checkmark
                st.markdown(f"**:green[✓ {STAGE_LABELS[stage_key]}]**")
            elif i == current_stage_idx:
                # Active stage — blue with arrow indicator
                st.markdown(f"**:blue[→ {STAGE_LABELS[stage_key]}]**")
            else:
                # Upcoming stage — gray
                st.markdown(f":gray[{STAGE_LABELS[stage_key]}]")


def render_company_context(scenario: dict):
    """
    Render the prospect company profile and stakeholder map in the sidebar.
    This stays visible throughout the simulation so the user can reference
    it while making decisions — just like having a prep doc during a real call.
    """
    company = scenario["company"]
    stakeholders = scenario["stakeholders"]

    st.sidebar.markdown("---")
    st.sidebar.markdown(f"### 🏢 {company['name']}")
    st.sidebar.markdown(f"**Industry:** {company['industry']}")
    st.sidebar.markdown(f"**Employees:** {company['employees']:,}")
    st.sidebar.markdown(f"**Revenue:** {company['revenue']}")
    st.sidebar.markdown(f"**HQ:** {company['hq']}")

    st.sidebar.markdown("---")
    st.sidebar.markdown("### 👥 Stakeholder Map")

    # Display each stakeholder role with their name, title, and priorities
    role_labels = {
        "champion": "🟢 Champion",
        "economic_buyer": "💰 Economic Buyer",
        "technical_evaluator": "🔧 Technical Evaluator",
        "blocker": "🔴 Potential Blocker",
    }
    for role_key, label in role_labels.items():
        person = stakeholders[role_key]
        st.sidebar.markdown(f"**{label}**")
        st.sidebar.markdown(f"*{person['name']}* — {person['title']}")
        for priority in person["priorities"]:
            st.sidebar.markdown(f"  - {priority}")

    # Tech stack reference — useful for technical decisions
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 💻 Tech Stack")
    for tech in company["tech_stack"]:
        st.sidebar.markdown(f"- {tech}")


def render_scenario_selection():
    """
    Render the scenario selection screen — the entry point of the app.
    Shows 3 scenario cards with company descriptions and a start button.
    """
    st.markdown("# 🎯 SaaS Sales Cycle Simulator")
    st.markdown(
        "Navigate a full enterprise SaaS sales cycle from **Discovery** to **Close**. "
        "Make strategic decisions at each stage and receive scoring based on "
        "**MEDDPICC**, **Challenger**, and **SPIN** sales methodologies."
    )
    st.markdown("---")
    st.markdown("### Choose Your Scenario")

    # Display each scenario as a card with company details
    cols = st.columns(3)
    for i, scenario in enumerate(ALL_SCENARIOS):
        with cols[i]:
            company = scenario["company"]
            st.markdown(f"#### {scenario['title']}")
            st.markdown(f"*{scenario['subtitle']}*")
            st.markdown(f"**{company['name']}**")
            st.markdown(f"📍 {company['industry']} | {company['employees']:,} employees | {company['revenue']} revenue")
            st.markdown(f"> {company['description'][:200]}...")

            # Start button for this scenario
            if st.button(f"Start Simulation →", key=f"start_{i}"):
                st.session_state.scenario_idx = i
                st.session_state.app_state = "in_simulation"
                st.session_state.current_stage_idx = 0
                st.session_state.current_decision_idx = 0
                st.session_state.scored_decisions = []
                st.session_state.stage_feedback = {}
                st.session_state.show_stage_review = False
                st.rerun()

    # Footer with methodology explanation
    st.markdown("---")
    st.markdown("### How It Works")
    method_cols = st.columns(5)
    stage_descs = [
        ("🔍 Discovery", "Qualify the opportunity and uncover pain"),
        ("📊 Demo", "Prove value with a tailored demonstration"),
        ("🧪 POC", "Validate results with a proof of concept"),
        ("🤝 Negotiation", "Navigate pricing, terms, and blockers"),
        ("✅ Close", "Drive to signature through legal and competition"),
    ]
    for col, (title, desc) in zip(method_cols, stage_descs):
        with col:
            st.markdown(f"**{title}**")
            st.markdown(f"_{desc}_")

    st.markdown("---")
    st.markdown("### Scoring Dimensions")
    for dim in COMPETENCY_DIMENSIONS:
        weight = int(DIMENSION_WEIGHTS[dim] * 100)
        st.markdown(f"- **{dim}** ({weight}% weight)")


def render_decision(scenario: dict, stage_key: str, decision: dict, decision_num: int, total_decisions: int):
    """
    Render a single decision point — the core interaction of the simulator.
    Shows the scenario context, the decision prompt, and radio buttons
    for each option. When the user clicks "Lock In Decision", the choice
    is scored and feedback is shown.
    """
    stage = scenario["stages"][stage_key]

    # Show decision prompt with context
    st.markdown(f"### Decision {decision_num} of {total_decisions}")
    st.markdown(f"**{decision['prompt']}**")
    st.markdown(f"*Competency tested: {decision['dimension']}*")
    st.markdown("---")

    # Build radio options — display the text, use the id for scoring
    option_texts = [opt["text"] for opt in decision["options"]]
    option_ids = [opt["id"] for opt in decision["options"]]

    selected = st.radio(
        "Choose your approach:",
        options=range(len(option_texts)),
        format_func=lambda i: option_texts[i],
        key=f"decision_{stage_key}_{decision['id']}",
    )

    # Lock-in button — scores the decision and advances
    if st.button("🔒 Lock In Decision", key=f"lock_{stage_key}_{decision['id']}"):
        chosen_id = option_ids[selected]

        # Score the decision using the deterministic scoring engine
        scored = score_decision(decision, chosen_id)
        st.session_state.scored_decisions.append(scored)

        # Show immediate feedback in a colored container based on tier
        tier = scored["tier"]
        tier_colors = {
            "excellent": "green",
            "good": "blue",
            "average": "orange",
            "poor": "red",
        }
        color = tier_colors.get(tier, "gray")

        st.markdown("---")
        st.markdown(f"### Result: :{color}[{tier.upper()}] — {scored['score']}/100")
        st.markdown(f"**Why:** {scored['rationale']}")

        # If the user didn't pick the best option, show what they missed
        if tier != "excellent":
            st.markdown("---")
            st.markdown(f"**💡 Best approach:** {scored['best_option_text']}")
            st.markdown(f"**Why it's better:** {scored['best_rationale']}")

        # Advance to the next decision or stage review
        stage_decisions = stage["decisions"]
        next_decision_idx = st.session_state.current_decision_idx + 1

        if next_decision_idx >= len(stage_decisions):
            # Stage complete — generate stage feedback and prepare for review
            stage_scored = [
                sd for sd in st.session_state.scored_decisions
                if sd["decision_id"].startswith(stage_key[:4])  # Match by stage prefix
            ]
            st.session_state.stage_feedback[stage_key] = generate_stage_feedback(stage_scored)
            st.session_state.show_stage_review = True
            st.session_state.current_decision_idx = 0  # Reset for next stage
        else:
            # More decisions in this stage
            st.session_state.current_decision_idx = next_decision_idx

        # Add a continue button so the user can read feedback before moving on
        if st.button("Continue →", key=f"continue_{stage_key}_{decision['id']}"):
            st.rerun()


def render_stage_review(scenario: dict, stage_key: str):
    """
    Render the stage review screen — shown after completing all decisions
    in a stage. Summarizes performance and lets the user advance to the
    next stage or view final results.
    """
    stage = scenario["stages"][stage_key]
    feedback = st.session_state.stage_feedback.get(stage_key, [])

    st.markdown(f"## ✅ {stage['title']} — Stage Complete")
    st.markdown("---")

    # Show stage summary — how many decisions were excellent/good/average/poor
    tier_counts = {"excellent": 0, "good": 0, "average": 0, "poor": 0}
    for fb in feedback:
        tier_counts[fb["your_tier"]] += 1

    summary_cols = st.columns(4)
    tier_labels = {
        "excellent": ("🟢 Excellent", "#d4edda"),
        "good": ("🔵 Good", "#cce5ff"),
        "average": ("🟡 Average", "#fff3cd"),
        "poor": ("🔴 Needs Work", "#f8d7da"),
    }
    for col, (tier, (label, _)) in zip(summary_cols, tier_labels.items()):
        with col:
            st.metric(label, tier_counts[tier])

    # Show each decision's feedback in an expandable section
    st.markdown("### Decision Review")
    for i, fb in enumerate(feedback, 1):
        tier_icon = {"excellent": "🟢", "good": "🔵", "average": "🟡", "poor": "🔴"}
        icon = tier_icon.get(fb["your_tier"], "⚪")

        with st.expander(f"{icon} Decision {i}: {fb['dimension']} — {fb['your_tier'].upper()} ({fb['your_score']}/100)"):
            st.markdown(f"**Your choice:** {fb['your_choice']}")
            st.markdown(f"**Feedback:** {fb['feedback']}")
            if fb["gap"] > 0:
                st.markdown(f"**Best choice:** {fb['best_choice']}")
                st.markdown(f"**Why it's better:** {fb['best_feedback']}")
                st.markdown(f"**Score gap:** {fb['gap']} points")

    st.markdown("---")

    # Advance button — either to next stage or to final results
    next_stage_idx = st.session_state.current_stage_idx + 1

    if next_stage_idx >= len(STAGE_ORDER):
        # All stages complete — go to results
        if st.button("📊 View Final Scorecard →", use_container_width=True):
            st.session_state.app_state = "show_results"
            st.rerun()
    else:
        next_stage_label = STAGE_LABELS[STAGE_ORDER[next_stage_idx]]
        if st.button(f"→ Advance to {next_stage_label}", use_container_width=True):
            st.session_state.current_stage_idx = next_stage_idx
            st.session_state.show_stage_review = False
            st.rerun()


def render_simulation(scenario: dict):
    """
    Main simulation renderer — orchestrates the flow between decisions
    and stage reviews within a scenario.
    """
    stage_key = STAGE_ORDER[st.session_state.current_stage_idx]
    stage = scenario["stages"][stage_key]

    # Show stage progress indicator at the top
    render_stage_progress(st.session_state.current_stage_idx)

    # Show the company context in the sidebar throughout the simulation
    render_company_context(scenario)

    # Sidebar: running score tracker updated after each decision
    if st.session_state.scored_decisions:
        st.sidebar.markdown("---")
        st.sidebar.markdown("### 📈 Running Score")
        results = aggregate_scores(st.session_state.scored_decisions)
        for dim in COMPETENCY_DIMENSIONS:
            data = results["dimensions"][dim]
            if data["count"] > 0:
                emoji = get_dimension_emoji(data["score"])
                st.sidebar.markdown(f"{emoji} **{dim}:** {data['score']:.0f}/100")

    # Main content: either stage review or next decision
    if st.session_state.show_stage_review:
        render_stage_review(scenario, stage_key)
    else:
        # Show stage header and context for the current stage
        st.markdown(f"## Stage {st.session_state.current_stage_idx + 1}: {stage['title']}")
        st.info(stage["context"])

        # Show the current decision
        decisions = stage["decisions"]
        decision_idx = st.session_state.current_decision_idx

        if decision_idx < len(decisions):
            render_decision(
                scenario,
                stage_key,
                decisions[decision_idx],
                decision_idx + 1,
                len(decisions),
            )


def render_results(scenario: dict):
    """
    Render the final scorecard and personalized recommendations.
    This is the payoff screen — where the user sees their full
    performance breakdown and gets actionable advice.
    """
    st.markdown("# 📊 Final Scorecard")
    st.markdown(f"**Scenario:** {scenario['title']}")
    st.markdown("---")

    # Aggregate all scored decisions into the final results
    results = aggregate_scores(st.session_state.scored_decisions)
    advice = generate_advice(results)

    # --- Overall Score Display ---
    score_cols = st.columns([1, 2])
    with score_cols[0]:
        # Big number display for the overall score
        grade_colors = {
            "A+": "green", "A": "green",
            "B+": "blue", "B": "blue",
            "C+": "orange", "C": "orange",
            "D": "red",
        }
        color = grade_colors.get(results["grade"], "gray")
        st.markdown(f"## :{color}[{results['grade']}]")
        st.markdown(f"### {results['overall']}/100")
        st.markdown(f"*{results['grade_desc']}*")
        st.markdown(f"**{results['total_decisions']} decisions scored**")

    with score_cols[1]:
        st.markdown("### Overall Assessment")
        st.markdown(f"**{advice['overall_advice']['headline']}**")
        st.markdown(advice['overall_advice']['detail'])

    st.markdown("---")

    # --- Competency Dimension Breakdown ---
    st.markdown("### Competency Breakdown")

    for dim in COMPETENCY_DIMENSIONS:
        data = results["dimensions"][dim]
        emoji = get_dimension_emoji(data["score"])
        weight = int(DIMENSION_WEIGHTS[dim] * 100)

        # Create a progress bar with the score
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(f"**{emoji} {dim}** ({weight}% weight)")
            st.progress(data["score"] / 100)
        with col2:
            st.markdown(f"### {data['score']:.0f}/100")

    st.markdown("---")

    # --- Strengths and Weaknesses ---
    strength_cols = st.columns(2)
    with strength_cols[0]:
        st.markdown("### 💪 Top Strength")
        st.success(f"**{advice['top_strength']}**")
        # Find the advice for the strongest dimension
        for da in advice["dimension_advice"]:
            if da["dimension"] == advice["top_strength"]:
                st.markdown(da["headline"])
                break

    with strength_cols[1]:
        st.markdown("### 🎯 Focus Area")
        st.warning(f"**{advice['top_weakness']}**")
        for da in advice["dimension_advice"]:
            if da["dimension"] == advice["top_weakness"]:
                st.markdown(da["headline"])
                break

    st.markdown("---")

    # --- Detailed Recommendations ---
    st.markdown("### 📚 Personalized Development Plan")
    st.markdown(f"*{advice['focus_area']}*")
    st.markdown("")

    # Show advice for each dimension, sorted by weakest first (most actionable)
    for da in advice["dimension_advice"]:
        emoji = get_dimension_emoji(da["score"])
        tier_label = {"high": "Strong", "mid": "Developing", "low": "Needs Work"}

        with st.expander(f"{emoji} {da['dimension']} — {da['score']:.0f}/100 ({tier_label[da['tier']]})"):
            st.markdown(f"**{da['headline']}**")
            st.markdown(da["detail"])
            st.markdown(f"**📖 Recommended Reading:** *{da['book']}*")
            st.markdown(f"**🏋️ Practice Exercise:** {da['exercise']}")

    st.markdown("---")

    # --- Full Decision History ---
    st.markdown("### 📋 Complete Decision History")
    for stage_key in STAGE_ORDER:
        stage_label = STAGE_LABELS[stage_key]
        feedback = st.session_state.stage_feedback.get(stage_key, [])
        if feedback:
            with st.expander(f"📌 {stage_label} ({len(feedback)} decisions)"):
                for i, fb in enumerate(feedback, 1):
                    tier_icon = {"excellent": "🟢", "good": "🔵", "average": "🟡", "poor": "🔴"}
                    icon = tier_icon.get(fb["your_tier"], "⚪")
                    st.markdown(f"**{icon} Decision {i}: {fb['dimension']}** — {fb['your_tier'].upper()} ({fb['your_score']}/100)")
                    st.markdown(f"> *Your choice:* {fb['your_choice']}")
                    if fb["gap"] > 0:
                        st.markdown(f"> *Better option:* {fb['best_choice']}")
                    st.markdown("---")

    # --- Restart Options ---
    st.markdown("---")
    restart_cols = st.columns(2)
    with restart_cols[0]:
        if st.button("🔄 Try This Scenario Again", use_container_width=True):
            # Reset but keep the same scenario selected
            idx = st.session_state.scenario_idx
            reset_simulation()
            st.session_state.scenario_idx = idx
            st.session_state.app_state = "in_simulation"
            st.rerun()
    with restart_cols[1]:
        if st.button("🔀 Choose a Different Scenario", use_container_width=True):
            reset_simulation()
            st.rerun()


# ---------------------------------------------------------------------------
# MAIN APP FLOW
# Routes between the three app states: scenario selection, simulation, results.
# ---------------------------------------------------------------------------
def main():
    """
    Main entry point — routes between the three app states based on
    st.session_state.app_state:
      - "select_scenario" → Scenario selection screen
      - "in_simulation"   → Active simulation (decisions + stage reviews)
      - "show_results"    → Final scorecard and recommendations
    """
    # Sidebar header — always visible
    st.sidebar.markdown("## 🎯 Sales Simulator")

    # Route to the appropriate screen based on app state
    if st.session_state.app_state == "select_scenario":
        render_scenario_selection()

    elif st.session_state.app_state == "in_simulation":
        scenario = ALL_SCENARIOS[st.session_state.scenario_idx]
        st.sidebar.markdown(f"**Scenario:** {scenario['title']}")

        # Reset button in sidebar during simulation
        if st.sidebar.button("← Back to Scenarios"):
            reset_simulation()
            st.rerun()

        render_simulation(scenario)

    elif st.session_state.app_state == "show_results":
        scenario = ALL_SCENARIOS[st.session_state.scenario_idx]
        render_results(scenario)


if __name__ == "__main__":
    main()
