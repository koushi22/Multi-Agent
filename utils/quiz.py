from typing import Dict, List, Tuple


def get_assessment_questions() -> List[Dict[str, str]]:
    """Return a list of assessment questions and options."""
    return [
        {
            "question": "What keyword is used to define a function in Python?",
            "options": ["func", "def", "function", "lambda"],
            "answer": "def",
        },
        {
            "question": "Which data structure uses key-value pairs?",
            "options": ["list", "tuple", "set", "dictionary"],
            "answer": "dictionary",
        },
        {
            "question": "What does HTML stand for?",
            "options": [
                "HyperText Markup Language",
                "Hyperlink Text Markup Language",
                "HyperText Machine Language",
                "HyperText Markup Link",
            ],
            "answer": "HyperText Markup Language",
        },
        {
            "question": "What is a common way to store environment variables in Python apps?",
            "options": ["bashrc", "requirements.txt", ".env", "README.md"],
            "answer": ".env",
        },
        {
            "question": "Which Python library is commonly used for data analysis?",
            "options": ["requests", "pandas", "flask", "pytest"],
            "answer": "pandas",
        },
        {
            "question": "Which algorithmic concept does binary search depend on?",
            "options": ["sorting", "recursion", "graph traversal", "divide and conquer"],
            "answer": "divide and conquer",
        },
        {
            "question": "What is the purpose of version control?",
            "options": ["Track file changes", "Run code faster", "Create UI", "Store passwords"],
            "answer": "Track file changes",
        },
        {
            "question": "Which HTTP method is most commonly used to retrieve data?",
            "options": ["GET", "POST", "PUT", "DELETE"],
            "answer": "GET",
        },
        {
            "question": "Which of these is a machine learning library in Python?",
            "options": ["matplotlib", "scikit-learn", "selenium", "pytest"],
            "answer": "scikit-learn",
        },
        {
            "question": "What does CSS stand for?",
            "options": [
                "Cascading Style Sheets",
                "Computer Style Sheets",
                "Creative Style System",
                "Coded Style Sheets",
            ],
            "answer": "Cascading Style Sheets",
        },
    ]


def score_assessment(answers: Dict[int, str]) -> Tuple[int, int]:
    """Calculate the assessment score and return the score plus number of correct answers."""
    questions = get_assessment_questions()
    correct_count = 0
    for idx, question in enumerate(questions):
        selected = answers.get(idx)
        if selected and selected.strip().lower() == question["answer"].strip().lower():
            correct_count += 1

    score = int((correct_count / len(questions)) * 100)
    return score, correct_count


def categorize_skill_level(score: int) -> str:
    """Categorize skill level based on score thresholds."""
    if score >= 80:
        return "Advanced"
    if score >= 50:
        return "Intermediate"
    return "Beginner"
