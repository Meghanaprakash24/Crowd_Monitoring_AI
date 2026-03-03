# RAG generator
class RAGGenerator:
    def generate(self, query, docs):
        context = "\n".join(d["content"] for d in docs)
        return f"Q: {query}\nContext:\n{context}"
