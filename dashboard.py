from pathlib import Path

import pandas as pd
import streamlit as st


CSV_FILE = Path("output/books.csv")


st.set_page_config(
    page_title="Book Scraper Dashboard",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Book Scraper Dashboard")

st.write(
    "Book data collected using Python, Playwright and Pandas."
)


if not CSV_FILE.exists():
    st.error(
        "books.csv file not found. "
        "Run `python scraper.py` first."
    )
    st.stop()


@st.cache_data
def load_data(file_modified_time):
    dataframe = pd.read_csv(CSV_FILE)

    dataframe["Price Value"] = (
        dataframe["Price"]
        .astype(str)
        .str.replace("£", "", regex=False)
    )

    dataframe["Price Value"] = pd.to_numeric(
        dataframe["Price Value"],
        errors="coerce"
    )

    return dataframe


data = load_data(
    CSV_FILE.stat().st_mtime
)


categories = sorted(
    data["Category"].dropna().unique().tolist()
)
ratings = sorted(
    data["Rating"].dropna().unique().tolist()
)

min_price = float(data["Price Value"].min(skipna=True))
max_price = float(data["Price Value"].max(skipna=True))

with st.sidebar:
    st.header("Filters")

    search_text = st.text_input("Search book titles")

    selected_categories = st.multiselect(
        "Categories",
        categories,
        default=categories
    )

    selected_ratings = st.multiselect(
        "Ratings",
        ratings,
        default=ratings
    )

    selected_price = st.slider(
        "Price range",
        min_value=min_price,
        max_value=max_price,
        value=(min_price, max_price),
        format="£%.2f"
    )


# -----------------------------
# Dashboard metrics
# -----------------------------
column1, column2, column3, column4 = st.columns(4)

with column1:
    st.metric(
        "Total Books",
        len(data)
    )

with column2:
    st.metric(
        "Categories",
        data["Category"].nunique()
    )

with column3:
    average_price = data["Price Value"].mean()

    st.metric(
        "Average Price",
        f"£{average_price:.2f}"
    )

with column4:
    five_star_books = len(
        data[data["Rating"] == "Five"]
    )

    st.metric(
        "Five-Star Books",
        five_star_books
    )


st.divider()

st.subheader("📊 Book Analytics")

chart_column1, chart_column2 = st.columns(2)

with chart_column1:
    st.write("### Books by Rating")

    rating_order = [
        "One",
        "Two",
        "Three",
        "Four",
        "Five"
    ]

    rating_counts = (
        data["Rating"]
        .value_counts()
        .reindex(rating_order, fill_value=0)
    )

    st.bar_chart(rating_counts)


with chart_column2:
    st.write("### Top 10 Categories")

    category_counts = (
        data["Category"]
        .value_counts()
        .head(10)
    )

    st.bar_chart(category_counts)
    
# -----------------------------
# Apply filters
# -----------------------------

filtered_data = data.copy()

if search_text:
    filtered_data = filtered_data[
        filtered_data["Title"]
        .str.contains(
            search_text,
            case=False,
            na=False
        )
    ]

if selected_categories:
    filtered_data = filtered_data[
        filtered_data["Category"]
        .isin(selected_categories)
    ]

if selected_ratings:
    filtered_data = filtered_data[
        filtered_data["Rating"]
        .isin(selected_ratings)
    ]

filtered_data = filtered_data[
    filtered_data["Price Value"]
    .between(
        selected_price[0],
        selected_price[1]
    )
]

st.subheader(
    f"Books Found: {len(filtered_data)}"
)


# -----------------------------
# Display books
# -----------------------------

display_columns = [
    "Title",
    "Price",
    "Rating",
    "Availability",
    "Category",
    "Image URL",
    "Product Link"
]


st.dataframe(
    filtered_data[display_columns],
    use_container_width=True,
    hide_index=True,
    column_config={
        "Image URL": st.column_config.ImageColumn(
            "Book Cover"
        ),
        "Product Link": st.column_config.LinkColumn(
            "View Book",
            display_text="Open"
        )
    }
)


# -----------------------------
# Download button
# -----------------------------

csv_data = filtered_data[
    display_columns
].to_csv(
    index=False
).encode("utf-8")


st.download_button(
    label="Download Filtered Books",
    data=csv_data,
    file_name="filtered_books.csv",
    mime="text/csv"
)