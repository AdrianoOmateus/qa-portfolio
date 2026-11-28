*** Settings ***
Documentation     Keywords de negócio do Sauce Demo com SeleniumLibrary.
...               Os testes só chamam estas keywords; locators ficam aqui, num lugar só.
Library           SeleniumLibrary    timeout=10s
Resource          variables.resource

*** Variables ***
${CAMPO_USUARIO}      id:user-name
${CAMPO_SENHA}        id:password
${BOTAO_LOGIN}        id:login-button
${TITULO_PAGINA}      css:.title
${MENSAGEM_ERRO}      css:[data-test="error"]
${ICONE_CARRINHO}     css:.shopping_cart_link
${BADGE_CARRINHO}     css:.shopping_cart_badge

*** Keywords ***
Abrir o Sauce Demo
    # Desliga o gerenciador de senhas e o alerta de "senha vazada" do Chrome:
    # o aviso aparece após o login com secret_sauce e trava os testes seguintes.
    ${opcoes}=    Evaluate    selenium.webdriver.ChromeOptions()    modules=selenium.webdriver
    Call Method    ${opcoes}    add_argument    --headless\=new
    Call Method    ${opcoes}    add_argument    --no-sandbox
    Call Method    ${opcoes}    add_argument    --disable-features\=PasswordLeakDetection,PasswordManagerOnboarding
    ${prefs}=    Evaluate    {"credentials_enable_service": False, "profile.password_manager_enabled": False, "profile.password_manager_leak_detection": False}
    Call Method    ${opcoes}    add_experimental_option    prefs    ${prefs}
    Open Browser    ${SAUCE_URL}    chrome    options=${opcoes}
    Set Window Size    1366    900

Fechar o navegador
    Capture Page Screenshot
    Close All Browsers

Dado que estou na página de login
    Delete All Cookies
    Execute Javascript    window.localStorage.clear()
    Go To    ${SAUCE_URL}
    Wait Until Element Is Visible    ${BOTAO_LOGIN}

Quando faço login com usuário "${usuario}" e senha "${senha}"
    Input Text    ${CAMPO_USUARIO}    ${usuario}
    Input Password    ${CAMPO_SENHA}    ${senha}
    Click Button    ${BOTAO_LOGIN}

Então devo ver a vitrine de produtos
    Wait Until Element Contains    ${TITULO_PAGINA}    Products

Então devo ver a mensagem de erro "${mensagem}"
    Wait Until Element Contains    ${MENSAGEM_ERRO}    ${mensagem}

Dado que estou logado como usuário padrão
    Dado que estou na página de login
    Quando faço login com usuário "${USUARIO_PADRAO}" e senha "${SENHA_PADRAO}"
    Então devo ver a vitrine de produtos

Quando adiciono o produto "${produto}" ao carrinho
    ${id}=    Evaluate    "add-to-cart-" + "${produto}".lower().replace(" ", "-")
    Wait Until Element Is Visible    id:${id}
    Click Button    id:${id}

Então o carrinho deve mostrar ${quantidade} item(ns)
    Wait Until Element Contains    ${BADGE_CARRINHO}    ${quantidade}

E o produto "${produto}" deve estar no carrinho
    Click Element    ${ICONE_CARRINHO}
    Wait Until Page Contains    ${produto}
