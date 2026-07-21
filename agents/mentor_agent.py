import os
from typing import Dict, List, Optional

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
openai_client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


def create_mentor_prompt(user_name: str, question: str, skill_level: str, question_type: str) -> str:
    """Build a mentor prompt to generate guidance for a user question."""
    return (
        f"You are an expert AI mentor guiding {user_name}. "
        f"The learner is at an {skill_level.lower()} level and asked a {question_type.lower()} question. "
        "Answer clearly, provide examples, and keep the tone supportive and motivating. "
        f"User question: {question}"
    )


def generate_quiz_question(topic: str) -> Dict[str, str]:
    """Return a simple quiz question for a topic."""
    quiz_bank = {
        "Python Basics": {
            "question": "What is the keyword used to define a function in Python?",
            "answer": "def",
        },
        "OOP": {
            "question": "Which OOP concept allows a child class to extend a parent class?",
            "answer": "Inheritance",
        },
        "Data Structures": {
            "question": "Name one Python built-in collection type used for ordered data.",
            "answer": "list",
        },
        "Web Development": {
            "question": "What does HTML stand for?",
            "answer": "HyperText Markup Language",
        },
    }
    return quiz_bank.get(topic, {
        "question": f"Explain the primary goal of {topic} in your own words.",
        "answer": "Answer will vary depending on topic.",
    })


def summarize_conversation_history(chat_history: List[Dict[str, str]]) -> str:
    """Create a short summary of the user's chat history for context."""
    if not chat_history:
        return "No prior conversations exist yet."
    last_messages = chat_history[-5:]
    summary_lines = [f"{entry['role'].capitalize()}: {entry['message']}" for entry in last_messages]
    return "\n".join(summary_lines)


def get_mentor_tips(skill_level: str, question_type: str) -> List[str]:
    """Return mentor tips based on skill level and question type."""
    tips = [
        "Break down complex ideas into smaller steps.",
        "Practice by writing code and experimenting with examples.",
        "Ask follow-up questions whenever something is unclear.",
    ]

    if skill_level == "Beginner":
        tips.append("Start with simple examples and build up from there.")
    elif skill_level == "Intermediate":
        tips.append("Try applying concepts to a mini-project or coding challenge.")
    else:
        tips.append("Focus on architecture and optimization as you refine your solutions.")

    if question_type.lower() == "interview":
        tips.append("Frame your answers with the problem, approach, and trade-offs.")
    elif question_type.lower() == "quiz":
        tips.append("Read the question carefully and test each edge case mentally.")

    return tips


def generate_local_answer(question: str, skill_level: str, question_type: str) -> str:
    """Generate a local mentor answer when OpenAI is unavailable."""
    normalized = question.strip().lower()

    if "function" in normalized:
        return (
            "In Python, a function is a reusable block of code that performs a specific task. "
            "You define it with the `def` keyword, give it a name, and call it when you want to run it."
        )
    if "class" in normalized and "object" in normalized:
        return (
            "A class is a blueprint for objects, and an object is an instance of that blueprint. "
            "Classes define data and behavior, while objects hold actual values and can perform actions."
        )
    if "list" in normalized and "tuple" in normalized:
        return (
            "Both lists and tuples are ordered collections in Python. "
            "Lists are mutable so you can change them, while tuples are immutable and cannot be changed after creation."
        )
    if "list" in normalized:
        return (
            "A Python list is an ordered collection of items that can be modified. "
            "You can add, remove, and change elements in a list as needed."
        )
    if "tuple" in normalized:
        return (
            "A tuple is an ordered collection like a list, but it is immutable. "
            "Tuples are useful when you want a fixed sequence of values that should not change."
        )
    if "dictionary" in normalized or "dict" in normalized:
        return (
            "A dictionary stores key-value pairs. "
            "You can quickly look up a value by using its unique key."
        )
    if "oop" in normalized or "object oriented" in normalized:
        return (
            "Object-oriented programming organizes code around classes and objects. "
            "It uses principles like encapsulation, inheritance, and polymorphism to structure programs."
        )
    if "algorithm" in normalized:
        return (
            "An algorithm is a sequence of steps for solving a problem. "
            "Good algorithms are clear, efficient, and easy to follow."
        )
    if "api" in normalized or "endpoint" in normalized:
        return (
            "An API lets different programs talk to each other. "
            "An endpoint is a specific URL where one system can request data from another."
        )
    if "html" in normalized or "css" in normalized or "web development" in normalized:
        return (
            "Web development uses HTML for structure, CSS for styling, and often JavaScript for behavior. "
            "These technologies work together to create interactive web pages."
        )

    return (
        "I am currently using a local fallback mode. "
        "Here is a helpful tip: break the problem into small steps, build a simple example, and test each part. "
        "If you ask a more specific question, I can give a more detailed answer."
    )


def is_openai_configured() -> bool:
    """Return whether the OpenAI API key is configured."""
    return bool(OPENAI_API_KEY)


def build_openai_messages(
    user_name: str,
    question: str,
    skill_level: str,
    question_type: str,
    chat_history: List[Dict[str, str]],
) -> List[Dict[str, str]]:
    """Build a list of chat messages for the OpenAI API."""
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful AI learning mentor. Answer user questions in a clear, encouraging, and beginner-friendly way. "
                "If the question is technical, provide examples and simple explanations."
            ),
        },
        {
            "role": "assistant",
            "content": (
                "The learner is currently at the skill level described below and is asking for study support."
            ),
        },
        {
            "role": "user",
            "content": create_mentor_prompt(user_name, question, skill_level, question_type),
        },
    ]

    for entry in chat_history[-5:]:
        if entry["role"] in {"user", "assistant"}:
            messages.append({"role": entry["role"], "content": entry["message"]})

    return messages


def get_openai_mentor_response(
    user_name: str,
    question: str,
    chat_history: List[Dict[str, str]],
    skill_level: str,
    question_type: str,
) -> Dict[str, str]:
    """Send the mentor question to OpenAI and return success state plus the assistant content."""
    if not openai_client:
        return {
            "success": False,
            "content": "OpenAI API key is not configured. Please set OPENAI_API_KEY in .env.",
        }

    messages = build_openai_messages(user_name, question, skill_level, question_type, chat_history)
    try:
        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            temperature=0.7,
            max_tokens=500,
        )
        content = response.choices[0].message.content.strip()
        return {"success": True, "content": content, "fallback": False}
    except Exception as exc:
        local_answer = generate_local_answer(question, skill_level, question_type)
        note = (
            "OpenAI is unavailable. Using a local fallback answer instead. "
            "Please check your API key, quota, or network connection."
        )
        return {
            "success": True,
            "content": local_answer,
            "fallback": True,
            "note": note,
            "error": str(exc),
        }
