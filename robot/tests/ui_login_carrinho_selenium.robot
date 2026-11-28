*** Settings ***
Documentation     Login e carrinho do Sauce Demo (SeleniumLibrary, estilo BDD).
Resource          ../resources/saucedemo_selenium.resource
Suite Setup       Abrir o Sauce Demo
Suite Teardown    Fechar o navegador
Test Tags         ui    selenium

*** Test Cases ***
RF01 - Login com usuário válido
    [Tags]    smoke
    Dado que estou na página de login
    Quando faço login com usuário "${USUARIO_PADRAO}" e senha "${SENHA_PADRAO}"
    Então devo ver a vitrine de produtos

RF02 - Login com usuário bloqueado
    Dado que estou na página de login
    Quando faço login com usuário "${USUARIO_BLOQUEADO}" e senha "${SENHA_PADRAO}"
    Então devo ver a mensagem de erro "Sorry, this user has been locked out."

RF03 - Login com senha inválida (data-driven)
    [Template]    Login inválido deve exibir erro
    standard_user    senha_errada    Username and password do not match
    ${EMPTY}         secret_sauce    Username is required
    standard_user    ${EMPTY}        Password is required

RF04 - Adicionar produto ao carrinho
    [Tags]    smoke
    Dado que estou logado como usuário padrão
    Quando adiciono o produto "Sauce Labs Backpack" ao carrinho
    Então o carrinho deve mostrar 1 item(ns)
    E o produto "Sauce Labs Backpack" deve estar no carrinho

*** Keywords ***
Login inválido deve exibir erro
    [Arguments]    ${usuario}    ${senha}    ${mensagem}
    Dado que estou na página de login
    Quando faço login com usuário "${usuario}" e senha "${senha}"
    Então devo ver a mensagem de erro "${mensagem}"
