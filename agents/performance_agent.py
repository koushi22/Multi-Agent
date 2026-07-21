from typing import Dict, List


def compute_progress_trends(quiz_scores: List[int], streak: int) -> Dict[str, str]:
    """Analyze quiz score trends and progress streaks."""
    if not quiz_scores:
        return {
            "trend": "No quiz history yet.",
            "comment": "Take your first assessment or quiz to begin tracking progress.",
        }

    average_score = sum(quiz_scores) / len(quiz_scores)
    last_score = quiz_scores[-1]
    if last_score >= average_score:
        trend = "Improving"
        comment = "Your recent performance is above your average, keep the momentum going."
    else:
        trend = "Needs Focus"
        comment = "Review prior topics and practice consistently to improve your next score."

    return {
        "trend": trend,
        "average_score": f"{average_score:.1f}%",
        "last_score": f"{last_score}%",
        "comment": comment,
        "streak": f"{streak} days",
    }


def identify_strengths_and_weaknesses(completed_topics: List[str], weak_topics: List[str]) -> Dict[str, List[str]]:
    """Return a structured view of strong and weak areas."""
    strengths = [topic for topic in completed_topics if topic not in weak_topics]
    return {
        "strengths": strengths or ["No strong topics identified yet."],
        "weaknesses": weak_topics or ["No weak topics identified yet."],
    }


def generate_weekly_report(
    skill_level: str,
    quiz_scores: List[int],
    completed_topics: List[str],
    weak_topics: List[str],
) -> str:
    """Generate a short weekly performance summary for the user."""
    score_summary = "no quiz data yet" if not quiz_scores else f"an average score of {sum(quiz_scores) / len(quiz_scores):.1f}%"
    topic_summary = (
        f"completed {len(completed_topics)} topic(s)" if completed_topics else "not completed any topics yet"
    )
    weakness_summary = ", ".join(weak_topics[:3]) if weak_topics else "no major weak areas"

    return (
        f"This week, as a {skill_level.lower()} learner, you have {score_summary}, "
        f"{topic_summary}, and your primary focus areas are {weakness_summary}. "
        "Keep practicing consistently and revisit weaker topics for faster improvement."
    )


def create_improvement_tips(skill_level: str, weak_topics: List[str]) -> List[str]:
    """Generate actionable tips tailored to current skill level and weak topics."""
    base_tips = [
        "Review core concepts for your weak topics.",
        "Practice with short coding exercises daily.",
        "Use visual diagrams to understand algorithms and workflows.",
    ]

    if skill_level == "Beginner":
        base_tips.append("Focus on building strong fundamentals before moving to advanced concepts.")
    elif skill_level == "Intermediate":
        base_tips.append("Solve medium-level problems to improve confidence and timing.")
    else:
        base_tips.append("Work on projects that combine multiple skills and real-world problems.")

    if weak_topics:
        base_tips.append(f"Spend extra time on: {', '.join(weak_topics[:3])}.")

    return base_tips
