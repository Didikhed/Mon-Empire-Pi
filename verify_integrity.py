from playwright.sync_api import sync_playwright
import os

def run_integrity_test(page):
    path = os.path.abspath("index.html")
    page.goto(f"file://{path}")
    page.wait_for_timeout(1000)

    # 1. Activation
    machine_id = page.input_value("#display-machine-id")
    page.keyboard.down("Control")
    page.keyboard.down("Shift")
    page.keyboard.down("Alt")
    page.keyboard.press("l")
    page.keyboard.up("Alt")
    page.keyboard.up("Shift")
    page.keyboard.up("Control")
    page.wait_for_timeout(500)
    page.fill("#dev-client-name", "Integrity Test")
    page.fill("#dev-machine-id", machine_id)
    page.click("button:has-text('Générer la Clé')")
    key = page.input_value("#dev-generated-key")
    page.click("button[onclick='App.toggleDevPanel()']")
    page.fill("#activate-company-name", "Integrity Test")
    page.fill("#activate-license-key", key)
    page.click("button:has-text('Activer le logiciel')")
    page.wait_for_timeout(1000)

    # 2. Setup Wizard
    page.wait_for_selector("#wiz-name", state="visible")
    page.fill("#wiz-name", "Master Corp")
    page.click("#wizard-step-1 button:has-text('Suivant')")
    page.wait_for_timeout(500)
    page.wait_for_selector("#wizard-step-2", state="visible")
    page.click("#wizard-step-2 button:has-text('Suivant')")
    page.wait_for_timeout(500)
    page.wait_for_selector("#wizard-step-3", state="visible")
    page.click("button:has-text('Terminer')")
    page.wait_for_timeout(1000)

    # 3. Settings: Change Prefix
    page.click("#nav-settings")
    page.wait_for_selector("#set-pre-fac", state="visible")
    page.fill("#set-pre-fac", "INV-")
    page.fill("#set-bank1", "TEST BANK 123")
    page.click("button:has-text('Enregistrer les réglages')")
    page.wait_for_timeout(500)

    # 4. Stock: Add item
    page.click("#nav-stock")
    page.click("button:has-text('Nouvel Article')")
    page.fill("#art-name", "Laptop Pro")
    page.fill("#art-price", "1000000")
    page.fill("#art-qty", "10")
    page.click("button:has-text('Enregistrer')")
    page.wait_for_timeout(500)

    # 5. Client: Add client
    page.click("#nav-clients")
    page.click("button:has-text('Nouveau Client')")
    page.fill("#cli-name", "Global Client")
    page.click("button:has-text('Enregistrer')")
    page.wait_for_timeout(500)

    # 6. Invoice: Create and check prefix
    page.click("#nav-invoices")
    page.click("button:has-text('Nouvelle Facture')")
    page.wait_for_selector("#inv-number", state="visible")
    inv_num = page.input_value("#inv-number")
    print(f"Detected Invoice Number: {inv_num}")
    if not inv_num.startswith("INV-"):
        raise Exception(f"Prefix not applied! Got {inv_num}")

    page.select_option("#inv-client", label="Global Client")
    page.select_option("select.w-24", label="Laptop Pro")
    page.fill("input[placeholder='Qté']", "1")
    page.click("button:has-text('Enregistrer le document')")
    page.wait_for_timeout(1000)

    # 7. Dashboard: Check CA and Stock
    page.click("#nav-dashboard")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/final_dashboard.png")

    # 8. Check History
    page.click("#nav-stock")
    page.click("button:has-text('Historique')")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/stock_history.png")
    page.click("button:has-text('Fermer')")

    print("Integrity test passed successfully.")

if __name__ == "__main__":
    os.makedirs("/home/jules/verification/videos", exist_ok=True)
    os.makedirs("/home/jules/verification/screenshots", exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(record_video_dir="/home/jules/verification/videos")
        page = context.new_page()
        try:
            run_integrity_test(page)
        finally:
            context.close()
            browser.close()
