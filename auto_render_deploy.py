from playwright.sync_api import sync_playwright
import time

RENDER_EMAIL = "metrololo1632@gmail.com"
RENDER_PASSWORD = "1234@Met@ro"
GITHUB_REPO = "metro-sudo/auto_app-"

def deploy_render():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=100)
        page = browser.new_page()

        # Step 1: Load Render dashboard
        page.goto("https://dashboard.render.com", timeout=60000)

        # Step 2: Login if needed
        if page.is_visible("input[type='email']") and page.is_visible("input[type='password']"):
            print("🔐 Signing in...")
            page.fill("input[type='email']", RENDER_EMAIL)
            page.fill("input[type='password']", RENDER_PASSWORD)
            page.click("button:has-text('Sign in')")
            page.wait_for_timeout(5000)

        # Step 3: Wait for dashboard
        try:
            page.wait_for_selector("text=Create new project", timeout=60000)
            print("✅ Dashboard loaded.")
        except:
            print("❌ Dashboard not loaded. Check login or network.")
            browser.close()
            return

        # Step 4: Click "Create new project"
        page.click("text=Create new project")
        page.wait_for_timeout(2000)

        # Step 5: Fill project modal
        try:
            page.wait_for_selector("input[name='projectName']", timeout=60000)
            page.fill("input[name='projectName']", "auto-app")
        except:
            print("⚠️ Could not find project name input. Trying fallback...")
            page.wait_for_timeout(3000)
            page.fill("input", "auto-app")  # fallback: first input on modal

        page.click("button:has-text('Create a project')")
        page.wait_for_timeout(3000)

        # Step 6: Click "Web Service"
        page.click("text=Web Service")
        page.wait_for_timeout(3000)

        # Step 7: Select GitHub repo
        page.click("text=Git Provider")
        page.fill("input[placeholder*='Search']", GITHUB_REPO)
        page.wait_for_timeout(2000)
        page.click(f"text={GITHUB_REPO}")
        page.click("text=Use this repository")

        # Step 8: Configure service
        page.wait_for_selector("input[name='name']", timeout=60000)
        page.fill("input[name='name']", "auto-app")
        page.select_option("select[name='runtime']", "python")
        page.fill("input[name='buildCommand']", "pip install -r requirements.txt")
        page.fill("input[name='startCommand']", "gunicorn app:app")
        page.select_option("select[name='region']", "london")

        # Step 9: Add environment variables
        env_vars = {
            "SECRET_KEY": "your_flask_secret_key",
            "STRIPE_KEY": "sk_test_1234567890abcdef",
            "PAYPAL_SECRET": "your_paypal_secret_here",
            "CAMERA_AUTH_KEY": "trusted_camera_token",
            "MOBILE_TRIGGER_KEY": "trusted_mobile_token"
        }
        for key, value in env_vars.items():
            page.click("text=Add Environment Variable")
            page.fill("input[placeholder='NAME_OF_VARIABLE']", key)
            page.fill("input[placeholder='value']", value)
            page.wait_for_timeout(500)

        # Step 10: Deploy
        page.click("text=Create Web Service")
        time.sleep(10)

        print("🚀 Deployment triggered. Your app is launching.")
        browser.close()

deploy_render()