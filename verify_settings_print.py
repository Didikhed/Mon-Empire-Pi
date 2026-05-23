from playwright.sync_api import sync_playwright
import os

def run_cuj(page):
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
    page.fill("#dev-client-name", "Test Biz")
    page.fill("#dev-machine-id", machine_id)
    page.click("button:has-text('Générer la Clé')")
    key = page.input_value("#dev-generated-key")
    page.click("button[onclick='App.toggleDevPanel()']")
    page.fill("#activate-company-name", "Test Biz")
    page.fill("#activate-license-key", key)
    page.click("button:has-text('Activer le logiciel')")
    page.wait_for_timeout(1000)

    # 2. Setup Wizard
    page.wait_for_selector("#wiz-name", state="visible")
    page.fill("#wiz-name", "My Enterprise")
    page.click("#wizard-step-1 button:has-text('Suivant')")
    page.wait_for_timeout(500)
    page.wait_for_selector("#wizard-step-2", state="visible")
    page.click("#wizard-step-2 button:has-text('Suivant')")
    page.wait_for_timeout(500)
    page.wait_for_selector("#wizard-step-3", state="visible")
    page.click("button:has-text('Terminer')")
    page.wait_for_timeout(1000)

    # 3. Create Data
    page.click("#nav-stock")
    page.click("button:has-text('Nouvel Article')")
    page.fill("#art-name", "Papier A4")
    page.fill("#art-price", "5000")
    page.fill("#art-qty", "100")
    page.click("button:has-text('Enregistrer')")

    page.click("#nav-clients")
    page.click("button:has-text('Nouveau Client')")
    page.fill("#cli-name", "Jean Dupont")
    page.click("button:has-text('Enregistrer')")

    # 4. Verify Settings Module
    page.click("#nav-settings")
    page.wait_for_selector("#set-name", state="visible")
    page.fill("#set-bank1", "BOA: 12345678")
    page.click("button:has-text('Enregistrer les réglages')")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/settings_page.png")

    # 5. Verify Invoicing and Live Preview
    page.click("#nav-invoices")
    page.click("button:has-text('Nouvelle Facture')")
    page.wait_for_selector("#inv-client", state="visible")
    page.select_option("#inv-client", label="Jean Dupont")
    page.select_option("select.w-24", label="Papier A4")
    page.fill("input[placeholder='Qté']", "5")

    # Check live preview text
    preview_text = page.inner_text("#live-preview-container")
    print(f"Preview contains: {preview_text[:50]}...")
    page.screenshot(path="/home/jules/verification/screenshots/invoice_creation_live_preview.png")

    page.click("button:has-text('Enregistrer le document')")
    page.wait_for_timeout(1000)

    # 6. Verify Print Button UI (Hover to show options)
    page.hover("button[title='Imprimer']")
    page.wait_for_timeout(500)
    page.screenshot(path="/home/jules/verification/screenshots/print_options_hover.png")

    # 7. Verify Export
    # We can't easily verify the download, but we can verify the button exists
    page.click("#nav-settings")
    page.wait_for_selector("button:has-text('Exporter au format JSON')")
    print("Export button found")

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
