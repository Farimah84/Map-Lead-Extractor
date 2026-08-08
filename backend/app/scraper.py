from playwright.sync_api import sync_playwright


CHROME_PATH = r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"


def search_google_maps(
    category: str,
    latitude: float,
    longitude: float,
    radius: int,
):
    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            executable_path=CHROME_PATH,
        )

        page = browser.new_page()

        url = (
            f"https://www.google.com/maps/search/"
            f"{category}/@{latitude},{longitude},14z"
        )

        page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000,
        )

        page.wait_for_timeout(5000)

        print("Google Maps opened successfully.")
        print("Current URL:", page.url)

        input("Press Enter to close the browser...")

        browser.close()


if __name__ == "__main__":

    search_google_maps(
        category="تعویض روغنی",
        latitude=35.75,
        longitude=51.31,
        radius=5000,
    )