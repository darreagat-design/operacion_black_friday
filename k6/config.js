import http from "k6/http";
import { check, sleep } from "k6";

export const BASE_URL = __ENV.BASE_URL || "http://localhost:4000";

export const commonThresholds = {
  http_req_failed: ["rate<0.5"],
  http_req_duration: ["p(95)<6000"],
  checks: ["rate>0.7"]
};

export function runIteration({ slowFrequency = 0.25, randomErrorFrequency = 0.5, memoryFrequency = 0.1 } = {}) {
  const healthResponse = http.get(`${BASE_URL}/api/health`);
  check(healthResponse, {
    "health returns 200": (res) => res.status === 200
  });

  if (Math.random() < slowFrequency) {
    const slowResponse = http.get(`${BASE_URL}/api/slow`);
    check(slowResponse, {
      "slow returns 200": (res) => res.status === 200
    });
  }

  if (Math.random() < randomErrorFrequency) {
    const randomErrorResponse = http.get(`${BASE_URL}/api/random-error`);
    check(randomErrorResponse, {
      "random-error returns 200 or 500": (res) => res.status === 200 || res.status === 500
    });
  }

  if (Math.random() < memoryFrequency) {
    const memoryResponse = http.get(`${BASE_URL}/api/memory`);
    check(memoryResponse, {
      "memory returns 200": (res) => res.status === 200
    });
  }

  sleep(1);
}
