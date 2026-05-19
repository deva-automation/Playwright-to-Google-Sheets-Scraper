# 📊 Web Scraper to Google Sheets Automation
An automated web scraping script that extracts product data and saves it directly to live Google Sheets in real-time.

## 🚀 Key Features
- **Dynamic Scraping:** Uses `Playwright` to handle JavaScript-heavy websites.
- **Live Sync:** Automatically appends data to Google Sheets using `gspread`.
- **Error Handling:** Robust try-except blocks for uninterrupted scraping.

## 🛠️ Technology Stack
- Python 3
- Playwright (Headless Browser)
- Google Sheets API
- OAuth2 Authentication

## 🔒 Note on Security
The `creds.json` file is required for Google Sheets API authentication but is excluded from this repository for security reasons.
