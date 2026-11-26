/// <reference types="cypress" />

// Funcionalidade: Login
// Técnicas: partição de equivalência (credenciais válidas x inválidas) e campos obrigatórios.

describe('Login - Sauce Demo', () => {
  let usuarios;

  before(() => {
    cy.fixture('usuarios').then((dados) => {
      usuarios = dados;
    });
  });

  it('CT01 - Deve fazer login com usuário e senha válidos', () => {
    cy.login(usuarios.padrao.usuario, usuarios.padrao.senha);

    cy.url().should('include', '/inventory.html');
    cy.get('.title').should('have.text', 'Products');
  });

  it('CT02 - Não deve permitir login de usuário bloqueado', () => {
    cy.login(usuarios.bloqueado.usuario, usuarios.bloqueado.senha);

    cy.get('[data-test="error"]')
      .should('be.visible')
      .and('contain', 'Sorry, this user has been locked out.');
  });

  it('CT03 - Não deve permitir login com senha inválida', () => {
    cy.login(usuarios.senhaInvalida.usuario, usuarios.senhaInvalida.senha);

    cy.get('[data-test="error"]')
      .should('be.visible')
      .and('contain', 'Username and password do not match');
  });

  it('CT04 - Deve exigir o usuário (campo obrigatório)', () => {
    cy.login(null, usuarios.padrao.senha);

    cy.get('[data-test="error"]').should('contain', 'Username is required');
  });

  it('CT05 - Deve exigir a senha (campo obrigatório)', () => {
    cy.login(usuarios.padrao.usuario, null);

    cy.get('[data-test="error"]').should('contain', 'Password is required');
  });
});
