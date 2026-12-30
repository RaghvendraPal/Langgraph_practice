from pathlib import Path
import random
from typing import Literal, NotRequired, TypedDict


# So the datatype is a TypedDict, which is a dictionary with specific keys and value types. 
# The TypedDict allows us to define the structure of the state that will be passed between 
# the nodes in the graph. In this case, the state has two keys: 
# "name" (a string) and 
# "game" (an optional string that can be either "cricket" or "badminton").
# But if you will pass different data typpe in str, it will not give any error'

class TypeDictStateSchema(TypedDict):
    name: str
    game: NotRequired[Literal["cricket", "badminton"]]


def play_game(state: TypeDictStateSchema) -> dict[str, str]:
    print(f"{state['name']} is playing.")
    return {}

def cricket_game(state: TypeDictStateSchema) -> TypeDictStateSchema:
    return {"name": state["name"], "game": "cricket"}

def badminton_game(state: TypeDictStateSchema) -> TypeDictStateSchema:
    return {"name": state["name"], "game": "badminton"}

def decide_game(
    state: TypeDictStateSchema,
) -> Literal["cricket_game", "badminton_game"]:
    return random.choice(["cricket_game", "badminton_game"])

from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END

graph = StateGraph(TypeDictStateSchema)
graph.add_node("play_game", play_game)
graph.add_node("cricket_game", cricket_game)
graph.add_node("badminton_game", badminton_game)

graph.add_edge(START, "play_game")
graph.add_conditional_edges("play_game", decide_game)
graph.add_edge("cricket_game", END)
graph.add_edge("badminton_game", END)

compiled_graph = graph.compile()
graph_png = compiled_graph.get_graph().draw_mermaid_png()
image_path = Path(__file__).with_name("state_schema_with_dataclass.png")
# image_path.write_bytes(graph_png)
# display(Image(data=graph_png))
print(f"Graph image saved to: {image_path}")

print(compiled_graph.invoke({"name": "Raghav"}))
print(compiled_graph.invoke({"name": 123}))  # This will not raise an error, but it is not type-safe