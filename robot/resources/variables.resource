*** Variables ***
# Sauce Demo (UI)
${SAUCE_URL}          https://www.saucedemo.com
${USUARIO_PADRAO}     standard_user
${USUARIO_BLOQUEADO}  locked_out_user
${SENHA_PADRAO}       secret_sauce
${BROWSER}            headlesschrome

# ServeRest (API) - sobe local no CI com "npx serverest"
${SERVEREST_URL}      http://localhost:3000
