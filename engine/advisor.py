"""
Advisory engine for the SaaS Sales Cycle Simulator.

Generates personalized improvement recommendations based on the user's
score patterns across the five competency dimensions. The advisor looks
at both absolute performance (how well you did) and relative patterns
(which areas are strongest/weakest) to produce actionable advice.

All recommendations are grounded in real sales methodology:
- MEDDPICC for qualification and process rigor
- Challenger Sale for value articulation and teaching
- SPIN Selling for discovery and need development
- Strategic Selling for stakeholder management
- Never Split the Difference for negotiation and objection handling

No LLM calls — all advice is deterministic, drawn from a curated
knowledge base of enterprise sales best practices.
"""

from data.scenarios import COMPETENCY_DIMENSIONS

# ---------------------------------------------------------------------------
# Advice bank organized by dimension and performance tier.
# Each entry has a "headline" (short, punchy) and "detail" (actionable).
# ---------------------------------------------------------------------------
ADVICE_BANK = {
    "Qualification Accuracy": {
        "low": {
            "headline": "Your qualification instincts need sharpening.",
            "detail": (
                "You're spending time on opportunities without fully understanding "
                "whether they're winnable. Focus on MEDDPICC: before every deal advances, "
                "confirm you can answer — Metrics (what does success look like in numbers?), "
                "Economic Buyer (who controls the budget?), Decision Criteria (how will they "
                "evaluate?), Decision Process (what are the steps to signature?), Paper Process "
                "(legal, procurement, security review), Identified Pain (quantified business "
                "impact), Champion (who's selling internally for you?), and Competition (who "
                "else is in the deal?). If you can't answer these, you're guessing — not qualifying."
            ),
            "book": "The Qualified Sales Leader by John McMahon",
            "exercise": (
                "After your next 3 discovery calls, fill out a MEDDPICC scorecard for each deal. "
                "If any field is blank, schedule a follow-up specifically to fill that gap."
            ),
        },
        "mid": {
            "headline": "Solid qualification — now go deeper on quantifying pain.",
            "detail": (
                "You ask good discovery questions, but you could be more rigorous about "
                "attaching dollar values to the problems you uncover. The difference between "
                "a $50K deal and a $500K deal is often the seller's ability to quantify the "
                "cost of inaction. Practice the 'So what?' ladder: for every pain point, ask "
                "'What does that cost you?' until you reach a number the economic buyer cares about."
            ),
            "book": "SPIN Selling by Neil Rackham",
            "exercise": (
                "On your next discovery call, don't leave without a specific dollar estimate of "
                "the problem's cost. If the prospect can't quantify it, help them build the math."
            ),
        },
        "high": {
            "headline": "Excellent qualification — you know how to separate real deals from time-wasters.",
            "detail": (
                "Your instinct for identifying genuine opportunities is strong. To reach the "
                "next level, focus on using qualification insights to SHAPE deal strategy — not "
                "just to qualify in/out. The best sellers use MEDDPICC data to reverse-engineer "
                "the buying committee's decision process and pre-wire outcomes."
            ),
            "book": "Mastering the Complex Sale by Jeff Thull",
            "exercise": (
                "For your top 3 deals, create a decision-process map showing every approval step "
                "from champion to signed contract. Identify where delays are likely and pre-empt them."
            ),
        },
    },
    "Stakeholder Management": {
        "low": {
            "headline": "You're single-threaded — that's the biggest deal-killer in enterprise sales.",
            "detail": (
                "Relying on one contact in a deal is like building a house on one pillar. "
                "Enterprise deals involve 6-10 stakeholders on average. If your champion leaves, "
                "gets reassigned, or loses political capital, a single-threaded deal dies instantly. "
                "Start mapping every deal's org chart: who's the economic buyer? Who's the technical "
                "evaluator? Who's the user buyer? Who could block this? Build relationships with "
                "at least 3 people in every deal, across different functions and levels."
            ),
            "book": "Strategic Selling by Miller & Heiman",
            "exercise": (
                "For every active deal, draw an influence map with 4 roles: Champion, Economic Buyer, "
                "Technical Evaluator, and Potential Blocker. If any role is unnamed, that's your "
                "next outreach target."
            ),
        },
        "mid": {
            "headline": "You're aware of stakeholder dynamics — now learn to orchestrate them.",
            "detail": (
                "You engage multiple stakeholders, but there's an opportunity to be more strategic "
                "about sequencing and messaging. Each stakeholder has different priorities: CFOs want "
                "ROI, CTOs want integration ease, end users want simplicity. The best sellers tailor "
                "every interaction to the individual's priorities AND coordinate messaging so "
                "stakeholders reinforce each other's commitment to the deal."
            ),
            "book": "The Challenger Customer by Brent Adamson",
            "exercise": (
                "Before your next multi-stakeholder meeting, write a one-line 'win theme' for each "
                "person in the room. During the meeting, make sure each theme gets addressed."
            ),
        },
        "high": {
            "headline": "You multi-thread like a pro — stakeholders feel managed, not manipulated.",
            "detail": (
                "Your ability to navigate complex buying committees is a differentiator. To go "
                "from great to elite, focus on creating 'mobilizers' — stakeholders who actively "
                "sell on your behalf in rooms you're not in. The difference between a champion "
                "(who supports you) and a mobilizer (who drives consensus) is the difference "
                "between deals that close and deals that stall in committee."
            ),
            "book": "The Challenger Customer by Brent Adamson",
            "exercise": (
                "Identify one stakeholder in your top deal who could become a mobilizer. Give them "
                "a specific tool (battle card, ROI one-pager) they can use to advocate for the deal."
            ),
        },
    },
    "Value Articulation": {
        "low": {
            "headline": "You're leading with features — buyers want outcomes.",
            "detail": (
                "The gap between good and great sellers is the ability to connect product "
                "capabilities to business outcomes that buyers care about. Nobody buys software — "
                "they buy revenue growth, cost reduction, risk mitigation, or competitive advantage. "
                "Practice the 'So that...' bridge: 'Our platform does X (feature) so that you can "
                "Y (capability) which means Z (business outcome).' Always land on Z."
            ),
            "book": "The Challenger Sale by Dixon & Adamson",
            "exercise": (
                "Rewrite your top 3 product talking points using the 'Feature → Capability → "
                "Outcome' framework. Test them on a colleague — if they can't identify the "
                "business outcome in 5 seconds, iterate."
            ),
        },
        "mid": {
            "headline": "You articulate value well — now quantify it for the economic buyer.",
            "detail": (
                "You connect features to outcomes, which puts you ahead of most sellers. The "
                "next level is building financial models that make the ROI irrefutable. Economic "
                "buyers (CFOs, Presidents, CEOs) don't buy 'better' — they buy '23% improvement "
                "in X at a 4x ROI.' Learn to build simple but defensible ROI models using the "
                "prospect's own data, and present them in the language of the P&L."
            ),
            "book": "Selling to the C-Suite by Nicholas Read & Stephen Bistritz",
            "exercise": (
                "Build a one-page ROI calculator for your product using a real prospect's numbers. "
                "Show it to your sales leader for feedback before presenting to the prospect."
            ),
        },
        "high": {
            "headline": "You sell outcomes, not products — that's why you win.",
            "detail": (
                "Your value articulation is a competitive advantage. To maintain this edge, "
                "stay current on the business metrics your buyers care about. Markets shift, "
                "KPIs evolve, and the ROI story that worked last year may not land next year. "
                "Invest time in understanding your buyers' industries deeply enough to teach "
                "them something they don't know — that's the Challenger 'teach' moment that "
                "creates real differentiation."
            ),
            "book": "Insight Selling by Mike Schultz & John Doerr",
            "exercise": (
                "Before your next executive meeting, research one industry trend that affects "
                "the prospect's business. Open the meeting by sharing this insight and connecting "
                "it to your solution."
            ),
        },
    },
    "Objection Handling": {
        "low": {
            "headline": "Objections are making you defensive — they should make you curious.",
            "detail": (
                "When a buyer pushes back, the instinct to defend or deflect is natural — but "
                "counterproductive. Every objection is actually information: it tells you what "
                "the buyer is worried about, which means it tells you what they care about. "
                "The best objection handling follows a 4-step framework: (1) Acknowledge the "
                "concern genuinely, (2) Ask a clarifying question to understand the root cause, "
                "(3) Reframe the concern in a way that aligns with your value, (4) Confirm the "
                "reframe landed. Practice this sequence until it becomes muscle memory."
            ),
            "book": "Never Split the Difference by Chris Voss",
            "exercise": (
                "Write down the 5 most common objections you hear. For each one, script a "
                "response using the Acknowledge → Clarify → Reframe → Confirm framework. "
                "Role-play with a colleague."
            ),
        },
        "mid": {
            "headline": "You handle objections competently — now turn them into selling moments.",
            "detail": (
                "You acknowledge and address concerns, which keeps deals alive. The next level "
                "is using objections as opportunities to deepen the conversation. When a CFO says "
                "'it's too expensive,' that's your opening to discuss ROI. When a CTO says 'we "
                "can build this ourselves,' that's your opening to discuss time-to-value. The "
                "best sellers hear an objection and think 'great — now I know what to talk about.'"
            ),
            "book": "Objections by Jeb Blount",
            "exercise": (
                "After your next call where you handle an objection, write down what you learned "
                "about the buyer from the objection itself. Use that insight to tailor your "
                "follow-up."
            ),
        },
        "high": {
            "headline": "You turn resistance into momentum — that's a rare skill.",
            "detail": (
                "Your objection handling builds trust rather than tension. To stay at this level, "
                "focus on anticipating objections before they surface. The best sellers pre-empt "
                "concerns by addressing them proactively: 'One thing other CTOs typically ask "
                "about is...' This shows empathy, expertise, and reduces the adversarial energy "
                "that objections can create."
            ),
            "book": "The Psychology of Selling by Brian Tracy",
            "exercise": (
                "Map the top 3 objections for each stakeholder persona in your deal. In your next "
                "meeting, address one proactively before the buyer raises it."
            ),
        },
    },
    "Close Rate": {
        "low": {
            "headline": "Deals are slipping because the close isn't being managed as a process.",
            "detail": (
                "Closing isn't a single moment — it's a series of micro-commitments that build "
                "momentum toward signature. If deals are stalling at the finish line, you're "
                "likely missing one or more of: (1) mutual action plan with specific dates, "
                "(2) legal/procurement engagement early enough, (3) champion enablement (arming "
                "your champion with tools for internal selling), (4) competitive defense strategy. "
                "Create a 'Close Plan' for every deal in the last 30 days of cycle — it should "
                "list every task, owner, and deadline between now and signature."
            ),
            "book": "New Sales. Simplified. by Mike Weinberg",
            "exercise": (
                "For your top deal, create a mutual action plan with the prospect. Include every "
                "step from today to signature, with owners and dates on BOTH sides."
            ),
        },
        "mid": {
            "headline": "You close deals — now focus on closing them on YOUR timeline.",
            "detail": (
                "You get to signature, but deals sometimes take longer than they should. The "
                "difference is urgency creation: tying your deal to a compelling event on the "
                "buyer's calendar (board meeting, budget cycle, regulatory deadline, competitive "
                "threat). When the buyer has their own reason to close by a date, you don't need "
                "end-of-quarter pressure — the deal pulls itself forward."
            ),
            "book": "Gap Selling by Keenan",
            "exercise": (
                "For every deal in your pipeline, identify the compelling event that creates "
                "natural urgency. If there isn't one, either create one (e.g., pilot window, "
                "price hold) or question whether the deal is real."
            ),
        },
        "high": {
            "headline": "You close with precision — deals land when you forecast them.",
            "detail": (
                "Your close execution is a competitive advantage. To maximize impact, focus on "
                "deal economics: are you closing at maximum value, or leaving money on the table? "
                "Elite closers don't just win deals — they win them at the right price, with the "
                "right terms, and with expansion built into the contract structure. Negotiation "
                "discipline at the close protects your company's margins and your buyer's "
                "long-term value."
            ),
            "book": "Getting to Yes by Fisher & Ury",
            "exercise": (
                "Review your last 5 closed deals. For each, identify one term or price point "
                "where you could have negotiated better. Use those insights in your next close."
            ),
        },
    },
}

# ---------------------------------------------------------------------------
# Overall performance advice based on aggregate score ranges.
# ---------------------------------------------------------------------------
OVERALL_ADVICE = {
    "elite": {
        "range": (90, 100),
        "headline": "You're operating at an elite level.",
        "detail": (
            "Your sales instincts are sharp across all dimensions. At this level, your biggest "
            "growth opportunity is mentoring others and scaling your approach. Consider documenting "
            "your methodology, coaching junior sellers, or building playbooks that encode your "
            "decision-making patterns. The best sellers eventually become the system — not just a "
            "practitioner within it."
        ),
    },
    "strong": {
        "range": (75, 89),
        "headline": "You're a strong enterprise seller with clear differentiation areas.",
        "detail": (
            "Your performance is above average across the board, with a few dimensions where "
            "you particularly excel. Focus your development on your weakest dimension — a 10-point "
            "improvement in your weakest area has more impact than a 10-point improvement in your "
            "strongest. Elite sellers are well-rounded; strong sellers have spikes and valleys."
        ),
    },
    "developing": {
        "range": (50, 74),
        "headline": "You have solid foundations — now it's about deliberate practice.",
        "detail": (
            "You understand the fundamentals of enterprise selling, but execution is inconsistent. "
            "This is the most common stage for sellers with 2-5 years of experience. The fix isn't "
            "more deals — it's more deliberate practice on the specific skills that are holding you "
            "back. Pick your weakest dimension, read the recommended book, and commit to the "
            "exercise for the next 30 days."
        ),
    },
    "foundational": {
        "range": (0, 49),
        "headline": "Invest in structured training — the ROI will be massive.",
        "detail": (
            "Your scores suggest gaps in fundamental selling skills that will hold back deal "
            "velocity and win rates. This isn't a criticism — it's an opportunity. The sellers "
            "who improve fastest are the ones who invest early in methodology training. Consider "
            "a structured program (Sandler, MEDDPICC certification, Force Management) and pair "
            "it with coaching from a senior seller who can give you real-time feedback on live deals."
        ),
    },
}


def _classify_tier(score: float) -> str:
    """
    Classify a dimension score into a tier for advice lookup.

    Parameters
    ----------
    score : float — 0-100 score for a competency dimension

    Returns
    -------
    str — "high", "mid", or "low"
    """
    if score >= 80:
        return "high"
    elif score >= 55:
        return "mid"
    else:
        return "low"


def _classify_overall(score: float) -> str:
    """
    Classify the overall score into an advice tier.

    Parameters
    ----------
    score : float — 0-100 weighted overall score

    Returns
    -------
    str — key for OVERALL_ADVICE lookup
    """
    if score >= 90:
        return "elite"
    elif score >= 75:
        return "strong"
    elif score >= 50:
        return "developing"
    else:
        return "foundational"


def generate_advice(results: dict) -> dict:
    """
    Generate personalized improvement recommendations based on
    the user's aggregated scores.

    Parameters
    ----------
    results : dict
        Output of scorer.aggregate_scores(), containing per-dimension
        scores and an overall score.

    Returns
    -------
    dict with keys:
        - overall_advice : dict — headline + detail for overall performance
        - dimension_advice : list[dict] — per-dimension advice, sorted weakest first
            Each entry: {dimension, score, tier, headline, detail, book, exercise}
        - top_strength : str — name of the strongest dimension
        - top_weakness : str — name of the weakest dimension
        - focus_area : str — short recommendation for what to work on first
    """
    # --- Overall advice ---
    overall_tier = _classify_overall(results["overall"])
    overall_advice = OVERALL_ADVICE[overall_tier]

    # --- Per-dimension advice ---
    dimension_advice = []
    for dim in COMPETENCY_DIMENSIONS:
        dim_data = results["dimensions"][dim]
        score = dim_data["score"]
        tier = _classify_tier(score)
        bank_entry = ADVICE_BANK[dim][tier]
        dimension_advice.append({
            "dimension": dim,
            "score": score,
            "tier": tier,
            "headline": bank_entry["headline"],
            "detail": bank_entry["detail"],
            "book": bank_entry["book"],
            "exercise": bank_entry["exercise"],
        })

    # Sort by score ascending so weakest areas appear first (most actionable)
    dimension_advice.sort(key=lambda x: x["score"])

    # Identify the single strongest and weakest dimensions
    top_strength = max(dimension_advice, key=lambda x: x["score"])["dimension"]
    top_weakness = min(dimension_advice, key=lambda x: x["score"])["dimension"]

    # Generate a focused recommendation sentence
    weak_entry = dimension_advice[0]  # Already sorted weakest-first
    focus_area = (
        f"Prioritize '{weak_entry['dimension']}' — a focused improvement here will have "
        f"the biggest impact on your overall deal outcomes. Start with: {weak_entry['exercise']}"
    )

    return {
        "overall_advice": overall_advice,
        "dimension_advice": dimension_advice,
        "top_strength": top_strength,
        "top_weakness": top_weakness,
        "focus_area": focus_area,
    }


def generate_stage_feedback(scored_decisions: list[dict]) -> list[dict]:
    """
    Generate decision-by-decision feedback for a completed stage.
    This is shown immediately after each stage, so the user can learn
    in context rather than waiting for the end.

    Parameters
    ----------
    scored_decisions : list[dict]
        List of dicts returned by scorer.score_decision() for
        decisions within a single stage.

    Returns
    -------
    list[dict] — one entry per decision, each with:
        - decision_id   : str
        - dimension     : str
        - your_choice   : str — text of the option you picked
        - your_tier     : str — excellent / good / average / poor
        - your_score    : int
        - feedback      : str — why your choice got that tier
        - best_choice   : str — text of the optimal option
        - best_feedback : str — why the best option is best
        - gap           : int — score difference between your pick and the best
    """
    feedback = []
    for sd in scored_decisions:
        # Calculate the gap between chosen and best option
        best_score = 100  # "excellent" is always 100
        gap = best_score - sd["score"]

        feedback.append({
            "decision_id": sd["decision_id"],
            "dimension": sd["dimension"],
            "your_choice": sd["chosen_text"],
            "your_tier": sd["tier"],
            "your_score": sd["score"],
            "feedback": sd["rationale"],
            "best_choice": sd["best_option_text"],
            "best_feedback": sd["best_rationale"],
            "gap": gap,
        })

    return feedback
