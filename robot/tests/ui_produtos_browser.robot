*** Settings ***
Documentation     Vitrine e ordenação do Sauce Demo (Browser library / Playwright).
Resource          ../resources/saucedemo_browser.resource
Suite Setup       Abrir o Sauce Demo no Playwright
Test Setup        Go To    ${SAUCE_URL}
Test Tags         ui    playwright

*** Test Cases ***
RF05 - Vitrine lista os 6 produtos
    [Tags]    smoke
    Dado que estou logado na vitrine
    Então devo ver 6 produtos na vitrine

RF06 - Ordenar por preço do menor para o maior
    Dado que estou logado na vitrine
    Quando ordeno os produtos por "lohi"
    Então os preços devem estar em ordem crescente

RF07 - Ordenar por nome de Z para A
    Dado que estou logado na vitrine
    Quando ordeno os produtos por "za"
    Então os nomes devem estar em ordem decrescente
