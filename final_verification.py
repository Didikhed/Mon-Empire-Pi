from playwright.sync_api import sync_playwright
import os

def run_final_verification(page):
    path = os.path.abspath("index.html")
    page.goto(f"file://{path}?devmode=ADMIN2025")
    page.wait_for_timeout(500)

    # 1. Activation
    machine_id = page.input_value("#dev-machine-id")
    page.fill("#dev-client-name", "Final Verification")
    page.click("button:has-text('Générer la Clé')")
    key = page.input_value("#dev-generated-key")
    page.click("button[onclick='App.toggleDevPanel()']")
    page.wait_for_timeout(500)

    page.fill("#activate-company-name", "Final Verification")
    page.fill("#activate-license-key", key)
    page.click("button:has-text('Activer le logiciel')")
    page.wait_for_timeout(500)

    # 2. Wizard
    page.fill("#wiz-name", "Enterprise Demo")
    page.click("#wizard-step-1 button:has-text('Suivant')")
    page.wait_for_timeout(200)
    page.click("#wizard-step-2 button:has-text('Suivant')")
    page.wait_for_timeout(200)
    page.click("button:has-text('Terminer')")
    page.wait_for_timeout(1000)

    # 3. Create Client
    page.click("#nav-clients")
    page.wait_for_timeout(200)
    page.click("button:has-text('Nouveau Client')")
    page.fill("#cli-name", "Client Alpha")
    page.click("button:has-text('Enregistrer')")
    page.wait_for_timeout(500)

    # 4. Create Stock
    page.click("#nav-stock")
    page.wait_for_timeout(200)
    page.click("button:has-text('Nouvel Article')")
    page.fill("#art-name", "Product X")
    page.fill("#art-price", "1500")
    page.fill("#art-qty", "50")
    page.click("button:has-text('Enregistrer')")
    page.wait_for_timeout(500)

    # 5. Create Invoice
    page.click("#nav-invoices")
    page.wait_for_timeout(200)
    page.click("button:has-text('Nouvelle Facture')")
    page.wait_for_selector("#inv-client", state="visible")
    page.select_option("#inv-client", label="Client Alpha")
    page.select_option("select.w-24", label="Product X")
    page.fill("input[placeholder='Qté']", "10")
    page.wait_for_timeout(500)
    page.click("button:has-text('Enregistrer le document')")
    page.wait_for_timeout(500)

    # 6. Record Payment
    page.click("button[title='Paiement']")
    page.wait_for_timeout(200)
    page.fill("#pay-amount", "5000")
    page.click("button:has-text('Enregistrer le paiement')")
    page.wait_for_timeout(1000)

    # 7. Dashboard View
    page.click("#nav-dashboard")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/final_state.png")
    page.wait_for_timeout(1000)

if __name__ == "__main__":
    os.makedirs("/home/jules/verification/videos", exist_ok=True)
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(record_video_dir="/home/jules/verification/videos")
        page = context.new_page()
        try:
            run_final_verification(page)
        finally:
            context.close()
            browser.close()
