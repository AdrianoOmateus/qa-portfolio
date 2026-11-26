/// <reference types="cypress" />

// Funcionalidade: Carrinho e finalização de compra (fluxo ponta a ponta)

describe('Compra - Sauce Demo', () => {
  beforeEach(() => {
    cy.fixture('usuarios').then(({ padrao }) => {
      cy.login(padrao.usuario, padrao.senha);
    });
  });

  it('CT06 - Deve adicionar um produto ao carrinho', () => {
    cy.adicionarAoCarrinho('sauce-labs-backpack');

    cy.get('.shopping_cart_badge').should('have.text', '1');
  });

  it('CT07 - Deve remover um produto do carrinho', () => {
    cy.adicionarAoCarrinho('sauce-labs-backpack');
    cy.get('#remove-sauce-labs-backpack').click();

    cy.get('.shopping_cart_badge').should('not.exist');
  });

  it('CT08 - Deve finalizar a compra com sucesso', () => {
    cy.adicionarAoCarrinho('sauce-labs-backpack');
    cy.adicionarAoCarrinho('sauce-labs-bike-light');
    cy.get('.shopping_cart_link').click();

    cy.get('.cart_item').should('have.length', 2);
    cy.get('#checkout').click();

    cy.get('#first-name').type('Adriano');
    cy.get('#last-name').type('Mateus');
    cy.get('#postal-code').type('79000000');
    cy.get('#continue').click();

    cy.get('.summary_total_label').should('contain', 'Total');
    cy.get('#finish').click();

    cy.get('.complete-header').should('have.text', 'Thank you for your order!');
  });

  it('CT09 - Não deve continuar o checkout sem o primeiro nome', () => {
    cy.adicionarAoCarrinho('sauce-labs-backpack');
    cy.get('.shopping_cart_link').click();
    cy.get('#checkout').click();

    cy.get('#last-name').type('Mateus');
    cy.get('#postal-code').type('79000000');
    cy.get('#continue').click();

    cy.get('[data-test="error"]').should('contain', 'First Name is required');
  });
});
