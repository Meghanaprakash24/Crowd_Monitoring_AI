from utils.chunker import chunk_text
from utils.logger import logger

class IngestAgent:
    def __init__(self, endee):
        self.endee = endee

    def ingest(self, text, chapter, time):
        chunks = chunk_text(text)

        docs = [{
            "content": c,
            "chapter": chapter,
            "story_time": time
        } for c in chunks]

        logger.info(f"Ingesting scene (chapter {chapter})")
        self.endee.upsert(docs)
