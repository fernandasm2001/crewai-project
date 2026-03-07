from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class OnboardingCrew:
    """Crew for conducting the newsletter onboarding interview via chat."""

    @agent
    def interview_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["interview_agent"],
            llm=LLM(model="anthropic/claude-sonnet-4-6", temperature=0.7),
            allow_delegation=False,
            inject_date=True,
        )

    @task
    def interview_task(self) -> Task:
        return Task(
            config=self.tasks_config["interview_task"],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="anthropic/claude-sonnet-4-6", temperature=0.7),
        )
