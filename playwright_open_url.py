from playwright.sync_api import sync_playwright

def open_url(url):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)
        print(f"Opened URL: {url}")
        page.wait_for_timeout(5000)  # Wait for 5 seconds to see the page
        browser.close()

if __name__ == "__main__":
    open_url("https://example.com")
