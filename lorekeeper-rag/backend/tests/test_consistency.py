# Tests for consistency
from agents.consistency_agent import ConsistencyAgent

def test_future_event():
    agent = ConsistencyAgent()
    issues = agent.check(
        1,
        [{"content": "City falls", "chapter": 3}]
    )
    assert len(issues) == 1
