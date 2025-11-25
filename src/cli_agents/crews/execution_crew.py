from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from cli_agent.tools.file_tools import FileWriteTool, FileReadTool, ListDirectoryTool
from cli_agent.tools.search_tools import GrepTool
from cli_agent.tools.todo_tools import TodoPlanningTool
from cli_agent.tools.skill_tools import SkillDiscoveryTool, SkillLoaderTool

@CrewBase
class ExecutionCrew:
    """Execution Crew"""

    @agent
    def executor(self) -> Agent:
        return Agent(
            role='Senior Software Engineer',
            goal='Implement the code changes based on the plan.',
            backstory='You are a skilled developer. You take a plan and implement it efficiently, writing clean and working code. You can explore the codebase using ls and grep, manage your own tasks using a TODO list, and load specialized skills when needed.',
            tools=[FileWriteTool(), FileReadTool(), ListDirectoryTool(), GrepTool(), TodoPlanningTool(), SkillDiscoveryTool(), SkillLoaderTool()],
            verbose=True,
            llm=LLM(model='gemini/gemini-2.5-flash')
        )

    @task
    def execute_task(self) -> Task:
        return Task(
            description='Using the following plan, implement the changes:\n{plan}\n\n1. Explore the codebase if needed using "List Directory" and "Grep Search".\n2. Check for available skills using "Discover Skills" if you need specialized knowledge (e.g. for code review).\n3. Create a TODO.md using "Manage Todo List" to track your steps.\n4. Implement the changes iteratively, updating the TODO list as you go.\n5. Write the necessary code to the files.',
            expected_output='A confirmation that the code has been written and any relevant details.',
            agent=self.executor()
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.executor()],
            tasks=[self.execute_task()],
            process=Process.sequential,
            verbose=True
        )
