#!/usr/bin/env python
"""Entry points for running the ResearchCrew during development.

Keep this file minimal: it provides small helper functions used by
maintainers to kickoff, train, replay, or test the crew locally.
"""
import sys
import warnings
from datetime import datetime

from research_crew.crew import ResearchCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run() -> None:
    """Interactive kickoff.

    Reads a topic from stdin and calls `kickoff` with interpolated inputs.
    """
    research_topic = input("Enter the research topic: ")
    inputs = {"topic": research_topic, "current_year": str(datetime.now().year)}

    ResearchCrew().crew().kickoff(inputs=inputs)


def train() -> None:
    """Train helper.

    Usage: `python -m research_crew.main train <n_iterations> <out_filename>`
    """
    inputs = {"topic": "AI LLMs", "current_year": str(datetime.now().year)}
    ResearchCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)


def replay() -> None:
    """Replay helper.

    Usage: `python -m research_crew.main replay <task_id>`
    """
    ResearchCrew().crew().replay(task_id=sys.argv[1])


def test() -> None:
    """Test helper.

    Usage: `python -m research_crew.main test <n_iterations> <eval_llm>`
    """
    inputs = {"topic": "AI LLMs", "current_year": str(datetime.now().year)}
    ResearchCrew().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)
