# Tests for retrieve
from vector_db.endee_client import EndeeClient
from agents.retrieve_agent import RetrieveAgent

def test_retrieve():
    db = EndeeClient()
    db.upsert([{"content": "Great war", "chapter": 1}])

    agent = RetrieveAgent(db)
    results = agent.retrieve("war")

    assert len(results) == 1
