from pathlib import Path
from urllib.parse import urljoin

import pandas as pd
from playwright.sync_api import sync_playwright


BASE_URL = "https://books.toscrape.com/"
OUTPUT_FILE = Path("output/books.csv")
SCREENSHOT_FOLDER = Path("screenshots")


def get_book_category(detail_page, product_url):
    """
    Open the individual book page and extract its category.
    """

    try:
        detail_page.goto(
            product_url,
            wait_until="domcontentloaded",
            timeout=30000
        )

        breadcrumb_items = detail_page.locator(
            "ul.breadcrumb li"
        )

        if breadcrumb_items.count() >= 3:
            return (
                breadcrumb_items
                .nth(2)
                .inner_text()
                .strip()
            )

    except Exception as error:
        print(
            f"Could not extract category from "
            f"{product_url}: {error}"
        )

    return "Unknown"


def scrape_books():
    """
    Scrape every available book from all listing pages.
    """

    books_data = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(
            headless=True
        )

        listing_page = browser.new_page(
            viewport={
                "width": 1440,
                "height": 900
            }
        )

        detail_page = browser.new_page(
            viewport={
                "width": 1440,
                "height": 900
            }
        )

        listing_page.set_default_timeout(30000)
        detail_page.set_default_timeout(30000)

        current_url = BASE_URL
        page_number = 1

        try:
            while current_url:
                print(
                    f"\nOpening listing page "
                    f"{page_number}: {current_url}"
                )

                listing_page.goto(
                    current_url,
                    wait_until="domcontentloaded",
                    timeout=30000
                )

                listing_page.wait_for_selector(
                    "article.product_pod"
                )

                book_cards = listing_page.locator(
                    "article.product_pod"
                )

                total_books = book_cards.count()

                print(
                    f"Books found on page "
                    f"{page_number}: {total_books}"
                )

                for index in range(total_books):
                    book = book_cards.nth(index)

                    title_element = book.locator(
                        "h3 a"
                    )

                    title = (
                        title_element
                        .get_attribute("title")
                        or "Unknown"
                    )

                    price = (
                        book
                        .locator(".price_color")
                        .inner_text()
                        .strip()
                    )

                    availability = (
                        book
                        .locator(".availability")
                        .inner_text()
                        .strip()
                    )

                    rating_class = (
                        book
                        .locator(".star-rating")
                        .get_attribute("class")
                        or ""
                    )

                    rating = (
                        rating_class
                        .replace("star-rating", "")
                        .strip()
                    )

                    relative_link = (
                        title_element
                        .get_attribute("href")
                        or ""
                    )

                    product_link = urljoin(
                        listing_page.url,
                        relative_link
                    )

                    image_element = book.locator(
                        ".image_container img"
                    )

                    relative_image_url = (
                        image_element
                        .get_attribute("src")
                        or ""
                    )

                    image_url = urljoin(
                        listing_page.url,
                        relative_image_url
                    )

                    category = get_book_category(
                        detail_page,
                        product_link
                    )

                    books_data.append(
                        {
                            "Title": title,
                            "Price": price,
                            "Rating": rating,
                            "Availability": availability,
                            "Category": category,
                            "Image URL": image_url,
                            "Product Link": product_link,
                            "Page Number": page_number
                        }
                    )

                    print(
                        f"{len(books_data)}. "
                        f"{title} | "
                        f"{price} | "
                        f"{rating} | "
                        f"{category}"
                    )

                    # Small delay to avoid sending requests too quickly.
                    detail_page.wait_for_timeout(200)

                next_button = listing_page.locator(
                    "li.next a"
                )

                if next_button.count() > 0:
                    next_link = (
                        next_button
                        .first
                        .get_attribute("href")
                        or ""
                    )

                    current_url = urljoin(
                        listing_page.url,
                        next_link
                    )

                else:
                    print(
                        "\nLast page reached. "
                        "No next button found."
                    )

                    current_url = None

                page_number += 1

        except Exception as error:
            SCREENSHOT_FOLDER.mkdir(
                parents=True,
                exist_ok=True
            )

            screenshot_path = (
                SCREENSHOT_FOLDER
                / "scraping_error.png"
            )

            try:
                listing_page.screenshot(
                    path=str(screenshot_path),
                    full_page=True
                )

                print(
                    f"Error screenshot saved at: "
                    f"{screenshot_path.resolve()}"
                )

            except Exception:
                pass

            raise error

        finally:
            browser.close()

    return books_data


def save_to_csv(books_data):
    """
    Convert scraped records into a Pandas DataFrame,
    clean them and save them to CSV.
    """

    if not books_data:
        print("No books were scraped.")
        return

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    dataframe = pd.DataFrame(
        books_data
    )

    dataframe.drop_duplicates(
        subset=["Product Link"],
        keep="first",
        inplace=True
    )

    dataframe.sort_values(
        by=[
            "Page Number",
            "Title"
        ],
        inplace=True
    )

    dataframe.reset_index(
        drop=True,
        inplace=True
    )

    dataframe.to_csv(
        OUTPUT_FILE,
        index=False,
        encoding="utf-8-sig"
    )

    print(
        "\nScraping completed successfully!"
    )

    print(
        f"Total unique books saved: "
        f"{len(dataframe)}"
    )

    print(
        f"Total pages scraped: "
        f"{dataframe['Page Number'].max()}"
    )

    print(
        f"CSV saved at: "
        f"{OUTPUT_FILE.resolve()}"
    )


def main():
    try:
        books = scrape_books()
        save_to_csv(books)

    except Exception as error:
        print(
            f"\nScraping failed: {error}"
        )


if __name__ == "__main__":
    main()