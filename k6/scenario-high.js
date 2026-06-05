import { commonThresholds, runIteration } from "./config.js";

// Carga alta para estresar el backend sin volver artificialmente imposible la prueba.
export const options = {
  vus: 200,
  duration: "10m",
  thresholds: commonThresholds
};

export default function () {
  runIteration({
    slowFrequency: 0.3,
    randomErrorFrequency: 0.55,
    memoryFrequency: 0.06
  });
}
