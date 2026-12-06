from langgraph.graph import StateGraph

def build_tutor_agent():
    graph = StateGraph(...)
    # TODO: node 1 - fetch_weak_topics (decide what to quiz on)
    # TODO: node 2 - generate_case (RAG-grounded case creation)
    # TODO: node 3 - waitfor students answer (flask handles this turn)
    # TODO: node 4 - grade answer + explain via retrieved source
    # TODO: node 5 - update performance features, decide next difficulty

    return graph.compile()