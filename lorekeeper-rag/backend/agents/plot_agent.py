class PlotAgent:
    def suggest(self, events):
        if not events:
            return ["Introduce a mysterious disturbance in the world."]

        return [
            "Past actions are now influencing political stability.",
            "Secondary characters may exploit the current chaos."
        ]
