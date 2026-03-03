class ConsistencyAgent:
    def check(self, current_chapter, events):
        issues = []
        for e in events:
            if e["chapter"] > current_chapter:
                issues.append(
                    f"Future event referenced (chapter {e['chapter']})"
                )
        return issues
