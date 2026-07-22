class SafetyAgent:

    def analyze(self, risk):

        level = risk["level"]

        if level == "LOW":
            return "All safety conditions are normal."

        elif level == "MEDIUM":
            return "Increase monitoring and ensure workers wear PPE."

        elif level == "HIGH":
            return "Raise safety alert and restrict access to hazardous area."

        else:
            return "Immediate evacuation required. Activate emergency response."