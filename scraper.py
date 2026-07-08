import csv
import time
import requests
from bs4 import BeautifulSoup

# CSV file setup
csv_file = "books_data.csv"
headers = [
    "Book Title",
    "Original Price",
    "Discounted Price",
    "Discount",
    "Book URL",
]

with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(headers)

    # Example: Pehle 5 pages scrape karne ke liye loop (Aap range badha sakte hain)
    for page in range(1, 6):
        print(f"Scraping Page {page}...")
        url = f"https://www.universalbooksellers.com/general-books/page/{page}/"

        headers_browser = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        }
        response = requests.get(url, headers=headers_browser)

        if response.status_code != 200:
            print(f"Page {page} load nahi ho paya.")
            continue

        soup = BeautifulSoup(response.text, "html.parser")

        # Website ke structure ke hisaab se sahi HTML tags aur classes dhoondhein
        # Note: Ye classes aapko browser me 'Inspect Element' karke verify karni hongi
        books = soup.find_all("li", class_="product")  # Example class

        for book in books:
            try:
                # Title nikalne ke liye
                title = book.find("h2", class_="woocommerce-loop-product__title").text.strip()

                # Discount percentage
                discount = book.find("span", class_="onsale").text.strip()

                # Prices nikalne ke liye
                price_box = book.find("span", class_="price")
                del_price = price_box.find("del")
                ins_price = price_box.find("ins")

                original_price = (
                    del_price.text.strip() if del_price else "N/A"
                )
                discounted_price = (
                    ins_price.text.strip() if ins_price else price_box.text.strip()
                )

                # Product URL
                book_url = book.find("a")["href"]

                # Data ko CSV me write karein
                writer.writerow(
                    [title, original_price, discounted_price, discount, book_url]
                )

            except Exception as e:
                # Agar kisi book me koi detail missing ho to skip ya handle karein
                continue

        # Website server par zyada load na pade isliye thoda delay
        time.sleep(2)

print("Scraping completed! Data 'books_data.csv' me save ho gaya hai.")

