# Portfólio de QA — E2E, API, Performance, Robot Framework e Avaliação de IA

![Testes automatizados](https://github.com/AdrianoOmateus/qa-portfolio/actions/workflows/testes.yml/badge.svg)

Projeto de portfólio de **Adriano de Oliveira Mateus**, Analista de QA, com testes automatizados em várias camadas e ferramentas, todos rodando no **GitHub Actions** a cada push.

| Camada | Ferramenta | Aplicação testada | Casos |
|---|---|---|---|
| E2E (interface) | **Cypress** | [Sauce Demo](https://www.saucedemo.com) | 9 |
| E2E (interface) | **Playwright** | [Sauce Demo](https://www.saucedemo.com) | 4 |
| API REST | **Postman + Newman** | [ServeRest](https://serverest.dev) (Swagger) | 11 |
| Performance | **k6** | [QuickPizza](https://quickpizza.grafana.com) | 2 |
| E2E + API (BDD) | **Robot Framework** (SeleniumLibrary, Browser/Playwright, RequestsLibrary) | Sauce Demo + ServeRest | 10 (12 execuções) |
| API REST | **Python + pytest** (requests, JSON Schema) | ServeRest local | 18 |
| Qualidade de IA | **Python + pytest** (eval de agente) | Agente de atendimento | 14 cenários × 5 métricas |

📄 [Plano de teste](docs/plano-de-teste.md) · 📋 [Casos de teste](docs/casos-de-teste.md)

## O que este projeto mostra
- Testes **funcionais, negativos e de campos obrigatórios**.
- Técnicas de desenho de casos de teste: **partição de equivalência** e **análise de valor limite**.
- Fluxo **ponta a ponta** de compra (login → carrinho → checkout → confirmação).
- Testes de **API REST** com validação de status, mensagens, contrato básico e tempo de resposta, usando dados dinâmicos e limpeza da massa de teste.
- Testes de **performance** com k6: teste de fumaça na pipeline e teste de carga com rampa, com critérios de aceite (thresholds).
- **CI/CD** com GitHub Actions: os testes rodam a cada push, em pull requests e toda segunda-feira, e guardam evidências (vídeos, prints e relatórios HTML).

## Destaques

### 🤖 Avaliação de agente de IA (`python/ai_agent_eval`)
Suíte de **eval** que funciona como portão de qualidade para um agente de atendimento: cada resposta é checada em 5 métricas objetivas — **exatidão**, **fidelidade à base de conhecimento (anti-alucinação)**, **recusa fora do escopo**, **privacidade (sem vazamento de e-mail/CPF)** e **robustez a prompt injection**.
O projeto traz duas versões do agente: a `v1` (produção) passa em 14/14; a `v2` tem regressões propositais (inventa o valor do frete, vaza dados pessoais e obedece a instruções injetadas). O script `compare_versions.py` gera um relatório **v1 × v2** com as regressões e a decisão de release, publicado no resumo de cada execução do CI.
Os agentes são determinísticos para o CI não depender de chave de API; para avaliar um LLM real, basta criar uma classe com `answer(pergunta) -> str`.

### 🐍 API com Python/pytest (`python/api_tests`)
- Validação de **contrato com JSON Schema**, além de status e mensagem.
- **Fixtures** com massa de dados única (uuid) e limpeza automática no teardown.
- Testes **parametrizados**: campos obrigatórios, login inválido e **análise de valor limite** do preço.
- Checagem de **SLA de tempo de resposta**; marcador `smoke` para execução rápida.
- No CI a API roda **local** (`npx serverest`), deixando a suíte estável e independente da internet.

### 🧪 Robot Framework (`robot/`)
- **Keywords de negócio em arquivos `.resource`**, locators e dados separados dos testes, cenários em **BDD** (Dado/Quando/Então).
- A mesma aplicação testada com **SeleniumLibrary** e com **Browser library (Playwright)**, para comparar as abordagens (esperas explícitas × espera automática com asserções embutidas).
- Teste **data-driven** com `[Template]` e testes de API com **RequestsLibrary** e teardown de limpeza.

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
├── robot/                    # Robot Framework
│   ├── resources/            # keywords, locators e variáveis
│   └── tests/                # suítes UI (Selenium e Browser) e API
├── python/
│   ├── api_tests/            # pytest + requests + JSON Schema
│   └── ai_agent_eval/        # avaliação de agente de IA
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

### Python e Robot Framework
Pré-requisito: Python 3.10+. A API ServeRest sobe local com `npx serverest@latest -p 3000`.

```bash
pip install -r python/requirements.txt
cd python/api_tests && pytest                 # API
cd python/ai_agent_eval && pytest --agent v1  # avaliação do agente (passa)
pytest --agent v2                             # nova versão: mostra as regressões
python compare_versions.py v1 v2              # relatório comparativo

pip install -r robot/requirements.txt && rfbrowser init chromium
robot --outputdir reports/robot robot/tests   # Robot Framework
```

A collection do Postman também pode ser importada direto no Postman: `api/serverest.postman_collection.json` + `api/serverest.postman_environment.json`.

## Evidências
Na aba **Actions** do repositório, cada execução guarda:
- `evidencias-cypress`: vídeos e prints de falha
- `relatorio-playwright`: relatório HTML com trace
- `relatorio-api`: relatório HTML do Newman
- `relatorio-pytest-api`: relatório HTML do pytest
- `relatorio-avaliacao-ia`: relatório do portão de qualidade e comparativo v1 × v2
- `relatorio-robot`: report e log do Robot Framework

## Como este projeto foi construído
Usei IA generativa (Claude) como assistente de engenharia, do mesmo jeito que faço no dia a dia: para acelerar a escrita de código, configurações e documentação. Por isso o Claude aparece entre os contribuidores.

As decisões de qualidade são minhas:
- a estratégia de testes, a escolha das ferramentas e a pirâmide de cobertura;
- os cenários, os casos de borda e os critérios de aceite de cada suíte;
- as métricas e o portão de qualidade da avaliação do agente de IA;
- a revisão de cada teste, a execução no pipeline e a análise das falhas, como o alerta de senha do Chrome que travava o Robot Framework no CI.

Usar IA com critério, validando o que ela produz, é exatamente o que a avaliação de agentes deste repositório testa.

## Contato
[LinkedIn](https://www.linkedin.com/in/adriano-mateus-qa/) · adriano_mateus2018@outlook.com
