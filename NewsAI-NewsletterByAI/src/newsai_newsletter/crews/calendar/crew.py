from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class CalendarCrew:
    """Crew for creating the recurring Google Calendar newsletter schedule."""

    @agent
    def calendar_manager(self) -> Agent:
        return Agent(
            config=self.agents_config["calendar_manager"],
            apps=["google_calendar/create_event"],
            llm=LLM(model="anthropic/claude-haiku-4-5-20251001", temperature=0.2),
            allow_delegation=False,
            inject_date=True,
        )

    @task
    def create_newsletter_schedule(self) -> Task:
        return Task(
            config=self.tasks_config["create_newsletter_schedule"],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
