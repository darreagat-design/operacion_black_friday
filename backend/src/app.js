const cors = require("cors");
const express = require("express");

const { getMetrics, metricsMiddleware, register } = require("./metrics");
const testRoutes = require("./routes/test.routes");

const app = express();

app.use(cors());
app.use(express.json());
app.use(metricsMiddleware);

app.use("/api", testRoutes);

app.get("/metrics", async (req, res, next) => {
  try {
    res.set("Content-Type", register.contentType);
    res.send(await getMetrics());
  } catch (error) {
    next(error);
  }
});

app.use((req, res) => {
  res.status(404).json({
    status: "error",
    message: "Route not found."
  });
});

app.use((error, req, res, next) => {
  res.status(error.status || 500).json({
    status: "error",
    message: error.message || "Internal server error."
  });
});

module.exports = app;
