from dotenv import load_dotenv

load_dotenv()
from langchain_groq import ChatGroq

from states import *
from prompts import *
from tools import *

from langgraph.constants import END
from langgraph.graph import StateGraph
from langgraph.prebuilt import create_react_agent



llm = ChatGroq(
    model = "openai/gpt-oss-120b",
)



def planner(state: dict) -> dict:
    """Planner agent"""

    print("\n I am the PLANNER agent. I will convert the user prompt into a COMPLETE software engineering project plan.\n")
    user_prompt = state["user_prompt"]
    resp = llm.with_structured_output(Plan).invoke(planner_prompt(user_prompt))
    print("\n I have created a plan for the user\n -----------------------\n")
    return {"plan": resp}



def architect(state: dict) -> dict:
    """Architect agent"""
    print("\n I am the ARCHITECT agent. I will break the project plan down into explicit engineering tasks.\n")
    plan: Plan = state["plan"]
    architect_prompt = get_architect_prompt(plan = plan.model_dump_json())
    resp = llm.with_structured_output(TaskPlan).invoke(architect_prompt)
    resp.plan = plan
    print("\n I have created a task plan for the user\n -----------------------\n")
    return {"task_plan": resp}


def coder_agent(state: dict) -> dict:
    """Coder agent"""
    
    coder_state: CoderState | None = state.get("coder_state")

    if coder_state is None:
        coder_state = CoderState(task_plan=state["task_plan"], current_step_idx=0)


    steps = coder_state.task_plan.implementation_steps

    if coder_state.current_step_idx>=len(steps):
        return {"coder_state": coder_state, "status":"DONE"}
    
    print(f"\n I am the CODER agent. Coding the file : {steps[coder_state.current_step_idx].filepath} \n")
    
    current_task = steps[coder_state.current_step_idx]
    existing_content = read_file.run(current_task.filepath)

    system_prompt = coder_system_prompt()
    user_prompt = (
        f"Task: {current_task.task_description}\n"
        f"File: {current_task.filepath}\n"
        f"Existing content:\n{existing_content}\n"
        "Use write_file(path, content) to save your changes."
    )

    coder_tools = [read_file, write_file, list_files, get_current_directory]
    react_agent = create_react_agent(llm, coder_tools)

    react_agent.invoke({"messages": [{"role": "system", "content": system_prompt},
                                     {"role": "user", "content": user_prompt}]})

    coder_state.current_step_idx += 1
    return {"coder_state": coder_state}



graph = StateGraph(dict)
graph.add_node("planner", planner)
graph.add_node("architect", architect)
graph.set_entry_point("planner")
graph.add_edge("planner", "architect")
graph.add_node("coder", coder_agent)
graph.add_edge("architect", "coder")

graph.add_conditional_edges(
    "coder",
    lambda s: "END" if s.get("status") == "DONE" else "coder",
    {"END": END, "coder": "coder"}
)
agent = graph.compile()

if __name__ == "__main__":

    user_prompt = input("I am small brain coder, I can create a small web application for you. What is your goal? : \n")

    resp = agent.invoke({"user_prompt": user_prompt})


