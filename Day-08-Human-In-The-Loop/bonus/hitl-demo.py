from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import interrupt, Command # new thing to import
 
# 1. Define State
class State(TypedDict):
    action: str
    result: str
 
# 2. Define Nodes
def ask_human(state: State):
    # Pause and ask the user
    answer = interrupt(f"Allow action: '{state['action']}'? (yes/no)")
    
    if answer.lower() == "yes":
        # Jump directly to the 'execute' node
        return Command(goto="execute")
    else:
        # Jump directly to the 'cancel' node
        return Command(goto="cancel")
 
def execute_action(state: State):
    return {"result": f"Executed: {state['action']}"}
 
def cancel_action(state: State):
    return {"result": "Action was cancelled by user."}
 
# 3. Build Graph
builder = StateGraph(State)
builder.add_node("ask_human", ask_human)
builder.add_node("execute", execute_action)
builder.add_node("cancel", cancel_action)
 
builder.add_edge(START, "ask_human") #interrupt
builder.add_edge("execute", END)
builder.add_edge("cancel", END)
 
# Checkpointer is REQUIRED for interrupt() to work
memory = MemorySaver()
graph = builder.compile(checkpointer=memory)
 
# --- RUNNING THE WORKFLOW ---
 
# Thread ID tracks this specific session
config = {"configurable": {"thread_id": "session_1"}}
 
# Step A: Start the graph. It will run until it hits interrupt() and pause.
paused_output = graph.invoke({"action": "Delete database"}, config=config)
 
# Inspect the interrupt message sent to the human
print("Paused! Prompt for human:", paused_output["__interrupt__"][0].value)
 
# Step B: Resume the graph using Command(resume=...)
final_output = graph.invoke(Command(resume="yes"), config=config)
print("Final Result:", final_output["result"])