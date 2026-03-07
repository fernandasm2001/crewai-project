import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	FileReadTool,
	SerperDevTool
)





@CrewBase
class MiraGoogleSheetsNewsletterAutomationCrew:
    """MiraGoogleSheetsNewsletterAutomation crew"""

    
    @agent
    def profile_manager(self) -> Agent:
        
        return Agent(
            config=self.agents_config["profile_manager"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="anthropic/claude-haiku-4-5-20251001",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def content_collector(self) -> Agent:
        
        return Agent(
            config=self.agents_config["content_collector"],
            
            
            tools=[				SerperDevTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="anthropic/claude-haiku-4-5-20251001",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def content_scorer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["content_scorer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="anthropic/claude-haiku-4-5-20251001",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def newsletter_writer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["newsletter_writer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="anthropic/claude-haiku-4-5-20251001",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def feedback_analyst(self) -> Agent:
        
        return Agent(
            config=self.agents_config["feedback_analyst"],
            
            
            tools=[				FileReadTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="anthropic/claude-haiku-4-5-20251001",
                temperature=0.7,
                
            ),
            
        )
    
    @agent
    def schedule_monitor(self) -> Agent:
        
        return Agent(
            config=self.agents_config["schedule_monitor"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="anthropic/claude-haiku-4-5-20251001",
                temperature=0.7,
                
            ),
            
        )
    

    
    @task
    def schedule_management(self) -> Task:
        return Task(
            config=self.tasks_config["schedule_management"],
            markdown=False,
            
            
        )
    
    @task
    def user_profile_onboarding(self) -> Task:
        return Task(
            config=self.tasks_config["user_profile_onboarding"],
            markdown=False,
            
            
        )
    
    @task
    def collect_relevant_news_content(self) -> Task:
        return Task(
            config=self.tasks_config["collect_relevant_news_content"],
            markdown=False,
            
            
        )
    
    @task
    def score_and_rank_articles(self) -> Task:
        return Task(
            config=self.tasks_config["score_and_rank_articles"],
            markdown=False,
            
            
        )
    
    @task
    def generate_personalized_newsletter(self) -> Task:
        return Task(
            config=self.tasks_config["generate_personalized_newsletter"],
            markdown=False,
            
            
        )
    
    @task
    def collect_user_feedback(self) -> Task:
        return Task(
            config=self.tasks_config["collect_user_feedback"],
            markdown=False,
            
            
        )
    
    @task
    def update_user_profile(self) -> Task:
        return Task(
            config=self.tasks_config["update_user_profile"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the MiraGoogleSheetsNewsletterAutomation crew"""
        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            chat_llm=LLM(model="anthropic/claude-haiku-4-5-20251001"),
        )


