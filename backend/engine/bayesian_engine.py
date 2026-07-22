from itertools import product


class BayesianRiskEngine:
    """
    AEGIS AI Probabilistic Safety Inference Engine

    This prototype uses an explicit probabilistic graphical model
    with expert-elicited heuristic priors.

    The probabilities are NOT claimed to be learned from real
    industrial incident data.

    Production deployment would require calibration using
    plant-specific historical incidents, near misses, operating
    conditions and safety-engineering expertise.
    """

    def __init__(self):

        # -----------------------------------------------------
        # MODEL STRUCTURE
        # -----------------------------------------------------

        self.model_nodes = [
            "gas_hazard",
            "thermal_hazard",
            "pressure_hazard",
            "hot_work",
            "maintenance",
            "worker_exposure",
        ]

        # Graph returned to frontend later for visualization.
        self.graph = {
            "nodes": [
                "Gas Hazard",
                "Thermal Hazard",
                "Pressure Hazard",
                "Hot Work",
                "Maintenance",
                "Worker Exposure",
                "Ignition Interaction",
                "Equipment Stress",
                "Critical Risk",
            ],

            "edges": [
                ["Gas Hazard", "Ignition Interaction"],
                ["Hot Work", "Ignition Interaction"],

                ["Thermal Hazard", "Equipment Stress"],
                ["Pressure Hazard", "Equipment Stress"],
                ["Maintenance", "Equipment Stress"],

                ["Ignition Interaction", "Critical Risk"],
                ["Equipment Stress", "Critical Risk"],
                ["Worker Exposure", "Critical Risk"],
            ],
        }

    # =========================================================
    # DISCRETIZATION
    # =========================================================

    def _extract_evidence(self, data):

        gas = float(data.get("gas", 0))
        temperature = float(data.get("temperature", 0))
        pressure = float(data.get("pressure", 0))
        workers = int(data.get("workers", 0))

        return {
            "gas_hazard": gas >= 35,
            "thermal_hazard": temperature >= 55,
            "pressure_hazard": pressure >= 65,
            "hot_work": bool(data.get("hot_work", False)),
            "maintenance": bool(data.get("maintenance", False)),
            "worker_exposure": workers >= 6,
        }

    # =========================================================
    # INTERMEDIATE PROBABILISTIC NODES
    # =========================================================

    def _ignition_probability(self, gas_hazard, hot_work):

        # P(Ignition Interaction | Gas Hazard, Hot Work)

        table = {
            (False, False): 0.02,
            (False, True): 0.12,
            (True, False): 0.18,
            (True, True): 0.88,
        }

        return table[(gas_hazard, hot_work)]

    def _equipment_stress_probability(
        self,
        thermal_hazard,
        pressure_hazard,
        maintenance,
    ):

        # Expert-elicited heuristic CPT.
        #
        # Thermal + pressure escalation creates the strongest
        # equipment-stress condition.
        #
        # Maintenance overlap slightly increases operational
        # complexity in this prototype.

        active = sum(
            [
                thermal_hazard,
                pressure_hazard,
                maintenance,
            ]
        )

        if thermal_hazard and pressure_hazard and maintenance:
            return 0.92

        if thermal_hazard and pressure_hazard:
            return 0.82

        if active == 2:
            return 0.62

        if active == 1:
            return 0.25

        return 0.04

    # =========================================================
    # CRITICAL-RISK CONDITIONAL PROBABILITY
    # =========================================================

    def _critical_probability(
        self,
        ignition_active,
        equipment_stress_active,
        worker_exposure,
    ):

        """
        P(Critical Risk |
          Ignition Interaction,
          Equipment Stress,
          Worker Exposure)
        """

        table = {
            (False, False, False): 0.03,
            (False, False, True): 0.08,

            (False, True, False): 0.38,
            (False, True, True): 0.62,

            (True, False, False): 0.55,
            (True, False, True): 0.78,

            (True, True, False): 0.88,
            (True, True, True): 0.97,
        }

        return table[
            (
                ignition_active,
                equipment_stress_active,
                worker_exposure,
            )
        ]

    # =========================================================
    # EXACT PROBABILISTIC INFERENCE
    # =========================================================

    def _infer_probability(self, evidence):

        ignition_probability = self._ignition_probability(
            evidence["gas_hazard"],
            evidence["hot_work"],
        )

        equipment_probability = (
            self._equipment_stress_probability(
                evidence["thermal_hazard"],
                evidence["pressure_hazard"],
                evidence["maintenance"],
            )
        )

        # -----------------------------------------------------
        # Exact enumeration over the two latent/intermediate
        # probabilistic nodes:
        #
        # Ignition Interaction
        # Equipment Stress
        # -----------------------------------------------------

        posterior = 0.0

        for ignition_state, equipment_state in product(
            [False, True],
            repeat=2,
        ):

            p_ignition = (
                ignition_probability
                if ignition_state
                else 1 - ignition_probability
            )

            p_equipment = (
                equipment_probability
                if equipment_state
                else 1 - equipment_probability
            )

            p_critical = self._critical_probability(
                ignition_state,
                equipment_state,
                evidence["worker_exposure"],
            )

            posterior += (
                p_ignition
                * p_equipment
                * p_critical
            )

        return posterior

    # =========================================================
    # LEVEL CLASSIFICATION
    # =========================================================

    def _classify(self, probability):

        if probability < 0.30:
            return "LOW"

        if probability < 0.60:
            return "MEDIUM"

        if probability < 0.85:
            return "HIGH"

        return "CRITICAL"

    # =========================================================
    # MAIN INFERENCE
    # =========================================================

    def calculate_probability(self, data):

        evidence = self._extract_evidence(data)

        posterior = self._infer_probability(evidence)

        return {
            "probability": round(posterior * 100, 2),
            "level": self._classify(posterior),

            "method": "Probabilistic Graphical Model",

            "evidence": evidence,
        }

    # =========================================================
    # APPROXIMATE MARGINAL ATTRIBUTION
    # =========================================================

    def calculate_attribution(self, data):

        evidence = self._extract_evidence(data)

        original_probability = self._infer_probability(evidence)

        contributions = []

        labels = {
            "gas_hazard": "Gas Hazard",
            "thermal_hazard": "Thermal Hazard",
            "pressure_hazard": "Pressure Hazard",
            "hot_work": "Hot Work",
            "maintenance": "Maintenance Overlap",
            "worker_exposure": "Worker Exposure",
        }

        for factor in self.model_nodes:

            if not evidence[factor]:
                continue

            modified_evidence = evidence.copy()

            # Remove one active evidence factor while keeping
            # all other observed conditions unchanged.
            modified_evidence[factor] = False

            new_probability = self._infer_probability(
                modified_evidence
            )

            marginal_effect = (
                original_probability - new_probability
            ) * 100

            contributions.append(
                {
                    "factor": labels[factor],

                    "impact_percentage_points": round(
                        max(marginal_effect, 0),
                        2,
                    ),
                }
            )

        contributions.sort(
            key=lambda item: item["impact_percentage_points"],
            reverse=True,
        )

        return contributions

    # =========================================================
    # COUNTERFACTUAL INTERVENTION
    # =========================================================

    def simulate_intervention(
        self,
        data,
        intervention,
    ):

        evidence = self._extract_evidence(data)

        original_probability = self._infer_probability(evidence)

        modified = evidence.copy()

        intervention_map = {

            "SUSPEND_HOT_WORK":
                ("hot_work", False),

            "REMOVE_WORKER_EXPOSURE":
                ("worker_exposure", False),

            "CONTROL_GAS_HAZARD":
                ("gas_hazard", False),

            "REDUCE_THERMAL_HAZARD":
                ("thermal_hazard", False),

            "REDUCE_PRESSURE_HAZARD":
                ("pressure_hazard", False),

            "END_MAINTENANCE_OVERLAP":
                ("maintenance", False),
        }

        if intervention not in intervention_map:

            return {
                "error": "Unknown intervention",
            }

        factor, value = intervention_map[intervention]

        modified[factor] = value

        counterfactual_probability = (
            self._infer_probability(modified)
        )

        reduction = (
            original_probability
            - counterfactual_probability
        ) * 100

        return {
            "intervention": intervention,

            "before": {
                "probability": round(
                    original_probability * 100,
                    2,
                ),

                "level": self._classify(
                    original_probability
                ),
            },

            "after": {
                "probability": round(
                    counterfactual_probability * 100,
                    2,
                ),

                "level": self._classify(
                    counterfactual_probability
                ),
            },

            "risk_reduction_percentage_points": round(
                max(reduction, 0),
                2,
            ),

            "modified_factor": factor,

            "method":
                "Counterfactual probabilistic inference",
        }

    # =========================================================
    # MODEL GRAPH
    # =========================================================

    def get_graph(self):

        return self.graph