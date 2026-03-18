# Retrieve agent
class RetrieveAgent:
    def __init__(self, endee):
        self.endee = endee

    def retrieve(self, query):
        return self.endee.search(query)
