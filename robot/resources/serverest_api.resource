*** Settings ***
Documentation     Keywords da API ServeRest com RequestsLibrary.
Library           RequestsLibrary
Library           Collections
Library           String
Resource          variables.resource

*** Keywords ***
Criar sessão na ServeRest
    Create Session    serverest    ${SERVEREST_URL}    verify=True    disable_warnings=1

Gerar dados de usuário
    ${sufixo}=    Generate Random String    8    [LOWER][NUMBERS]
    ${usuario}=    Create Dictionary
    ...    nome=Robot QA ${sufixo}
    ...    email=robot.${sufixo}@teste.com
    ...    password=Senha@123
    ...    administrador=true
    RETURN    ${usuario}

Cadastrar usuário
    [Arguments]    ${usuario}    ${status_esperado}=201
    ${resp}=    POST On Session    serverest    /usuarios    json=${usuario}    expected_status=${status_esperado}
    RETURN    ${resp}

Fazer login
    [Arguments]    ${email}    ${senha}    ${status_esperado}=200
    ${corpo}=    Create Dictionary    email=${email}    password=${senha}
    ${resp}=    POST On Session    serverest    /login    json=${corpo}    expected_status=${status_esperado}
    RETURN    ${resp}

Excluir usuário
    [Arguments]    ${id}
    DELETE On Session    serverest    /usuarios/${id}    expected_status=200

Resposta deve conter a mensagem
    [Arguments]    ${resp}    ${mensagem}
    Should Be Equal As Strings    ${resp.json()}[message]    ${mensagem}
