from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool


@CrewBase
class NewsletterCrew:
    """Crew for generating and delivering personalized newsletter content."""

    @agent
    def content_collector(self) -> Agent:
        return Agent(
            config=self.agents_config["content_collector"],
            tools=[SerperDevTool()],
            llm=LLM(model="anthropic/claude-haiku-4-5-20251001", temperature=0.5),
            allow_delegation=False,
            inject_date=True,
            max_iter=20,
        )

    @agent
    def content_scorer(self) -> Agent:
        return Agent(
            config=self.agents_config["content_scorer"],
            llm=LLM(model="anthropic/claude-haiku-4-5-20251001", temperature=0.2),
            allow_delegation=False,
            inject_date=True,
        )

    @agent
    def newsletter_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["newsletter_writer"],
            llm=LLM(model="anthropic/claude-sonnet-4-6", temperature=0.8),
            allow_delegation=False,
            inject_date=True,
        )

    @agent
    def newsletter_sender(self) -> Agent:
        return Agent(
            config=self.agents_config["newsletter_sender"],
            apps=["gmail/send_email"],
            llm=LLM(model="anthropic/claude-haiku-4-5-20251001", temperature=0.1),
            allow_delegation=False,
            inject_date=True,
        )

    @task
    def collect_news(self) -> Task:
        return Task(config=self.tasks_config["collect_news"])

    @task
    def rank_articles(self) -> Task:
        return Task(config=self.tasks_config["rank_articles"])

    @task
    def write_newsletter(self) -> Task:
        return Task(
            config=self.tasks_config["write_newsletter"],
            markdown=True,
        )

    @task
    def send_newsletter_email(self) -> Task:
        return Task(config=self.tasks_config["send_newsletter_email"])

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
