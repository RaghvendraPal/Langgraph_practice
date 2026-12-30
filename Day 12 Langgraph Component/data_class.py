# We can also use DataClass for the state schema, 
# which provides a more structured and type-safe way to define the state.

from dataclasses import dataclass
import random
from typing import Literal

@dataclass
class DataClassStateSchema:
    name: str
    game: Literal["cricket", "badminton"] | None = None

def play_game(state: DataClassStateSchema) -> dict[str, str]:
    print(f"{state.name} is playing.")
    return {}

def cricket_game(state: DataClassStateSchema) -> DataClassStateSchema:
    return DataClassStateSchema(name=state.name, game="cricket")

def badminton_game(state: DataClassStateSchema) -> DataClassStateSchema:
    return DataClassStateSchema(name=state.name, game="badminton")

def decide_game(
    state: DataClassStateSchema,
) -> Literal["cricket_game", "badminton_game"]:
    return random.choice(["cricket_game", "badminton_game"])


from langgraph.graph import StateGraph, START, END

graph = StateGraph(DataClassStateSchema)
graph.add_node("play_game", play_game)
graph.add_node("cricket_game", cricket_game)
graph.add_node("badminton_game", badminton_game)

graph.add_edge(START, "play_game")
graph.add_conditional_edges("play_game", decide_game)
graph.add_edge("cricket_game", END)
graph.add_edge("badminton_game", END)

compiled_graph = graph.compile()

print(compiled_graph.invoke({"name": "Raghav", "game": None}))
print(compiled_graph.invoke({"name": 123, "game": None}))