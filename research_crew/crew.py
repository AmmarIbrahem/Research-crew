from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List
from crewai_tools import BraveSearchTool


@CrewBase
class ResearchCrew:
    """Crew wiring for agents and tasks.

    Keep this file focused on wiring configuration -> runtime objects. Do not
    perform heavy I/O or long-running initialization at import time.
    """

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def researcher(self) -> Agent:
        """Agent factory for the 'researcher' agent.

        Returns an Agent configured from `agents_config['researcher']` and
        registered tools. Modify only to add/remove tools or change wiring.
        """
        return Agent(
            config=self.agents_config['researcher'],  # type: ignore[index]
            verbose=True,
            tools=[BraveSearchTool()],
        )

    @agent
    def reporting_analyst(self) -> Agent:
        """Agent factory for the reporting analyst."""
        return Agent(
            config=self.agents_config['reporting_analyst'],  # type: ignore[index]
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        """Create the research task from config."""
        return Task(
            config=self.tasks_config['research_task'],  # type: ignore[index]
        )

    @task
    def reporting_task(self) -> Task:
        """Create reporting task and set output file."""
        return Task(
            config=self.tasks_config['reporting_task'],  # type: ignore[index]
            output_file="report.md",
        )

    @crew
    def crew(self) -> Crew:
        """Compose Crew with agents, tasks and process model.

        process: Process.sequential by default. Switch to hierarchical only
        if task orchestration requires parent-child task relationships.
        """
        return Crew(
            agents=self.agents,  # created by @agent
            tasks=self.tasks,  # created by @task
            process=Process.sequential,
            verbose=True,
        )
