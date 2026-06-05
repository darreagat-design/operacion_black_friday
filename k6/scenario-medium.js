import { commonThresholds, runIteration } from "./config.js";

// Carga media para observar latencia, errores y consumo bajo mayor concurrencia.
export const options = {
  vus: 100,
  duration: "5m",
  thresholds: commonThresholds
};

export default function () {
  runIteration({
    slowFrequency: 0.25,
    randomErrorFrequency: 0.5,
    memoryFrequency: 0.08
  });
}
