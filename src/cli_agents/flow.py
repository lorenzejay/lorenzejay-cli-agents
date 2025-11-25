from crewai.flow.flow import Flow, listen, start
from pydantic import BaseModel
from cli_agent.crews.planning_crew import PlanningCrew
from cli_agent.crews.execution_crew import ExecutionCrew
from cli_agent.utils.memory_manager import MemoryManager

class AgentState(BaseModel):
    user_input: str = ""
    memories: str = ""
    plan: str = ""
    final_output: str = ""

class CodingAgentFlow(Flow[AgentState]):

    def __init__(self, user_input: str):
        super().__init__()
        self.initial_input = user_input

    @start()
    def load_memories(self):
        print("Loading memories...")
        self.state.user_input = self.initial_input
        memory_manager = MemoryManager()
        self.state.memories = memory_manager.get_all_memories()
        print(f"Loaded memories: {len(self.state.memories)} chars")

    @listen(load_memories)
    def plan_task(self):
        print("Planning task...")
        result = PlanningCrew().crew().kickoff(inputs={
            "user_input": self.state.user_input,
            "memories": self.state.memories
        })
        self.state.plan = result.raw
        print("Plan created.")
        return result.raw

    @listen(plan_task)
    def execute_task(self, plan):
        print("Executing task...")
        result = ExecutionCrew().crew().kickoff(inputs={
            "plan": plan
        })
        self.state.final_output = result.raw
        print("Task executed.")
        return result.raw

    @listen(execute_task)
    def save_result(self, output):
        print("Finished.")
        print(output)
