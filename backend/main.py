import asyncio

from fastapi import (
    FastAPI,
    WebSocket,
    WebSocketDisconnect,
    HTTPException,
)

from fastapi.middleware.cors import CORSMiddleware

from simulation.scenario import SCENARIOS

from agents.safety_agent import SafetyAgent
from agents.maintenance_agent import MaintenanceAgent
from agents.operations_agent import OperationsAgent

from database.database import (
    save_sensor_record,
    get_history,
    get_analytics,
)
# ============================================================
# AEGIS AI APPLICATION
# ============================================================

app = FastAPI(
    title="AEGIS AI API",
    description="Industrial Predictive Safety Intelligence Platform",
    version="3.0",
)


# ============================================================
# CORS
# ============================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "http://localhost:5175",
        "http://127.0.0.1:5175",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# AGENTS
# ============================================================

safety_agent = SafetyAgent()
maintenance_agent = MaintenanceAgent()
operations_agent = OperationsAgent()


# ============================================================
# ACTIVE SCENARIO
# ============================================================

active_scenario = "vizag_steel"

scenario_indexes = {
    "vizag_steel": 0,
    "singhitarai_power": 0,
    "virudhunagar_fireworks": 0,
}


# ============================================================
# HOME
# ============================================================

@app.get("/")
def home():

    return {
        "system": "AEGIS AI",
        "status": "ONLINE",
        "version": "3.0",
        "platform":
            "Industrial Predictive Safety Intelligence",
        "mission":
            "Zero-Harm Operations Command Center",
    }


# ============================================================
# GET AVAILABLE SCENARIOS
# ============================================================

@app.get("/scenarios")
def get_scenarios():

    result = []

    for scenario_id, scenario in SCENARIOS.items():

        result.append({
            "id": scenario_id,
            "name": scenario["name"],
            "location": scenario["location"],
            "scenario_title": scenario["scenario_title"],
            "scenario_type": scenario["scenario_type"],
            "description": scenario["description"],
        })

    return result


# ============================================================
# GET ACTIVE SCENARIO
# ============================================================

@app.get("/active-scenario")
def get_active_scenario():

    scenario = SCENARIOS[active_scenario]

    return {
        "id": active_scenario,
        "name": scenario["name"],
        "location": scenario["location"],
        "scenario_title": scenario["scenario_title"],
        "scenario_type": scenario["scenario_type"],
        "description": scenario["description"],
    }


# ============================================================
# CHANGE ACTIVE SCENARIO
# ============================================================

@app.post("/scenario/{scenario_id}")
def change_scenario(scenario_id: str):

    global active_scenario

    if scenario_id not in SCENARIOS:

        raise HTTPException(
            status_code=404,
            detail="Scenario not found",
        )

    active_scenario = scenario_id

    # Start selected scenario from beginning
    scenario_indexes[scenario_id] = 0

    scenario = SCENARIOS[scenario_id]

    return {
        "status": "SUCCESS",
        "active_scenario": scenario_id,
        "facility": scenario["name"],
        "message":
            f"AEGIS AI scenario changed to {scenario['name']}",
    }


# ============================================================
# GENERATE SIMULATION
# ============================================================

def generate_simulation():

    scenario = SCENARIOS[active_scenario]

    states = scenario["states"]

    index = scenario_indexes[active_scenario]

    state = states[index]

    scenario_indexes[active_scenario] = (
        index + 1
    ) % len(states)


    # --------------------------------------------------------
    # CURRENT RISK
    # --------------------------------------------------------

    risk = {
        "probability":
            state["risk_probability"],

        "level":
            state["risk_level"],
    }


    # --------------------------------------------------------
    # PREDICTIVE INTELLIGENCE
    # --------------------------------------------------------

    prediction = {

        "probability":
            state["prediction_probability"],

        "level":
            state["prediction_level"],

        "time_to_critical":
            state["time_to_critical"],

        "trend":
            state["trend"],

    }


    # --------------------------------------------------------
    # AGENT RESPONSES
    # --------------------------------------------------------

    try:

        safety_response = safety_agent.analyze(risk)

    except Exception:

        safety_response = (
            "Safety agent evaluating current conditions."
        )


    try:

        maintenance_response = maintenance_agent.analyze(risk)

    except Exception:

        maintenance_response = (
            "Maintenance agent evaluating equipment condition."
        )


    try:

        operations_response = operations_agent.analyze(risk)

    except Exception:

        operations_response = (
            "Operations agent evaluating production safety."
        )


    # --------------------------------------------------------
    # DATABASE
    # --------------------------------------------------------

    save_sensor_record(
        state,
        risk,
    )


    # --------------------------------------------------------
    # RESPONSE
    # --------------------------------------------------------

    return {

        "facility": {

            "id":
                active_scenario,

            "name":
                scenario["name"],

            "location":
                scenario["location"],

            "scenario_title":
                scenario["scenario_title"],

            "scenario_type":
                scenario["scenario_type"],

            "description":
                scenario["description"],

        },


        "simulation": {

            "tick":
                state["tick"],

            "time":
                state["time"],

            "gas":
                state["gas"],

            "temperature":
                state["temperature"],

            "pressure":
                state["pressure"],

            "workers":
                state["workers"],

            "hot_work":
                state["hot_work"],

            "maintenance":
                state["maintenance"],

            "event":
                state["event"],

        },


        "risk":
            risk,


        "prediction":
            prediction,


        "causal_analysis": {

            "factors":
                state["causal_factors"],

            "explanation":
                "AEGIS AI identified multiple interacting "
                "conditions that can increase combined "
                "industrial risk.",

        },


        "intervention": {

            "recommended_action":
                state["recommended_action"],

            "priority":
                (
                    "IMMEDIATE"
                    if state["prediction_level"] == "CRITICAL"
                    else
                    "MONITOR"
                ),

        },


        "agents": {

            "safety":
                safety_response,

            "maintenance":
                maintenance_response,

            "operations":
                operations_response,

        },

    }


# ============================================================
# SIMULATION API
# ============================================================

@app.get("/simulation")
def simulation():

    return generate_simulation()


# ============================================================
# HISTORY
# ============================================================

@app.get("/history")
def history():

    records = get_history(
        limit=50
    )

    history_data = []

    for record in records:

        history_data.append({

            "id":
                record.id,

            "time":
                record.simulation_time,

            "gas":
                record.gas,

            "temperature":
                record.temperature,

            "pressure":
                record.pressure,

            "workers":
                record.workers,

            "hot_work":
                record.hot_work,

            "maintenance":
                record.maintenance,

            "event":
                record.event,

            "risk_probability":
                record.risk_probability,

            "risk_level":
                record.risk_level,

            "created_at":
                record.created_at,

        })

    return history_data


# ============================================================
# ANALYTICS
# ============================================================

@app.get("/analytics")
def analytics():

    return get_analytics()


# ============================================================
# WEBSOCKET
# ============================================================

@app.websocket("/ws")
async def websocket_endpoint(
    websocket: WebSocket
):

    await websocket.accept()

    print(
        "AEGIS AI Command Center Connected"
    )

    try:

        while True:

            result = generate_simulation()

            await websocket.send_json(
                result
            )

            await asyncio.sleep(3)


    except WebSocketDisconnect:

        print(
            "AEGIS AI Command Center Disconnected"
        )


    except Exception as error:

        print(
            f"WebSocket Error: {error}"
        )

        try:

            await websocket.close()

        except Exception:

            pass