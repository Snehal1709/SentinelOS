# ============================================================
# AEGIS AI - INDUSTRIAL PREVENTION SCENARIOS
# ============================================================
#
# IMPORTANT:
# These are reconstructed AI prevention scenarios inspired by
# real industrial hazards/incidents.
#
# Sensor values below are SIMULATED for demonstration and
# are NOT claimed to be actual plant telemetry.
# ============================================================


SCENARIOS = {

    # ========================================================
    # SCENARIO 1
    # VISAKHAPATNAM STEEL PLANT
    # ========================================================

    "vizag_steel": {

        "name": "Visakhapatnam Steel Plant",

        "location": "Visakhapatnam, Andhra Pradesh",

        "scenario_title":
            "Gas Accumulation + Hot Work Interaction",

        "scenario_type":
            "Reconstructed Prevention Scenario",

        "description":
            "Demonstrates how increasing gas concentration, "
            "hot-work activity, maintenance overlap and worker "
            "exposure can combine into a critical industrial "
            "safety condition.",

        "states": [

            {
                "tick": 0,
                "time": "09:00",

                "gas": 10,
                "temperature": 40,
                "pressure": 45,
                "workers": 2,

                "hot_work": False,
                "maintenance": False,

                "event":
                    "Normal plant operation",

                "risk_probability": 5.0,
                "risk_level": "LOW",

                "prediction_probability": 20.0,
                "prediction_level": "LOW",

                "time_to_critical":
                    "15+ minutes",

                "trend":
                    "STABLE",

                "causal_factors": [
                    "Gas concentration within normal simulated range",
                    "No hot-work activity detected",
                    "Low personnel exposure",
                ],

                "recommended_action":
                    "Continue standard monitoring.",

            },


            {
                "tick": 1,
                "time": "09:05",

                "gas": 20,
                "temperature": 42,
                "pressure": 50,
                "workers": 4,

                "hot_work": False,
                "maintenance": False,

                "event":
                    "Gas concentration beginning to rise",

                "risk_probability": 20.0,
                "risk_level": "LOW",

                "prediction_probability": 55.0,
                "prediction_level": "MEDIUM",

                "time_to_critical":
                    "10 minutes",

                "trend":
                    "RISING",

                "causal_factors": [
                    "Gas concentration increasing",
                    "Pressure trend increasing",
                    "Worker exposure increasing",
                ],

                "recommended_action":
                    "Increase atmospheric monitoring and investigate "
                    "the source of the rising gas concentration.",

            },


            {
                "tick": 2,
                "time": "09:10",

                "gas": 35,
                "temperature": 46,
                "pressure": 60,
                "workers": 6,

                "hot_work": True,
                "maintenance": True,

                "event":
                    "Hot work initiated during elevated gas conditions",

                "risk_probability": 55.0,
                "risk_level": "MEDIUM",

                "prediction_probability": 90.0,
                "prediction_level": "CRITICAL",

                "time_to_critical":
                    "5 minutes",

                "trend":
                    "ESCALATING",

                "causal_factors": [
                    "Gas concentration continuing to rise",
                    "Hot-work ignition source active",
                    "Maintenance activity overlapping operations",
                    "Six workers exposed in the simulated work zone",
                    "Pressure and temperature trending upward",
                ],

                "recommended_action":
                    "Suspend hot-work permit immediately. "
                    "Isolate ignition sources, verify atmosphere, "
                    "restrict the work zone and move exposed personnel "
                    "to a safe location pending safety clearance.",

            },


            {
                "tick": 3,
                "time": "09:15",

                "gas": 55,
                "temperature": 50,
                "pressure": 72,
                "workers": 10,

                "hot_work": True,
                "maintenance": True,

                "event":
                    "Critical combined gas and ignition hazard",

                "risk_probability": 90.0,
                "risk_level": "CRITICAL",

                "prediction_probability": 95.0,
                "prediction_level": "CRITICAL",

                "time_to_critical":
                    "CRITICAL NOW",

                "trend":
                    "CRITICAL",

                "causal_factors": [
                    "High simulated gas concentration",
                    "Active ignition-producing hot work",
                    "Maintenance and operational activity overlap",
                    "High worker exposure",
                    "Elevated pressure",
                ],

                "recommended_action":
                    "Initiate emergency response. Suspend hot work, "
                    "isolate the affected zone, remove exposed personnel "
                    "and require atmospheric and process safety clearance "
                    "before operations resume.",

            },

        ],

    },


    # ========================================================
    # SCENARIO 2
    # VEDANTA SINGHITARAI POWER PLANT
    # ========================================================

    "singhitarai_power": {

        "name":
            "Vedanta Singhitarai Power Plant",

        "location":
            "Chhattisgarh, India",

        "scenario_title":
            "Boiler Thermal + Pressure Escalation",

        "scenario_type":
            "Reconstructed Prevention Scenario",

        "description":
            "Demonstrates predictive detection of increasing thermal "
            "and pressure conditions around power-generation equipment.",

        "states": [

            {
                "tick": 0,
                "time": "14:00",

                "gas": 5,
                "temperature": 55,
                "pressure": 48,
                "workers": 3,

                "hot_work": False,
                "maintenance": False,

                "event":
                    "Boiler operating within simulated baseline",

                "risk_probability": 8.0,
                "risk_level": "LOW",

                "prediction_probability": 25.0,
                "prediction_level": "LOW",

                "time_to_critical":
                    "15+ minutes",

                "trend":
                    "STABLE",

                "causal_factors": [
                    "Thermal conditions near simulated baseline",
                    "Pressure within expected simulated range",
                ],

                "recommended_action":
                    "Continue automated condition monitoring.",

            },


            {
                "tick": 1,
                "time": "14:05",

                "gas": 7,
                "temperature": 68,
                "pressure": 58,
                "workers": 4,

                "hot_work": False,
                "maintenance": False,

                "event":
                    "Abnormal thermal rise detected",

                "risk_probability": 28.0,
                "risk_level": "LOW",

                "prediction_probability": 60.0,
                "prediction_level": "MEDIUM",

                "time_to_critical":
                    "10 minutes",

                "trend":
                    "RISING",

                "causal_factors": [
                    "Temperature increasing rapidly",
                    "Pressure trending upward",
                    "Personnel present near equipment",
                ],

                "recommended_action":
                    "Alert control room and initiate equipment condition "
                    "verification before the thermal anomaly escalates.",

            },


            {
                "tick": 2,
                "time": "14:10",

                "gas": 8,
                "temperature": 82,
                "pressure": 72,
                "workers": 6,

                "hot_work": False,
                "maintenance": True,

                "event":
                    "Combined high-temperature and pressure anomaly",

                "risk_probability": 62.0,
                "risk_level": "MEDIUM",

                "prediction_probability": 92.0,
                "prediction_level": "CRITICAL",

                "time_to_critical":
                    "5 minutes",

                "trend":
                    "ESCALATING",

                "causal_factors": [
                    "Rapid temperature escalation",
                    "High pressure trend",
                    "Maintenance intervention underway",
                    "Personnel exposure near abnormal equipment",
                ],

                "recommended_action":
                    "Reduce or isolate affected equipment load, "
                    "restrict personnel access and initiate emergency "
                    "engineering inspection.",

            },


            {
                "tick": 3,
                "time": "14:15",

                "gas": 10,
                "temperature": 96,
                "pressure": 88,
                "workers": 8,

                "hot_work": False,
                "maintenance": True,

                "event":
                    "Critical boiler thermal-pressure condition",

                "risk_probability": 92.0,
                "risk_level": "CRITICAL",

                "prediction_probability": 97.0,
                "prediction_level": "CRITICAL",

                "time_to_critical":
                    "CRITICAL NOW",

                "trend":
                    "CRITICAL",

                "causal_factors": [
                    "Extreme simulated thermal condition",
                    "Critical pressure condition",
                    "Personnel exposure",
                    "Equipment abnormality continuing despite intervention",
                ],

                "recommended_action":
                    "Initiate emergency equipment isolation and shutdown "
                    "procedure, establish an exclusion zone and conduct "
                    "engineering inspection before restart.",

            },

        ],

    },


    # ========================================================
    # SCENARIO 3
    # VIRUDHUNAGAR FIREWORKS
    # ========================================================

    "virudhunagar_fireworks": {

        "name":
            "Virudhunagar Fireworks Manufacturing Unit",

        "location":
            "Virudhunagar, Tamil Nadu",

        "scenario_title":
            "Chemical Mixing + Ignition Risk",

        "scenario_type":
            "Reconstructed Prevention Scenario",

        "description":
            "Demonstrates detection of escalating process risk during "
            "hazardous material handling and chemical mixing operations.",

        "states": [

            {
                "tick": 0,
                "time": "10:00",

                "gas": 4,
                "temperature": 31,
                "pressure": 20,
                "workers": 2,

                "hot_work": False,
                "maintenance": False,

                "event":
                    "Controlled material preparation",

                "risk_probability": 7.0,
                "risk_level": "LOW",

                "prediction_probability": 20.0,
                "prediction_level": "LOW",

                "time_to_critical":
                    "15+ minutes",

                "trend":
                    "STABLE",

                "causal_factors": [
                    "Process temperature within simulated baseline",
                    "Limited worker exposure",
                ],

                "recommended_action":
                    "Continue controlled handling and process monitoring.",

            },


            {
                "tick": 1,
                "time": "10:05",

                "gas": 8,
                "temperature": 36,
                "pressure": 24,
                "workers": 4,

                "hot_work": False,
                "maintenance": False,

                "event":
                    "Chemical mixing activity increasing",

                "risk_probability": 25.0,
                "risk_level": "LOW",

                "prediction_probability": 58.0,
                "prediction_level": "MEDIUM",

                "time_to_critical":
                    "10 minutes",

                "trend":
                    "RISING",

                "causal_factors": [
                    "Process temperature increasing",
                    "Hazardous material interaction increasing",
                    "Worker occupancy increasing",
                ],

                "recommended_action":
                    "Reduce personnel exposure and verify safe mixing "
                    "conditions before continuing.",

            },


            {
                "tick": 2,
                "time": "10:10",

                "gas": 14,
                "temperature": 43,
                "pressure": 30,
                "workers": 6,

                "hot_work": False,
                "maintenance": True,

                "event":
                    "Unsafe friction and thermal escalation indicators",

                "risk_probability": 60.0,
                "risk_level": "MEDIUM",

                "prediction_probability": 94.0,
                "prediction_level": "CRITICAL",

                "time_to_critical":
                    "5 minutes",

                "trend":
                    "ESCALATING",

                "causal_factors": [
                    "Increasing thermal condition",
                    "Potential friction/ignition condition",
                    "Hazardous material processing active",
                    "High personnel exposure",
                ],

                "recommended_action":
                    "Suspend mixing immediately, eliminate potential "
                    "friction or ignition sources, clear unnecessary "
                    "personnel and initiate process-safety inspection.",

            },


            {
                "tick": 3,
                "time": "10:15",

                "gas": 18,
                "temperature": 52,
                "pressure": 38,
                "workers": 8,

                "hot_work": False,
                "maintenance": True,

                "event":
                    "Critical explosive-process condition",

                "risk_probability": 94.0,
                "risk_level": "CRITICAL",

                "prediction_probability": 98.0,
                "prediction_level": "CRITICAL",

                "time_to_critical":
                    "CRITICAL NOW",

                "trend":
                    "CRITICAL",

                "causal_factors": [
                    "High thermal escalation",
                    "Potential ignition/friction mechanism",
                    "Hazardous materials present",
                    "High worker exposure",
                ],

                "recommended_action":
                    "Stop hazardous processing, evacuate the immediate "
                    "hazard zone, isolate potential ignition mechanisms "
                    "and activate emergency response procedures.",

            },

        ],

    },

}


# Default scenario for backward compatibility
SCENARIO = SCENARIOS["vizag_steel"]["states"]