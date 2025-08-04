from langgraph.graph import StateGraph, END
from app.model.state.model_state import LangraphState
from app.nodes.chat import generate_content
from app.nodes.language import translate_content
from app.nodes.seo import seo_feedback_content
from app.nodes.critique import critique_content

# Step node function wrappers
def generate_node(state):
    state.draft = generate_content(state)
    return state

def critique_node(state):
    state.Critique = critique_content(state)
    return state

def seo_node(state):
    state.Seo = seo_feedback_content(state)
    return state

def translate_node(state):
    state.multi_lingual_output = translate_content(state)
    return state

# Create LangGraph flow definition
def create_langgraph_workflow():
    workflow = StateGraph(LangraphState)

    # Add nodes (steps in the pipeline)
    workflow.add_node("generate", generate_node)
    workflow.add_node("critique", critique_node)
    workflow.add_node("seo", seo_node)
    workflow.add_node("translate", translate_node)

    # Set starting point
    workflow.set_entry_point("generate")

    # Define flow (edges)
    workflow.add_edge("generate", "critique")
    workflow.add_edge("critique", "seo")
    workflow.add_edge("seo", "translate")
    workflow.add_edge("translate", END)

    # Compile and return graph
    return workflow.compile()

# Compiled graph instance
langgraph_pipeline = create_langgraph_workflow()
