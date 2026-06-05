import { commonThresholds, runIteration } from "./config.js";

// Soak test largo para detectar degradacion progresiva, aumento de latencia y crecimiento de memoria.
export const options = {
  vus: 50,
  duration: "20m",
  thresholds: commonThresholds
};

export default function () {
  runIteration({
    slowFrequency: 0.2,
    randomErrorFrequency: 0.45,
    memoryFrequency: 0.12
  });
}
