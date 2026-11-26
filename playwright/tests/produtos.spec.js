// @ts-check
const { test, expect } = require('@playwright/test');

// Funcionalidade: Listagem e ordenação de produtos

test.describe('Produtos - Sauce Demo', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/');
    await page.locator('#user-name').fill('standard_user');
    await page.locator('#password').fill('secret_sauce');
    await page.locator('#login-button').click();
    await expect(page.locator('.title')).toHaveText('Products');
  });

  test('CT10 - Deve listar 6 produtos', async ({ page }) => {
    await expect(page.locator('.inventory_item')).toHaveCount(6);
  });

  test('CT11 - Deve ordenar por preço do menor para o maior', async ({ page }) => {
    await page.locator('.product_sort_container').selectOption('lohi');

    const textos = await page.locator('.inventory_item_price').allTextContents();
    const precos = textos.map((t) => Number(t.replace('$', '')));
    const ordenados = [...precos].sort((a, b) => a - b);

    expect(precos).toEqual(ordenados);
  });

  test('CT12 - Deve ordenar por nome de Z para A', async ({ page }) => {
    await page.locator('.product_sort_container').selectOption('za');

    const nomes = await page.locator('.inventory_item_name').allTextContents();
    const ordenados = [...nomes].sort().reverse();

    expect(nomes).toEqual(ordenados);
  });

  test('CT13 - Deve abrir o detalhe do produto', async ({ page }) => {
    await page.locator('.inventory_item_name', { hasText: 'Sauce Labs Backpack' }).click();

    await expect(page.locator('.inventory_details_name')).toHaveText('Sauce Labs Backpack');
    await expect(page.locator('.inventory_details_price')).toHaveText('$29.99');
  });
});
