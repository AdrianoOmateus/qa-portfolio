*** Settings ***
Documentation     Keywords do Sauce Demo com a Browser library (Playwright).
...               Mesmo site da suíte Selenium, para comparar as duas abordagens:
...               a Browser library tem espera automática e asserções embutidas
...               (Get Text ... ==), sem precisar de "Wait Until".
Library           Browser    timeout=10s
Resource          variables.resource

*** Keywords ***
Abrir o Sauce Demo no Playwright
    New Browser    chromium    headless=True
    New Context    viewport={'width': 1366, 'height': 900}
    New Page    ${SAUCE_URL}

Dado que estou logado na vitrine
    Fill Text    id=user-name    ${USUARIO_PADRAO}
    Fill Secret    id=password    $SENHA_PADRAO
    Click    id=login-button
    Get Text    .title    ==    Products

Quando ordeno os produtos por "${opcao}"
    Select Options By    .product_sort_container    value    ${opcao}

Então os preços devem estar em ordem crescente
    ${textos}=    Get Texts Of Prices
    ${precos}=    Evaluate    [float(t.replace("$", "")) for t in $textos]
    ${ordenados}=    Evaluate    sorted($precos)
    Should Be Equal    ${precos}    ${ordenados}

Então os nomes devem estar em ordem decrescente
    ${nomes}=    Get Texts Of Names
    ${ordenados}=    Evaluate    sorted($nomes, reverse=True)
    Should Be Equal    ${nomes}    ${ordenados}

Então devo ver ${quantidade} produtos na vitrine
    Get Element Count    .inventory_item    ==    ${quantidade}

Get Texts Of Prices
    ${elementos}=    Get Elements    .inventory_item_price
    ${textos}=    Create List
    FOR    ${el}    IN    @{elementos}
        ${t}=    Get Text    ${el}
        Append To List    ${textos}    ${t}
    END
    RETURN    ${textos}

Get Texts Of Names
    ${elementos}=    Get Elements    .inventory_item_name
    ${textos}=    Create List
    FOR    ${el}    IN    @{elementos}
        ${t}=    Get Text    ${el}
        Append To List    ${textos}    ${t}
    END
    RETURN    ${textos}

Append To List
    [Arguments]    ${lista}    ${valor}
    Evaluate    $lista.append($valor)
