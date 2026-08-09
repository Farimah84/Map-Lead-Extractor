from .csv_exporter import save_leads_to_csv
import math
import os

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

load_dotenv()

CHROME_PATH = os.getenv("CHROME_PATH")


def normalize_text(value: str) -> str:
    return " ".join(value.lower().split())


def get_result_count(page) -> int:
    feed = page.locator('div[role="feed"]')

    if feed.count() == 0:
        return 0

    return feed.locator(':scope > div').count()


def calculate_distance_km(
    latitude_1: float,
    longitude_1: float,
    latitude_2: float,
    longitude_2: float,
) -> float:

    earth_radius_km = 6371.0

    lat1 = math.radians(latitude_1)
    lat2 = math.radians(latitude_2)

    delta_lat = math.radians(
        latitude_2 - latitude_1
    )

    delta_lon = math.radians(
        longitude_2 - longitude_1
    )

    a = (
        math.sin(delta_lat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(delta_lon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a),
    )

    return earth_radius_km * c


def validate_lead(lead: dict) -> bool:

    name = lead.get("name", "").strip()

    if not name:
        return False

    if len(name) < 2:
        return False

    return True


def smart_scroll(
    page,
    max_scrolls: int = 20,
    stable_rounds: int = 2,
):
    previous_count = 0
    stable_count = 0

    for scroll_number in range(1, max_scrolls + 1):

        feed = page.locator(
            'div[role="feed"]'
        )

        if feed.count() == 0:
            print("Results feed was not found.")
            break

        current_count = get_result_count(page)

        print(
            f"Scroll {scroll_number}: "
            f"{current_count} result containers"
        )

        if current_count == previous_count:
            stable_count += 1
        else:
            stable_count = 0

        if stable_count >= stable_rounds:
            print(
                "No new results found. "
                "Stopping scroll."
            )
            break

        previous_count = current_count

        feed.evaluate(
            "(element) => "
            "element.scrollTop = element.scrollHeight"
        )

        page.wait_for_timeout(2000)

    print(
        "Smart scrolling finished. "
        f"Final result count: "
        f"{get_result_count(page)}"
    )


def extract_lead(page, result):

    name = ""

    name_element = result.locator(
        'div.fontHeadlineSmall'
    )

    if name_element.count() > 0:
        name = (
            name_element.first
            .inner_text()
            .strip()
        )

    if not name:
        return None

    result.click()

    page.wait_for_timeout(2000)

    address = ""

    address_button = page.locator(
        'button[data-item-id^="address"]'
    )

    if address_button.count() > 0:
        address = (
            address_button.first
            .get_attribute("aria-label")
            or ""
        )

    phone = ""

    phone_button = page.locator(
        'button[data-item-id^="phone"]'
    )

    if phone_button.count() > 0:
        phone = (
            phone_button.first
            .get_attribute("aria-label")
            or ""
        )

    website = ""

    website_link = page.locator(
        'a[data-item-id^="authority"]'
    )

    if website_link.count() > 0:
        website = (
            website_link.first
            .get_attribute("href")
            or ""
        )

    return {
        "name": name,
        "address": address,
        "phone": phone,
        "website": website,
    }


def create_lead_key(lead: dict) -> str:

    return "|".join(
        [
            normalize_text(
                lead.get("name", "")
            ),
            normalize_text(
                lead.get("address", "")
            ),
            normalize_text(
                lead.get("phone", "")
            ),
        ]
    )


def search_google_maps(
    category: str,
    latitude: float,
    longitude: float,
    radius: int,
    max_scrolls: int = 20,
    max_results: int = 100,
):
    leads = []
    seen_leads = set()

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

        print(
            "Google Maps opened successfully."
        )

        print(
            "Current URL:",
            page.url,
        )

        feed = page.locator(
            'div[role="feed"]'
        )

        if feed.count() == 0:

            print(
                "Results feed was not found."
            )

            input(
                "Press Enter to close "
                "the browser..."
            )

            browser.close()

            return leads

        print(
            "Results feed found."
        )

        smart_scroll(
            page,
            max_scrolls=max_scrolls,
            stable_rounds=2,
        )

        results = page.locator(
            'div[role="feed"] > div'
        )

        result_count = results.count()

        print(
            f"Processing {result_count} "
            "loaded result containers."
        )

        index = 0

        while index < result_count:

            if len(leads) >= max_results:

                print(
                    "Maximum result limit "
                    f"reached: {max_results}"
                )

                break

            try:

                results = page.locator(
                    'div[role="feed"] > div'
                )

                if index >= results.count():
                    break

                result = results.nth(index)

                lead = extract_lead(
                    page,
                    result,
                )

                if lead is None:

                    index += 1
                    continue

                # -----------------------------
                # Validate lead
                # -----------------------------

                if not validate_lead(lead):

                    print(
                        "Invalid lead skipped."
                    )

                    page.go_back(
                        wait_until="domcontentloaded",
                        timeout=60000,
                    )

                    page.wait_for_timeout(1500)

                    index += 1
                    continue

                # -----------------------------
                # Deduplicate
                # -----------------------------

                lead_key = create_lead_key(
                    lead
                )

                if lead_key in seen_leads:

                    print(
                        f"Duplicate skipped: "
                        f"{lead['name']}"
                    )

                else:

                    seen_leads.add(
                        lead_key
                    )

                    leads.append(lead)

                    print(
                        f"[{len(leads)}] "
                        f"{lead['name']}"
                    )

                    print(
                        f"Address: "
                        f"{lead['address']}"
                    )

                    print(
                        f"Phone: "
                        f"{lead['phone']}"
                    )

                    print(
                        f"Website: "
                        f"{lead['website']}"
                    )

                # -----------------------------
                # Return to results
                # -----------------------------

                page.go_back(
                    wait_until="domcontentloaded",
                    timeout=60000,
                )

                page.wait_for_timeout(1500)

                index += 1

            except Exception as e:

                print(
                    f"Could not process result "
                    f"{index + 1}: {e}"
                )

                try:

                    page.go_back(
                        wait_until="domcontentloaded",
                        timeout=60000,
                    )

                    page.wait_for_timeout(1500)

                except Exception:
                    pass

                index += 1

        print("\n" + "=" * 60)

        print(
            f"Total unique valid leads: "
            f"{len(leads)}"
        )

        input(
            "Press Enter to close "
            "the browser..."
        )

        browser.close()

    return leads


if __name__ == "__main__":

    leads = search_google_maps(
        category="تعویض روغنی",
        latitude=35.75,
        longitude=51.31,
        radius=5000,
        max_scrolls=20,
        max_results=100,
    )

    csv_path = save_leads_to_csv(
        leads,
        filename="leads.csv",
    )

    print("\nExport completed.")
    print(f"Leads: {len(leads)}")
    print(f"CSV: {csv_path}")