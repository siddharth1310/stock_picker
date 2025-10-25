# In-built packages (Standard Library modules)
from typing import List

# External packages
from crewai_tools import SerperDevTool
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.memory.storage.rag_storage import RAGStorage
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai.memory import LongTermMemory, ShortTermMemory, EntityMemory
from crewai.memory.storage.ltm_sqlite_storage import LTMSQLiteStorage

# Our Own Imports
from .tools.push_notification_tool import PushNotificationTool
from .tools.send_email_tool import SendMail
from .schemas import CompanyResearchList, FinalResponse, FinalResult, MultiChannelContent, SendEmailResponse, SendMobileAppResponse, TrendingCompaniesList

@CrewBase
class StockPicker():
    """StockPicker crew"""

    agents : List[BaseAgent]
    tasks : List[Task]
    
    #---------AGENTS---------#
    @agent
    def trending_company_finder(self) -> Agent:
        return Agent(config = self.agents_config["trending_company_finder"], tools = [SerperDevTool()], verbose = True)
    
    @agent
    def financial_researcher(self) -> Agent:
        return Agent(config = self.agents_config["financial_researcher"], tools = [SerperDevTool()], verbose = True)
    
    @agent
    def stock_picker(self) -> Agent:
        return Agent(config = self.agents_config["stock_picker"], verbose = True)
    
    @agent
    def multi_channel_content_creator(self) -> Agent:
        return Agent(config = self.agents_config["multi_channel_content_creator"], verbose = True)
    
    @agent
    def mail_sender(self) -> Agent:
        return Agent(config = self.agents_config["mail_sender"], tools = [SendMail()], verbose = True)
    
    @agent
    def mobile_app_notification_sender(self) -> Agent:
        return Agent(config = self.agents_config["mobile_app_notification_sender"], tools = [PushNotificationTool()], verbose = True)
    
    @agent
    def final_result_aggregator(self) -> Agent:
        return Agent(config = self.agents_config["final_result_aggregator"], verbose = True)
    
    #---------TASKS---------#
    @task
    def find_trending_companies(self) -> Task:
        return Task(config = self.tasks_config["find_trending_companies"], output_pydantic = TrendingCompaniesList)

    @task
    def research_trending_companies(self) -> Task:
        return Task(config = self.tasks_config["research_trending_companies"], output_pydantic = CompanyResearchList)
    
    @task
    def pick_best_company(self) -> Task:
        return Task(config = self.tasks_config["pick_best_company"], output_pydantic = FinalResult)
    
    @task
    def content_composition(self) -> Task:
        return Task(config = self.tasks_config["content_composition"], output_pydantic = MultiChannelContent)
    
    @task
    def send_email(self) -> Task:
        return Task(config = self.tasks_config["send_email"], output_pydantic = SendEmailResponse)
    
    @task
    def send_mobile_notification(self) -> Task:
        return Task(config = self.tasks_config["send_mobile_notification"], output_pydantic = SendMobileAppResponse)
    
    @task
    def aggregate_final_result(self) -> Task:
        return Task(config = self.tasks_config["aggregate_final_result"], output_pydantic = FinalResponse)
    
    #---------CREW---------#
    @crew
    def crew(self) -> Crew:
        """Creates the StockPicker crew"""
        
        return Crew(agents = self.agents, tasks = self.tasks, process = Process.sequential, verbose = True)
