# Plano de Teste

## 1. Objetivo
Demonstrar uma estratégia de testes completa em aplicações públicas de demonstração, cobrindo interface (E2E), API REST e performance, com execução contínua no GitHub Actions.

## 2. Escopo

| Camada | Aplicação | Ferramenta | O que é coberto |
|---|---|---|---|
| E2E (interface) | [Sauce Demo](https://www.saucedemo.com) | Cypress | Login, carrinho e finalização de compra |
| E2E (interface) | [Sauce Demo](https://www.saucedemo.com) | Playwright | Listagem, ordenação e detalhe de produtos |
| API REST | [ServeRest](https://serverest.dev) (Swagger) | Postman + Newman | Usuários, login, produtos, cenários negativos e valores limite |
| Performance | [QuickPizza](https://quickpizza.grafana.com) | k6 | Teste de fumaça (CI) e teste de carga com rampa (manual) |

**Fora do escopo:** testes de segurança, acessibilidade e testes em dispositivos móveis.

## 3. Técnicas de teste aplicadas
- **Partição de equivalência:** credenciais válidas x inválidas x usuário bloqueado.
- **Análise de valor limite:** preço do produto no limite mínimo aceito (1) e abaixo dele (0).
- **Campos obrigatórios:** login sem usuário, sem senha e sem e-mail (API); checkout sem nome.
- **Fluxo ponta a ponta:** do login até a confirmação do pedido.
- **Testes negativos:** e-mail duplicado, acesso sem token.

## 4. Critérios de entrada e saída
- **Entrada:** ambientes públicos disponíveis; dependências instaladas.
- **Saída:** 100% dos casos executados; nenhum caso crítico falhando; thresholds de performance atendidos.

## 5. Critérios de aceite de performance (k6)
| Métrica | Limite |
|---|---|
| Taxa de erro (`http_req_failed`) | < 1% |
| Tempo de resposta p95 (smoke) | < 1,5 s |
| Tempo de resposta p95 / p99 (carga) | < 2 s / < 3 s |

## 6. Evidências
- Cypress: vídeos e prints de falha (artefato `evidencias-cypress`).
- Playwright: relatório HTML com trace e vídeo em caso de falha (artefato `relatorio-playwright`).
- API: relatório HTML do Newman (artefato `relatorio-api`).
- k6: resumo de métricas no log da execução.

## 7. Riscos
- Os ambientes são públicos e podem ficar instáveis. Mitigação: retentativa automática (1x) nos testes E2E.
- A ServeRest bloqueia comportamento de teste de carga (HTTP 429). Por isso a performance é testada apenas no QuickPizza, que foi feito para isso.
