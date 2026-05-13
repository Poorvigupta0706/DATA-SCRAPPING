import os
import pandas as pd

from scraper.listing_scraper import (
    scrape_listing_pages
)

os.makedirs(
    "data",
    exist_ok=True
)


print("\n" + "=" * 50)
print("Starting AmbitionBox Scraper")
print("=" * 50)

try:

    companies = scrape_listing_pages()

    df = pd.DataFrame(companies)

    output_file = (
        "data/companies.csv"
    )


    df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )


    print("\n" + "=" * 50)
    print("SCRAPING COMPLETED")
    print("=" * 50)

    print(
        f"Total Companies Scraped: "
        f"{len(df)}"
    )

    print(
        f"CSV Saved At: "
        f"{output_file}"
    )

except Exception as e:

    print("\n[ERROR OCCURRED]")
    print(e)