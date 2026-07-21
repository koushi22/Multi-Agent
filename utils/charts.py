from typing import List
import plotly.graph_objects as go
import pandas as pd


def build_progress_bar(progress_percentage: float) -> go.Figure:
    """Build a horizontal progress bar figure for the dashboard."""
    figure = go.Figure(
        go.Bar(
            x=[progress_percentage],
            y=["Progress"],
            orientation="h",
            marker_color="#4CAF50",
            text=[f"{progress_percentage:.1f}%"],
            textposition="inside",
        )
    )
    figure.update_layout(
        xaxis=dict(range=[0, 100], showgrid=False, showticklabels=False),
        yaxis=dict(showgrid=False, showticklabels=False),
        height=180,
        margin=dict(l=0, r=0, t=10, b=10),
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return figure


def build_quiz_score_chart(quiz_scores: List[int]) -> go.Figure:
    """Create a line chart showing quiz score history."""
    if not quiz_scores:
        quiz_scores = [0]

    df = pd.DataFrame({"Attempt": list(range(1, len(quiz_scores) + 1)), "Score": quiz_scores})
    figure = go.Figure(
        go.Scatter(
            x=df["Attempt"],
            y=df["Score"],
            mode="lines+markers",
            line=dict(color="#1f77b4", width=3),
            marker=dict(size=8),
        )
    )
    figure.update_layout(
        xaxis_title="Attempt",
        yaxis_title="Score (%)",
        yaxis=dict(range=[0, 100]),
        template="plotly_white",
        margin=dict(l=20, r=20, t=30, b=20),
    )
    return figure


def build_topic_completion_pie(completed_topics: List[str], total_topics: int) -> go.Figure:
    """Create a pie chart displaying topic completion ratio."""
    completed_count = len(completed_topics)
    remaining = max(total_topics - completed_count, 0)
    figure = go.Figure(
        go.Pie(
            labels=["Completed", "Remaining"],
            values=[completed_count, remaining],
            hole=0.55,
            marker_colors=["#4CAF50", "#E0E0E0"],
        )
    )
    figure.update_layout(margin=dict(l=0, r=0, t=20, b=0), showlegend=True)
    return figure
