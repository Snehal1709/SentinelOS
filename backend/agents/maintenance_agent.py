class MaintenanceAgent:

    def analyze(self, risk):

        level = risk["level"]

        if level == "LOW":
            return "Equipment operating normally."

        elif level == "MEDIUM":
            return "Schedule preventive maintenance."

        elif level == "HIGH":
            return "Inspect gas pipelines and pressure valves."

        else:
            return "Emergency shutdown and inspect all critical equipment."