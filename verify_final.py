from playwright.sync_api import sync_playwright
import os

def run_final_check(page):
    path = os.path.abspath("index.html")
    # Test devmode URL
    page.goto(f"file://{path}?devmode=ADMIN2025")
    page.wait_for_timeout(1000)

    # Check if dev panel is open
    if not page.is_visible("#developer-panel"):
        raise Exception("Dev mode URL parameter failed!")

    # Generate key and activate
    machine_id = page.input_value("#dev-machine-id")
    page.fill("#dev-client-name", "Final Test")
    page.click("button:has-text('Générer la Clé')")
    key = page.input_value("#dev-generated-key")
    page.click("button[onclick='App.toggleDevPanel()']")

    page.fill("#activate-company-name", "Final Test")
    page.fill("#activate-license-key", key)
    page.click("button:has-text('Activer le logiciel')")

    # Wizard
    page.wait_for_selector("#wiz-name", state="visible")
    page.fill("#wiz-name", "Final Enterprise")
    page.click("#wizard-step-1 button:has-text('Suivant')")
    page.click("#wizard-step-2 button:has-text('Suivant')")
    page.click("button:has-text('Terminer')")

    # 1. Add Client FIRST
    page.click("#nav-clients")
    page.click("button:has-text('Nouveau Client')")
    page.fill("#cli-name", "Client X")
    page.click("button:has-text('Enregistrer')")
    page.wait_for_timeout(500)

    # 2. Add Stock
    page.click("#nav-stock")
    page.click("button:has-text('Nouvel Article')")
    page.fill("#art-name", "Item A")
    page.fill("#art-price", "100")
    page.fill("#art-qty", "50")
    page.click("button:has-text('Enregistrer')")

    page.click("button:has-text('Nouvel Article')")
    page.fill("#art-name", "Item B")
    page.fill("#art-price", "200")
    page.fill("#art-qty", "30")
    page.click("button:has-text('Enregistrer')")

    # Test Sorting Stock
    page.click("th:has-text('Prix Unit')")
    page.wait_for_timeout(200)

    # 3. Create Invoice
    page.click("#nav-invoices")
    page.click("button:has-text('Nouvelle Facture')")
    page.wait_for_selector("#inv-client", state="visible")
    page.select_option("#inv-client", label="Client X")
    page.select_option("select.w-24", label="Item B")
    page.fill("input[placeholder='Qté']", "5")
    page.click("button:has-text('Enregistrer le document')")
    page.wait_for_timeout(500)

    # Check Dashboard
    page.click("#nav-dashboard")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/final_check_dashboard.png")

    print("Final integration check passed.")

if __name__ == "__main__":
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        try:
            run_final_check(page)
        finally:
            browser.close()
