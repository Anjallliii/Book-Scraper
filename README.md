# Book Scraper Dashboard

A web scraping project developed using Python, Playwright, Pandas and Streamlit.

The application automatically collects book information from the Books to Scrape website, saves the extracted data in a CSV file and displays it through an interactive dashboard.

## Features

- Scrapes multiple website pages
- Extracts book title
- Extracts price
- Extracts star rating
- Extracts stock availability
- Extracts book category
- Extracts book cover image
- Extracts product link
- Removes duplicate records
- Saves data to CSV
- Displays data in a Streamlit dashboard
- Search books by title
- Filter books by category
- Filter books by rating
- Filter books by price
- Displays book analytics charts
- Downloads filtered results as CSV

## Technologies Used

- Python
- Playwright
- Pandas
- Streamlit
- CSV
- Chromium
- Visual Studio Code

## Website Used

The project extracts publicly available practice data from:

https://books.toscrape.com/

Books to Scrape is a sandbox website created for practising web scraping.

## Project Structure

```text
book-scraper/
│
├── scraper.py
├── dashboard.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── output/
    └── books.csv