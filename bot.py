def study_bot(user_message, plan, subjects):
    """
    Offline AI Study Coach Bot (Rule-Based + Context-Aware)
    No API needed. Works in hackathon demo perfectly.
    """

    msg = user_message.lower()

    # --- Plan-based responses ---
    if "today" in msg or "now" in msg:
        first_day = list(plan.keys())[0]
        tasks = plan[first_day]

        reply = f"📌 Today you should start with:\n"
        for t, h in tasks[:2]:
            reply += f"- {t} ({h} hrs)\n"

        reply += "\n🔥 Focus on the hardest subject first."
        return reply

    if "why" in msg:
        return (
            "Your schedule is generated using:\n"
            "✅ Deadline urgency\n"
            "✅ Difficulty level\n"
            "✅ Weakness score\n"
            "✅ Cognitive load balancing\n"
            "So subjects closer to exams appear earlier."
        )

    if "revision" in msg:
        return (
            "🧠 Smart Revision Strategy:\n"
            "Day 1 → Learn Concepts\n"
            "Day 3 → Quick Revision\n"
            "Day 7 → Practice Test\n\n"
            "This improves long-term retention."
        )

    if "missed" in msg:
        return (
            "No worries! If you miss a day:\n"
            "➡️ Tasks automatically shift to the next day.\n"
            "Try doing at least 1 small session to maintain streak."
        )

    if "streak" in msg:
        return (
            "🔥 Streak Tip:\n"
            "Even 30 mins daily keeps your consistency alive.\n"
            "Small wins build big momentum."
        )

    # Default fallback
    return (
        "🤖 I'm your AI Study Coach.\n"
        "Ask me things like:\n"
        "- What should I study today?\n"
        "- Why is DSA prioritized?\n"
        "- Give revision plan\n"
        "- I missed yesterday\n"
    )
