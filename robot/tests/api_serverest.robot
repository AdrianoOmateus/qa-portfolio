*** Settings ***
Documentation     Usuários e login da API ServeRest (RequestsLibrary).
Resource          ../resources/serverest_api.resource
Suite Setup       Criar sessão na ServeRest
Test Tags         api

*** Test Cases ***
RF08 - Cadastrar usuário e fazer login
    [Tags]    smoke
    ${usuario}=    Gerar dados de usuário
    ${resp}=    Cadastrar usuário    ${usuario}
    Resposta deve conter a mensagem    ${resp}    Cadastro realizado com sucesso
    ${login}=    Fazer login    ${usuario}[email]    ${usuario}[password]
    Should Start With    ${login.json()}[authorization]    Bearer
    [Teardown]    Excluir usuário    ${resp.json()}[_id]

RF09 - Não deve cadastrar e-mail duplicado
    ${usuario}=    Gerar dados de usuário
    ${resp}=    Cadastrar usuário    ${usuario}
    ${dup}=    Cadastrar usuário    ${usuario}    status_esperado=400
    Resposta deve conter a mensagem    ${dup}    Este email já está sendo usado
    [Teardown]    Excluir usuário    ${resp.json()}[_id]

RF10 - Login com senha inválida retorna 401
    ${usuario}=    Gerar dados de usuário
    ${resp}=    Cadastrar usuário    ${usuario}
    ${login}=    Fazer login    ${usuario}[email]    senha_errada    status_esperado=401
    Resposta deve conter a mensagem    ${login}    Email e/ou senha inválidos
    [Teardown]    Excluir usuário    ${resp.json()}[_id]
