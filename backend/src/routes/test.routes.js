const express = require("express");

const { getBlockCount, resetBlocks, retainBlock } = require("../utils/memory-store");

const router = express.Router();

function wait(ms) {
  return new Promise((resolve) => {
    setTimeout(resolve, ms);
  });
}

router.get("/health", (req, res) => {
  res.status(200).json({
    status: "ok",
    service: "operacion-black-friday-backend",
    timestamp: new Date().toISOString()
  });
});

router.get("/slow", async (req, res, next) => {
  try {
    const delayMs = Math.floor(Math.random() * 2001) + 3000;
    await wait(delayMs);

    res.status(200).json({
      status: "ok",
      message: "Artificial delay completed.",
      delayMs
    });
  } catch (error) {
    next(error);
  }
});

router.get("/random-error", (req, res) => {
  const failureRate = 0.2 + Math.random() * 0.2;
  const shouldFail = Math.random() < failureRate;

  if (shouldFail) {
    return res.status(500).json({
      status: "error",
      message: "Intermittent failure simulated.",
      failureRate: Number(failureRate.toFixed(2))
    });
  }

  return res.status(200).json({
    status: "ok",
    message: "Request completed successfully.",
    failureRate: Number(failureRate.toFixed(2))
  });
});

router.get("/memory", (req, res) => {
  const retainedBlocks = retainBlock();

  res.status(200).json({
    status: "ok",
    message: "Memory block retained.",
    retainedBlocks
  });
});

router.post("/memory/reset", (req, res) => {
  resetBlocks();

  res.status(200).json({
    status: "ok",
    message: "Memory store cleared.",
    retainedBlocks: getBlockCount()
  });
});

module.exports = router;
