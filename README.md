# Portfólio de QA — Testes E2E, API e Performance

![Testes automatizados](https://github.com/AdrianoOmateus/qa-portfolio/actions/workflows/testes.yml/badge.svg)

Projeto de portfólio de **Adriano de Oliveira Mateus**, Analista de QA, com testes automatizados em três camadas e execução contínua no **GitHub Actions**.

| Camada | Ferramenta | Aplicação testada | Casos |
|---|---|---|---|
| E2E (interface) | **Cypress** | [Sauce Demo](https://www.saucedemo.com) | 9 |
| E2E (interface) | **Playwright** | [Sauce Demo](https://www.saucedemo.com) | 4 |
| API REST | **Postman + Newman** | [ServeRest](https://serverest.dev) (Swagger) | 11 |
| Performance | **k6** | [QuickPizza](https://quickpizza.grafana.com) | 2 |

📄 [Plano de teste](docs/plano-de-teste.md) · 📋 [Casos de teste](docs/casos-de-teste.md)

## O que este projeto mostra
- Testes **funcionais, negativos e de campos obrigatórios**.
- Técnicas de desenho de casos de teste: **partição de equivalência** e **análise de valor limite**.
- Fluxo **ponta a ponta** de compra (login → carrinho → checkout → confirmação).
- Testes de **API REST** com validação de status, mensagens, contrato básico e tempo de resposta, usando dados dinâmicos e limpeza da massa de teste.
- Testes de **performance** com k6: teste de fumaça na pipeline e teste de carga com rampa, com critérios de aceite (thresholds).
- **CI/CD** com GitHub Actions: os testes rodam a cada push, em pull requests e toda segunda-feira, e guardam evidências (vídeos, prints e relatórios HTML).

## Estrutura
```
qa-portfolio/
├── cypress/                  # Testes E2E com Cypress
│   ├── e2e/saucedemo/        # login.cy.js e compra.cy.js
│   ├── fixtures/             # massa de dados
│   └── support/              # comandos customizados
├── playwright/tests/         # Testes E2E com Playwright
├── api/                      # Collection e environment do Postman
├── performance/k6/           # Scripts de performance (smoke e carga)
├── docs/                     # Plano e casos de teste
└── .github/workflows/        # Pipeline de CI
```

## Como executar localmente
Pré-requisitos: [Node.js 20+](https://nodejs.org) e, para performance, o [k6](https://grafana.com/docs/k6/latest/set-up/install-k6/).

```bash
npm install

# E2E
npm run test:cypress            # modo headless
npm run cypress:open            # modo interativo
npx playwright install chromium
npm run test:playwright

# API (gera relatório em reports/api/relatorio-api.html)
npm run test:api

# Performance
npm run test:k6:smoke
npm run test:k6:carga
```

A collection do Postman também pode ser importada direto no Postman: `api/serverest.postman_collection.json` + `api/serverest.postman_environment.json`.

## Evidências
Na aba **Actions** do repositório, cada execução guarda:
- `evidencias-cypress`: vídeos e prints de falha
- `relatorio-playwright`: relatório HTML com trace
- `relatorio-api`: relatório HTML do Newman

## Contato
[LinkedIn](https://www.linkedin.com/in/adriano-de-oliveira-mateus-35ab0368/) · adriano_mateus2018@outlook.com
