from playwright.sync_api import sync_playwright

def test_google():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless = False)
        page = browser.new_page()
        page.goto("https://google.com")
        page.get_by_role("combobox").fill("Playwright")
        page.get_by_role("combobox").press("Enter")
        page.wait_for_url("**/search**")
        assert "Playwright" in page.title()
        browser.close()