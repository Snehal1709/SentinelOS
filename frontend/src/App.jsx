import { useEffect, useState } from "react";
import "./App.css";

import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  Chip,
  Button,
  MenuItem,
  Select,
  FormControl,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  Paper,
  LinearProgress,
  Alert,
} from "@mui/material";

import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  Tooltip,
  Legend,
  CartesianGrid,
  PieChart,
  Pie,
  Cell,
} from "recharts";

/* ==========================================================
   AEGIS AI CONFIGURATION
========================================================== */

const API_URL = "http://127.0.0.1:8000";
const WS_URL = "ws://127.0.0.1:8000/ws";

/* ==========================================================
   MAIN APPLICATION
========================================================== */

export default function App() {
  const [activePage, setActivePage] = useState("live");

  const [data, setData] = useState(null);

  const [connectionStatus, setConnectionStatus] =
    useState("CONNECTING");

  const [liveHistory, setLiveHistory] = useState([]);

  const [scenarios, setScenarios] = useState([]);

  const [selectedScenario, setSelectedScenario] =
    useState("vizag_steel");

  const [analytics, setAnalytics] = useState(null);

  const [databaseHistory, setDatabaseHistory] = useState([]);

  const [scenarioChanging, setScenarioChanging] = useState(false);

  /* ========================================================
     LOAD SCENARIOS
  ======================================================== */

  useEffect(() => {
    const loadScenarios = async () => {
      try {
        const response = await fetch(`${API_URL}/scenarios`);

        if (!response.ok) {
          throw new Error("Unable to load scenarios");
        }

        const result = await response.json();

        setScenarios(result);
      } catch (error) {
        console.error("Scenario loading error:", error);
      }
    };

    loadScenarios();
  }, []);

  /* ========================================================
     WEBSOCKET CONNECTION
  ======================================================== */

  useEffect(() => {
    let socket;
    let reconnectTimer;
    let shouldReconnect = true;

    const connectWebSocket = () => {
      setConnectionStatus("CONNECTING");

      socket = new WebSocket(WS_URL);

      socket.onopen = () => {
        console.log("AEGIS AI Safety Network Connected");

        setConnectionStatus("CONNECTED");
      };

      socket.onmessage = (event) => {
        try {
          const newData = JSON.parse(event.data);

          setData(newData);

          if (newData.facility?.id) {
            setSelectedScenario(newData.facility.id);
          }

          if (
            newData.simulation &&
            newData.risk &&
            newData.prediction
          ) {
            setLiveHistory((previous) => {
              const updated = [
                ...previous,
                {
                  time: newData.simulation.time,

                  gas: Number(newData.simulation.gas || 0),

                  temperature: Number(
                    newData.simulation.temperature || 0
                  ),

                  pressure: Number(
                    newData.simulation.pressure || 0
                  ),

                  currentRisk: Number(
                    newData.risk.probability || 0
                  ),

                  predictedRisk: Number(
                    newData.prediction.probability || 0
                  ),
                },
              ];

              return updated.slice(-16);
            });
          }
        } catch (error) {
          console.error("WebSocket message error:", error);
        }
      };

      socket.onerror = (error) => {
        console.error("WebSocket error:", error);

        setConnectionStatus("ERROR");
      };

      socket.onclose = () => {
        setConnectionStatus("DISCONNECTED");

        if (shouldReconnect) {
          reconnectTimer = setTimeout(() => {
            connectWebSocket();
          }, 3000);
        }
      };
    };

    connectWebSocket();

    return () => {
      shouldReconnect = false;

      if (reconnectTimer) {
        clearTimeout(reconnectTimer);
      }

      if (socket) {
        socket.close();
      }
    };
  }, []);

  /* ========================================================
     CHANGE SCENARIO
  ======================================================== */

  const changeScenario = async (scenarioId) => {
    setSelectedScenario(scenarioId);

    setScenarioChanging(true);

    setLiveHistory([]);

    try {
      const response = await fetch(
        `${API_URL}/scenario/${scenarioId}`,
        {
          method: "POST",
        }
      );

      if (!response.ok) {
        throw new Error("Unable to change scenario");
      }

      const result = await response.json();

      console.log("Scenario changed:", result);
    } catch (error) {
      console.error("Scenario change error:", error);
    } finally {
      setTimeout(() => {
        setScenarioChanging(false);
      }, 500);
    }
  };

  /* ========================================================
     ANALYTICS
  ======================================================== */

  const loadAnalytics = async () => {
    try {
      const analyticsResponse = await fetch(
        `${API_URL}/analytics`
      );

      const historyResponse = await fetch(`${API_URL}/history`);

      if (!analyticsResponse.ok) {
        throw new Error("Analytics endpoint unavailable");
      }

      if (!historyResponse.ok) {
        throw new Error("History endpoint unavailable");
      }

      const analyticsData = await analyticsResponse.json();

      const historyData = await historyResponse.json();

      setAnalytics(analyticsData);

      setDatabaseHistory(
        Array.isArray(historyData) ? historyData : []
      );
    } catch (error) {
      console.error("Analytics error:", error);
    }
  };

  const openAnalytics = () => {
    setActivePage("analytics");

    loadAnalytics();
  };

  /* ========================================================
     HELPERS
  ======================================================== */

  const riskColor = (level) => {
    if (level === "LOW") return "#22c55e";

    if (level === "MEDIUM") return "#facc15";

    if (level === "HIGH") return "#f97316";

    if (level === "CRITICAL") return "#ef4444";

    return "#94a3b8";
  };

  const chipColor = (level) => {
    if (level === "LOW") return "success";

    if (level === "MEDIUM") return "warning";

    if (level === "HIGH") return "error";

    if (level === "CRITICAL") return "error";

    return "default";
  };

  /* ========================================================
     HEADER
  ======================================================== */

  const Header = () => (
    <>
      <Box
        sx={{
          textAlign: "center",
          mb: 3,
        }}
      >
        <Typography
          variant="h3"
          fontWeight="bold"
          sx={{
            color: "#60a5fa",
            letterSpacing: "1px",
          }}
        >
          🛡️ AEGIS AI
        </Typography>

        <Typography
          variant="h6"
          sx={{
            color: "#e2e8f0",
            mt: 1,
          }}
        >
          Industrial Predictive Safety Intelligence
        </Typography>

        <Typography
          sx={{
            color: "#94a3b8",
            mt: 0.5,
          }}
        >
          Zero-Harm Operations Command Center
        </Typography>
      </Box>

      <Box
        sx={{
          display: "flex",
          justifyContent: "center",
          gap: 2,
          mb: 4,
          flexWrap: "wrap",
        }}
      >
        <Button
          variant={activePage === "live" ? "contained" : "outlined"}
          onClick={() => setActivePage("live")}
        >
          LIVE COMMAND CENTER
        </Button>

        <Button
          variant={
            activePage === "analytics" ? "contained" : "outlined"
          }
          onClick={openAnalytics}
        >
          ANALYTICS & HISTORY
        </Button>
      </Box>
    </>
  );

  /* ========================================================
     CONNECTING SCREEN
  ======================================================== */

  if (!data && activePage === "live") {
    return (
      <Box
        sx={{
          minHeight: "100vh",
          background: "#07111f",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          flexDirection: "column",
          p: 3,
        }}
      >
        <Typography
          variant="h3"
          fontWeight="bold"
          sx={{
            color: "#60a5fa",
          }}
        >
          🛡️ AEGIS AI
        </Typography>

        <Typography
          variant="h6"
          sx={{
            color: "#e2e8f0",
            mt: 2,
          }}
        >
          Industrial Predictive Safety Intelligence
        </Typography>

        <Typography
          sx={{
            color: "#94a3b8",
            mt: 3,
          }}
        >
          Connecting to Industrial Safety Network...
        </Typography>

        <Chip
          sx={{ mt: 2 }}
          label={connectionStatus}
          color={
            connectionStatus === "CONNECTED"
              ? "success"
              : connectionStatus === "ERROR"
              ? "error"
              : "warning"
          }
        />

        <LinearProgress
          sx={{
            width: 300,
            mt: 3,
          }}
        />
      </Box>
    );
  }

  /* ========================================================
     ANALYTICS PAGE
  ======================================================== */

  if (activePage === "analytics") {
    const pieData = analytics
      ? [
          {
            name: "Low",
            value: Number(analytics.low_incidents || 0),
          },
          {
            name: "Medium",
            value: Number(analytics.medium_incidents || 0),
          },
          {
            name: "Critical",
            value: Number(analytics.critical_incidents || 0),
          },
        ]
      : [];

    const pieColors = ["#22c55e", "#facc15", "#ef4444"];

    return (
      <Box
        sx={{
          minHeight: "100vh",
          background: "#07111f",
          p: {
            xs: 2,
            md: 4,
          },
        }}
      >
        <Header />

        <Typography
          variant="h4"
          color="white"
          fontWeight="bold"
          mb={1}
        >
          📊 Safety Intelligence Analytics
        </Typography>

        <Typography
          sx={{
            color: "#94a3b8",
            mb: 3,
          }}
        >
          Historical industrial safety intelligence stored by the
          AEGIS AI monitoring system.
        </Typography>

        {!analytics ? (
          <DarkCard>
            <Typography color="white">
              Loading safety analytics...
            </Typography>
          </DarkCard>
        ) : (
          <>
            <Grid container spacing={2}>
              <Grid item xs={12} sm={6} md={3}>
                <MetricCard
                  title="Stored Readings"
                  value={analytics.total_readings}
                  icon="🗄️"
                />
              </Grid>

              <Grid item xs={12} sm={6} md={3}>
                <MetricCard
                  title="Critical Risk States"
                  value={analytics.critical_incidents}
                  icon="🚨"
                  valueColor="#ef4444"
                />
              </Grid>

              <Grid item xs={12} sm={6} md={3}>
                <MetricCard
                  title="Average Risk"
                  value={`${analytics.average_risk}%`}
                  icon="🧠"
                  valueColor="#facc15"
                />
              </Grid>

              <Grid item xs={12} sm={6} md={3}>
                <MetricCard
                  title="Maximum Risk"
                  value={`${analytics.maximum_risk}%`}
                  icon="⚠️"
                  valueColor="#ef4444"
                />
              </Grid>
            </Grid>

            <Grid
              container
              spacing={2}
              sx={{
                mt: 1,
              }}
            >
              <Grid item xs={12} md={4}>
                <DarkCard>
                  <Typography
                    variant="h5"
                    color="white"
                    fontWeight="bold"
                  >
                    Risk Distribution
                  </Typography>

                  <Typography
                    sx={{
                      color: "#94a3b8",
                      mt: 1,
                    }}
                  >
                    Distribution of historical safety states
                  </Typography>

                  <ResponsiveContainer width="100%" height={330}>
                    <PieChart>
                      <Pie
                        data={pieData}
                        dataKey="value"
                        nameKey="name"
                        outerRadius={105}
                        label
                      >
                        {pieData.map((item, index) => (
                          <Cell
                            key={index}
                            fill={pieColors[index]}
                          />
                        ))}
                      </Pie>

                      <Tooltip />

                      <Legend />
                    </PieChart>
                  </ResponsiveContainer>
                </DarkCard>
              </Grid>

              <Grid item xs={12} md={8}>
                <DarkCard>
                  <Typography
                    variant="h5"
                    color="white"
                    fontWeight="bold"
                    mb={1}
                  >
                    Recent Safety Event History
                  </Typography>

                  <Typography
                    sx={{
                      color: "#94a3b8",
                      mb: 2,
                    }}
                  >
                    Latest stored readings from the AEGIS AI safety
                    database
                  </Typography>

                  <TableContainer
                    component={Paper}
                    sx={{
                      maxHeight: 380,
                    }}
                  >
                    <Table stickyHeader size="small">
                      <TableHead>
                        <TableRow>
                          <TableCell>Time</TableCell>

                          <TableCell>Event</TableCell>

                          <TableCell>Gas</TableCell>

                          <TableCell>Temp</TableCell>

                          <TableCell>Pressure</TableCell>

                          <TableCell>Workers</TableCell>

                          <TableCell>Risk</TableCell>

                          <TableCell>Level</TableCell>
                        </TableRow>
                      </TableHead>

                      <TableBody>
                        {databaseHistory.slice(0, 50).map((record) => (
                          <TableRow key={record.id}>
                            <TableCell>{record.time}</TableCell>

                            <TableCell>{record.event}</TableCell>

                            <TableCell>{record.gas}</TableCell>

                            <TableCell>
                              {record.temperature}°C
                            </TableCell>

                            <TableCell>{record.pressure}</TableCell>

                            <TableCell>{record.workers}</TableCell>

                            <TableCell>
                              {record.risk_probability}%
                            </TableCell>

                            <TableCell>
                              <Chip
                                size="small"
                                label={record.risk_level}
                                color={chipColor(record.risk_level)}
                              />
                            </TableCell>
                          </TableRow>
                        ))}
                      </TableBody>
                    </Table>
                  </TableContainer>
                </DarkCard>
              </Grid>
            </Grid>
          </>
        )}
      </Box>
    );
  }

  /* ========================================================
     SAFETY CHECK
  ======================================================== */

  if (
    !data ||
    !data.facility ||
    !data.simulation ||
    !data.risk ||
    !data.prediction
  ) {
    return (
      <Box
        sx={{
          minHeight: "100vh",
          background: "#07111f",
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
        }}
      >
        <Typography color="white">
          Waiting for complete AEGIS AI safety data...
        </Typography>
      </Box>
    );
  }

  const factors = Array.isArray(data.causal_analysis?.factors)
    ? data.causal_analysis.factors
    : [];

  /* ========================================================
     LIVE COMMAND CENTER
  ======================================================== */

  return (
    <Box
      sx={{
        minHeight: "100vh",
        background: "#07111f",
        p: {
          xs: 2,
          md: 4,
        },
      }}
    >
      <Header />

      {/* ====================================================
          ACTIVE INDUSTRIAL CASE
      ==================================================== */}

      <DarkCard>
        <Grid container spacing={3} alignItems="center">
          <Grid item xs={12} md={5}>
            <Typography
              sx={{
                color: "#94a3b8",
                fontSize: 13,
                fontWeight: "bold",
                letterSpacing: 1,
              }}
            >
              ACTIVE INDUSTRIAL CASE
            </Typography>

            <Typography
              variant="h5"
              color="white"
              fontWeight="bold"
              sx={{ mt: 1 }}
            >
              🏭 {data.facility.name}
            </Typography>

            <Typography
              sx={{
                color: "#60a5fa",
                mt: 0.5,
              }}
            >
              📍 {data.facility.location}
            </Typography>

            <Typography
              sx={{
                color: "#cbd5e1",
                mt: 1,
              }}
            >
              {data.facility.scenario_title}
            </Typography>
          </Grid>

          <Grid item xs={12} md={4}>
            <Typography
              sx={{
                color: "#94a3b8",
                mb: 1,
              }}
            >
              Select Prevention Scenario
            </Typography>

            <FormControl fullWidth>
              <Select
                value={selectedScenario}
                onChange={(event) =>
                  changeScenario(event.target.value)
                }
                disabled={scenarioChanging}
                sx={{
                  color: "white",
                  bgcolor: "#0f172a",
                }}
              >
                {scenarios.map((scenario) => (
                  <MenuItem key={scenario.id} value={scenario.id}>
                    {scenario.name}
                  </MenuItem>
                ))}
              </Select>
            </FormControl>
          </Grid>

          <Grid item xs={12} md={3}>
            <Typography
              sx={{
                color: "#94a3b8",
                mb: 1,
              }}
            >
              Industrial Safety Network
            </Typography>

            <Chip
              label={
                connectionStatus === "CONNECTED"
                  ? "● REAL-TIME CONNECTED"
                  : connectionStatus
              }
              color={
                connectionStatus === "CONNECTED"
                  ? "success"
                  : connectionStatus === "ERROR"
                  ? "error"
                  : "warning"
              }
            />
          </Grid>
        </Grid>

        <Alert severity="info" sx={{ mt: 3 }}>
          <strong>Reconstructed Prevention Scenario:</strong>{" "}
          Sensor values are simulated for predictive industrial safety
          demonstration and are not presented as actual plant
          telemetry.
        </Alert>
      </DarkCard>

      {/* ====================================================
          LIVE INDUSTRIAL CONDITIONS
      ==================================================== */}

      <Typography
        variant="h5"
        color="white"
        fontWeight="bold"
        sx={{
          mt: 4,
          mb: 2,
        }}
      >
        ⚡ Live Industrial Conditions
      </Typography>

      <Grid container spacing={2}>
        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Gas Level"
            value={`${data.simulation.gas} ppm`}
            icon="🔥"
          />
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Temperature"
            value={`${data.simulation.temperature}°C`}
            icon="🌡️"
          />
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Pressure"
            value={data.simulation.pressure}
            icon="⏱️"
          />
        </Grid>

        <Grid item xs={12} sm={6} md={3}>
          <MetricCard
            title="Workers Exposed"
            value={data.simulation.workers}
            icon="👷"
          />
        </Grid>
      </Grid>

      {/* ====================================================
          PREDICTIVE RISK
      ==================================================== */}

      <Typography
        variant="h5"
        color="white"
        fontWeight="bold"
        sx={{
          mt: 4,
          mb: 2,
        }}
      >
        🧠 Predictive Risk Intelligence
      </Typography>

      <Grid container spacing={2}>
        {/* CURRENT */}

        <Grid item xs={12} md={6}>
          <DarkCard>
            <Typography
              sx={{
                color: "#94a3b8",
                fontWeight: "bold",
                letterSpacing: 1,
              }}
            >
              CURRENT RISK STATE
            </Typography>

            <Typography
              variant="h2"
              fontWeight="bold"
              sx={{
                mt: 1,
                color: riskColor(data.risk.level),
              }}
            >
              {data.risk.probability}%
            </Typography>

            <Chip
              label={data.risk.level}
              color={chipColor(data.risk.level)}
            />

            <LinearProgress
              variant="determinate"
              value={Number(data.risk.probability || 0)}
              sx={{
                mt: 3,
                height: 10,
                borderRadius: 5,
              }}
            />

            <Typography
              sx={{
                color: "#cbd5e1",
                mt: 2,
              }}
            >
              Current Event: {data.simulation.event}
            </Typography>
          </DarkCard>
        </Grid>

        {/* PREDICTED */}

        <Grid item xs={12} md={6}>
          <Card
            sx={{
              bgcolor:
                data.prediction.level === "CRITICAL"
                  ? "#450a0a"
                  : "#111827",

              border:
                data.prediction.level === "CRITICAL"
                  ? "2px solid #ef4444"
                  : "1px solid #1e293b",

              borderRadius: 3,
              height: "100%",
            }}
          >
            <CardContent>
              <Typography
                sx={{
                  color: "#94a3b8",
                  fontWeight: "bold",
                  letterSpacing: 1,
                }}
              >
                🔮 PREDICTED NEXT-STATE RISK
              </Typography>

              <Typography
                variant="h2"
                fontWeight="bold"
                sx={{
                  mt: 1,
                  color: riskColor(data.prediction.level),
                }}
              >
                {data.prediction.probability}%
              </Typography>

              <Chip
                label={data.prediction.level}
                color={chipColor(data.prediction.level)}
              />

              <Typography
                variant="h6"
                color="white"
                sx={{ mt: 2 }}
              >
                📈 Trend: {data.prediction.trend}
              </Typography>

              <Typography
                variant="h6"
                sx={{
                  color:
                    data.prediction.level === "CRITICAL"
                      ? "#fca5a5"
                      : "#facc15",
                  mt: 1,
                }}
              >
                ⏳ Estimated Time to Critical:{" "}
                {data.prediction.time_to_critical}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* ====================================================
          CRITICAL PREDICTION WARNING
      ==================================================== */}

      {data.prediction.level === "CRITICAL" && (
        <Alert
          severity="error"
          sx={{
            mt: 3,
            fontSize: 17,
            fontWeight: 500,
          }}
        >
          <strong>🚨 PREDICTIVE EARLY WARNING:</strong>{" "}
          AEGIS AI predicts that the current combination of
          industrial conditions is progressing toward a CRITICAL
          safety state. Preventive intervention is recommended
          before escalation occurs.
        </Alert>
      )}

      {/* ====================================================
          LIVE RISK GRAPH
      ==================================================== */}

      <Box sx={{ mt: 3 }}>
        <DarkCard>
          <Typography
            variant="h5"
            color="white"
            fontWeight="bold"
          >
            📈 Live Risk Evolution
          </Typography>

          <Typography
            sx={{
              color: "#94a3b8",
              mt: 1,
              mb: 2,
            }}
          >
            Current risk compared with AEGIS AI predicted
            next-state risk.
          </Typography>

          <ResponsiveContainer width="100%" height={330}>
            <LineChart data={liveHistory}>
              <CartesianGrid stroke="#334155" />

              <XAxis dataKey="time" stroke="#cbd5e1" />

              <YAxis
                stroke="#cbd5e1"
                domain={[0, 100]}
              />

              <Tooltip />

              <Legend />

              <Line
                type="monotone"
                dataKey="currentRisk"
                name="Current Risk %"
                stroke="#60a5fa"
                strokeWidth={3}
              />

              <Line
                type="monotone"
                dataKey="predictedRisk"
                name="Predicted Risk %"
                stroke="#ef4444"
                strokeWidth={3}
              />

              <Line
                type="monotone"
                dataKey="gas"
                name="Gas Level"
                stroke="#f59e0b"
                strokeWidth={2}
              />
            </LineChart>
          </ResponsiveContainer>
        </DarkCard>
      </Box>

      {/* ====================================================
          CAUSAL INTELLIGENCE
      ==================================================== */}

      <Grid
        container
        spacing={2}
        sx={{
          mt: 1,
        }}
      >
        <Grid item xs={12} md={6}>
          <DarkCard>
            <Typography
              variant="h5"
              color="white"
              fontWeight="bold"
              mb={1}
            >
              🧠 Causal Risk Intelligence
            </Typography>

            <Typography
              sx={{
                color: "#94a3b8",
                mb: 3,
              }}
            >
              AEGIS AI correlates multiple interacting industrial
              conditions rather than evaluating every sensor
              independently.
            </Typography>

            {factors.map((factor, index) => (
              <Box
                key={index}
                sx={{
                  display: "flex",
                  alignItems: "flex-start",
                  gap: 1.5,
                  mb: 2,
                  p: 1.5,
                  bgcolor: "#0f172a",
                  borderRadius: 2,
                }}
              >
                <Typography>⚠️</Typography>

                <Typography
                  sx={{
                    color: "#e2e8f0",
                  }}
                >
                  {factor}
                </Typography>
              </Box>
            ))}

            <Typography
              sx={{
                color: "#94a3b8",
                mt: 2,
                fontStyle: "italic",
              }}
            >
              {data.causal_analysis?.explanation ||
                "AEGIS AI is analysing interacting industrial conditions."}
            </Typography>
          </DarkCard>
        </Grid>

        {/* ==================================================
            PREVENTIVE INTERVENTION
        ================================================== */}

        <Grid item xs={12} md={6}>
          <Card
            sx={{
              bgcolor:
                data.intervention?.priority === "IMMEDIATE"
                  ? "#3f0d0d"
                  : "#111827",

              border:
                data.intervention?.priority === "IMMEDIATE"
                  ? "2px solid #ef4444"
                  : "1px solid #1e293b",

              borderRadius: 3,
              height: "100%",
            }}
          >
            <CardContent>
              <Typography
                variant="h5"
                color="white"
                fontWeight="bold"
              >
                🚨 Preventive Intervention
              </Typography>

              <Typography
                sx={{
                  color: "#94a3b8",
                  mt: 1,
                }}
              >
                Recommended action generated from the current
                causal risk pattern.
              </Typography>

              <Chip
                sx={{
                  mt: 2,
                  mb: 3,
                }}
                label={data.intervention?.priority || "MONITOR"}
                color={
                  data.intervention?.priority === "IMMEDIATE"
                    ? "error"
                    : data.intervention?.priority === "HIGH"
                    ? "warning"
                    : "success"
                }
              />

              <Typography
                sx={{
                  color: "#e2e8f0",
                  fontSize: 17,
                  lineHeight: 1.8,
                }}
              >
                {data.intervention?.recommended_action ||
                  "Continue standard industrial safety monitoring."}
              </Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* ====================================================
          MULTI AGENT INTELLIGENCE
      ==================================================== */}

      <Typography
        variant="h5"
        color="white"
        fontWeight="bold"
        sx={{
          mt: 4,
          mb: 2,
        }}
      >
        🤖 Multi-Agent Safety Intelligence
      </Typography>

      <Grid container spacing={2}>
        <Grid item xs={12} md={4}>
          <AgentCard
            title="Safety Agent"
            subtitle="Personnel & hazard protection"
            icon="🛡️"
            text={
              data.agents?.safety ||
              "Safety intelligence unavailable."
            }
          />
        </Grid>

        <Grid item xs={12} md={4}>
          <AgentCard
            title="Maintenance Agent"
            subtitle="Equipment condition intelligence"
            icon="🔧"
            text={
              data.agents?.maintenance ||
              "Maintenance intelligence unavailable."
            }
          />
        </Grid>

        <Grid item xs={12} md={4}>
          <AgentCard
            title="Operations Agent"
            subtitle="Operational decision intelligence"
            icon="⚙️"
            text={
              data.agents?.operations ||
              "Operations intelligence unavailable."
            }
          />
        </Grid>
      </Grid>

      {/* ====================================================
          CURRENT EVENT
      ==================================================== */}

      <Box sx={{ mt: 3 }}>
        <DarkCard>
          <Grid container spacing={2} alignItems="center">
            <Grid item xs={12} md={8}>
              <Typography
                variant="h5"
                color="white"
                fontWeight="bold"
              >
                🏭 Current Operational Event
              </Typography>

              <Typography
                variant="h6"
                sx={{
                  color: "#60a5fa",
                  mt: 2,
                }}
              >
                {data.simulation.event}
              </Typography>

              <Typography
                sx={{
                  color: "#cbd5e1",
                  mt: 1,
                }}
              >
                Simulation Time: {data.simulation.time}
              </Typography>
            </Grid>

            <Grid item xs={12} md={4}>
              <Box
                sx={{
                  display: "flex",
                  gap: 1,
                  flexWrap: "wrap",
                }}
              >
                <Chip
                  label={
                    data.simulation.hot_work
                      ? "🔥 HOT WORK ACTIVE"
                      : "✓ HOT WORK INACTIVE"
                  }
                  color={
                    data.simulation.hot_work
                      ? "error"
                      : "success"
                  }
                />

                <Chip
                  label={
                    data.simulation.maintenance
                      ? "🔧 MAINTENANCE ACTIVE"
                      : "✓ MAINTENANCE INACTIVE"
                  }
                  color={
                    data.simulation.maintenance
                      ? "warning"
                      : "success"
                  }
                />
              </Box>
            </Grid>
          </Grid>
        </DarkCard>
      </Box>

      {/* ====================================================
          CASE CONTEXT
      ==================================================== */}

      <Box
        sx={{
          mt: 3,
          mb: 3,
        }}
      >
        <DarkCard>
          <Typography
            variant="h5"
            color="white"
            fontWeight="bold"
          >
            📋 Industrial Case Context
          </Typography>

          <Typography
            sx={{
              color: "#cbd5e1",
              mt: 2,
              lineHeight: 1.7,
            }}
          >
            {data.facility.description}
          </Typography>

          <Typography
            sx={{
              color: "#94a3b8",
              mt: 2,
            }}
          >
            Scenario Classification:{" "}
            <strong>{data.facility.scenario_type}</strong>
          </Typography>
        </DarkCard>
      </Box>

      {/* ====================================================
          FOOTER
      ==================================================== */}

      <Box
        sx={{
          textAlign: "center",
          mt: 5,
          pb: 3,
        }}
      >
        <Typography
          sx={{
            color: "#64748b",
          }}
        >
          AEGIS AI • Industrial Predictive Safety Intelligence
        </Typography>

        <Typography
          sx={{
            color: "#475569",
            fontSize: 13,
            mt: 0.5,
          }}
        >
          AI-powered early warning • Causal risk intelligence •
          Multi-agent decision support
        </Typography>
      </Box>
    </Box>
  );
}

/* ==========================================================
   METRIC CARD
========================================================== */

function MetricCard({
  title,
  value,
  icon,
  valueColor = "#60a5fa",
}) {
  return (
    <Card
      sx={{
        bgcolor: "#111827",
        border: "1px solid #1e293b",
        borderRadius: 3,
        height: "100%",
      }}
    >
      <CardContent>
        <Typography
          sx={{
            color: "#94a3b8",
          }}
        >
          <span
            style={{
              marginRight: "8px",
            }}
          >
            {icon}
          </span>

          {title}
        </Typography>

        <Typography
          variant="h4"
          fontWeight="bold"
          sx={{
            color: valueColor,
            mt: 2,
          }}
        >
          {value}
        </Typography>
      </CardContent>
    </Card>
  );
}

/* ==========================================================
   DARK CARD
========================================================== */

function DarkCard({ children }) {
  return (
    <Card
      sx={{
        bgcolor: "#111827",
        border: "1px solid #1e293b",
        borderRadius: 3,
        height: "100%",
      }}
    >
      <CardContent>{children}</CardContent>
    </Card>
  );
}

/* ==========================================================
   AGENT CARD
========================================================== */

function AgentCard({
  title,
  subtitle,
  icon,
  text,
}) {
  return (
    <Card
      sx={{
        bgcolor: "#111827",
        border: "1px solid #1e293b",
        borderRadius: 3,
        height: "100%",
      }}
    >
      <CardContent>
        <Typography
          variant="h6"
          fontWeight="bold"
          sx={{
            color: "#60a5fa",
          }}
        >
          {icon} {title}
        </Typography>

        <Typography
          sx={{
            color: "#94a3b8",
            fontSize: 13,
            mt: 0.5,
          }}
        >
          {subtitle}
        </Typography>

        <Typography
          sx={{
            color: "#e2e8f0",
            mt: 2,
            lineHeight: 1.7,
          }}
        >
          {text}
        </Typography>
      </CardContent>
    </Card>
  );
}