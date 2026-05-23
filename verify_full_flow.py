from playwright.sync_api import sync_playwright
import os

def run_cuj(page):
    path = os.path.abspath("index.html")
    page.goto(f"file://{path}")
    page.wait_for_timeout(1000)

    # 1. Activation
    machine_id = page.input_value("#display-machine-id")

    # Open Dev Panel
    page.keyboard.down("Control")
    page.keyboard.down("Shift")
    page.keyboard.down("Alt")
    page.keyboard.press("l")
    page.keyboard.up("Alt")
    page.keyboard.up("Shift")
    page.keyboard.up("Control")
    page.wait_for_timeout(1000)

    page.fill("#dev-client-name", "Test Biz")
    page.fill("#dev-machine-id", machine_id)
    page.click("button:has-text('Générer la Clé')")
    page.wait_for_timeout(500)
    key = page.input_value("#dev-generated-key")
    page.click("button[onclick='App.toggleDevPanel()']")
    page.wait_for_timeout(500)

    # Activate
    page.fill("#activate-company-name", "Test Biz")
    page.fill("#activate-license-key", key)
    page.click("button:has-text('Activer le logiciel')")
    page.wait_for_timeout(2000)

    # 2. Setup Wizard
    page.wait_for_selector("#wiz-name", state="visible", timeout=5000)
    page.fill("#wiz-name", "My Enterprise")
    page.click("#wizard-step-1 button:has-text('Suivant')")
    page.wait_for_timeout(500)
    page.wait_for_selector("#wizard-step-2", state="visible")
    page.click("#wizard-step-2 button:has-text('Suivant')")
    page.wait_for_timeout(500)
    page.wait_for_selector("#wizard-step-3", state="visible")
    page.click("button:has-text('Terminer')")
    page.wait_for_timeout(2000)

    # 3. Create Stock
    page.click("#nav-stock")
    page.wait_for_timeout(500)
    page.click("button:has-text('Nouvel Article')")
    page.wait_for_selector("#art-name", state="visible")
    page.fill("#art-name", "Papier A4")
    page.fill("#art-price", "5000")
    page.fill("#art-qty", "100")
    page.click("button:has-text('Enregistrer')")
    page.wait_for_timeout(500)

    # 4. Create Client
    page.click("#nav-clients")
    page.wait_for_timeout(500)
    page.click("button:has-text('Nouveau Client')")
    page.wait_for_selector("#cli-name", state="visible")
    page.fill("#cli-name", "Jean Dupont")
    page.click("button:has-text('Enregistrer')")
    page.wait_for_timeout(500)

    # 5. Create Invoice
    page.click("#nav-invoices")
    page.wait_for_timeout(500)
    page.click("button:has-text('Nouvelle Facture')")
    page.wait_for_selector("#inv-client", state="visible")
    page.select_option("#inv-client", label="Jean Dupont")
    page.select_option("select.w-24", label="Papier A4")
    page.fill("input[placeholder='Qté']", "2")
    page.click("button:has-text('Enregistrer le document')")
    page.wait_for_timeout(1000)

    # 6. Test Payment
    # Click the wallet icon
    page.click("button[title='Paiement']")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/payment_modal.png")

    # Record a partial payment
    page.fill("#pay-amount", "5000")
    page.fill("#pay-ref", "PAY-001")
    page.click("button:has-text('Enregistrer le paiement')")
    page.wait_for_timeout(1000)

    # Verify status is "Partiel"
    page.screenshot(path="/home/jules/verification/screenshots/invoice_list_partial.png")

    # 7. Test Conversion
    # Create a Devis first
    page.click("button:has-text('Nouvelle Facture')")
    page.wait_for_selector("#inv-type", state="visible")
    page.select_option("#inv-type", value="Devis")
    page.select_option("#inv-client", label="Jean Dupont")
    page.select_option("select.w-24", label="Papier A4")
    page.fill("input[placeholder='Qté']", "1")
    page.click("button:has-text('Enregistrer le document')")
    page.wait_for_timeout(1000)

    # Convert Devis to Invoice
    page.click("button[title='Convertir en Facture']")
    # Handle confirmation dialog
    page.on("dialog", lambda dialog: dialog.accept())
    page.wait_for_timeout(1000)

    # Verify new Invoice created
    page.screenshot(path="/home/jules/verification/screenshots/invoice_list_converted.png")

if __name__ == "__main__":
    os.makedirs("/home/jules/verification/videos", exist_ok=True)
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(record_video_dir="/home/jules/verification/videos")
        page = context.new_page()
        try:
            run_cuj(page)
        finally:
            context.close()
            browser.close()
