# Casos de Teste

| ID | Camada | Cenário | Resultado esperado | Técnica |
|---|---|---|---|---|
| CT01 | E2E Cypress | Login com usuário e senha válidos | Abre a página de produtos | Partição de equivalência (válido) |
| CT02 | E2E Cypress | Login de usuário bloqueado | Mensagem "user has been locked out" | Partição de equivalência (inválido) |
| CT03 | E2E Cypress | Login com senha inválida | Mensagem de usuário e senha não conferem | Partição de equivalência (inválido) |
| CT04 | E2E Cypress | Login sem usuário | "Username is required" | Campo obrigatório |
| CT05 | E2E Cypress | Login sem senha | "Password is required" | Campo obrigatório |
| CT06 | E2E Cypress | Adicionar produto ao carrinho | Contador do carrinho = 1 | Funcional |
| CT07 | E2E Cypress | Remover produto do carrinho | Contador some | Funcional |
| CT08 | E2E Cypress | Finalizar compra com 2 produtos | "Thank you for your order!" | Ponta a ponta |
| CT09 | E2E Cypress | Checkout sem primeiro nome | "First Name is required" | Campo obrigatório |
| CT10 | E2E Playwright | Listar produtos | 6 produtos exibidos | Funcional |
| CT11 | E2E Playwright | Ordenar por preço crescente | Preços em ordem crescente | Funcional |
| CT12 | E2E Playwright | Ordenar por nome Z-A | Nomes em ordem decrescente | Funcional |
| CT13 | E2E Playwright | Abrir detalhe do produto | Nome e preço corretos | Funcional |
| CT-API01 | API | Cadastrar usuário administrador | 201 + "Cadastro realizado com sucesso" | Funcional |
| CT-API02 | API | Cadastrar e-mail duplicado | 400 + "Este email já está sendo usado" | Negativo |
| CT-API03 | API | Login válido | 200 + token Bearer | Funcional |
| CT-API04 | API | Login com senha inválida | 401 + "Email e/ou senha inválidos" | Negativo |
| CT-API05 | API | Login sem e-mail | 400 + erro no campo email | Campo obrigatório |
| CT-API06 | API | Listar produtos | 200 + lista de produtos | Funcional |
| CT-API07 | API | Cadastrar produto sem token | 401 + "Token de acesso ausente…" | Segurança básica (autorização) |
| CT-API08 | API | Cadastrar produto com preço = 1 | 201 | Valor limite (mínimo válido) |
| CT-API09 | API | Cadastrar produto com preço = 0 | 400 + erro no campo preco | Valor limite (abaixo do mínimo) |
| CT-API10 | API | Excluir produto | 200 + "Registro excluído com sucesso" | Funcional |
| CT-API11 | API | Excluir usuário criado | 200 + "Registro excluído com sucesso" | Limpeza de massa de dados |
| PERF01 | k6 | Smoke: 2 usuários por 30 s | Erros < 1% e p95 < 1,5 s | Teste de fumaça |
| PERF02 | k6 | Carga: rampa até 5 usuários | Erros < 1%, p95 < 2 s e p99 < 3 s | Teste de carga |

Todos os casos de API também validam **tempo de resposta abaixo de 2 segundos**.
