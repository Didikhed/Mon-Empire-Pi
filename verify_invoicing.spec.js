const { test, expect } = require('@playwright/test');

test('Invoice creation and stock deduction', async ({ page }) => {
  await page.goto('file://' + process.cwd() + '/index.html');

  // Activate license
  const machineId = await page.innerText('#machine-id');
  const secret = "DEV_SECRET_KEY_2025";
  const clientName = "Test Business";

  // Simple hash for testing (must match index.html logic)
  const generateTestKey = (name, id) => {
    const str = name + id + "LIFETIME" + secret;
    let hash = 0;
    for (let i = 0; i < str.length; i++) {
        hash = ((hash << 5) - hash) + str.charCodeAt(i);
        hash |= 0;
    }
    const hex = Math.abs(hash).toString(16).toUpperCase().padStart(8, '0');
    return (hex.slice(0, 5) + '-' + hex.slice(3, 8) + '-' + hex.slice(1, 6) + '-' + hex.slice(2, 7)).toUpperCase();
  };

  const key = generateTestKey(clientName, machineId);
  await page.fill('#activation-name', clientName);
  await page.fill('#activation-key', key);
  await page.click('button:has-text("Activer le logiciel")');

  // Wizard
  await page.fill('#setup-name', 'My Shop');
  await page.click('button:has-text("Suivant")');
  await page.click('button:has-text("Suivant")');
  await page.click('button:has-text("Terminer la configuration")');

  // 1. Create a stock item
  await page.click('nav a:has-text("Stock")');
  await page.click('button:has-text("Ajouter un article")');
  await page.fill('#stk-name', 'Paper');
  await page.fill('#stk-ref', 'P001');
  await page.fill('#stk-qty', '100');
  await page.fill('#stk-price', '10');
  await page.click('button:has-text("Enregistrer l\'article")');

  // 2. Create a client
  await page.click('nav a:has-text("Clients")');
  await page.click('button:has-text("Nouveau Client")');
  await page.fill('#cli-name', 'John Doe');
  await page.click('button:has-text("Enregistrer le client")');

  // 3. Create an invoice and link stock
  await page.click('nav a:has-text("Facturation")');
  await page.click('button:has-text("Nouvelle Facture")');

  await page.selectOption('#inv-client', { label: 'John Doe' });

  // Select the article from the dropdown in the first line
  await page.selectOption('select.w-24', { label: 'Paper' });

  // Change quantity to 10
  await page.fill('input[placeholder="Qté"]', '10');

  // Verify totals
  const totalTTC = await page.innerText('#inv-total-ttc');
  // 10 qty * 10 price = 100 HT. Default TVA 18% = 18. Total = 118.
  expect(totalTTC).toContain('118,00');

  await page.click('button:has-text("Enregistrer le document")');

  // 4. Verify stock was deducted
  await page.click('nav a:has-text("Stock")');
  const stockQty = await page.locator('tr:has-text("Paper") td:nth-child(6)').innerText();
  expect(stockQty).toBe('90'); // 100 - 10
});
