from pydantic import BaseModel
from langgraph.graph import StateGraph, START, END
from typing import Literal
import random

class StateSchema(BaseModel):
    name: str
    game: str 

def play_game(state: StateSchema) -> dict[str, str]:
    print(f"{state.name} is playing.")
    return {}

def cricket_game(state: StateSchema) -> dict[str, str]:
    return {"name": state.name, "game": "cricket"}

def badminton_game(state: StateSchema) -> dict[str, str]:
    return {"name": state.name, "game": "badminton"}

def decide_game(
    state: StateSchema,
) -> Literal["cricket_game", "badminton_game"]:
    return random.choice(["cricket_game", "badminton_game"])

graph = StateGraph(StateSchema)
graph.add_node("play_game", play_game)
graph.add_node("cricket_game", cricket_game)
graph.add_node("badminton_game", badminton_game)

graph.add_edge(START, "play_game")
graph.add_conditional_edges("play_game", decide_game)
graph.add_edge("cricket_game", END)
graph.add_edge("badminton_game", END)

compiled_graph = graph.compile()

print(compiled_graph.invoke({"name": "Raghav", "game": "None"}))
print(compiled_graph.invoke({"name": 123, "game": "None"}))