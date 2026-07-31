# 📚 Book Scraper Dashboard

A web scraping and data visualization project built using **Python, Playwright, Pandas, and Streamlit**.

The application automatically visits all pages of the **Books to Scrape** website, extracts book information, cleans the collected data, saves it in a CSV file, and displays it through an interactive dashboard.

---

## 📌 Project Overview

Collecting information manually from multiple website pages is repetitive and time-consuming.

This project automates the complete process:

1. Opens the website using Chromium.
2. Visits all available catalogue pages.
3. Extracts book details from every listing.
4. Opens individual book pages to collect categories.
5. Removes duplicate records.
6. Saves the cleaned data in CSV format.
7. Displays the data in an interactive Streamlit dashboard.

The scraper processes approximately:

- **50 catalogue pages**
- **1,000 unique books**
- **50 book categories**

---

## ✨ Features

### Web Scraping

- Scrapes all available catalogue pages
- Automatically handles pagination
- Extracts information from individual book pages
- Runs Chromium in headless mode
- Stops automatically after reaching the final page
- Handles missing information and scraping errors

### Data Extraction

The scraper collects:

- Book title
- Price
- Star rating
- Stock availability
- Category
- Book cover image URL
- Product page URL
- Source page number

### Data Processing

- Converts scraped records into a Pandas DataFrame
- Removes duplicate books using product URLs
- Sorts books by page number and title
- Saves data with UTF-8 encoding
- Preserves special characters such as the pound symbol

### Dashboard

- Displays total number of books
- Displays total categories
- Calculates average book price
- Shows the number of five-star books
- Searches books by title
- Filters books by category
- Filters books by rating
- Filters books by price range
- Displays book cover images
- Provides clickable product links
- Shows rating and category charts
- Downloads filtered data as CSV

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Playwright | Browser automation and web scraping |
| Chromium | Automated browser used by Playwright |
| Pandas | Data cleaning, processing, and CSV generation |
| Streamlit | Interactive dashboard development |
| CSV | Lightweight data storage |
| VS Code | Code development and debugging |
| Git and GitHub | Version control and project hosting |

---

## 🌐 Website Used

The project collects publicly displayed practice data from:

```text
https://books.toscrape.com/
```

**Books to Scrape** is a sandbox website created specifically for practising web scraping.

---

## 📂 Project Structure

```text
book-scraper-dashboard/
│
├── output/
│   └── books.csv
│
├── screenshots/
│   └── dashboard.png
│
├── scraper.py
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

### File Description

- `scraper.py` — Extracts book information from the website
- `dashboard.py` — Creates the Streamlit dashboard
- `output/books.csv` — Stores the final scraped dataset
- `requirements.txt` — Contains required Python packages
- `.gitignore` — Excludes unnecessary files from Git
- `README.md` — Contains project documentation

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/book-scraper-dashboard.git
```

Open the project folder:

```bash
cd book-scraper-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

On Windows:

```powershell
venv\Scripts\activate
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### 4. Install the dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Install Chromium for Playwright

```bash
python -m playwright install chromium
```

---

## ▶️ Run the Scraper

Run:

```bash
python scraper.py
```

The scraper will:

1. Open the catalogue.
2. Extract books from the current page.
3. Open individual book pages.
4. Extract category information.
5. Continue to the next page.
6. Stop after reaching the final page.
7. Save the results inside `output/books.csv`.

Expected completion message:

```text
Scraping completed successfully!
Total unique books saved: 1000
Total pages scraped: 50
CSV saved at: output/books.csv
```

---

## 📊 Run the Dashboard

Run:

```bash
python -m streamlit run dashboard.py
```

The dashboard will open in the browser at:

```text
http://localhost:8501
```

---

## 🔄 Project Workflow

```text
Books to Scrape Website
          ↓
Playwright Opens Chromium
          ↓
Catalogue Pages Are Visited
          ↓
Book Cards Are Located
          ↓
Book Details Are Extracted
          ↓
Individual Product Pages Are Opened
          ↓
Book Categories Are Extracted
          ↓
Pandas Cleans and Organizes the Data
          ↓
Duplicate Records Are Removed
          ↓
Data Is Saved in books.csv
          ↓
Streamlit Displays the Dashboard
```

---

## 📋 Dataset Columns

| Column | Description |
|---|---|
| Title | Name of the book |
| Price | Book price in pounds |
| Rating | Star rating from One to Five |
| Availability | Stock availability |
| Category | Book category |
| Image URL | Book cover image address |
| Product Link | Individual book page |
| Page Number | Catalogue page where the book was found |

---

## 📊 Dashboard Analytics

The dashboard displays:

- Total books scraped
- Total unique categories
- Average book price
- Total five-star books
- Books grouped by rating
- Top book categories
- Search and filtering results

---

## 📸 Dashboard Preview

Add your dashboard screenshot inside:

```text
screenshots/dashboard.png
```

Then uncomment this line:

```markdown
![Book Scraper Dashboard](screenshots/dashboard.png)
```

---

## ⚠️ Limitations

- The scraper depends on the current HTML structure of the website.
- Website selector changes may require code updates.
- Internet access is required during scraping.
- CSV storage is suitable for this project but may not be ideal for very large datasets.
- The data source is a demonstration website, not a real commercial bookstore.

---

## 🚀 Future Scope

Possible future improvements include:

- Database integration using MySQL or PostgreSQL
- Scheduled automatic scraping
- Book price history tracking
- Multiple bookstore support
- Email notifications
- Book recommendation system
- REST API development
- Cloud deployment

---

## 🎯 Learning Outcomes

This project demonstrates:

- Browser automation
- Web scraping
- CSS selectors and Playwright locators
- Pagination handling
- Data cleaning with Pandas
- CSV file operations
- Error handling
- Streamlit dashboard development
- Data filtering and visualization
- Git and GitHub version control

---

## 👩‍💻 Author

**Anjali Gupta**

B.Tech Computer Science and Engineering — Data Science

---

## 📄 Disclaimer

This project is intended only for educational purposes. It uses a publicly available sandbox website designed for web-scraping practice.