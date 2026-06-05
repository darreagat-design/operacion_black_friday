import { commonThresholds, runIteration } from "./config.js";

// Carga baja para validar estabilidad inicial con trafico moderado.
export const options = {
  vus: 50,
  duration: "2m",
  thresholds: commonThresholds
};

export default function () {
  runIteration({
    slowFrequency: 0.2,
    randomErrorFrequency: 0.4,
    memoryFrequency: 0.05
  });
}
