// Comandos customizados reutilizáveis

Cypress.Commands.add('login', (usuario, senha) => {
  cy.visit('/');
  if (usuario) cy.get('#user-name').type(usuario);
  if (senha) cy.get('#password').type(senha, { log: false });
  cy.get('#login-button').click();
});

Cypress.Commands.add('adicionarAoCarrinho', (idProduto) => {
  cy.get(`#add-to-cart-${idProduto}`).click();
});
