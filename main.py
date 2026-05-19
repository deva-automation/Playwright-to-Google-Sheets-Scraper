import gspread
from google.oauth2.service_account import Credentials
from playwright.sync_api import sync_playwright

# =========================================
# GOOGLE SHEETS AUTHENTICATION
# =========================================

scope = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

creds = Credentials.from_service_account_file(
    "creds.json",
    scopes=scope
)

client = gspread.authorize(creds)

sheet = client.open("Property Data").sheet1

# =========================================
# PLAYWRIGHT SCRAPER
# =========================================

with sync_playwright() as p:

    print("\n🚀 Launching Browser...\n")

    browser = p.chromium.launch(
        headless=False
    )

    page = browser.new_page()

    print("🌍 Opening Website...\n")

    page.goto(
        "https://books.toscrape.com/",
        wait_until="domcontentloaded"
    )

    page.wait_for_selector(".product_pod")

    print("✅ Website Loaded Successfully\n")

    products = page.locator(".product_pod")

    count = products.count()

    print("=" * 50)
    print(f"📚 Total Products Found: {count}")
    print("=" * 50)

    # =========================================
    # SCRAPING LOOP
    # =========================================

    for i in range(count):

        try:

            product = products.nth(i)

            title = product.locator(
                "h3 a"
            ).get_attribute("title")

            price = product.locator(
                ".price_color"
            ).inner_text()

            availability = product.locator(
                ".availability"
            ).inner_text().strip()

            data = [
                title,
                price,
                availability
            ]

            # SAVE TO GOOGLE SHEETS
            sheet.append_row(data)

            print(f"""
✅ Product #{i + 1} Saved Successfully

📖 Title : {title}
💰 Price : {price}
📦 Stock : {availability}

{'-' * 50}
""")

        except Exception as e:

            print(f"""
❌ Error While Scraping Product #{i + 1}

Error:
{e}

{'-' * 50}
""")

    print("\n🎉 Scraping Completed Successfully!\n")

    browser.close()
    