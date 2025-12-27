# Online Leads Scraper
A Python-based web scraping project to extract business leads from YellowPages and save them in CSV and Excel formats. Built using Selenium and Pandas, this tool automates the collection of business information like names, phone numbers, categories, and addresses.

## Features
- Scrapes business leads from YellowPages for a specified search term and location.
- Saves results in CSV and Excel formats.
- Headless browser support for faster scraping without opening the browser window.
- Handles multiple pages automatically.
- Logging included to track scraping progress and errors.

## Technologies & Libraries
- Python 3.x
- Selenium
- WebDriver Manager
- Pandas
- Chrome WebDriver
- Logging

## Setup & Installation
1. Clone the repository: git clone https://github.com/muaaz1094/online-leads-scraper.git and cd online-leads-scraper
2. Create a virtual environment: python -m venv venv
3. Activate the virtual environment: 
   - Windows (PowerShell): .\venv\Scripts\Activate.ps1
   - Windows (CMD): .\venv\Scripts\activate.bat
   - Mac/Linux: source venv/bin/activate
4. Install the dependencies: pip install -r requirements.txt
5. Run the scraper: python scraper.py

## Output
- All scraped data is saved in the output/ directory: business_leads.csv and business_leads.xlsx
- Columns included: Name, Phone, Category, Address

## Configuration
- HEADLESS in scraper.py: Set to True to run the browser in the background, or False to see it visually.
- DELAY_BETWEEN_PAGES: Adjust the delay between page requests to avoid being blocked.
- Modify the search term and location directly in the scraper URL to scrape other businesses.

## Screenshots
- Scraper Running: screenshots/terminal-success.png
- Excel Output: screenshots/excel-preview.png
- Code Structure: screenshots/code-structure.png

## License
This project is licensed under the MIT License. See the LICENSE file for details.

## Author
Muaaz Bin Waqas  
GitHub: https://github.com/muaaz1094  
Portfolio: Add your portfolio link here
