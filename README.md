# 📚 Book Scraper Dashboard

A complete web scraping and data visualization project built using **Python, Playwright, Pandas, and Streamlit**.

The application automatically visits every catalogue page of the **Books to Scrape** website, extracts detailed information about books, cleans and stores the collected data in CSV format, and displays it through an interactive dashboard.

---

## 📌 Project Overview

Collecting information manually from multiple website pages is repetitive, slow, and error-prone.

The **Book Scraper Dashboard** automates the complete process:

1. Opens the website using an automated Chromium browser.
2. Visits all available catalogue pages.
3. Finds every book card on each page.
4. Extracts basic book information.
5. Opens individual product pages to collect category information.
6. Handles pagination automatically.
7. Removes duplicate records.
8. Saves the cleaned data in a CSV file.
9. Displays the collected data through an interactive Streamlit dashboard.

The completed scraping run processed:

- **50 catalogue pages**
- **1,000 unique books**
- **50 book categories**

---

## ✨ Features

### 🌐 Web Scraping

- Scrapes all available catalogue pages
- Automatically handles pagination
- Opens individual book detail pages
- Extracts data using Playwright locators
- Runs Chromium in headless mode
- Stops automatically after reaching the final page
- Handles missing values
- Includes exception handling
- Uses a small delay between detail-page visits
- Prevents duplicate book records

### 📖 Data Extraction

The scraper collects the following information:

- Book title
- Price
- Star rating
- Stock availability
- Category
- Book cover image URL
- Product page URL
- Source catalogue page number

### 🧹 Data Processing

- Converts scraped records into a Pandas DataFrame
- Removes duplicate books using product URLs
- Sorts books by page number and title
- Resets the DataFrame index
- Preserves special characters such as the pound symbol
- Saves the final dataset using UTF-8 encoding
- Converts price values into numeric format for dashboard calculations

### 📊 Interactive Dashboard

- Displays total books
- Displays total categories
- Calculates the average book price
- Displays the number of five-star books
- Searches books by title
- Filters books by category
- Filters books by rating
- Filters books by price range
- Displays book cover images
- Provides clickable product links
- Displays books grouped by rating
- Displays top book categories
- Shows filtered results in a table
- Downloads filtered results as a CSV file

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language and application logic |
| Playwright | Browser automation and web scraping |
| Chromium | Automated browser controlled by Playwright |
| Pandas | Data cleaning, transformation, analysis, and CSV generation |
| Streamlit | Interactive dashboard development |
| CSV | Lightweight storage for the scraped dataset |
| Pathlib | File and folder path management |
| urllib | Conversion of relative links into complete URLs |
| VS Code | Code development and debugging |
| Git | Version control |
| GitHub | Project hosting and documentation |

---

## 🌐 Website Used

The project collects publicly displayed practice data from:

```text
https://books.toscrape.com/
```

**Books to Scrape** is a sandbox website created specifically for learning and practising web scraping.

---

## 📂 Project Structure

```text
Book-Scraper/
│
├── output/
│   └── books.csv
│
├── screenshots/
│   ├── dashboard.png
│   └── scraper-output.png
│
├── scraper.py
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

### File Descriptions

| File | Description |
|---|---|
| `scraper.py` | Automates Chromium and extracts book information |
| `dashboard.py` | Creates the interactive Streamlit dashboard |
| `output/books.csv` | Stores the complete scraped dataset |
| `screenshots/dashboard.png` | Shows the completed dashboard |
| `screenshots/scraper-output.png` | Shows the successful scraper terminal output |
| `requirements.txt` | Contains the required Python packages |
| `.gitignore` | Excludes unnecessary files from version control |
| `README.md` | Contains the complete project documentation |

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Anjallliiii/Book-Scraper.git
```

Open the project directory:

```bash
cd Book-Scraper
```

---

### 2. Create a virtual environment

```bash
python -m venv venv
```

---

### 3. Activate the virtual environment

#### Windows

```powershell
venv\Scripts\activate
```

#### macOS or Linux

```bash
source venv/bin/activate
```

---

### 4. Install the required packages

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

---

### 5. Install Chromium for Playwright

```bash
python -m playwright install chromium
```

---

## ▶️ Run the Scraper

Run the following command:

```bash
python scraper.py
```

The scraper will:

1. Start Playwright.
2. Launch Chromium in headless mode.
3. Open the first catalogue page.
4. Locate all book cards.
5. Extract title, price, rating, availability, image URL, and product URL.
6. Open each book detail page.
7. Extract the book category.
8. Move automatically to the next catalogue page.
9. Stop when no Next button is available.
10. Remove duplicate records.
11. Save the results inside `output/books.csv`.

Expected completion output:

```text
Last page reached. No next button found.

Scraping completed successfully!
Total unique books saved: 1000
Total pages scraped: 50
CSV saved at: output/books.csv
```

> The complete scraping process may take a few minutes because the application opens the individual detail page of every book to collect its category.

---

## 📊 Run the Dashboard

Run:

```bash
python -m streamlit run dashboard.py
```

The dashboard will open automatically in the default browser.

Local address:

```text
http://localhost:8501
```

---

## 🔄 Project Workflow

```text
Books to Scrape Website
          ↓
Playwright Starts Chromium
          ↓
Catalogue Page Is Opened
          ↓
Book Cards Are Located
          ↓
Basic Book Details Are Extracted
          ↓
Individual Product Page Is Opened
          ↓
Book Category Is Extracted
          ↓
Next Catalogue Page Is Visited
          ↓
All 50 Pages Are Processed
          ↓
1,000 Book Records Are Collected
          ↓
Pandas Creates a DataFrame
          ↓
Duplicate Records Are Removed
          ↓
Data Is Sorted and Cleaned
          ↓
Data Is Saved in books.csv
          ↓
Streamlit Loads the CSV File
          ↓
Metrics, Filters, Charts, and Books Are Displayed
```

---

## 📋 Dataset Columns

| Column | Description |
|---|---|
| `Title` | Name of the book |
| `Price` | Price of the book in pounds |
| `Rating` | Star rating from One to Five |
| `Availability` | Current stock status |
| `Category` | Category of the book |
| `Image URL` | Address of the book cover image |
| `Product Link` | Link to the individual product page |
| `Page Number` | Catalogue page where the book was found |

---

## 📊 Dashboard Analytics

The dashboard displays the following statistics:

- Total books scraped
- Total unique categories
- Average book price
- Total five-star books
- Number of books grouped by rating
- Top 10 book categories
- Number of books matching the selected filters

Current completed dataset results:

| Metric | Result |
|---|---:|
| Total Books | 1,000 |
| Catalogue Pages | 50 |
| Categories | 50 |
| Average Price | Approximately £35.07 |
| Five-Star Books | 196 |

---

## 🔎 Dashboard Filters

Users can filter the dataset using:

### Search

Search books using part or all of the book title.

### Category Filter

Select one or multiple book categories.

### Rating Filter

Select one or multiple ratings:

- One
- Two
- Three
- Four
- Five

### Price Range

Use the price slider to select the required minimum and maximum price.

---

## 📸 Dashboard Preview

![Book Scraper Dashboard](screenshots/dashboard.png)

---

## 🖥️ Scraping Output

![Scraper Terminal Output](screenshots/scraper-output.png)

---

## 💾 Download Feature

The dashboard allows users to download filtered book records as:

```text
filtered_books.csv
```

For example, a user can select:

- Category: Fiction
- Rating: Four or Five
- Price range: £20 to £40

Only matching books will be included in the downloaded CSV file.

---

## 🧠 How the Scraper Works

### Playwright Browser Automation

Playwright launches Chromium and opens the website programmatically.

```python
browser = playwright.chromium.launch(headless=True)
```

### Book Card Selection

Every book listing is contained inside:

```text
article.product_pod
```

Playwright locates all book cards using:

```python
book_cards = listing_page.locator("article.product_pod")
```

### Pagination Handling

The scraper searches for the Next button:

```python
next_button = listing_page.locator("li.next a")
```

When the Next button exists, the next page URL is generated and opened.

When no Next button is found, the scraper stops automatically.

### Category Extraction

Category information is collected from the breadcrumb on each individual product page.

Example breadcrumb:

```text
Home > Books > Poetry > Book Title
```

The third breadcrumb item contains the category.

### Duplicate Removal

Pandas removes duplicate records using the unique product URL:

```python
dataframe.drop_duplicates(
    subset=["Product Link"],
    keep="first",
    inplace=True
)
```

---

## ⚠️ Limitations

- The scraper depends on the current HTML structure of the website.
- Changes to CSS classes or selectors may require code updates.
- Internet access is required during scraping.
- Scraping speed depends on network and website response time.
- Opening every product page increases the total execution time.
- CSV storage is suitable for this dataset but may not be ideal for very large applications.
- The data source is a demonstration website and not a real commercial bookstore.
- Product prices and availability are sample values provided by the sandbox website.

---

## 🚀 Future Scope

Possible future improvements include:

- MySQL or PostgreSQL database integration
- Scheduled automatic scraping
- Book price history tracking
- Multiple bookstore support
- Email alerts for price changes
- Book recommendation system
- REST API development
- User authentication
- Advanced analytics
- Cloud deployment
- Automated testing
- Docker support

---

## 🎯 Learning Outcomes

This project demonstrates knowledge of:

- Python programming
- Browser automation
- Web scraping
- Playwright locators
- CSS selectors
- Pagination handling
- Multi-page navigation
- Data extraction
- Relative and absolute URLs
- Exception handling
- Data cleaning with Pandas
- Duplicate removal
- CSV file operations
- Streamlit dashboard development
- Interactive filtering
- Data visualization
- Git version control
- GitHub repository management
- Technical documentation

---

## 👩‍💻 Author

**Anjali Gupta**

B.Tech Computer Science and Engineering  
Data Science

---

## 📄 Disclaimer

This project is intended only for educational and learning purposes.

It uses a publicly available sandbox website created specifically for practising web scraping. The project does not scrape private information, bypass authentication, or access restricted website content.