"""
Scoring engine for the SaaS Sales Cycle Simulator.

Evaluates user decisions against best-practice sales methodology
(MEDDPICC, Challenger, SPIN) and produces per-competency scores.

The scorer is deterministic — no LLM calls. Each decision option carries
a pre-assigned tier (excellent / good / average / poor) and maps to one
of five competency dimensions. The engine aggregates these into a
normalized 0-100 score per dimension and an overall weighted score.

Weighting reflects the relative importance of each competency in
enterprise SaaS sales:
  - Qualification Accuracy   → 20%  (garbage in, garbage out)
  - Stakeholder Management   → 25%  (multi-threading wins deals)
  - Value Articulation       → 20%  (can you make the business case?)
  - Objection Handling       → 15%  (overcome resistance without burning trust)
  - Close Rate               → 20%  (execute at the finish line)
"""

from data.scenarios import SCORE_TIERS, COMPETENCY_DIMENSIONS

# ---------------------------------------------------------------------------
# Weights for the overall score calculation.
# Sum to 1.0.  These reflect real-world enterprise deal dynamics.
# ---------------------------------------------------------------------------
DIMENSION_WEIGHTS = {
    "Qualification Accuracy": 0.20,
    "Stakeholder Management": 0.25,
    "Value Articulation": 0.20,
    "Objection Handling": 0.15,
    "Close Rate": 0.20,
}

# ---------------------------------------------------------------------------
# Letter-grade thresholds used in the final scorecard.
# These are intentionally generous — the simulator is a learning tool,
# not a performance review.
# ---------------------------------------------------------------------------
GRADE_THRESHOLDS = [
    (90, "A+", "Elite Seller — you'd thrive in any enterprise sales org"),
    (80, "A",  "Strong Performer — ready for complex enterprise deals"),
    (70, "B+", "Above Average — solid instincts with room to sharpen"),
    (60, "B",  "Competent — you get deals done but leave value on the table"),
    (50, "C+", "Developing — focus on the fundamentals before scaling"),
    (40, "C",  "Needs Work — revisit MEDDPICC and Challenger methodology"),
    (0,  "D",  "Foundational Gaps — consider structured sales training"),
]


def _find_option(decision: dict, option_id: str) -> dict | None:
    """
    Look up a specific option within a decision's option list.
    Returns the option dict or None if not found.
    """
    for opt in decision.get("options", []):
        if opt["id"] == option_id:
            return opt
    return None


def score_decision(decision: dict, chosen_option_id: str) -> dict:
    """
    Score a single decision point.

    Parameters
    ----------
    decision : dict
        A decision node from a scenario stage (contains id, prompt,
        dimension, and options list).
    chosen_option_id : str
        The id of the option the user selected (e.g. "a", "b", "c", "d").

    Returns
    -------
    dict with keys:
        - decision_id     : str   — the decision's id
        - dimension       : str   — which competency this scores
        - chosen_id       : str   — the option the user picked
        - chosen_text     : str   — display text of the chosen option
        - tier            : str   — excellent / good / average / poor
        - score           : int   — numeric score (100 / 75 / 50 / 25)
        - rationale       : str   — why this tier was assigned
        - best_option_id  : str   — id of the "excellent" option
        - best_option_text: str   — display text of the best option
        - best_rationale  : str   — rationale for the best option
    """
    # Find the option the user chose
    chosen = _find_option(decision, chosen_option_id)
    if chosen is None:
        raise ValueError(
            f"Option '{chosen_option_id}' not found in decision '{decision['id']}'"
        )

    # Find the "excellent" option so we can show what the best move was
    best = None
    for opt in decision["options"]:
        if opt["tier"] == "excellent":
            best = opt
            break
    # Fallback: if no excellent option exists (shouldn't happen), use the
    # highest-scoring option available
    if best is None:
        best = max(decision["options"], key=lambda o: SCORE_TIERS.get(o["tier"], 0))

    return {
        "decision_id": decision["id"],
        "dimension": decision["dimension"],
        "chosen_id": chosen["id"],
        "chosen_text": chosen["text"],
        "tier": chosen["tier"],
        "score": SCORE_TIERS[chosen["tier"]],
        "rationale": chosen["rationale"],
        "best_option_id": best["id"],
        "best_option_text": best["text"],
        "best_rationale": best["rationale"],
    }


def aggregate_scores(scored_decisions: list[dict]) -> dict:
    """
    Aggregate individual decision scores into per-dimension and overall scores.

    Parameters
    ----------
    scored_decisions : list[dict]
        List of dicts returned by score_decision().

    Returns
    -------
    dict with keys:
        - dimensions : dict  — {dimension_name: {"score": int, "count": int, "decisions": list}}
        - overall    : float — weighted overall score (0-100)
        - grade      : str   — letter grade (A+ through D)
        - grade_desc : str   — one-line description of the grade
        - total_decisions : int — how many decisions were scored
    """
    # Initialize buckets for each competency dimension
    dimensions = {}
    for dim in COMPETENCY_DIMENSIONS:
        dimensions[dim] = {"score": 0, "count": 0, "decisions": []}

    # Accumulate scores into their respective dimension buckets
    for sd in scored_decisions:
        dim = sd["dimension"]
        if dim in dimensions:
            dimensions[dim]["score"] += sd["score"]
            dimensions[dim]["count"] += 1
            dimensions[dim]["decisions"].append(sd)

    # Calculate average score per dimension (avoid division by zero)
    for dim in dimensions:
        count = dimensions[dim]["count"]
        if count > 0:
            dimensions[dim]["score"] = round(dimensions[dim]["score"] / count, 1)
        else:
            dimensions[dim]["score"] = 0

    # Calculate weighted overall score using dimension weights
    overall = 0.0
    for dim, data in dimensions.items():
        weight = DIMENSION_WEIGHTS.get(dim, 0.0)
        overall += data["score"] * weight
    overall = round(overall, 1)

    # Determine letter grade based on overall score
    grade = "D"
    grade_desc = "Foundational Gaps"
    for threshold, g, desc in GRADE_THRESHOLDS:
        if overall >= threshold:
            grade = g
            grade_desc = desc
            break

    return {
        "dimensions": dimensions,
        "overall": overall,
        "grade": grade,
        "grade_desc": grade_desc,
        "total_decisions": len(scored_decisions),
    }


def get_dimension_emoji(score: float) -> str:
    """
    Return a visual indicator for a dimension score.
    Used in the Streamlit UI to make the scorecard scannable.

    Parameters
    ----------
    score : float — 0-100 score for a dimension

    Returns
    -------
    str — emoji representing performance level
    """
    if score >= 90:
        return "🟢"   # Excellent
    elif score >= 70:
        return "🔵"   # Good
    elif score >= 50:
        return "🟡"   # Average
    else:
        return "🔴"   # Needs work


def format_scorecard(results: dict) -> str:
    """
    Produce a plain-text scorecard string for display or export.

    Parameters
    ----------
    results : dict — output of aggregate_scores()

    Returns
    -------
    str — formatted multi-line scorecard
    """
    lines = []
    lines.append("=" * 50)
    lines.append("  SALES SIMULATION SCORECARD")
    lines.append("=" * 50)
    lines.append("")
    lines.append(f"  Overall Score:  {results['overall']}/100")
    lines.append(f"  Grade:          {results['grade']} — {results['grade_desc']}")
    lines.append(f"  Decisions Made: {results['total_decisions']}")
    lines.append("")
    lines.append("-" * 50)
    lines.append("  COMPETENCY BREAKDOWN")
    lines.append("-" * 50)

    for dim in COMPETENCY_DIMENSIONS:
        data = results["dimensions"][dim]
        indicator = get_dimension_emoji(data["score"])
        weight_pct = int(DIMENSION_WEIGHTS[dim] * 100)
        lines.append(
            f"  {indicator} {dim:<28} {data['score']:>5.1f}/100  ({weight_pct}% weight)"
        )

    lines.append("")
    lines.append("=" * 50)
    return "\n".join(lines)
