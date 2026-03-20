"""
Scenario definitions for the SaaS Sales Cycle Simulator.

Each scenario represents a realistic enterprise sales engagement with:
- A prospect company profile (industry, size, tech stack, pain points)
- Stakeholder map (who's involved, their priorities, political dynamics)
- 5 stages (Discovery → Demo → POC → Negotiation → Close)
- 3-4 decision points per stage, each with 3-4 ranked options
- Scoring rationale grounded in MEDDPICC / Challenger / SPIN methodology

The branching tree structure means every decision influences context shown
in subsequent stages, so the simulation feels like a real deal progression.
"""

# ---------------------------------------------------------------------------
# Scoring tiers used across all scenarios.  Higher = better.
# Each option is tagged with one of these tiers so the scorer can
# translate choices into a 0-100 scale per competency dimension.
# ---------------------------------------------------------------------------
SCORE_TIERS = {
    "excellent": 100,
    "good": 75,
    "average": 50,
    "poor": 25,
}

# ---------------------------------------------------------------------------
# Competency dimensions tracked throughout the simulation.
# These map to the five key skills every enterprise SaaS seller needs.
# ---------------------------------------------------------------------------
COMPETENCY_DIMENSIONS = [
    "Qualification Accuracy",
    "Stakeholder Management",
    "Value Articulation",
    "Objection Handling",
    "Close Rate",
]

# ---------------------------------------------------------------------------
# SCENARIO 1 — Enterprise SaaS to Media Company
# Modeled after a mid-market programmatic ad platform selling an
# audience-data platform to a large broadcasting / streaming company.
# ---------------------------------------------------------------------------
SCENARIO_ENTERPRISE_MEDIA = {
    "id": "enterprise_media",
    "title": "Enterprise SaaS → Media Company",
    "subtitle": "Sell a unified audience-data platform to a major broadcaster pivoting to streaming.",
    "company": {
        "name": "Meridian Media Group",
        "industry": "Media & Entertainment",
        "employees": 4500,
        "revenue": "$1.2B",
        "hq": "New York, NY",
        "description": (
            "Meridian is a legacy broadcasting company that owns 12 local TV stations "
            "and a growing DTC streaming service (MeridianPlus). They're 18 months into "
            "a digital transformation and struggling to unify audience data across linear "
            "TV, CTV, and digital properties. Ad revenue is flat; CPMs on their streaming "
            "inventory are 40% below industry benchmarks because they can't prove "
            "cross-platform reach to advertisers."
        ),
        "tech_stack": [
            "Salesforce CRM",
            "Google Ad Manager",
            "Snowflake (early stage)",
            "Legacy Nielsen integration",
            "Custom CMS (technical debt)",
        ],
        "fiscal_year_end": "December",
        "budget_cycle": "Q3 planning for next FY",
    },
    "stakeholders": {
        "champion": {
            "name": "Dana Torres",
            "title": "VP, Digital Revenue",
            "priorities": [
                "Prove cross-platform audience reach to upfront buyers",
                "Increase streaming CPMs by 30%+ within 12 months",
            ],
            "style": "Data-driven, impatient with vaporware, respects peers who know media math",
        },
        "economic_buyer": {
            "name": "Marcus Webb",
            "title": "CFO",
            "priorities": [
                "Reduce cost per ad-impression served",
                "Justify digital transformation spend to the board",
            ],
            "style": "Skeptical of new vendors; wants ROI within 2 quarters",
        },
        "technical_evaluator": {
            "name": "Priya Nair",
            "title": "SVP, Engineering",
            "priorities": [
                "Minimize integration burden on her already-stretched team",
                "Ensure data privacy / CCPA compliance",
            ],
            "style": "Detail-oriented, will block deals that create technical debt",
        },
        "blocker": {
            "name": "Greg Lawson",
            "title": "VP, Linear Ad Sales",
            "priorities": [
                "Protect linear TV ad budgets from being cannibalized",
            ],
            "style": "Territorial, long tenure, has the CEO's ear from golf outings",
        },
    },
    # ------------------------------------------------------------------
    # STAGE 1 — Discovery
    # ------------------------------------------------------------------
    "stages": {
        "discovery": {
            "title": "Discovery",
            "context": (
                "You've secured a 45-minute discovery call with Dana Torres (VP Digital Revenue). "
                "She's been vocal on LinkedIn about Meridian's cross-platform measurement gaps. "
                "Marcus Webb (CFO) may join for the last 15 minutes."
            ),
            "decisions": [
                {
                    "id": "disc_1",
                    "prompt": "How do you open the discovery call?",
                    "dimension": "Qualification Accuracy",
                    "options": [
                        {
                            "id": "a",
                            "text": "Start with your company overview and product demo slides to establish credibility.",
                            "tier": "poor",
                            "rationale": (
                                "Leading with a pitch in discovery signals you're more interested in talking "
                                "than listening. SPIN methodology says the seller who asks the best questions "
                                "wins — not the one who presents first. You've wasted precious discovery time "
                                "on content the prospect didn't ask for."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Reference Dana's LinkedIn post about measurement gaps and ask what's changed since she wrote it.",
                            "tier": "excellent",
                            "rationale": (
                                "This demonstrates pre-call research (Challenger 'teach' approach), shows you "
                                "respect her thought leadership, and immediately opens a problem-centric "
                                "conversation. By anchoring to her own words you bypass small talk and signal "
                                "that you understand her world — the single best way to earn trust in the "
                                "first 5 minutes."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Ask a broad question: 'Tell me about your biggest priorities this quarter.'",
                            "tier": "average",
                            "rationale": (
                                "Open-ended questions are better than pitching, but this one is too generic. "
                                "It signals you haven't done homework and forces Dana to do the heavy lifting. "
                                "A more targeted question based on research would show preparation and get to "
                                "pain faster."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Share a relevant case study from a similar media company and ask if they face the same challenges.",
                            "tier": "good",
                            "rationale": (
                                "Leading with a peer example is a solid Challenger tactic — it teaches "
                                "something new and invites comparison. It's not as strong as referencing Dana's "
                                "own words (which is more personal), but it demonstrates industry expertise and "
                                "gives her a framework to articulate her own situation."
                            ),
                        },
                    ],
                },
                {
                    "id": "disc_2",
                    "prompt": "Dana mentions they're losing upfront deals because advertisers want unified reach data. How do you dig deeper?",
                    "dimension": "Qualification Accuracy",
                    "options": [
                        {
                            "id": "a",
                            "text": "Ask: 'How much revenue do you estimate you've lost in the last two upfront cycles because of this gap?'",
                            "tier": "excellent",
                            "rationale": (
                                "Quantifying the pain is MEDDPICC 101 — the 'I' in Identified Pain must be "
                                "measurable. By asking Dana to put a dollar figure on the problem, you're "
                                "helping her build an internal business case AND giving yourself the ROI ammo "
                                "you'll need when Marcus (CFO) evaluates the deal later."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Ask: 'Which advertisers specifically have pushed back, and what did they ask for?'",
                            "tier": "good",
                            "rationale": (
                                "Getting specific advertiser names and their asks is excellent qualification — "
                                "it tests whether this is a real, recurring problem or an anecdote. Slightly "
                                "less impactful than quantifying the revenue gap because it doesn't anchor to "
                                "dollars, but it gives you concrete proof points for the business case."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Immediately explain how your platform solves cross-platform measurement.",
                            "tier": "poor",
                            "rationale": (
                                "Jumping to solution mode before fully understanding the problem is the most "
                                "common mistake in enterprise sales. You don't yet know the full scope, the "
                                "internal politics, or what 'good' looks like to Dana. Prescribing before "
                                "diagnosing destroys credibility — especially with data-driven buyers."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Ask: 'What solutions have you already tried to solve this?'",
                            "tier": "good",
                            "rationale": (
                                "Understanding prior attempts reveals technical constraints, budget history, "
                                "and internal politics. It's a strong SPIN 'Problem' question. Ranks slightly "
                                "below quantifying the pain because it doesn't anchor to dollars, but it maps "
                                "the competitive landscape and shows empathy."
                            ),
                        },
                    ],
                },
                {
                    "id": "disc_3",
                    "prompt": "The CFO, Marcus Webb, joins with 15 minutes left. He asks: 'Why should we add another vendor when we just invested in Snowflake?'",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Explain that your platform complements Snowflake — it sits on top as an audience activation layer, not a replacement.",
                            "tier": "excellent",
                            "rationale": (
                                "This reframes the objection from 'redundancy' to 'amplification.' By "
                                "positioning as a complement to an investment Marcus already approved, you "
                                "reduce perceived risk and validate his prior decision. The best objection "
                                "handling makes the buyer feel smart, not defensive."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Acknowledge the concern and ask what Snowflake is handling today vs. what gaps remain.",
                            "tier": "good",
                            "rationale": (
                                "Acknowledging before countering is textbook objection handling. Asking about "
                                "gaps invites Marcus to self-discover the whitespace your product fills. "
                                "Slightly less direct than the 'complement' reframe, but safe and consultative."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Point out that Snowflake alone can't do cross-platform audience resolution — that's a specialized problem.",
                            "tier": "average",
                            "rationale": (
                                "Technically correct, but it subtly criticizes Marcus's Snowflake investment. "
                                "CFOs don't like hearing that their prior spend was insufficient. The same "
                                "message lands better when framed as 'complement' rather than 'Snowflake can't "
                                "do this.'"
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Defer the question: 'Great question — let's table that for a deeper technical conversation with your data team.'",
                            "tier": "poor",
                            "rationale": (
                                "Deferring a direct question from the economic buyer signals you either don't "
                                "know the answer or are avoiding it. Marcus has 15 minutes of attention — if "
                                "you don't earn his interest now, you may not get another shot. Always address "
                                "the CFO's concerns head-on, even if briefly."
                            ),
                        },
                    ],
                },
                {
                    "id": "disc_4",
                    "prompt": "As the call wraps up, how do you set up next steps?",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Propose a follow-up demo with Dana, Priya (SVP Eng), and a member of the ad sales team in the room.",
                            "tier": "excellent",
                            "rationale": (
                                "Multi-threading is the single most important enterprise selling skill. By "
                                "requesting specific stakeholders (including the technical evaluator and "
                                "someone from ad sales), you widen your influence, reduce single-thread risk, "
                                "and signal that you understand this is an org-wide initiative — not just "
                                "Dana's project."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Ask Dana to send over any internal docs or RFP criteria so you can tailor the next meeting.",
                            "tier": "good",
                            "rationale": (
                                "Requesting internal artifacts is a smart MEDDPICC move — it tests Dana's "
                                "commitment (will she actually share?) and gives you decision criteria intel. "
                                "However, it doesn't address multi-threading, which is the bigger strategic "
                                "priority at this stage."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Say 'I'll send over a proposal and follow up next week.'",
                            "tier": "poor",
                            "rationale": (
                                "Vague next steps are deal killers. 'Follow up next week' means the deal goes "
                                "dark. There's no specific date, no agenda, no additional stakeholders, and "
                                "sending a proposal after one discovery call is premature — you don't have "
                                "enough information to scope a credible proposal yet."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Suggest a 30-minute technical deep-dive with Priya's team to assess integration requirements.",
                            "tier": "good",
                            "rationale": (
                                "Engaging the technical evaluator early is smart — Priya can block the deal "
                                "later if she's not involved now. This is a solid next step, but it misses "
                                "the opportunity to also loop in ad sales (to manage the Greg Lawson blocker "
                                "risk) and doesn't maximize multi-threading."
                            ),
                        },
                    ],
                },
            ],
        },
        # ------------------------------------------------------------------
        # STAGE 2 — Demo
        # ------------------------------------------------------------------
        "demo": {
            "title": "Demo",
            "context": (
                "You've got a 60-minute demo slot. Dana (VP Digital Revenue), Priya (SVP Eng), "
                "and two of Priya's data engineers are on the call. Greg Lawson (VP Linear Ad Sales) "
                "was invited but declined. Dana seems slightly nervous about internal politics."
            ),
            "decisions": [
                {
                    "id": "demo_1",
                    "prompt": "Greg Lawson declined the demo invite. How do you address this?",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Ask Dana privately before the demo: 'I noticed Greg couldn't join — what's his perspective on this initiative? How can we make sure linear ad sales feels included?'",
                            "tier": "excellent",
                            "rationale": (
                                "Acknowledging the missing stakeholder shows political awareness. Asking Dana "
                                "how to include Greg respects the internal hierarchy while gathering intel on "
                                "potential blockers. The best sellers manage the org chart, not just the "
                                "buyer they like."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Ignore Greg's absence — focus on the people who showed up.",
                            "tier": "poor",
                            "rationale": (
                                "Ignoring a known blocker is one of the most dangerous mistakes in enterprise "
                                "sales. Greg has the CEO's ear and controls the linear ad budget. If he feels "
                                "threatened by this initiative, he can kill it in a hallway conversation. You "
                                "need a strategy for him, not silence."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Send Greg a separate email with a recording of the demo and a note about how the platform helps linear too.",
                            "tier": "good",
                            "rationale": (
                                "Proactive outreach to the blocker shows political savvy. However, doing it "
                                "without first asking Dana about the internal dynamics could backfire — you "
                                "might inadvertently step on political landmines. Always coordinate through "
                                "your champion before reaching out to blockers directly."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Ask Dana to reschedule the demo until Greg can attend.",
                            "tier": "average",
                            "rationale": (
                                "Including Greg is the right instinct, but delaying the demo creates momentum "
                                "risk. Priya and her engineers made time — rescheduling for one person "
                                "signals that Greg has veto power and could frustrate your champion. Better to "
                                "proceed and find a separate path to engage Greg."
                            ),
                        },
                    ],
                },
                {
                    "id": "demo_2",
                    "prompt": "During the demo, Priya's engineer asks: 'How does your identity resolution work with our existing first-party data in Snowflake?'",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Switch to a live technical architecture diagram showing exactly how your platform ingests Snowflake data via a native connector, with a 3-step integration flow.",
                            "tier": "excellent",
                            "rationale": (
                                "Technical buyers want to see HOW, not just hear promises. Switching to an "
                                "architecture diagram mid-demo shows you anticipated their environment and "
                                "prepared for it. The 3-step flow reduces perceived complexity — engineers "
                                "fear scope creep, so simplicity is your best friend."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Give a high-level answer and offer to schedule a separate deep-dive with the engineering team.",
                            "tier": "average",
                            "rationale": (
                                "Deferring technical questions during a demo with engineers in the room is a "
                                "missed opportunity. They showed up specifically for this. If you can't go "
                                "deep when they're paying attention, they'll assume your product can't handle "
                                "their architecture."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Explain the identity resolution methodology in detail, including match rates and privacy-safe techniques.",
                            "tier": "good",
                            "rationale": (
                                "Strong technical depth earns engineering credibility. The gap vs. 'excellent' "
                                "is that you didn't specifically tie it to Meridian's Snowflake setup — "
                                "generic technical depth is good, but contextualized technical depth wins deals."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Redirect the conversation back to the business value: 'Great question — but first let me show how this translates to CPM lift for Dana's team.'",
                            "tier": "poor",
                            "rationale": (
                                "Dismissing an engineer's question to pivot to business value is the fastest "
                                "way to lose technical buy-in. Priya will see this as a red flag — it signals "
                                "you either can't answer or don't respect technical due diligence. Always "
                                "answer the technical question FIRST, then bridge to business impact."
                            ),
                        },
                    ],
                },
                {
                    "id": "demo_3",
                    "prompt": "Dana asks you to show how the platform would help her prove cross-platform reach during upfront negotiations with a specific advertiser (a major CPG brand).",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Build a live, mock audience segment for 'CPG brand buyers, 25-54, reached across CTV + digital' using their sample data, showing the deduplicated reach number.",
                            "tier": "excellent",
                            "rationale": (
                                "Nothing sells like a live demo with the prospect's own data. Building a mock "
                                "segment in real-time proves the product works, shows exactly what Dana would "
                                "present to advertisers, and makes the value tangible. This is 'show, don't "
                                "tell' at its best — the gold standard for enterprise demos."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Show a pre-built demo scenario with a fictional media company and walk through the reach reporting workflow.",
                            "tier": "good",
                            "rationale": (
                                "Pre-built demos are safe and polished, which is better than a slideware "
                                "pitch. But they don't create the 'aha moment' that comes from seeing your "
                                "own data in the tool. Dana will still have to imagine how it applies to "
                                "Meridian, which adds cognitive distance."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Pull up a slide deck with case study results from similar media companies.",
                            "tier": "average",
                            "rationale": (
                                "Slides during a demo are a letdown. The audience expected to see software, "
                                "not PowerPoint. Case studies are useful at other stages (discovery, "
                                "negotiation), but in a demo slot, the product should do the talking."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Explain the methodology behind cross-platform reach calculation verbally, without showing the product.",
                            "tier": "poor",
                            "rationale": (
                                "Talking about the product instead of showing it during a demo is a fundamental "
                                "failure. If Dana wanted a lecture, she'd have asked for a whitepaper. Demos "
                                "exist to build confidence through experience — verbal explanations build "
                                "skepticism."
                            ),
                        },
                    ],
                },
            ],
        },
        # ------------------------------------------------------------------
        # STAGE 3 — POC (Proof of Concept)
        # ------------------------------------------------------------------
        "poc": {
            "title": "Proof of Concept",
            "context": (
                "Meridian has agreed to a 30-day POC. Priya's team will provide a sample dataset "
                "of 2M anonymized viewer records across CTV and digital. Success criteria haven't "
                "been formally defined yet. Dana is excited; Marcus wants 'hard numbers'; Priya is "
                "cautious about data sharing."
            ),
            "decisions": [
                {
                    "id": "poc_1",
                    "prompt": "How do you define success criteria for the POC?",
                    "dimension": "Qualification Accuracy",
                    "options": [
                        {
                            "id": "a",
                            "text": "Collaborate with Dana AND Marcus to define 3 measurable success metrics: match rate threshold, time-to-insight, and projected CPM lift — documented in a shared one-pager both sign off on.",
                            "tier": "excellent",
                            "rationale": (
                                "Getting the champion AND the economic buyer to co-define and sign off on "
                                "success criteria is the single most important POC move. It creates shared "
                                "accountability, eliminates ambiguity, and pre-wires the conversion "
                                "conversation: 'We agreed X was success — we hit X — let's proceed.' MEDDPICC "
                                "calls this 'Paper Process' alignment."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Let Dana define the criteria — she's the champion and knows what matters.",
                            "tier": "average",
                            "rationale": (
                                "Champions define what matters to their function, but they don't control "
                                "budget. If Marcus has different success criteria (ROI, cost savings) and you "
                                "only optimized for Dana's metrics, you'll win the POC and lose the deal. "
                                "Always include the economic buyer in POC scoping."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Propose your standard POC success criteria based on what's worked for similar customers.",
                            "tier": "good",
                            "rationale": (
                                "Bringing a framework shows expertise and reduces the burden on the prospect. "
                                "The gap is that standard criteria may not align with Meridian's specific "
                                "priorities — especially Marcus's ROI focus. A hybrid approach (your framework "
                                "customized to their KPIs) would be stronger."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Skip formal criteria — just focus on delivering impressive results and the numbers will speak for themselves.",
                            "tier": "poor",
                            "rationale": (
                                "POCs without defined success criteria are a trap. 'Impressive' is subjective "
                                "— each stakeholder will judge results through their own lens. Without "
                                "pre-agreed metrics, you can't prove success, and the prospect can move the "
                                "goalposts. This is the #1 reason POCs stall."
                            ),
                        },
                    ],
                },
                {
                    "id": "poc_2",
                    "prompt": "Priya's team is slow to share the sample dataset, citing data governance concerns. The POC is already 8 days in with no data loaded. What do you do?",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Schedule a 30-minute call with Priya to understand her specific concerns, then propose a data-sharing framework that addresses each one (encryption, access controls, DPA addendum).",
                            "tier": "excellent",
                            "rationale": (
                                "Meeting Priya where she is — addressing her concerns directly rather than "
                                "going around her — builds trust with the technical evaluator. Engineering "
                                "leaders respect vendors who take security seriously. This approach also "
                                "removes the blocker faster than escalation, because Priya will prioritize "
                                "a vendor who 'gets it.'"
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Ask Dana to escalate internally and push Priya's team to move faster.",
                            "tier": "poor",
                            "rationale": (
                                "Escalating through your champion to pressure the technical evaluator creates "
                                "a political rift. Priya will resent being overruled on a legitimate governance "
                                "concern, and she'll find ways to block the deal later. Never weaponize your "
                                "champion against other stakeholders."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Offer to use synthetic / anonymized data as a workaround so the POC can start while governance is resolved.",
                            "tier": "good",
                            "rationale": (
                                "Creative problem-solving that keeps momentum while respecting Priya's "
                                "concerns. The downside is that synthetic data won't produce the 'real' "
                                "results Marcus wants, so you may need to re-run the POC later with actual "
                                "data. Still, it shows flexibility and keeps the deal moving."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Extend the POC timeline by 2 weeks to accommodate the governance process.",
                            "tier": "average",
                            "rationale": (
                                "Extending timelines is sometimes necessary, but doing it without addressing "
                                "the root cause (Priya's specific concerns) means the delay could repeat. "
                                "Also, longer POCs increase deal risk — momentum matters in enterprise sales. "
                                "Address the blocker, don't just add time."
                            ),
                        },
                    ],
                },
                {
                    "id": "poc_3",
                    "prompt": "Midway through the POC, your match rate on their data is 72% — decent but below the 80% target you agreed on. What do you do?",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Be transparent: share the 72% result with context — explain what's driving the gap (data quality issues in their CMS feed), show the path to 80%+ with data hygiene improvements, and reframe by showing the revenue impact even at 72%.",
                            "tier": "excellent",
                            "rationale": (
                                "Transparency with context is how trusted advisors handle bad news. By "
                                "diagnosing the gap (their data quality, not your product), showing a fix "
                                "path, AND proving value at current performance, you demonstrate honesty, "
                                "technical depth, and business acumen simultaneously. Buyers respect sellers "
                                "who give them the full picture."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Focus on the metrics where you exceeded targets and downplay the match rate miss.",
                            "tier": "poor",
                            "rationale": (
                                "Cherry-picking results is a trust destroyer. If Dana or Priya catch you "
                                "minimizing a miss (and they will), your credibility is gone. In enterprise "
                                "sales, the deal you win through transparency lasts; the deal you win through "
                                "spin churns."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Ask for more time to optimize the match rate before sharing results.",
                            "tier": "average",
                            "rationale": (
                                "Optimizing is fine, but hiding interim results creates suspicion. Priya's "
                                "team will notice the delay and wonder what's wrong. Better to share the "
                                "current state transparently while continuing to optimize — stakeholders "
                                "appreciate being kept in the loop."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Present the 72% result alongside industry benchmarks showing it's above average for first-run integrations.",
                            "tier": "good",
                            "rationale": (
                                "Benchmarking is a solid reframing technique — it provides context that makes "
                                "72% feel less like a miss. The gap vs. 'excellent' is that you haven't "
                                "diagnosed the root cause or shown the path to 80%, which leaves the problem "
                                "unsolved in the stakeholders' minds."
                            ),
                        },
                    ],
                },
            ],
        },
        # ------------------------------------------------------------------
        # STAGE 4 — Negotiation
        # ------------------------------------------------------------------
        "negotiation": {
            "title": "Negotiation",
            "context": (
                "The POC was successful — match rates reached 81% after data hygiene improvements, "
                "and the projected CPM lift is 25%. Dana is pushing to move forward. Marcus wants "
                "a detailed cost-benefit analysis. Your list price is $450K/year; Meridian's budget "
                "is tight after the Snowflake investment."
            ),
            "decisions": [
                {
                    "id": "neg_1",
                    "prompt": "Marcus asks for a 40% discount because 'that's what we got from our last SaaS vendor.' How do you respond?",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Acknowledge the budget constraint, then reframe: 'Rather than discount, let me show you the ROI model — at 25% CPM lift on your $80M streaming inventory, the platform pays for itself in 90 days. Let's structure the deal around value delivered.'",
                            "tier": "excellent",
                            "rationale": (
                                "Anchoring to value instead of cost is the hallmark of elite negotiators. By "
                                "tying the price to a measurable outcome (CPM lift on a known inventory "
                                "number), you shift Marcus from 'how much does this cost?' to 'what's my "
                                "return?' — the conversation CFOs actually want to have. This also protects "
                                "your pricing integrity."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Offer a 20% discount to meet him halfway and close the deal faster.",
                            "tier": "average",
                            "rationale": (
                                "Meeting halfway feels fair but sets a dangerous precedent. Marcus opened at "
                                "40% knowing you'd counter — by moving to 20% without tying it to value, you "
                                "signal that your pricing is flexible and invites further negotiation. You've "
                                "also trained him to ask for discounts on renewal."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Hold firm on the $450K price with no negotiation — the POC results speak for themselves.",
                            "tier": "average",
                            "rationale": (
                                "Holding firm shows confidence in your value, but 'no negotiation' is tone-deaf "
                                "in enterprise sales. Every CFO expects some give-and-take. The art is giving "
                                "on terms (payment schedule, contract length, scope) while protecting price — "
                                "not refusing to engage."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Propose a phased approach: start with a smaller scope at $300K and expand to full platform at $450K in year two, contingent on hitting CPM targets.",
                            "tier": "good",
                            "rationale": (
                                "Phased deals reduce risk for the buyer and maintain your per-unit pricing. "
                                "Tying expansion to CPM targets shows confidence in your product and gives "
                                "Marcus a 'prove it' structure he can defend to the board. The gap vs. "
                                "'excellent' is that you've still reduced first-year revenue without "
                                "anchoring to the full ROI story."
                            ),
                        },
                    ],
                },
                {
                    "id": "neg_2",
                    "prompt": "Greg Lawson (VP Linear Ad Sales) surfaces late in the process and tells Marcus: 'This will cannibalize our linear ad business.' How do you handle it?",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Request a meeting with Greg directly. Present data showing that unified measurement actually increases total ad spend (not cannibalize) by proving incremental reach. Offer to co-build a 'total audience' pitch with his team for the next upfront.",
                            "tier": "excellent",
                            "rationale": (
                                "Engaging the blocker head-on with data AND giving him something (a co-built "
                                "pitch that helps his team too) turns a blocker into an ally. The 'incremental "
                                "reach' reframe addresses his real fear: that streaming will steal his budget. "
                                "By showing that unified data grows the pie, you align his interests with "
                                "the deal. This is advanced stakeholder management."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Ask Dana to handle Greg internally — it's an internal politics issue, not a product issue.",
                            "tier": "poor",
                            "rationale": (
                                "Delegating blocker management to your champion is lazy and risky. Dana may "
                                "not have the political capital to overrule Greg, and putting her in that "
                                "position strains the relationship. The seller's job is to arm the champion "
                                "with tools, not dump problems on them."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Escalate to Marcus with ROI data showing the deal's value far exceeds any linear cannibalization risk.",
                            "tier": "good",
                            "rationale": (
                                "Going to the CFO with ROI data is a reasonable escalation path — Marcus has "
                                "the authority to override Greg. But it's a win-lose approach that leaves Greg "
                                "as an active opponent. He might comply in the short term but sabotage adoption "
                                "post-sale. Winning the deal AND winning Greg is the better play."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Modify your proposal to exclude linear TV data from the platform, so Greg's territory isn't affected.",
                            "tier": "average",
                            "rationale": (
                                "Accommodating Greg's concern shows flexibility, but it guts the product's "
                                "core value proposition — cross-platform measurement REQUIRES linear + digital "
                                "data. This is a classic trap: solving a political problem by crippling your "
                                "product's effectiveness. Better to change the narrative than change the product."
                            ),
                        },
                    ],
                },
                {
                    "id": "neg_3",
                    "prompt": "Marcus asks: 'Can you guarantee the 25% CPM lift you projected in the POC?'",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Don't guarantee the exact number, but propose a performance-based structure: a base platform fee plus a success bonus tied to CPM improvement thresholds, with a clawback if minimum lift isn't achieved within 6 months.",
                            "tier": "excellent",
                            "rationale": (
                                "Performance-based pricing is the most sophisticated response because it "
                                "demonstrates confidence in your product while sharing risk — exactly what a "
                                "CFO wants to hear. The clawback provision gives Marcus downside protection, "
                                "and the success bonus aligns your incentives with Meridian's outcomes. This "
                                "is how deals with tight-budget buyers get un-stuck."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Say yes — guarantee the 25% lift to close the deal.",
                            "tier": "poor",
                            "rationale": (
                                "Guaranteeing a specific outcome you can't fully control (CPM lift depends on "
                                "Meridian's sales execution, market conditions, advertiser mix) is reckless. "
                                "If you miss, you'll face a clawback, a churned customer, and reputational "
                                "damage. Savvy CFOs also distrust vendors who guarantee too readily — it "
                                "signals desperation."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Explain that CPM lift depends on multiple factors beyond your platform and share what similar customers have achieved (range: 18-35%).",
                            "tier": "good",
                            "rationale": (
                                "Providing a range with customer proof points is honest and defensible. "
                                "The gap vs. 'excellent' is that it doesn't offer a commercial mechanism "
                                "to align incentives — Marcus still bears 100% of the risk. Adding a "
                                "performance component would make this answer significantly stronger."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Redirect: 'The better question is what happens if you DON'T do this — you'll lose another upfront cycle worth $15M in potential revenue.'",
                            "tier": "average",
                            "rationale": (
                                "Fear-of-inaction is a legitimate negotiation lever (MEDDPICC 'Compelling "
                                "Event'), but using it to dodge a direct question about guarantees feels "
                                "evasive. Marcus asked a specific question — answer it first, then add "
                                "the cost-of-inaction context as reinforcement."
                            ),
                        },
                    ],
                },
            ],
        },
        # ------------------------------------------------------------------
        # STAGE 5 — Close
        # ------------------------------------------------------------------
        "close": {
            "title": "Close",
            "context": (
                "You've reached verbal agreement on a $420K/year deal with a performance bonus "
                "structure. Legal is reviewing the contract. Dana is your champion, Marcus is "
                "supportive, and Greg is neutral (not blocking). But Meridian's legal team is "
                "pushing back on data processing terms, and a competitor (DataBridge) has "
                "submitted a last-minute counter-proposal at $350K."
            ),
            "decisions": [
                {
                    "id": "close_1",
                    "prompt": "Meridian's legal team sends a 40-page redline of your MSA with major changes to data processing, liability caps, and SLA terms. How do you respond?",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Organize a joint call with your legal team and Meridian's legal team. Triage the redlines into 3 buckets: 'accept,' 'negotiate,' 'can't accept.' Resolve the easy ones on the call and create a shared tracker for the rest with deadlines.",
                            "tier": "excellent",
                            "rationale": (
                                "Legal delays kill more enterprise deals than competitors do. The best closers "
                                "treat legal as a workstream to manage, not a black box to wait on. "
                                "Bucket-triaging on a live call collapses weeks of email ping-pong into hours, "
                                "and a shared tracker creates mutual accountability. This approach shows "
                                "Meridian you're a partner, not just a vendor."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Send the redlines to your legal team and wait for their response before re-engaging.",
                            "tier": "poor",
                            "rationale": (
                                "Passive legal management is a deal killer. Each round of redlines over email "
                                "takes 3-5 business days. With a competitor lurking, time is your enemy. "
                                "Meanwhile, the champion's enthusiasm cools and the CFO starts second-guessing. "
                                "You need to actively drive the legal process, not wait for it."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Escalate to Dana: 'We need to fast-track legal or we'll miss your Q1 implementation window.'",
                            "tier": "average",
                            "rationale": (
                                "Creating urgency through the champion is a valid tactic, but it puts the "
                                "burden on Dana to push her own legal team — which may not be her "
                                "strongest lever. A direct legal-to-legal engagement (option A) is more "
                                "efficient and doesn't burn champion capital on an admin task."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Accept most of the legal redlines to speed up the process — you can renegotiate at renewal.",
                            "tier": "average",
                            "rationale": (
                                "Speed matters, but accepting unfavorable terms creates long-term risk. "
                                "Liability caps and data processing terms affect your entire business, not "
                                "just this deal. And 'renegotiate at renewal' is wishful thinking — terms "
                                "rarely improve after signing. Negotiate now, but do it efficiently."
                            ),
                        },
                    ],
                },
                {
                    "id": "close_2",
                    "prompt": "Dana calls you: 'DataBridge just submitted a proposal at $350K — Marcus is asking me to explain why we should pay $70K more for you.' How do you help Dana?",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Build Dana a one-page 'Why Us' battle card: side-by-side comparison on the 3 criteria that matter most to Meridian (match rate, Snowflake integration, time-to-value), plus the POC results that DataBridge can't replicate. Coach Dana on how to present it to Marcus.",
                            "tier": "excellent",
                            "rationale": (
                                "Arming your champion with a concrete, shareable asset is the most effective "
                                "way to fight a late-stage competitor. The battle card does three things: "
                                "(1) anchors the comparison to criteria where you win, (2) leverages POC "
                                "results that DataBridge can't match, (3) makes Dana look prepared and "
                                "strategic in front of Marcus. Champions who feel supported close deals."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Drop your price to $360K to neutralize the competitor.",
                            "tier": "poor",
                            "rationale": (
                                "Racing to the bottom on price signals that your product isn't differentiated. "
                                "If you match DataBridge's price, you've validated their bid AND reduced your "
                                "revenue. Marcus will respect a vendor who defends their value more than one "
                                "who caves. Price cuts also train buyers to shop you against competitors every "
                                "renewal cycle."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Ask to present directly to Marcus alongside Dana, walking through the POC results and total cost of ownership.",
                            "tier": "good",
                            "rationale": (
                                "Presenting directly to the economic buyer is a strong move — it shows "
                                "confidence and gives you a chance to shape the narrative. The gap vs. "
                                "'excellent' is that you haven't armed Dana with a standalone tool she can "
                                "use when you're not in the room. Executive conversations happen without "
                                "vendors present — your champion needs ammo for those moments."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Highlight the risk of switching: 'DataBridge hasn't done a POC — they're selling a promise. We've already proven results with your data.'",
                            "tier": "good",
                            "rationale": (
                                "The 'proven vs. promise' contrast is a powerful closing argument — it "
                                "leverages your POC investment and raises the competitor's risk profile. "
                                "It's a strong verbal argument but not as actionable as giving Dana a battle "
                                "card she can share with Marcus and the broader buying committee."
                            ),
                        },
                    ],
                },
                {
                    "id": "close_3",
                    "prompt": "It's the final week of the quarter. Everything is aligned but Marcus asks for one more thing: 'I need a 3-year commitment at a fixed rate to get board approval.' Your company typically does 1-year contracts. What do you propose?",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Offer a 3-year contract with a fixed rate for year 1, a modest annual escalator (3-5%) for years 2-3, and a 90-day opt-out clause after year 1 contingent on hitting agreed performance benchmarks.",
                            "tier": "excellent",
                            "rationale": (
                                "This structure gives Marcus everything he needs for board approval (3-year "
                                "commitment, predictable pricing) while protecting your business (annual "
                                "escalator, performance-based exit clause). The opt-out clause signals "
                                "confidence — you're betting that once Meridian sees results, they'll never "
                                "exercise it. This is creative deal-making that creates win-win outcomes."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Agree to the 3-year fixed rate — locking in $420K/year for 3 years is a great outcome.",
                            "tier": "average",
                            "rationale": (
                                "A 3-year lock at today's rate sounds good, but you're leaving money on the "
                                "table. Your costs will increase over 3 years (infrastructure, support, "
                                "engineering), and flat pricing erodes margins. More importantly, you've given "
                                "Marcus exactly what he asked for without getting anything in return — always "
                                "trade value for value in negotiation."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Decline the 3-year ask and insist on your standard 1-year contract.",
                            "tier": "poor",
                            "rationale": (
                                "Rigidly adhering to standard terms when the economic buyer needs flexibility "
                                "for board approval is a deal-losing move. If a 3-year commitment is what "
                                "unlocks the deal, find a way to structure it — just protect yourself with "
                                "escalators and performance clauses. Saying 'no' here pushes Marcus toward "
                                "DataBridge, who will happily offer 3 years."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Offer a 2-year contract as a compromise with an option to extend to 3 years at a locked rate.",
                            "tier": "good",
                            "rationale": (
                                "Splitting the difference shows willingness to negotiate, and the extension "
                                "option gives Marcus a path to the 3-year structure he needs. The gap vs. "
                                "'excellent' is that it may not fully satisfy Marcus's board requirement for "
                                "a 3-year commitment, potentially creating another round of negotiation."
                            ),
                        },
                    ],
                },
            ],
        },
    },
}

# ---------------------------------------------------------------------------
# SCENARIO 2 — AI Platform to Sports Organization
# Modeled after selling a computer-vision / analytics platform to a
# major professional sports league or franchise.
# ---------------------------------------------------------------------------
SCENARIO_AI_SPORTS = {
    "id": "ai_sports",
    "title": "AI Platform → Sports Organization",
    "subtitle": "Sell a computer-vision analytics platform to a pro sports franchise modernizing fan engagement and player performance.",
    "company": {
        "name": "Pinnacle Sports Group",
        "industry": "Professional Sports & Entertainment",
        "employees": 1200,
        "revenue": "$800M",
        "hq": "Chicago, IL",
        "description": (
            "Pinnacle owns a major professional basketball franchise and operates 3 sports "
            "venues. They're investing heavily in 'smart arena' technology to improve fan "
            "experience, optimize concession/retail revenue, and provide coaching staff with "
            "advanced player-tracking analytics. Their current analytics are fragmented — "
            "separate systems for ticketing, in-venue cameras, broadcast data, and player "
            "wearables — with no unified AI layer."
        ),
        "tech_stack": [
            "Ticketmaster / SeatGeek integration",
            "Hawk-Eye player tracking (limited)",
            "AWS infrastructure",
            "Tableau for business analytics",
            "Custom mobile app (React Native)",
        ],
        "fiscal_year_end": "June",
        "budget_cycle": "Q1 (July-Sep) planning for next FY",
    },
    "stakeholders": {
        "champion": {
            "name": "Jordan McKee",
            "title": "Chief Innovation Officer",
            "priorities": [
                "Unify fan data across all touchpoints (app, venue, broadcast)",
                "Launch 2-3 visible AI features before next season",
            ],
            "style": "Visionary, wants to be first-mover, susceptible to shiny-object syndrome",
        },
        "economic_buyer": {
            "name": "Carolyn Reeves",
            "title": "President, Business Operations",
            "priorities": [
                "Increase per-fan revenue by 20%",
                "Reduce operational costs in venue management",
            ],
            "style": "Pragmatic operator, needs clear ROI, skeptical of 'innovation for innovation's sake'",
        },
        "technical_evaluator": {
            "name": "Raj Mehta",
            "title": "VP, Technology",
            "priorities": [
                "Ensure platform integrates with existing AWS/Tableau stack",
                "Avoid vendor lock-in",
            ],
            "style": "Careful, prefers open standards, will ask about APIs and data portability",
        },
        "blocker": {
            "name": "Coach Tom Briggs",
            "title": "Head Coach",
            "priorities": [
                "Doesn't want technology distracting players or coaching staff",
                "Protective of player data and competitive advantage",
            ],
            "style": "Old school, trusts gut instinct, views tech vendors with suspicion",
        },
    },
    "stages": {
        "discovery": {
            "title": "Discovery",
            "context": (
                "Jordan McKee (CIO) reached out after seeing your platform at CES. He wants a "
                "'smart arena' solution by next season (8 months away). You have a 45-minute "
                "discovery call with Jordan and Raj Mehta (VP Tech)."
            ),
            "decisions": [
                {
                    "id": "disc_1",
                    "prompt": "Jordan is excited about 15 different AI use cases he saw at CES. How do you focus the conversation?",
                    "dimension": "Qualification Accuracy",
                    "options": [
                        {
                            "id": "a",
                            "text": "Ask: 'Of those 15 ideas, which 2-3 would Carolyn (President) fund tomorrow if you could prove ROI in 90 days?'",
                            "tier": "excellent",
                            "rationale": (
                                "This question does three things simultaneously: (1) forces prioritization, "
                                "(2) introduces the economic buyer's perspective into Jordan's visionary "
                                "thinking, and (3) establishes an ROI timeframe. Visionary champions need "
                                "guardrails — the best sellers provide them without killing enthusiasm."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Match his energy — discuss all 15 use cases and show how your platform can handle each one.",
                            "tier": "poor",
                            "rationale": (
                                "Feeding a visionary's shiny-object syndrome guarantees scope creep, budget "
                                "bloat, and an overwhelmed implementation. 15 use cases means 15 stakeholders, "
                                "15 integration points, and 15 chances to fail. The deal will stall under its "
                                "own weight. Always narrow before you expand."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Suggest starting with the fan engagement use case since it has the clearest revenue connection.",
                            "tier": "good",
                            "rationale": (
                                "Prescribing a starting point based on revenue potential shows business acumen. "
                                "The gap: you've chosen the use case for him rather than helping him discover "
                                "it through the economic buyer's lens. Champions who feel told (not guided) "
                                "push back."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Ask Raj which use cases are technically feasible within 8 months given their current infrastructure.",
                            "tier": "good",
                            "rationale": (
                                "Grounding the conversation in technical feasibility is smart and earns Raj's "
                                "trust. However, it prioritizes implementation ease over business impact — "
                                "the economic buyer funds outcomes, not easy projects. Best to combine "
                                "feasibility with ROI."
                            ),
                        },
                    ],
                },
                {
                    "id": "disc_2",
                    "prompt": "Raj asks about data portability: 'We don't want to be locked into another vendor's ecosystem. How does your platform handle data export?'",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Walk through your open API architecture: all data stays in their AWS environment, your platform processes in-place, and every model output is exportable via standard formats (Parquet, JSON). Show the API documentation.",
                            "tier": "excellent",
                            "rationale": (
                                "Answering a data-portability question with specific formats, architecture "
                                "details, and live documentation is exactly what a VP of Tech needs. By "
                                "emphasizing that data stays in THEIR AWS environment, you neutralize the "
                                "lock-in fear at its root. Technical evaluators trust vendors who speak their "
                                "language."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Say: 'We're fully committed to open standards — I can get you a detailed architecture doc after this call.'",
                            "tier": "average",
                            "rationale": (
                                "The right message but wrong timing. Raj asked because he needs this answered "
                                "NOW to decide if this deal moves forward. Deferring to a document creates "
                                "uncertainty and slows momentum. If you have the technical knowledge, share "
                                "it in real-time."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Reframe: 'Lock-in is a concern when the vendor owns your data — we don't. Here's how our architecture differs from competitors who do.'",
                            "tier": "good",
                            "rationale": (
                                "Competitive differentiation on architecture is compelling. The gap vs. "
                                "'excellent' is that the reframe is slightly evasive — Raj asked specifically "
                                "about export capabilities, not philosophy. Answer the specific question "
                                "first, then add the competitive context."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Assure him: 'Our customers never leave, so lock-in hasn't been an issue in practice.'",
                            "tier": "poor",
                            "rationale": (
                                "This dismisses a legitimate technical concern with a flippant sales line. "
                                "Engineers hear this as: 'We make it hard to leave and we're proud of it.' "
                                "If Raj perceives arrogance about lock-in, he will become an active blocker."
                            ),
                        },
                    ],
                },
                {
                    "id": "disc_3",
                    "prompt": "Jordan mentions Coach Briggs is resistant to any new technology. How do you plan to address this?",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Ask Jordan: 'What does Coach Briggs care about most? If we can show how the platform gives HIM a competitive edge — not more work — would he be open to a 15-minute conversation?'",
                            "tier": "excellent",
                            "rationale": (
                                "Reframing the technology through the blocker's priorities is advanced "
                                "stakeholder management. Coaches care about winning, not AI features. By "
                                "asking Jordan to help you understand Briggs's world, you're building a "
                                "bridge through the champion — and a 15-minute ask is non-threatening. "
                                "Meet blockers on their turf, in their language."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Suggest working around Coach Briggs — focus on the business/fan use cases and keep the coaching staff out of scope.",
                            "tier": "average",
                            "rationale": (
                                "Avoiding the blocker is a short-term comfort that creates long-term risk. "
                                "If player analytics is part of the platform's value prop, Briggs will "
                                "eventually be affected — and discovering a tech initiative he wasn't told "
                                "about will make him an even stronger blocker."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Share case studies of other coaches who initially resisted but later became champions of the platform.",
                            "tier": "good",
                            "rationale": (
                                "Peer examples are a solid objection-handling technique for skeptics. The "
                                "gap: you're talking ABOUT coaches generically rather than understanding "
                                "THIS coach's specific concerns. A tailored approach based on Briggs's "
                                "priorities will land better than a generic case study."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Let Carolyn (President) mandate it — if the business case is strong enough, Briggs will have to comply.",
                            "tier": "poor",
                            "rationale": (
                                "Forced adoption by executive mandate creates resentment and guarantees "
                                "sabotage. Head coaches in professional sports have enormous political capital. "
                                "If Briggs publicly complains about the platform, it becomes a PR issue, not "
                                "just a deal issue. You need buy-in, not compliance."
                            ),
                        },
                    ],
                },
            ],
        },
        "demo": {
            "title": "Demo",
            "context": (
                "You have a 90-minute demo at Pinnacle's arena with Jordan (CIO), Raj (VP Tech), "
                "Carolyn (President), and two members of the analytics team. The demo is split: "
                "45 min on fan engagement AI, 45 min on venue operations AI. Coach Briggs is not "
                "present but 'might walk through.'"
            ),
            "decisions": [
                {
                    "id": "demo_1",
                    "prompt": "The arena's Wi-Fi is spotty and your cloud demo is loading slowly. Carolyn looks impatient. What do you do?",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Switch to a pre-loaded local demo you prepared as a backup, narrating: 'This is actually built from data similar to your venue — let me show you what the fan journey looks like on game day.'",
                            "tier": "excellent",
                            "rationale": (
                                "Having a local backup demonstrates preparation and professionalism. In "
                                "enterprise demos, ALWAYS have a Plan B for technical issues — Murphy's Law "
                                "applies double in venue environments. Narrating through the transition "
                                "smoothly shows confidence and keeps the audience engaged."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Wait for the cloud demo to load while making small talk about the arena.",
                            "tier": "poor",
                            "rationale": (
                                "Dead air during a demo with the President in the room is unacceptable. "
                                "Every second of wait time erodes credibility and amplifies the 'this tech "
                                "won't work in our environment' narrative. Carolyn's impatience will become "
                                "skepticism, and you've wasted your demo slot."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Use the Wi-Fi issue as a teaching moment: 'This is exactly why our platform processes data at the edge, not just in the cloud — let me whiteboard the architecture.'",
                            "tier": "good",
                            "rationale": (
                                "Turning a negative into a selling point shows quick thinking and ties to "
                                "a real product capability. The gap: a whiteboard session during a demo slot "
                                "is a downgrade from seeing software in action. Use this as a bridge to your "
                                "backup demo, not as the entire fallback."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Ask Raj's team if there's a hardwired connection you can use instead.",
                            "tier": "average",
                            "rationale": (
                                "Practical problem-solving, but it puts the burden on the prospect to fix your "
                                "demo environment. Even if they find a connection, you've lost 10-15 minutes "
                                "and momentum. A prepared seller has a local backup ready to go."
                            ),
                        },
                    ],
                },
                {
                    "id": "demo_2",
                    "prompt": "Coach Briggs walks through during the venue operations demo. He stops, watches for a minute, and asks: 'Can this thing tell me something about my players that my coaching staff can't?'",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Pause the demo respectfully. Say: 'Coach, this section is about fan ops, but I'd love 10 minutes of your time later to show you something specific — player fatigue patterns that correlate with 4th-quarter performance. Would that be useful?'",
                            "tier": "excellent",
                            "rationale": (
                                "This handles a potentially derailing moment perfectly: (1) acknowledge the "
                                "coach respectfully, (2) don't pivot the entire demo for one person, (3) "
                                "tease a specific, coaching-relevant insight that earns a follow-up meeting. "
                                "The specificity of '4th-quarter fatigue patterns' shows you know his world — "
                                "that's how you convert a skeptic."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Immediately pivot the demo to show player analytics — this is your chance to win over the blocker.",
                            "tier": "average",
                            "rationale": (
                                "The instinct to engage the blocker is right, but hijacking the demo for "
                                "Carolyn and the analytics team to go down a coaching rabbit hole disrespects "
                                "everyone else's time. Carolyn came for fan engagement and venue ops — those "
                                "are the business use cases she'll fund."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Give a brief verbal overview of the player analytics capabilities and offer to send a one-pager.",
                            "tier": "good",
                            "rationale": (
                                "Brief and non-disruptive — a good balance. The gap: a one-pager is passive "
                                "(will Briggs actually read it?). A specific, scheduled follow-up meeting is "
                                "more likely to convert interest into engagement."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Say: 'Coach, we work with several teams who've seen measurable improvements — I'd love to share some results.'",
                            "tier": "good",
                            "rationale": (
                                "Social proof from peer coaches is relevant. The gap: 'measurable "
                                "improvements' is vague. Briggs needs a SPECIFIC insight that speaks to "
                                "HIS competitive advantage — not a generic pitch. Coaches tune out sales "
                                "talk instantly."
                            ),
                        },
                    ],
                },
                {
                    "id": "demo_3",
                    "prompt": "Carolyn asks: 'What does per-fan revenue improvement actually look like in numbers? Walk me through a game day scenario.'",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Pull up a game-day simulation using Pinnacle's actual arena capacity (20,000 seats), current per-fan spend (~$45), and model the AI-driven uplift: personalized concession offers (+$8/fan), dynamic parking pricing (+$3/fan), and merchandise recommendations (+$4/fan) = $15/fan uplift × 41 home games = $12.3M incremental annual revenue.",
                            "tier": "excellent",
                            "rationale": (
                                "Anchoring value to THEIR specific numbers (capacity, per-fan spend, home "
                                "games) makes the ROI impossible to dismiss as theoretical. Carolyn can "
                                "immediately sense-check these numbers against her own data. This is "
                                "consultative selling at its best — you've done the math so she doesn't "
                                "have to, and the specificity builds trust."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Share aggregate results from other sports venues: 'Our customers typically see 15-25% per-fan revenue increase.'",
                            "tier": "good",
                            "rationale": (
                                "Benchmarks are useful but generic. Carolyn wants to know what it means for "
                                "HER venue, not an average. 'Typically see' suggests variance she can't "
                                "predict — specific is always better than typical in enterprise sales."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Explain the AI models that drive personalization — collaborative filtering, real-time behavioral analysis, etc.",
                            "tier": "poor",
                            "rationale": (
                                "Carolyn is the President of Business Operations — she asked for revenue "
                                "numbers, not algorithms. Answering a business question with technical details "
                                "is a persona mismatch. Save the model explanations for Raj; give Carolyn "
                                "the dollars."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Offer to build a custom ROI model for Pinnacle based on their actual data during the POC.",
                            "tier": "average",
                            "rationale": (
                                "Offering a future ROI model is a reasonable next step, but Carolyn asked "
                                "for numbers NOW. If you can't articulate value in the demo, she'll wonder "
                                "whether the value is real. Always have a ready-to-go ROI framework — you "
                                "can refine it later with actual data."
                            ),
                        },
                    ],
                },
            ],
        },
        "poc": {
            "title": "Proof of Concept",
            "context": (
                "Pinnacle has approved a 6-week POC focused on two use cases: (1) AI-driven "
                "concession recommendations via the mobile app, and (2) venue camera analytics "
                "for foot traffic optimization. You have access to 3 home games' worth of data. "
                "Coach Briggs has agreed to a separate 30-minute briefing on player analytics."
            ),
            "decisions": [
                {
                    "id": "poc_1",
                    "prompt": "The POC kicks off, but the mobile app team is overwhelmed with other feature requests and can't prioritize your API integration. Jordan is frustrated. What do you do?",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Offer to embed one of your engineers with the mobile team for 2 weeks to handle the integration, reducing their burden to just code review and deployment.",
                            "tier": "excellent",
                            "rationale": (
                                "Embedded engineering support shows extraordinary commitment and dramatically "
                                "reduces the prospect's implementation cost. It also gives your engineer "
                                "insider knowledge of their stack — invaluable for long-term partnership. "
                                "This is the kind of 'above and beyond' move that separates winners from "
                                "vendors. Just ensure it's scoped (2 weeks, specific deliverable)."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Escalate to Carolyn — she approved the POC and needs to ensure her teams prioritize it.",
                            "tier": "average",
                            "rationale": (
                                "Executive escalation can work but it creates friction. The mobile team is "
                                "already overwhelmed — adding executive pressure without reducing their burden "
                                "breeds resentment. If they're forced to integrate your API at the expense of "
                                "their roadmap, they'll deprioritize quality."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Suggest a workaround: test the recommendations via a standalone web app instead of the native mobile app, to avoid the integration bottleneck.",
                            "tier": "good",
                            "rationale": (
                                "Creative workarounds show flexibility and keep momentum. The risk: a "
                                "standalone web app doesn't prove the in-app experience that Carolyn "
                                "envisioned, so POC results may feel incomplete. It's a good interim step "
                                "but should lead to native integration, not replace it."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Wait for the mobile team to free up — there's no point rushing a bad integration.",
                            "tier": "poor",
                            "rationale": (
                                "Waiting is the enemy of enterprise deals. Every week without POC progress "
                                "increases the chance of losing executive attention. With only 3 home games "
                                "in the POC window, you can't afford to waste game-day data collection "
                                "opportunities. Solve the problem, don't wait for it to solve itself."
                            ),
                        },
                    ],
                },
                {
                    "id": "poc_2",
                    "prompt": "After the first game-day test, the concession recommendation engine shows a 12% click-through rate on offers but only a 3% conversion to purchase. Jordan expected higher. How do you frame the results?",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Present the full picture: '12% CTR is strong — it means the personalization is working. The 3% conversion gap is likely a UX/timing issue (fans are in their seats when they get the offer, not near concessions). Let's test push-notification timing before the next game: send offers during timeouts when fans are more likely to walk.'",
                            "tier": "excellent",
                            "rationale": (
                                "This response demonstrates three critical skills: (1) validating what's "
                                "working (CTR proves the AI is relevant), (2) diagnosing the gap with a "
                                "specific hypothesis (timing, not targeting), and (3) proposing a concrete "
                                "optimization for the next test. This is how trusted advisors handle mixed "
                                "results — with transparency, diagnosis, and a plan."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Focus on the 12% CTR: 'That's 3x the industry average for in-venue mobile offers — the AI is clearly outperforming.'",
                            "tier": "good",
                            "rationale": (
                                "Benchmarking against industry averages is a legitimate reframe and it "
                                "positions the result positively. The gap: it doesn't address the conversion "
                                "issue, which is what Jordan is actually worried about. Celebrate wins, but "
                                "don't dodge the miss."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Explain that conversion rates always improve with more data: 'Give us 2 more games and the model will self-optimize.'",
                            "tier": "average",
                            "rationale": (
                                "'More data' is often true in ML but sounds like a stall to a non-technical "
                                "stakeholder. Jordan needs to show Carolyn results, not promises. A specific "
                                "optimization plan (e.g., timing changes) is more credible than 'the model "
                                "will get better on its own.'"
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Blame the mobile app's user experience — if the purchase flow were smoother, conversion would be higher.",
                            "tier": "poor",
                            "rationale": (
                                "Blaming the prospect's app is a relationship killer. Even if it's partially "
                                "true, it sounds defensive and shifts accountability. The best response "
                                "diagnoses the issue collaboratively (it's a timing/UX problem WE can solve "
                                "together), not finger-points (it's YOUR app's fault)."
                            ),
                        },
                    ],
                },
                {
                    "id": "poc_3",
                    "prompt": "Coach Briggs attends his 30-minute briefing. After seeing fatigue-pattern data, he says: 'This is interesting but I don't want my players knowing Big Brother is watching. How do you handle player privacy?'",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Take the concern seriously: explain that data is aggregated (no individual surveillance), accessible only to coaching staff (not management or media), and compliant with the CBA's data usage provisions. Then ask: 'What level of transparency with players would you be comfortable with?'",
                            "tier": "excellent",
                            "rationale": (
                                "Addressing privacy with specific safeguards (aggregation, access controls, "
                                "CBA compliance) and then asking the coach to define his comfort level is "
                                "masterful. You've shown you understand the political sensitivity (player-"
                                "coach trust is sacred in sports) and given Briggs a sense of control over "
                                "implementation. This is how you convert a skeptic."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Minimize the concern: 'Every team in the league uses wearable data — players are already being tracked.'",
                            "tier": "poor",
                            "rationale": (
                                "Minimizing a coach's concern about his players is the fastest way to lose "
                                "him permanently. Briggs sees his role as protecting his players — dismissing "
                                "that instinct dismisses HIM. The 'everyone does it' argument also doesn't "
                                "address HIS specific fear about the perception."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Offer to limit data collection to only what the coaching staff explicitly requests — opt-in, not opt-out.",
                            "tier": "good",
                            "rationale": (
                                "Opt-in gives Briggs control and reduces his fear. The gap: it doesn't "
                                "address the underlying concern about player perception. Even opt-in data "
                                "might make players uncomfortable if they don't understand it. A more "
                                "complete answer addresses both the technical controls AND the communication "
                                "strategy with players."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Suggest that player analytics be a Phase 2 initiative, handled after the fan engagement use cases are live.",
                            "tier": "average",
                            "rationale": (
                                "Deferring is pragmatic but misses the moment. Briggs showed up (a win!) "
                                "and is actively engaging (another win!). Punting player analytics to Phase 2 "
                                "signals that his concerns are too hard to address now, which could harden "
                                "his resistance rather than soften it."
                            ),
                        },
                    ],
                },
            ],
        },
        "negotiation": {
            "title": "Negotiation",
            "context": (
                "POC results are in: 22% increase in concession revenue on game days using AI "
                "recommendations (after timing optimization), and 15% reduction in venue "
                "operations costs from foot traffic analytics. Coach Briggs is cautiously "
                "supportive. Your proposal is $600K/year for the full platform. Carolyn's budget "
                "is $500K."
            ),
            "decisions": [
                {
                    "id": "neg_1",
                    "prompt": "Carolyn says: 'Your POC was great, but $600K is above our budget. We can do $500K and not a dollar more.'",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Propose a value-based compromise: 'At 22% concession uplift across 41 home games, the platform generates roughly $5M in incremental revenue. At $550K, your ROI is 9x. Let's split the difference but add a revenue-share kicker above a certain threshold — you only pay more when you earn more.'",
                            "tier": "excellent",
                            "rationale": (
                                "This response wins on three fronts: (1) reframes the conversation from cost "
                                "to ROI using their own POC data, (2) proposes a specific number ($550K) that "
                                "shows willingness to negotiate, and (3) adds a revenue-share mechanism that "
                                "aligns incentives. Carolyn can justify $550K to her board because the ROI "
                                "math is irrefutable."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Accept $500K to close the deal quickly.",
                            "tier": "average",
                            "rationale": (
                                "Accepting without negotiation leaves value on the table and trains the "
                                "buyer to hardball on renewal. If you had room to drop $100K instantly, "
                                "Carolyn wonders what else she could have gotten. Always trade — never just "
                                "concede."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Offer to reduce scope: remove player analytics from the initial contract to bring the price to $500K, with an add-on option later.",
                            "tier": "good",
                            "rationale": (
                                "Scope reduction to hit a budget is a legitimate negotiation tactic. The "
                                "risk: removing player analytics kills the momentum you built with Coach "
                                "Briggs and reduces the platform's stickiness. Better to find a commercial "
                                "structure that keeps full scope at a workable price."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Hold firm at $600K and explain that the POC results justify the investment.",
                            "tier": "poor",
                            "rationale": (
                                "Refusing to negotiate when the economic buyer has clearly stated a budget "
                                "ceiling is tone-deaf. Even if $600K is fair, Carolyn has organizational "
                                "constraints. The best negotiators find creative structures — they don't "
                                "just repeat the price and hope the buyer blinks."
                            ),
                        },
                    ],
                },
                {
                    "id": "neg_2",
                    "prompt": "Jordan wants a 'most favored nation' clause — if you offer any sports team a lower price, Pinnacle automatically gets the same rate. How do you handle this?",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Counter with a 'most favored innovation' clause instead: Pinnacle gets first access to new features and beta programs, priority on the product roadmap, and a seat on your customer advisory board — but not pricing parity, which limits your ability to grow with smaller teams.",
                            "tier": "excellent",
                            "rationale": (
                                "Reframing MFN from price to innovation gives Jordan what he actually wants "
                                "(first-mover advantage, prestige, influence) without the commercial constraint "
                                "that limits your business. Innovation access is often MORE valuable to a CIO "
                                "than price parity — and it costs you less. This is creative negotiation at "
                                "its best."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Agree to the MFN clause — it shows confidence in your pricing.",
                            "tier": "poor",
                            "rationale": (
                                "MFN clauses are poison pills for growing companies. They constrain your "
                                "ability to offer promotional pricing, volume discounts, or market-entry "
                                "pricing to new customers. One aggressive deal with another team could "
                                "retroactively reduce Pinnacle's rate — and your revenue with it."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Offer a limited MFN: price protection against teams in the same league only, with a minimum deal-size threshold.",
                            "tier": "good",
                            "rationale": (
                                "A scoped MFN is a reasonable compromise — it addresses Jordan's competitive "
                                "concern (rivals getting a better deal) without globally constraining your "
                                "pricing. The gap: even a limited MFN creates operational complexity and "
                                "audit requirements. The 'most favored innovation' reframe avoids this entirely."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Decline and explain that pricing is confidential across all customers.",
                            "tier": "average",
                            "rationale": (
                                "Citing confidentiality is legally correct but commercially unhelpful. It "
                                "doesn't give Jordan anything and leaves the request unresolved. In "
                                "enterprise negotiation, 'no' should always come with an alternative."
                            ),
                        },
                    ],
                },
                {
                    "id": "neg_3",
                    "prompt": "Carolyn's legal team wants to include a 'data destruction' clause — if the contract ends, you must delete ALL of Pinnacle's data within 30 days and provide certified proof. Your platform uses anonymized data for model training. What do you do?",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Accept the data destruction clause for all identifiable data. For anonymized/aggregated data used in model training, propose a carve-out: anonymized insights that can't be traced back to Pinnacle remain in the model, but all raw and identifiable data is destroyed per their timeline. Have your privacy counsel draft the language.",
                            "tier": "excellent",
                            "rationale": (
                                "This balances the prospect's legitimate data-protection concern with your "
                                "business need to retain model training value. The carve-out for anonymized "
                                "data is industry-standard and defensible. Involving privacy counsel shows "
                                "you take this seriously. The key is proactive transparency — explain WHY "
                                "the carve-out matters (better models = better service for all customers)."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Accept the full data destruction clause as-is — it's a deal-breaker for them and you can rebuild models without Pinnacle's data.",
                            "tier": "good",
                            "rationale": (
                                "Accepting to close the deal is pragmatic and shows good faith. The cost: "
                                "losing model training data reduces the quality of your product over time, "
                                "and if every customer demands full destruction, you can't improve your AI. "
                                "It's a workable concession but not optimal."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Push back: 'Our terms allow us to retain anonymized data — it's how we continuously improve the platform for all customers, including you.'",
                            "tier": "average",
                            "rationale": (
                                "Pushing back without offering a compromise puts you in an adversarial "
                                "position with their legal team. Even if your argument is valid, telling "
                                "a prospect their data helps other customers isn't compelling. They want to "
                                "know how their data is protected, not how it benefits your other clients."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Ask to table the data clause until after commercial terms are agreed.",
                            "tier": "poor",
                            "rationale": (
                                "Data governance is often a gating issue for legal review. Tabling it delays "
                                "the deal and signals avoidance. Carolyn's legal team will view this as a "
                                "red flag — if you won't address data destruction, what are you hiding?"
                            ),
                        },
                    ],
                },
            ],
        },
        "close": {
            "title": "Close",
            "context": (
                "Commercial terms are agreed: $550K/year with a revenue-share kicker, 2-year "
                "initial term, 'most favored innovation' program, data destruction with an "
                "anonymized carve-out. Final signatures are needed from Carolyn (business) and "
                "the General Counsel. The league's pre-season technology freeze starts in 6 weeks."
            ),
            "decisions": [
                {
                    "id": "close_1",
                    "prompt": "Carolyn says: 'I'm ready to sign, but our General Counsel wants a reference call with another sports client before he'll approve. Your only comparable reference is a rival team in the same league. How do you handle this?'",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Offer a reference call with a non-competing sports client (different league, similar venue size) who can speak to data security, integration, and ROI. Also provide the GC with your SOC 2 report, data processing addendum, and a letter from your own legal counsel addressing his specific concerns.",
                            "tier": "excellent",
                            "rationale": (
                                "Navigating the competitor-reference trap with a substitute reference (same "
                                "industry, different league) protects your existing client relationship while "
                                "giving the GC what he needs. Adding documentation (SOC 2, DPA, legal letter) "
                                "addresses the GC's REAL concern — risk mitigation — which a reference call "
                                "alone might not fully satisfy."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Provide the rival team reference — the GC needs to talk to someone in the same league to feel confident.",
                            "tier": "poor",
                            "rationale": (
                                "Connecting two rival teams in the same league is a career-ending mistake. "
                                "Your existing client will be furious that you shared their vendor "
                                "relationship without consent, and Pinnacle's GC may use the conversation "
                                "to extract competitive intelligence. Never reference rival teams without "
                                "explicit permission — which you're unlikely to get."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Ask if the GC would accept a written case study (anonymized) instead of a live reference call.",
                            "tier": "average",
                            "rationale": (
                                "Anonymized case studies are useful but rarely satisfy a GC's due diligence "
                                "requirement. GCs want to ask questions about contract terms, incident "
                                "response, and data handling — things a case study doesn't cover. This may "
                                "delay the deal as the GC pushes for a live conversation."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Connect the GC with a sports venue client (non-team) who uses your platform for event management.",
                            "tier": "good",
                            "rationale": (
                                "A venue client is adjacent enough to be relevant. The gap vs. 'excellent': "
                                "a venue client may not address the GC's concerns about team-specific data "
                                "(player analytics, fan PII) which are the core risk factors for a "
                                "professional franchise."
                            ),
                        },
                    ],
                },
                {
                    "id": "close_2",
                    "prompt": "With 4 weeks until the technology freeze, the contract is stuck in a legal review loop. Each side's lawyers keep adding redlines. What's your move?",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Propose a 'contract sprint': schedule a 2-hour joint session with both legal teams (plus Carolyn and Jordan) to resolve all open redlines in real-time. Set the agenda in advance with the 5 open items listed, and frame it as: 'We both want to launch before the tech freeze — let's clear the path in one session.'",
                            "tier": "excellent",
                            "rationale": (
                                "A contract sprint compresses weeks of email into hours of real-time "
                                "collaboration. Including commercial stakeholders (Carolyn, Jordan) alongside "
                                "legal prevents lawyers from negotiating in a vacuum — business context "
                                "resolves many legal impasses. The tech-freeze deadline creates natural "
                                "urgency that both sides share."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Concede on the remaining legal points to get the deal signed before the freeze.",
                            "tier": "average",
                            "rationale": (
                                "Speed matters, but conceding on legal terms you haven't fully evaluated "
                                "creates long-term risk. Liability caps, indemnification, and IP clauses have "
                                "real consequences. The urgency is real, but so are the terms you're agreeing "
                                "to for 2 years."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Ask Jordan to push Carolyn to override the legal team and sign.",
                            "tier": "poor",
                            "rationale": (
                                "Asking commercial leaders to override legal is a high-risk move that can "
                                "backfire spectacularly. GCs have valid concerns, and being overruled by "
                                "the business side creates resentment. The GC may flag the deal to the "
                                "board as a governance failure, which is worse than a delay."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Suggest signing a Letter of Intent (LOI) now with a commitment to finalize the full contract within 60 days, allowing implementation to start before the freeze.",
                            "tier": "good",
                            "rationale": (
                                "An LOI preserves momentum and allows implementation to start — a creative "
                                "solution. The risk: LOIs are typically non-binding, so you're starting work "
                                "without a signed contract. If the final contract falls apart, you've invested "
                                "resources with no deal. It's a reasonable backup but less clean than "
                                "resolving the legal issues directly."
                            ),
                        },
                    ],
                },
                {
                    "id": "close_3",
                    "prompt": "The contract is ready to sign. Carolyn calls and says: 'Before I sign, tell me honestly — is there anything about this deal that keeps you up at night? I want to know what could go wrong.'",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Be honest: 'Two things — (1) the mobile app integration depends on your app team's bandwidth, so we need a dedicated liaison from day one, and (2) player analytics adoption will require Coach Briggs's continued buy-in, so I recommend we loop him into the implementation kickoff. Here's how I'd mitigate both risks.'",
                            "tier": "excellent",
                            "rationale": (
                                "Radical honesty at the close is the ultimate trust-builder. By naming real "
                                "risks (not fake ones) AND presenting mitigation plans, you demonstrate three "
                                "things: (1) you understand their org deeply, (2) you're a partner who thinks "
                                "beyond the sale, (3) you're confident enough in the deal to raise concerns. "
                                "This answer cements a long-term relationship, not just a transaction."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Reassure her: 'Nothing keeps me up at night — we've covered everything in the POC and I'm confident in the outcome.'",
                            "tier": "poor",
                            "rationale": (
                                "When a President asks 'what could go wrong' and you say 'nothing,' you've "
                                "failed a trust test. Every sophisticated buyer knows implementation has risks. "
                                "Claiming otherwise signals either naivety or dishonesty — both disqualifying "
                                "at the executive level."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Mention generic risks: 'Change management is always the hardest part — we'll need strong executive sponsorship from your side.'",
                            "tier": "average",
                            "rationale": (
                                "Mentioning change management is true but generic. Carolyn is asking for "
                                "YOUR specific assessment of THIS deal's risks — not a consulting platitude. "
                                "She wants to see that you've thought deeply about Pinnacle's specific "
                                "situation, not that you've read a textbook."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Turn it around: 'What keeps YOU up at night about this deal? Let me address your concerns directly.'",
                            "tier": "good",
                            "rationale": (
                                "Turning the question back shows consultative instinct — and you'll learn "
                                "what Carolyn's real last-minute doubts are. The gap: she asked YOU first, "
                                "and deflecting can feel evasive. Answer her question with substance, then "
                                "ask hers."
                            ),
                        },
                    ],
                },
            ],
        },
    },
}

# ---------------------------------------------------------------------------
# SCENARIO 3 — AdTech Platform to Agency
# Modeled after selling a programmatic advertising / data-management
# platform to a major agency holding company.
# ---------------------------------------------------------------------------
SCENARIO_ADTECH_AGENCY = {
    "id": "adtech_agency",
    "title": "AdTech Platform → Agency Holding Company",
    "subtitle": "Sell a programmatic advertising optimization platform to one of the Big 6 agency holding companies.",
    "company": {
        "name": "Nexus Media Partners",
        "industry": "Advertising / Agency Holding Company",
        "employees": 8000,
        "revenue": "$3.2B",
        "hq": "New York, NY",
        "description": (
            "Nexus is a top-6 agency holding company with 15 agency brands spanning media "
            "buying, creative, data, and commerce. They manage $12B in annual media spend "
            "across 200+ clients. Their programmatic team runs on a patchwork of DSPs, DMPs, "
            "and custom tools. The CEO just announced a '50% Programmatic' initiative — "
            "shifting half of all media spend to programmatic within 2 years. The problem: "
            "their current tech stack can't handle the scale, and they're losing pitches to "
            "competitors with better data and automation capabilities."
        ),
        "tech_stack": [
            "The Trade Desk (primary DSP)",
            "Google DV360 (secondary DSP)",
            "Salesforce DMP (underutilized)",
            "Custom reporting layer (fragile)",
            "Tableau for client reporting",
        ],
        "fiscal_year_end": "March",
        "budget_cycle": "Q4 (Jan-Mar) planning for next FY",
    },
    "stakeholders": {
        "champion": {
            "name": "Alex Hurst",
            "title": "Global Head of Programmatic",
            "priorities": [
                "Win 5 major new-business pitches this year with programmatic-first strategies",
                "Reduce manual campaign optimization time by 60%",
            ],
            "style": "Hands-on, used to vendor pitches, respects specificity over buzzwords",
        },
        "economic_buyer": {
            "name": "Sandra Liu",
            "title": "Global CEO",
            "priorities": [
                "Deliver the '50% Programmatic' initiative on time",
                "Improve agency margins from 8% to 12%",
            ],
            "style": "Big-picture strategist, limited technical knowledge, makes decisions based on strategic alignment and margin impact",
        },
        "technical_evaluator": {
            "name": "Derek Okafor",
            "title": "CTO",
            "priorities": [
                "Reduce tech-stack complexity (fewer vendors, better integrations)",
                "Improve data governance across all agency brands",
            ],
            "style": "Efficiency-focused, allergic to 'another tool' — wants consolidation, not addition",
        },
        "blocker": {
            "name": "Rachel Kim",
            "title": "Head of Client Services",
            "priorities": [
                "Protect client relationships from being disrupted by tech changes",
                "Ensure campaign performance doesn't dip during transition",
            ],
            "style": "Client-protective, skeptical of automation replacing human expertise",
        },
    },
    "stages": {
        "discovery": {
            "title": "Discovery",
            "context": (
                "Alex Hurst (Global Head of Programmatic) invited you to present at Nexus's "
                "quarterly 'Tech Review' — a 30-minute slot where the programmatic team evaluates "
                "potential vendors. Derek Okafor (CTO) will be in the room. This is competitive — "
                "two other vendors are presenting the same day."
            ),
            "decisions": [
                {
                    "id": "disc_1",
                    "prompt": "You have 30 minutes in a competitive bake-off format. How do you use the time?",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Spend the first 10 minutes asking Alex and Derek about their top 3 programmatic pain points, then spend 20 minutes showing ONLY the product capabilities that directly address those 3 issues — nothing else.",
                            "tier": "excellent",
                            "rationale": (
                                "In a bake-off, the vendor who listens wins. Your competitors will likely "
                                "do a 30-minute product walkthrough. By spending a third of the time on "
                                "discovery, you (1) learn exactly what matters, (2) show respect for their "
                                "expertise, and (3) deliver a laser-focused demo that feels like a solution, "
                                "not a feature tour. In competitive situations, relevance beats comprehensiveness."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Do a full product demo covering all major features — they need to see the complete platform to evaluate it fairly.",
                            "tier": "average",
                            "rationale": (
                                "Feature-dump demos are the default in bake-offs, which means your competitors "
                                "are probably doing the same thing. When everyone looks the same, buyers "
                                "default to price. A full walkthrough also risks spending time on features "
                                "they don't care about while rushing through the ones they do."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Lead with your competitive differentiators — AI-powered optimization, cross-DSP reporting, and automation — since those are likely the deciding factors.",
                            "tier": "good",
                            "rationale": (
                                "Leading with differentiators is better than a generic walkthrough, but you're "
                                "guessing which differentiators matter most. What if Derek cares more about "
                                "data governance than AI optimization? A few minutes of discovery would tell "
                                "you exactly which differentiators to emphasize."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Open with a provocative insight: share a data point about programmatic waste that reframes how they think about their current approach.",
                            "tier": "good",
                            "rationale": (
                                "A Challenger 'teach' moment is excellent in competitive settings — it "
                                "positions you as a thought leader, not just a vendor. The gap: without "
                                "discovery, the insight might not connect to their specific situation. The "
                                "most powerful teach moments are tailored, not generic."
                            ),
                        },
                    ],
                },
                {
                    "id": "disc_2",
                    "prompt": "Derek Okafor says: 'We already have 14 vendors in our ad-tech stack. I don't want a 15th. How are you different?'",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Agree with his frustration, then show how your platform replaces 4-5 existing tools in their stack (with a specific replacement map you prepared based on their tech stack research), resulting in a NET REDUCTION of vendors.",
                            "tier": "excellent",
                            "rationale": (
                                "This is objection judo — turning Derek's 'no more tools' stance into your "
                                "selling point. The replacement map shows extreme preparation and directly "
                                "addresses his #1 priority (consolidation). If you can prove you're a "
                                "subtraction, not an addition, Derek becomes a champion."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Explain that your platform integrates with their existing tools rather than replacing them.",
                            "tier": "average",
                            "rationale": (
                                "'We integrate' is what every vendor says, and it's the opposite of what "
                                "Derek wants. He explicitly said he doesn't want another tool — integration "
                                "still means 15 vendors. You need to position as consolidation, not addition."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Acknowledge the vendor fatigue and propose a phased approach: start as an overlay, then gradually deprecate other tools as your platform proves itself.",
                            "tier": "good",
                            "rationale": (
                                "A phased approach reduces risk and shows empathy for Derek's concern. The "
                                "gap: 'gradually deprecate' is vague — Derek needs to see a specific "
                                "consolidation roadmap with named vendors being replaced. The more concrete "
                                "your plan, the more credible it is."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Focus on ROI: 'The question isn't how many vendors you have — it's whether each vendor is earning its keep. Let me show you our ROI model.'",
                            "tier": "average",
                            "rationale": (
                                "Reframing to ROI is valid for an economic buyer, but Derek is the CTO — he "
                                "cares about operational complexity, not just cost. Telling a CTO that the "
                                "number of vendors doesn't matter when he just said it does feels dismissive."
                            ),
                        },
                    ],
                },
                {
                    "id": "disc_3",
                    "prompt": "Alex asks: 'We're pitching a $200M account next month. Can you help us win it with a programmatic-first strategy?'",
                    "dimension": "Qualification Accuracy",
                    "options": [
                        {
                            "id": "a",
                            "text": "Ask: 'Tell me about the pitch — what's the client's category, who are you competing against, and what does "programmatic-first" need to look like to win? If there's a fit, I'll personally help build the programmatic section of your pitch deck.'",
                            "tier": "excellent",
                            "rationale": (
                                "Offering to help win a specific pitch is the ultimate value-creation move. "
                                "It qualifies the opportunity (is there genuine fit?), demonstrates "
                                "consultative partnership, and creates mutual investment — if they win the "
                                "pitch using your platform, you're embedded in the account. This is how "
                                "strategic sellers differentiate from vendor salespeople."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Say yes immediately — 'Absolutely, we've helped agencies win pitches like this before. Let's schedule a strategy session.'",
                            "tier": "good",
                            "rationale": (
                                "Enthusiasm is good, but blind commitment without understanding the pitch "
                                "details is risky. What if the client category doesn't fit your platform? "
                                "What if the timeline is impossible? Qualifying before committing protects "
                                "both sides."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Provide a general overview of how agencies use your platform in pitches, with case study examples.",
                            "tier": "average",
                            "rationale": (
                                "Case studies are useful but Alex asked a specific question about a specific "
                                "pitch. A general overview when a champion is asking for concrete help is a "
                                "missed opportunity to create partnership. Be specific, not generic."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Say: 'Let's get the contract signed first, then I can dedicate resources to help with pitches.'",
                            "tier": "poor",
                            "rationale": (
                                "Gating help behind a signed contract is the opposite of consultative selling. "
                                "The $200M pitch is your golden opportunity to prove value BEFORE the contract "
                                "— and to create urgency for Alex to close. Sellers who help first, sell "
                                "second build the deepest relationships."
                            ),
                        },
                    ],
                },
            ],
        },
        "demo": {
            "title": "Demo",
            "context": (
                "You've advanced past the bake-off and have a 90-minute deep-dive with Alex's "
                "programmatic team (8 people), Derek (CTO), and Rachel Kim (Head of Client "
                "Services, who is skeptical). You've been given access to anonymized campaign "
                "data from a recent client to use in the demo."
            ),
            "decisions": [
                {
                    "id": "demo_1",
                    "prompt": "Rachel Kim opens the meeting: 'Before we start — my clients have spent years trusting our human traders. I'm not going to tell them an algorithm is running their campaigns.'",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Validate her concern: 'You're right — and our best agency partners position this the same way. The platform doesn't replace human traders; it gives them superpowers. Your traders still make strategic decisions — the platform handles the tedious optimization at scale so they can focus on what clients actually value: insight and strategy. Let me show you exactly what changes and what doesn't.'",
                            "tier": "excellent",
                            "rationale": (
                                "This response does three things: (1) validates Rachel's instinct (don't fight "
                                "the guardian of client relationships), (2) reframes automation as augmentation "
                                "(the 'superpowers' framing is sticky), and (3) creates curiosity for the demo "
                                "by promising specifics. Rachel's real fear is losing client trust — showing "
                                "that human expertise stays central addresses it directly."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Show data proving that algorithmic optimization outperforms human traders by 30-40%.",
                            "tier": "poor",
                            "rationale": (
                                "Telling the Head of Client Services that machines beat her team is politically "
                                "catastrophic. Even if the data is real, you've just insulted her organization's "
                                "core competency in front of 10 people. Rachel will become an immovable blocker. "
                                "Never position automation as a replacement for the team you're selling to."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Suggest that client communication is handled separately — the platform runs behind the scenes and clients never need to know about it.",
                            "tier": "average",
                            "rationale": (
                                "Hiding the platform from clients feels deceptive and doesn't address Rachel's "
                                "concern — she's worried about trust, not transparency. If clients eventually "
                                "learn (and they will), the trust damage is worse. Better to show how the "
                                "platform enhances the client relationship rather than hide it."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Ask Rachel: 'What would it look like if your team could spend 60% less time on manual optimization and 60% more time on strategic client work?'",
                            "tier": "good",
                            "rationale": (
                                "Reframing from 'less human' to 'more strategic' is the right instinct. "
                                "The gap: it's a hypothetical question before you've shown anything. Rachel "
                                "needs to SEE the human-AI collaboration in the demo before she'll engage "
                                "with hypotheticals. Show first, then reframe."
                            ),
                        },
                    ],
                },
                {
                    "id": "demo_2",
                    "prompt": "During the demo, you show a campaign optimization that outperforms Nexus's current approach by 35%. One of Alex's senior traders pushes back: 'That's cherry-picked — show me what happens with a harder vertical like pharmaceutical or financial services with heavy compliance constraints.'",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Load a pharmaceutical campaign scenario from your demo environment live — show how the platform handles compliance guardrails (ISI requirements, fair-balance rules, audience restrictions) while still optimizing within those constraints. Walk through the compliance dashboard.",
                            "tier": "excellent",
                            "rationale": (
                                "Answering a 'cherry-picking' challenge with a live demo of the hardest "
                                "vertical is a power move. It proves depth (you've handled regulated "
                                "industries before), destroys the objection in real-time, and earns respect "
                                "from the senior trader — the person whose buy-in Rachel needs. In agency "
                                "demos, winning the room means winning the practitioners."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Acknowledge the challenge: 'Fair point — regulated verticals are different. Let me walk you through our compliance framework conceptually.'",
                            "tier": "average",
                            "rationale": (
                                "Acknowledging is good, but going 'conceptual' during a live demo when the "
                                "audience wants to see product is a letdown. If you have the capability, "
                                "SHOW it. If you don't, be honest — but don't substitute a whiteboard for "
                                "a demo."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Reference a pharmaceutical client success story with specific compliance metrics.",
                            "tier": "good",
                            "rationale": (
                                "A client reference in the specific vertical is credible and relevant. "
                                "The gap: the trader asked to SEE the product handle pharma, not hear about "
                                "it. A live demo beats a story every time in a technical evaluation. Use the "
                                "reference to reinforce the demo, not replace it."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Redirect: 'We can set up a vertical-specific deep dive — today let's focus on the core optimization engine that works across all verticals.'",
                            "tier": "poor",
                            "rationale": (
                                "Deflecting a direct challenge from a senior practitioner signals weakness. "
                                "The trader raised pharma specifically because it's the hardest test — and "
                                "agencies live or die on vertical expertise. If you can't demonstrate "
                                "compliance-aware optimization, you may be eliminated."
                            ),
                        },
                    ],
                },
                {
                    "id": "demo_3",
                    "prompt": "Derek asks: 'If we go with you, how do we handle the migration from our current DMP and reporting stack? I don't want 6 months of parallel systems.'",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Present a 90-day migration playbook you've prepared: Phase 1 (weeks 1-4) parallel run with current DMP, Phase 2 (weeks 5-8) gradual traffic shift with rollback capability, Phase 3 (weeks 9-12) full cutover with dedicated migration engineer. Include a risk register and escalation protocol.",
                            "tier": "excellent",
                            "rationale": (
                                "A prepared migration playbook with specific timelines, phases, and risk "
                                "mitigation is exactly what a CTO needs to say 'yes.' Derek's concern is "
                                "operational disruption — this plan shows you've done this before and have "
                                "a repeatable process. The dedicated migration engineer removes the 'my team "
                                "is too busy' objection. Preparation wins deals."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Assure him: 'Our platform runs alongside your existing tools — there's no big-bang migration. You phase it in at your own pace.'",
                            "tier": "good",
                            "rationale": (
                                "No-big-bang messaging is reassuring, but 'at your own pace' is vague. Derek "
                                "needs a PLAN, not a philosophy. Without specific timelines and milestones, "
                                "'at your own pace' means 'indefinite parallel systems' — exactly what he said "
                                "he doesn't want."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Suggest a POC on a single agency brand first, then expand based on results.",
                            "tier": "good",
                            "rationale": (
                                "Starting small is a proven de-risking strategy. The gap: Derek asked about "
                                "the FULL migration path, not just the starting point. He needs to see the "
                                "complete journey — otherwise, the POC feels like a delay tactic, not a plan."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Tell Derek your team can handle the migration entirely — his team won't need to lift a finger.",
                            "tier": "average",
                            "rationale": (
                                "Zero-burden promises are red flags for CTOs. Migration ALWAYS requires "
                                "internal involvement — data mapping, testing, stakeholder communication. "
                                "Promising otherwise is either naive or dishonest, and Derek will know it. "
                                "Better to be realistic about shared responsibility."
                            ),
                        },
                    ],
                },
            ],
        },
        "poc": {
            "title": "Proof of Concept",
            "context": (
                "Nexus has approved a 60-day POC on one agency brand (Nexus Digital, their "
                "largest programmatic team). The POC will run live campaigns for 3 clients "
                "across CPG, automotive, and pharma. Alex's team will compare your platform's "
                "performance against their current approach. Rachel insists on client-by-client "
                "approval before any campaign goes live."
            ),
            "decisions": [
                {
                    "id": "poc_1",
                    "prompt": "Rachel demands that each of the 3 clients personally approve the POC and understand that 'experimental' technology is being used on their campaigns. This could delay the POC by weeks. How do you respond?",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Work WITH Rachel to craft the client communication — help her write a brief, client-friendly explanation that frames it as 'advanced optimization capabilities' (not 'experimental technology'), and offer to join the client calls if helpful. Make Rachel the hero of the narrative.",
                            "tier": "excellent",
                            "rationale": (
                                "Collaborating with Rachel instead of going around her converts a blocker "
                                "into a partner. By helping craft the narrative (not 'experimental' but "
                                "'advanced optimization'), you solve her real concern (client trust) while "
                                "keeping the POC on track. Making her the hero builds political capital you'll "
                                "need throughout the deal."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Ask Alex to override Rachel — client approval isn't standard for back-end technology changes.",
                            "tier": "poor",
                            "rationale": (
                                "Overriding the Head of Client Services on a client-communication issue is "
                                "an unforgivable political misstep. Rachel owns the client relationship — if "
                                "Alex forces this through, she'll find other ways to sabotage the POC. "
                                "Client-facing changes REQUIRE client services buy-in at agencies."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Agree to Rachel's requirement — client transparency is important, and the delay is worth the trust.",
                            "tier": "good",
                            "rationale": (
                                "Respecting Rachel's authority builds goodwill. The gap: simply agreeing "
                                "without helping creates a multi-week delay and puts the narrative entirely "
                                "in Rachel's hands (who may frame it negatively). Better to collaborate on "
                                "the message so it lands positively."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Propose running the POC in a shadow mode — parallel campaigns with no actual media spend on your platform — so clients don't need to know.",
                            "tier": "average",
                            "rationale": (
                                "Shadow mode avoids the client-communication issue, but the results won't "
                                "be as compelling (no real performance data). Also, if Rachel discovers "
                                "you're running campaigns without client awareness, the trust damage is "
                                "severe. In agency-land, transparency wins."
                            ),
                        },
                    ],
                },
                {
                    "id": "poc_2",
                    "prompt": "The automotive client's campaign shows a 42% improvement in cost-per-acquisition. The CPG client shows 28% improvement. But the pharmaceutical client's campaign shows WORSE performance (-8%) due to heavy compliance restrictions limiting the AI's optimization space. How do you present results?",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Present ALL three results transparently, leading with the wins but addressing pharma head-on: 'The -8% result reveals an important insight — our platform's optimization engine needs wider guardrail configuration for pharma-specific compliance rules. Here's our plan: we'll work with your pharma team to pre-configure compliance templates so the AI optimizes WITHIN the rules, not against them. We expect this to flip to positive in the next campaign cycle.'",
                            "tier": "excellent",
                            "rationale": (
                                "Full transparency with diagnosis and a fix plan is the only credible approach "
                                "with a room full of practitioners. Hiding the pharma result would be "
                                "discovered instantly (the team is running these campaigns daily). The "
                                "'compliance template' fix shows you've already thought about the solution, "
                                "not just the problem — and it turns a weakness into a roadmap feature."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Focus on the weighted average across all three clients: 'Overall, the platform delivered a 21% improvement in CPA across the portfolio.'",
                            "tier": "average",
                            "rationale": (
                                "Averaging hides the variance — and the senior trader who challenged you "
                                "about pharma during the demo will absolutely notice. Blended metrics are "
                                "useful for executive summaries but inadequate for practitioner-level "
                                "evaluation. Present the full picture."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Lead with the auto and CPG wins, mention pharma briefly as 'an area for optimization,' and move to next steps.",
                            "tier": "average",
                            "rationale": (
                                "Minimizing the pharma miss is the instinct of a nervous seller. Alex's team "
                                "will see through it — they live in campaign data daily. Better to own the "
                                "miss and show the fix than to gloss over it and lose credibility."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Explain that pharmaceutical is a known edge case and recommend excluding it from the initial rollout scope.",
                            "tier": "good",
                            "rationale": (
                                "Scoping out pharma is pragmatic, but Nexus manages pharma clients across "
                                "multiple agency brands — it can't be permanently excluded. If you can't "
                                "handle pharma, your total addressable value within Nexus drops significantly. "
                                "Better to show a fix plan than to exclude a major vertical."
                            ),
                        },
                    ],
                },
                {
                    "id": "poc_3",
                    "prompt": "Alex tells you confidentially: 'Sandra (the CEO) is getting cold feet. A board member told her that agencies shouldn't rely on external tech — they should build proprietary tools. How do I fight this narrative?'",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Help Alex build a 'build vs. buy' analysis for Sandra: (1) cost of internal engineering team to build comparable platform ($3-5M/year + 18-month timeline), (2) opportunity cost of delayed '50% Programmatic' initiative, (3) your platform's roadmap investment ($20M+/year R&D) vs. what they'd spend internally. Offer to present it together.",
                            "tier": "excellent",
                            "rationale": (
                                "The build-vs-buy objection is the most common enterprise blocker at the "
                                "board level. Arming Alex with a rigorous financial analysis gives him "
                                "the tools to fight the narrative in rooms you'll never be in. The 'present "
                                "together' offer shows partnership and gives Alex air cover. Always arm your "
                                "champion — never leave them to fight alone."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Suggest Alex arrange a call between you and Sandra to address the concern directly.",
                            "tier": "good",
                            "rationale": (
                                "Direct access to the CEO is valuable if you can get it. The gap: Sandra's "
                                "concern came from a board member — it's a governance-level conversation, "
                                "not a vendor-evaluation conversation. A prepared analysis that Alex can "
                                "present (with or without you) is more versatile than a single call."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Share case studies of other agencies that tried to build internally and failed.",
                            "tier": "average",
                            "rationale": (
                                "Failure case studies of build attempts are compelling but can come across as "
                                "self-serving ('trust me, you can't do it yourself'). A financial build-vs-buy "
                                "analysis is more objective and gives Sandra something she can share with "
                                "the board member."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Offer to white-label the platform so it appears proprietary to Nexus.",
                            "tier": "average",
                            "rationale": (
                                "White-labeling solves the 'perception' problem but not the substance. If "
                                "the board's concern is reliance on an external vendor, a label change "
                                "doesn't change the dependency. It also adds complexity and cost. Better to "
                                "address the concern head-on than to disguise the solution."
                            ),
                        },
                    ],
                },
            ],
        },
        "negotiation": {
            "title": "Negotiation",
            "context": (
                "Sandra has approved moving forward after the build-vs-buy analysis convinced "
                "the board. POC results were strong (average 28% CPA improvement with a pharma "
                "fix plan). Your proposal is $1.2M/year for the full platform across all 15 "
                "agency brands. Derek wants a single enterprise agreement. Alex wants to start "
                "with 3 brands and expand."
            ),
            "decisions": [
                {
                    "id": "neg_1",
                    "prompt": "Derek (CTO) and Alex (Head of Programmatic) disagree on rollout scope. Derek wants a single enterprise deal; Alex wants to start small. Sandra asks you: 'What do you recommend?'",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Propose a 'land and expand' enterprise agreement: enterprise pricing locked in at $1.2M for all 15 brands, but deployment staged in 3 waves (5 brands per quarter). Derek gets his single contract and governance structure; Alex gets his phased rollout. Year-1 payment is prorated to brands live.",
                            "tier": "excellent",
                            "rationale": (
                                "This is the Solomon solution — it gives BOTH stakeholders what they want "
                                "without requiring either to concede. Derek gets one contract to manage; Alex "
                                "gets controlled rollout to prove value. Prorated year-1 payment reduces "
                                "financial risk. When two internal stakeholders disagree, the best sellers "
                                "find the third option that makes everyone right."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Side with Derek — an enterprise deal locks in the full revenue and simplifies procurement.",
                            "tier": "average",
                            "rationale": (
                                "Siding with the CTO for a bigger deal is tempting but risky. Alex is your "
                                "champion — overriding his recommendation to grab more revenue undermines "
                                "the relationship. Also, a full enterprise rollout before proving scale "
                                "creates implementation risk that could tank the entire deal."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Side with Alex — starting small reduces risk and proves value before expanding.",
                            "tier": "good",
                            "rationale": (
                                "Supporting your champion's recommendation is safe and commercially sound. "
                                "The gap: it doesn't address Derek's governance concern (multiple contracts "
                                "create procurement overhead) and it may result in lower first-year revenue. "
                                "A hybrid structure serves both stakeholders better."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Defer to Sandra: 'Both approaches have merit — this is an internal strategic decision I shouldn't weigh in on.'",
                            "tier": "poor",
                            "rationale": (
                                "Sandra asked for your recommendation specifically — deferring signals either "
                                "indecision or unwillingness to take a position. CEOs value vendors who can "
                                "be strategic advisors. If you can't recommend a deal structure for your own "
                                "product, why would they trust your product to optimize their campaigns?"
                            ),
                        },
                    ],
                },
                {
                    "id": "neg_2",
                    "prompt": "Sandra wants to include a 'performance guarantee' in the contract: if the platform doesn't deliver at least 15% CPA improvement within 6 months, Nexus can terminate without penalty. How do you respond?",
                    "dimension": "Objection Handling",
                    "options": [
                        {
                            "id": "a",
                            "text": "Accept the concept but negotiate the structure: 'I'm confident in our results — here's my counter: if we miss 15% CPA improvement at the 6-month mark, we'll extend the contract by 3 months at no cost and dedicate a solutions engineer to close the gap. If we still miss at 9 months, you can terminate. This gives us a reasonable optimization window while protecting your downside.'",
                            "tier": "excellent",
                            "rationale": (
                                "Accepting the principle of performance accountability (confident sellers "
                                "don't fear guarantees) while negotiating a fair cure period shows both "
                                "confidence and commercial sophistication. The 3-month extension at no cost "
                                "is a meaningful concession that demonstrates commitment without a cliff-edge "
                                "termination that creates panic-driven optimization."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Accept the guarantee as-is — your POC showed 28% improvement, so 15% should be easy.",
                            "tier": "average",
                            "rationale": (
                                "POC performance doesn't always replicate at scale. Different agency brands, "
                                "clients, and verticals introduce variance. Accepting a hard 6-month "
                                "termination clause without negotiation is overconfident — and it removes "
                                "your leverage if external factors (client churn, market shifts) affect "
                                "performance."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Reject performance guarantees: 'Campaign performance depends on too many variables beyond our control — media mix, creative quality, market conditions.'",
                            "tier": "poor",
                            "rationale": (
                                "Refusing a performance guarantee after a successful POC is contradictory. "
                                "You just proved 28% improvement — why wouldn't you stand behind 15%? "
                                "Sandra will interpret this as either a lack of confidence or a sign that "
                                "the POC was a fluke. In enterprise SaaS, confident sellers welcome "
                                "accountability."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Counter with a mutual accountability clause: Nexus must provide minimum campaign volume, data access, and team resources — if they don't, the guarantee is void.",
                            "tier": "good",
                            "rationale": (
                                "Mutual accountability is fair and addresses the real risk (underperformance "
                                "due to customer-side gaps). The gap: it can feel adversarial — 'we guarantee "
                                "results only if you do your part' puts conditions on confidence. Better to "
                                "lead with your commitment (cure period) and include mutual obligations as "
                                "supporting structure."
                            ),
                        },
                    ],
                },
                {
                    "id": "neg_3",
                    "prompt": "As you near final terms, Rachel (Head of Client Services) makes a last-minute request: she wants a dedicated client-success manager who attends weekly client review meetings and helps her team tell the optimization story to clients. This is beyond your standard support scope. What do you do?",
                    "dimension": "Stakeholder Management",
                    "options": [
                        {
                            "id": "a",
                            "text": "Agree to a dedicated CSM for the first year as part of the enterprise agreement, with a defined scope (weekly meetings, client-facing reporting, optimization storytelling). Position it as an investment in making the rollout successful — and use it to convert Rachel from skeptic to champion.",
                            "tier": "excellent",
                            "rationale": (
                                "Rachel has been a blocker the entire deal — this request is actually her "
                                "OPENING to become an ally. By investing a dedicated CSM in her success, "
                                "you turn the deal's biggest risk (client-services resistance) into its "
                                "strongest asset (Rachel advocating for the platform to clients). The cost "
                                "of one CSM is trivial compared to the risk of a $1.2M deal failing because "
                                "the client-facing team doesn't support it."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Explain that dedicated CSMs are an add-on at $150K/year — it's not included in the base platform fee.",
                            "tier": "poor",
                            "rationale": (
                                "Nickel-and-diming a late-stage request from a stakeholder who's been a "
                                "blocker is deal-killing behavior. Rachel finally engaged constructively, "
                                "and you responded with an invoice. Even if dedicated CSMs have a real cost, "
                                "this is the wrong moment to monetize it — build it into the relationship "
                                "and price it into the enterprise agreement."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Offer quarterly business reviews with a CSM instead of weekly meetings — a more scalable commitment.",
                            "tier": "average",
                            "rationale": (
                                "Quarterly reviews are standard, but Rachel asked for weekly meetings. Going "
                                "from weekly to quarterly feels like you're minimizing her request. In the "
                                "context of a $1.2M deal, the difference between weekly and quarterly CSM "
                                "time is a rounding error — invest in the relationship."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Agree to the dedicated CSM but limit it to the first 6 months as a launch support package.",
                            "tier": "good",
                            "rationale": (
                                "A 6-month commitment shows willingness while managing your long-term cost. "
                                "The gap: 6 months may not be enough to fully convert Rachel and embed the "
                                "platform in client conversations. A year gives you two full campaign cycles "
                                "to prove value through client-facing metrics."
                            ),
                        },
                    ],
                },
            ],
        },
        "close": {
            "title": "Close",
            "context": (
                "Final terms: $1.15M/year enterprise agreement, 3-wave deployment, performance "
                "guarantee with 3-month cure period, dedicated CSM for year 1, pharma compliance "
                "roadmap. Sandra and Derek are aligned. Alex is excited. Rachel is cautiously "
                "supportive. The contract needs Sandra's signature plus board ratification "
                "(standard for deals over $1M)."
            ),
            "decisions": [
                {
                    "id": "close_1",
                    "prompt": "Sandra says: 'The board meets in 3 weeks. I need a one-page executive summary that makes this an easy "yes." What should be in it?'",
                    "dimension": "Value Articulation",
                    "options": [
                        {
                            "id": "a",
                            "text": "Build the one-pager with Sandra's input, structured around the board's 3 likely questions: (1) Strategic fit — how this enables the '50% Programmatic' initiative, (2) Financial impact — build-vs-buy savings ($2M+ over 3 years) + revenue uplift from pitch wins, (3) Risk mitigation — performance guarantee, phased rollout, and termination protection. Include a 'Recommended Motion' at the bottom for the board to approve.",
                            "tier": "excellent",
                            "rationale": (
                                "Co-building the board summary with Sandra shows you understand governance. "
                                "Structuring around the board's likely questions (strategic, financial, risk) "
                                "means Sandra doesn't have to rewrite your material. The 'Recommended Motion' "
                                "makes it easy for the board to say yes — remove friction at every step. "
                                "This is how deals get done at the enterprise level."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Send Sandra your standard executive summary template and let her customize it for the board.",
                            "tier": "average",
                            "rationale": (
                                "A template shifts the work to Sandra, who asked for YOUR help. If she has "
                                "to rewrite your material for her board, you've failed the test. Enterprise "
                                "sellers who get champion-level access should deliver champion-level support."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Create a detailed 5-page business case with full ROI modeling, competitive analysis, and implementation timeline.",
                            "tier": "average",
                            "rationale": (
                                "Sandra asked for a one-pager — delivering five pages shows you didn't "
                                "listen. Board members don't read 5-page vendor pitches. The constraint is "
                                "the challenge: distilling a complex deal into one compelling page requires "
                                "more skill than writing five pages, and that's exactly what Sandra needs."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Focus the one-pager entirely on POC results — the data speaks for itself.",
                            "tier": "good",
                            "rationale": (
                                "POC results are compelling evidence, but a board evaluates more than data — "
                                "they need strategic alignment, financial projection, and risk mitigation. "
                                "A POC-only summary addresses the 'does it work?' question but not the "
                                "'should we bet on this?' question that boards actually vote on."
                            ),
                        },
                    ],
                },
                {
                    "id": "close_2",
                    "prompt": "Two days before the board meeting, a competitor (OptimizeIQ) reaches out to Derek directly with a 'last look' proposal at 30% lower pricing. Derek forwards it to Sandra. What's your move?",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Call Alex immediately: help him prepare a 'switching cost' analysis for Sandra — the cost of restarting evaluation (3 months), re-running POC (2 months), delayed '50% Programmatic' initiative (5 months total lost), plus the risk premium of unproven technology. Frame it as: 'OptimizeIQ is offering a cheaper price, but the real cost is 5 months of delayed revenue and strategic initiative.'",
                            "tier": "excellent",
                            "rationale": (
                                "The last-look competitor play works by making price the deciding factor. "
                                "Your counter-strategy: make TIME the deciding factor. A 5-month delay to "
                                "Sandra's strategic initiative is worth far more than 30% savings on a $1.15M "
                                "deal. By quantifying the switching cost, you make the competitor's 'cheaper' "
                                "deal actually more expensive. This is elite competitive selling."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Match OptimizeIQ's price — you can't lose a deal this close to the finish line.",
                            "tier": "poor",
                            "rationale": (
                                "Matching a last-minute competitor's price rewards ambush tactics and "
                                "destroys your pricing integrity. If you can drop 30% at the last minute, "
                                "you were overpriced all along — that's the message the board receives. "
                                "It also trains Nexus to run competitive bake-offs at every renewal."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Request a meeting with Sandra to present your full value proposition one more time, emphasizing the POC results and relationship built over 6 months.",
                            "tier": "average",
                            "rationale": (
                                "Relationship and POC results matter, but Sandra is being asked a financial "
                                "question by the board. Emotional appeals ('we've built a relationship') "
                                "don't win at the board level — financial rigor does. You need a quantified "
                                "argument, not a relational one."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Reach out to Derek directly to understand his concerns — he forwarded the competitor's proposal, so he may have reservations.",
                            "tier": "good",
                            "rationale": (
                                "Understanding why Derek forwarded the proposal is smart intelligence "
                                "gathering. He may have done it as a courtesy (unlikely threat) or because "
                                "he's genuinely reconsidering (real threat). The gap: gathering intel is "
                                "necessary but not sufficient — you also need to arm Alex with a counter "
                                "argument for the board meeting in 2 days."
                            ),
                        },
                    ],
                },
                {
                    "id": "close_3",
                    "prompt": "The board approves the deal. Sandra calls to confirm, then asks: 'What does the first 30 days look like? I want to see momentum immediately so I can report progress at the next board meeting.'",
                    "dimension": "Close Rate",
                    "options": [
                        {
                            "id": "a",
                            "text": "Share a '30-60-90 Day Success Plan' you've already prepared: Day 1-30: Wave 1 deployment (5 brands), first campaign live by day 14, initial performance baseline by day 21, executive review with Sandra by day 30. Include specific milestones, owners, and a 'board-ready' metrics dashboard she can screenshot for her next board meeting.",
                            "tier": "excellent",
                            "rationale": (
                                "Having a 30-60-90 plan READY before the signature shows you've been planning "
                                "for success, not just the close. The 'board-ready dashboard' detail is "
                                "brilliant — Sandra told you she needs to show progress to the board, and "
                                "you've already built the reporting mechanism. This is how you start a "
                                "partnership that leads to expansion, not churn."
                            ),
                        },
                        {
                            "id": "b",
                            "text": "Say: 'We'll schedule a kickoff meeting next week to plan the implementation.'",
                            "tier": "poor",
                            "rationale": (
                                "Vague next steps after a signed deal is the fastest path to buyer's remorse. "
                                "Sandra just spent political capital at the board level — she needs to see "
                                "immediate momentum, not a promise to plan. The transition from sales to "
                                "implementation should be seamless, and that means being prepared BEFORE "
                                "the deal closes."
                            ),
                        },
                        {
                            "id": "c",
                            "text": "Introduce Sandra to your customer success team and let them drive the onboarding plan.",
                            "tier": "average",
                            "rationale": (
                                "Transitioning to CS is necessary but jarring if done too abruptly. Sandra "
                                "has a relationship with you — being handed off to strangers on day one "
                                "feels like a bait-and-switch. Stay involved through the first 30 days, "
                                "then gradually transition as the CS team builds their own relationship."
                            ),
                        },
                        {
                            "id": "d",
                            "text": "Outline the key implementation milestones and offer to check in with Sandra weekly for the first month.",
                            "tier": "good",
                            "rationale": (
                                "Weekly check-ins show personal commitment, and milestones provide structure. "
                                "The gap: Sandra asked for something she can show the board — 'milestones' "
                                "is close, but a prepared plan with visual dashboards is significantly more "
                                "impactful than a verbal outline."
                            ),
                        },
                    ],
                },
            ],
        },
    },
}

# ---------------------------------------------------------------------------
# Master list of all scenarios for the app to iterate over.
# ---------------------------------------------------------------------------
ALL_SCENARIOS = [
    SCENARIO_ENTERPRISE_MEDIA,
    SCENARIO_AI_SPORTS,
    SCENARIO_ADTECH_AGENCY,
]
