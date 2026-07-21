from typing import Dict, List, Tuple


def determine_skill_level(score: int) -> str:
    """Determine the user's skill level from their assessment score."""
    if score >= 80:
        return "Advanced"
    if score >= 50:
        return "Intermediate"
    return "Beginner"


def infer_learning_style(interests: List[str], goals: str) -> str:
    """Infer a learning style based on user interests and goals."""
    learning_keywords = {
        "visual": ["design", "frontend", "ux", "graphics", "visual"],
        "project-based": ["build", "project", "app", "website", "portfolio"],
        "conceptual": ["theory", "machine learning", "algorithms", "data structures", "architecture"],
        "practical": ["practice", "coding", "leetcoding", "hands-on", "implementation"],
    }

    style_scores = {"visual": 0, "project-based": 0, "conceptual": 0, "practical": 0}

    combined_text = " ".join(interests).lower() + " " + goals.lower()
    for style, keywords in learning_keywords.items():
        for keyword in keywords:
            if keyword in combined_text:
                style_scores[style] += 1

    best_style = max(style_scores, key=style_scores.get)
    if style_scores[best_style] == 0:
        return "Balanced"
    return best_style.capitalize()


def generate_user_profile(
    name: str,
    interests: List[str],
    goals: str,
    assessment_score: int,
    strengths: List[str],
    weaknesses: List[str],
) -> Dict[str, str]:
    """Generate a normalized user profile summary for guided recommendations."""
    skill_level = determine_skill_level(assessment_score)
    learning_style = infer_learning_style(interests, goals)

    recommended_path = " -> ".join(
        [
            "Python Fundamentals",
            "Object-Oriented Programming",
            "Data Structures & Algorithms",
            "Web Development",
            "AI & Machine Learning",
            "Projects & Interview Prep",
        ]
    )

    return {
        "name": name,
        "skill_level": skill_level,
        "learning_style": learning_style,
        "summary": (
            f"{name} is a {skill_level.lower()} learner who prefers {learning_style.lower()} learning. "
            f"Strengths include {', '.join(strengths)} and opportunities to grow in {', '.join(weaknesses)}. "
            "This profile guides personalized recommendations and roadmaps."
        ),
        "recommended_path": recommended_path,
    }


def extract_profile_insights(user_input: Dict[str, str]) -> Tuple[List[str], str]:
    """Extract interests and goals from user input for profiling."""
    interests = [interest.strip() for interest in user_input.get("interests", "").split(",") if interest.strip()]
    goals = user_input.get("learning_goal", "Build a strong foundation in programming").strip()
    return interests, goals
