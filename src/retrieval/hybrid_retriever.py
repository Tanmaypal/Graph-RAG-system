from src.retrieval.graph_store import graph
def graph_search(query):
    words = query.lower().split()
    result = []
    for w in words:
        if w in graph:
            result.extend(graph[w])
    return result

def hybrid_search(query, retriever):
    docs = retriever.get_relevant_documents(query)
    return docs, graph_search(query)
