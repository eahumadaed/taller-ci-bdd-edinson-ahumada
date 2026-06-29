import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  vus: 5,
  duration: "20s",
  thresholds: {
    http_req_failed: ["rate<0.05"],
    http_req_duration: ["p(95)<500"]
  }
};

export default function () {
  const payload = JSON.stringify({
    username: "edinson",
    password: "ClaveSegura123"
  });

  const params = {
    headers: { "Content-Type": "application/json" }
  };

  const response = http.post("http://localhost:8080/login", payload, params);

  check(response, {
    "login responde 200": (r) => r.status === 200,
    "respuesta concede acceso": (r) => r.body.includes('"allowed":true')
  });

  sleep(1);
}
