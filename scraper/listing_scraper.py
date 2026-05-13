from scraper.config import (
    BASE_URL,
    MAX_PAGES
)

from scraper.utils import (
    get_soup,
    random_delay
)

from scraper.company_scraper import (
    scrape_company_details
)

# -------------------------------------------------
# SCRAPE LISTING PAGES
# -------------------------------------------------

def scrape_listing_pages():

    final_data = []

    # ---------------------------------------------
    # LOOP THROUGH PAGES
    # ---------------------------------------------

    for page in range(1, MAX_PAGES + 1):

        print("=" * 50)
        print(f"Scraping Page {page}")
        print("=" * 50)

        # -----------------------------------------
        # LISTING PAGE URL
        # -----------------------------------------

        listing_url = (
            f"{BASE_URL}/list-of-companies?page={page}"
        )

        # -----------------------------------------
        # GET PAGE HTML
        # -----------------------------------------

        soup = get_soup(listing_url)

        if soup is None:
            continue

        # -----------------------------------------
        # FIND COMPANY CARDS
        # -----------------------------------------

        company_cards = soup.find_all(
            "div",
            class_="companyCardWrapper"
        )

        print(
            f"Companies Found: "
            f"{len(company_cards)}"
        )

        # -----------------------------------------
        # LOOP THROUGH COMPANY CARDS
        # -----------------------------------------

        for card in company_cards:

            try:

                # ---------------------------------
                # FIND ALL LINKS
                # ---------------------------------

                all_links = card.find_all(
                    "a",
                    href=True
                )

                company_slug = None

                # ---------------------------------
                # FIND REVIEW LINK
                # ---------------------------------

                for link in all_links:

                    href = link.get(
                        "href",
                        ""
                    )

                    print(
                        f"Found Link: {href}"
                    )

                    # Example:
                    # /reviews/tcs-reviews

                    if "/reviews/" in href:

                        # Extract slug
                        company_slug = (
                            href.split(
                                "/reviews/"
                            )[-1]
                            .replace(
                                "-reviews",
                                ""
                            )
                        )

                        break

                # ---------------------------------
                # SKIP INVALID SLUG
                # ---------------------------------

                if not company_slug:

                    print(
                        "No company slug found"
                    )

                    continue

                # ---------------------------------
                # BUILD COMPANY PROFILE URL
                # ---------------------------------

                company_url = (
                    f"{BASE_URL}/overview/"
                    f"{company_slug}-overview"
                )

                # ---------------------------------
                # PRINT URL
                # ---------------------------------

                print(
                    f"Scraping: {company_url}"
                )

                # ---------------------------------
                # RANDOM DELAY
                # ---------------------------------

                random_delay()

                # ---------------------------------
                # SCRAPE COMPANY DETAILS
                # ---------------------------------

                company_data = (
                    scrape_company_details(
                        company_url
                    )
                )

                # ---------------------------------
                # STORE DATA
                # ---------------------------------

                if company_data:

                    company_data[
                        "Profile URL"
                    ] = company_url

                    final_data.append(
                        company_data
                    )

            except Exception as e:

                print(
                    f"Error: {e}"
                )

    # ---------------------------------------------
    # RETURN FINAL DATA
    # ---------------------------------------------

    return final_data