// Teste de carga (load) com rampa de usuários
// Objetivo: observar tempo de resposta e taxa de erro com carga crescente e sustentada.
// Carga propositalmente pequena, respeitando o ambiente público de demonstração.
// Execução manual: k6 run performance/k6/quickpizza-carga.js

import http from 'k6/http';
import { check, sleep } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'https://quickpizza.grafana.com';

export const options = {
  stages: [
    { duration: '30s', target: 5 }, // rampa de subida
    { duration: '1m', target: 5 }, // carga sustentada
    { duration: '20s', target: 0 }, // rampa de descida
  ],
  thresholds: {
    http_req_failed: ['rate<0.01'],
    http_req_duration: ['p(95)<2000', 'p(99)<3000'],
  },
};

export default function () {
  const payload = JSON.stringify({
    maxCaloriesPerSlice: 800,
    mustBeVegetarian: true,
    excludedIngredients: [],
    excludedTools: [],
    maxNumberOfToppings: 4,
    minNumberOfToppings: 2,
  });

  const res = http.post(`${BASE_URL}/api/pizza`, payload, {
    headers: {
      'Content-Type': 'application/json',
      Authorization: 'Token abcdef0123456789',
    },
  });

  check(res, {
    'status 200': (r) => r.status === 200,
    'pizza com ingredientes': (r) => r.json('pizza.ingredients.#') > 0,
  });

  sleep(1);
}
