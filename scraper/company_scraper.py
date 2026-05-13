from scraper.utils import (
    safe_text,
    get_soup
)

# -------------------------------------------------
# SCRAPE COMPANY DETAILS
# -------------------------------------------------

def scrape_company_details(company_url):

    soup = get_soup(company_url)

    if soup is None:
        return None

    # ---------------------------------------------
    # COMPANY NAME
    # ---------------------------------------------

    company_name = "N/A"

    h1 = soup.find("h1")

    if h1:

        company_name = safe_text(h1)

        # Clean unwanted text
        company_name = (
            company_name
            .replace("Working at", "")
            .replace("Life at", "")
            .strip()
        )

    # ---------------------------------------------
    # OVERALL RATING
    # ---------------------------------------------

    overall_rating = "N/A"

    rating_tag = soup.find(
        "span",
        class_="rating"
    )

    if rating_tag:
        overall_rating = safe_text(
            rating_tag
        )

    # ---------------------------------------------
    # TOTAL REVIEWS
    # ---------------------------------------------

    total_reviews = "N/A"

    review_tag = soup.find(
        string=lambda text:
        text and "Reviews" in text
    )

    if review_tag:
        total_reviews = (
            review_tag.strip()
        )

    # ---------------------------------------------
    # INDUSTRY
    # ---------------------------------------------

    industry = "N/A"

    industry_tag = soup.find(
        "a",
        href=lambda href:
        href and "/industry/" in href
    )

    if industry_tag:
        industry = safe_text(
            industry_tag
        )

    # ---------------------------------------------
    # DESCRIPTION
    # ---------------------------------------------

    description = "N/A"

    description_tag = soup.find("p")

    if description_tag:
        description = safe_text(
            description_tag
        )

    # ---------------------------------------------
    # KEY RATINGS
    # ---------------------------------------------

    key_ratings = {}

    categories = [
        "Work-Life Balance",
        "Salary & Benefits",
        "Job Security",
        "Skill Development",
        "Company Culture"
    ]

    for category in categories:

        rating_text = soup.find(
            string=lambda text:
            text and category in text
        )

        if rating_text:

            key_ratings[
                category
            ] = "Found"

    # ---------------------------------------------
    # RETURN FINAL DATA
    # ---------------------------------------------

    return {

        "Company Name": company_name,

        "Overall Rating": overall_rating,

        "Total Reviews": total_reviews,

        "Industry": industry,

        "Description": description,

        "Key Ratings": key_ratings
    }