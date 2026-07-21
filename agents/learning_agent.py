from typing import Dict, List


def build_roadmap(skill_level: str, learning_goal: str) -> Dict[str, List[str]]:
    """Build a multi-phase learning roadmap based on the user's skill level and goals."""
    roadmap = {
        "Beginner": [
            "Python Basics",
            "Programming Fundamentals",
            "Version Control with Git",
            "Introduction to Web Development",
            "Beginner Project: To-do App",
            "Interview Basics: Resume & Problem Solving",
        ],
        "Intermediate": [
            "Advanced Python Concepts",
            "Data Structures & Algorithms",
            "Web Frameworks (Flask/Django)",
            "APIs and Backend Integration",
            "Intermediate Project: Full-Stack App",
            "Interview Prep: System Design Basics",
        ],
        "Advanced": [
            "Machine Learning Foundations",
            "Software Architecture",
            "Advanced Web & Cloud Deployment",
            "Open Source Contribution",
            "Capstone Project: Real-World Application",
            "Interview Prep: Behavioral + System Design",
        ],
    }

    base_topics = roadmap.get(skill_level, roadmap["Beginner"])
    return {
        "phases": [
            {
                "phase": 1,
                "title": "Foundation",
                "topics": [base_topics[0], base_topics[1], base_topics[2]],
                "duration": "2-3 weeks",
                "focus": "Build strong fundamentals",
            },
            {
                "phase": 2,
                "title": "Core Skills",
                "topics": [base_topics[3], base_topics[4]],
                "duration": "3-4 weeks",
                "focus": "Hands-on development and practical practice",
            },
            {
                "phase": 3,
                "title": "Projects & Prep",
                "topics": [base_topics[5]],
                "duration": "2-3 weeks",
                "focus": "Project building and interview readiness",
            },
        ],
        "learning_goal": learning_goal,
    }


def recommend_resources(skill_level: str) -> Dict[str, List[str]]:
    """Recommend resources such as articles, videos, and practice platforms."""
    resources = {
        "Beginner": {
            "videos": [
                "Python Crash Course - YouTube",
                "Intro to HTML & CSS - freeCodeCamp",
            ],
            "courses": [
                "Coursera: Python for Everybody",
                "freeCodeCamp: Responsive Web Design",
            ],
            "practice": [
                "Codecademy Python",
                "HackerRank 30 Days of Code",
            ],
            "documentation": [
                "Python Official Tutorial",
                "MDN Web Docs",
            ],
        },
        "Intermediate": {
            "videos": [
                "Data Structures in Python - YouTube",
                "Full Stack Web Dev Bootcamp - freeCodeCamp",
            ],
            "courses": [
                "Coursera: Data Structures and Algorithms",
                "Udemy: Flask Bootcamp",
            ],
            "practice": [
                "LeetCode Explore",
                "Exercism Python",
            ],
            "documentation": [
                "Flask Documentation",
                "Django Documentation",
            ],
        },
        "Advanced": {
            "videos": [
                "Machine Learning Fundamentals - YouTube",
                "Design Patterns in Python",
            ],
            "courses": [
                "Coursera: Deep Learning Specialization",
                "Udemy: Advanced Python Programming",
            ],
            "practice": [
                "Project Euler",
                "Kaggle Micro-courses",
            ],
            "documentation": [
                "Scikit-learn Docs",
                "FastAPI Docs",
            ],
        },
    }
    return resources.get(skill_level, resources["Beginner"])


def create_recommendation_summary(skill_level: str, learning_goal: str) -> str:
    """Create a personalized recommendation summary for the dashboard."""
    return (
        f"As a {skill_level.lower()} learner aiming to {learning_goal.lower()}, "
        "focus first on strong fundamentals, then hands-on projects, and finally interview preparation. "
        "This roadmap adapts to your pace and builds confidence with practice-first learning."
    )
