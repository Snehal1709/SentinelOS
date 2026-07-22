class OperationsAgent:

    def analyze(self, risk):

        level = risk["level"]

        if level == "LOW":
            return "Continue production."

        elif level == "MEDIUM":
            return "Continue with caution."

        elif level == "HIGH":
            return "Reduce production capacity."

        else:
            return "Stop all operations immediately."