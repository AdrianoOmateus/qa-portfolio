// Teste de fumaça (smoke) de performance
// Objetivo: validar que a aplicação responde bem com carga mínima antes de testes maiores.
// Alvo: QuickPizza, aplicação pública da Grafana feita para testes de performance de pequena escala.

import http from 'k6/http';
import { check, group, sleep } from 'k6';

const BASE_URL = __ENV.BASE_URL || 'https://quickpizza.grafana.com';

export const options = {
  vus: 2,
  duration: '30s',
  thresholds: {
    http_req_failed: ['rate<0.01'], // menos de 1% de erros
    http_req_duration: ['p(95)<1500'], // 95% das requisições abaixo de 1,5 s
    checks: ['rate>0.99'],
  },
};

export default function () {
  group('Página inicial', () => {
    const res = http.get(`${BASE_URL}/`, { tags: { name: 'GET_home' } });
    check(res, { 'home: status 200': (r) => r.status === 200 });
  });

  group('Recomendação de pizza', () => {
    const payload = JSON.stringify({
      maxCaloriesPerSlice: 1000,
      mustBeVegetarian: false,
      excludedIngredients: [],
      excludedTools: [],
      maxNumberOfToppings: 5,
      minNumberOfToppings: 2,
    });
    const res = http.post(`${BASE_URL}/api/pizza`, payload, {
      headers: {
        'Content-Type': 'application/json',
        Authorization: 'Token abcdef0123456789',
      },
      tags: { name: 'POST_pizza' },
    });
    check(res, {
      'pizza: status 200': (r) => r.status === 200,
      'pizza: retorna nome': (r) => r.json('pizza.name') !== undefined,
    });
  });

  sleep(1);
}
