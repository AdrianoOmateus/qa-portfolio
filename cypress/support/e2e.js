import './commands';

// O site de demonstração pode lançar erros de terceiros (analytics) que não fazem parte do escopo do teste.
Cypress.on('uncaught:exception', () => false);
