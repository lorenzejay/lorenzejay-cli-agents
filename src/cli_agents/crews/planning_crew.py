from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import EXASearchTool, ScrapeWebsiteTool
from pydantic import BaseModel


class PlannerOutputs(BaseModel):
    plan: str
    knowledge_gaps: list[str]


@CrewBase
class PlanningCrew:
    """Planning Crew"""

    # Since we are doing a simple implementation without the full crewai project structure with yamls for now,
    # I will define agents and tasks inline for simplicity and self-containment,
    # or I can stick to the pattern.
    # Let's define them inline to avoid too many files for this initial plan.

    @agent
    def planner(self) -> Agent:
        return Agent(
            role="Senior Technical Planner",
            goal="Create a solid initial implementation plan based on internal knowledge and project memories.",
            backstory="You are an expert software architect. You rely on your deep knowledge of best practices and the provided project memories to draft a plan. You do not have internet access, so you identify what you know and flag what requires external research.",
            verbose=True,
            llm=LLM(model="gemini/gemini-2.5-flash"),
            allow_delegation=False,
        )

    @agent
    def researcher(self) -> Agent:
        return Agent(
            role="Technical Researcher",
            goal="Validate the draft plan and fill in any knowledge gaps using web research.",
            backstory="You are a resourceful technical researcher. You review draft plans. If the planner identified gaps or if you see usage of unknown libraries, you use your web tools to find the documentation and refine the plan to be accurate and actionable.",
            verbose=True,
            llm=LLM(model="gemini/gemini-2.5-pro"),
            tools=[EXASearchTool(), ScrapeWebsiteTool()],
        )

    @task
    def draft_plan_task(self) -> Task:
        return Task(
            description='Analyze the user request: "{user_input}"\n\nConsider these project memories/conventions:\n{memories}\n\nCreate a preliminary step-by-step implementation plan. If you are unsure about specific library details or new features, explicitly note them as "REQUIRES RESEARCH" in the plan.',
            expected_output="A draft implementation plan with potential knowledge gaps identified.",
            agent=self.planner(),
            output_pydantic=PlannerOutputs,
        )

    @task
    def refine_plan_task(self) -> Task:
        return Task(
            description='Review the draft plan from the Planner.\n\n1. Identify any "REQUIRES RESEARCH" items or potential hallucinations.\n2. Use EXASearchTool and ScrapeWebsiteTool to find the missing information.\n3. Update the plan with the correct details, API usages, and file paths.\n4. Ensure the final plan is complete and ready for execution.',
            expected_output="A detailed and verified implementation plan including file paths and code changes.",
            agent=self.researcher(),
            context=[self.draft_plan_task()],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.planner(), self.researcher()],
            tasks=[self.draft_plan_task(), self.refine_plan_task()],
            process=Process.sequential,
            verbose=True,
            stream=True,
        )


if __name__ == "__main__":
    crew = PlanningCrew().crew()
    result = crew.kickoff(
        inputs={
            "user_input": "Create a python script that fetches the latest news about AI using requests and beautifulsoup",
            "memories": "",
        }
    )
