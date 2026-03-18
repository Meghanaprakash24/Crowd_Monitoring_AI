from fastapi import FastAPI
from models.scene import Scene
from vector_db.endee_client import EndeeClient
from agents.ingest_agent import IngestAgent
from agents.retrieve_agent import RetrieveAgent
from agents.consistency_agent import ConsistencyAgent
from agents.plot_agent import PlotAgent

app = FastAPI(title="LoreKeeper RAG")

endee = EndeeClient()
ingest = IngestAgent(endee)
retrieve = RetrieveAgent(endee)
consistency = ConsistencyAgent()
plot = PlotAgent()

@app.post("/scene")
def submit_scene(scene: Scene):
    ingest.ingest(scene.text, scene.chapter, scene.story_time)
    events = retrieve.retrieve(scene.text)
    issues = consistency.check(scene.chapter, events)
    suggestions = plot.suggest(events)

    return {
        "issues": issues,
        "plot_suggestions": suggestions
    }
