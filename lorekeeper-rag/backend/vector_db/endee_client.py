from typing import List, Dict
from utils.logger import logger

class EndeeClient:
    

    def __init__(self):
        self._store: List[Dict] = []

    def upsert(self, docs: List[Dict]):
        logger.info(f"Upserting {len(docs)} documents into Endee")
        self._store.extend(docs)

    def search(self, query: str, top_k: int = 5):
    logger.info(f"Searching Endee for: {query}")
    return [
        d for d in self._store
        if query.lower() in d["content"].lower()
    ][:top_k]
