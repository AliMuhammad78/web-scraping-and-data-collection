import pandas as pd
import os
import re
import html
from pathlib import Path


# ============================================================
# 1. SETTINGS
# ============================================================

CSV_FILE = "bbc_news_2026_08_12.csv"
OUTPUT_FOLDER = "bbc_news_website"
ARTICLES_FOLDER = os.path.join(OUTPUT_FOLDER, "articles")


# ============================================================
# 2. READ CSV FILE
# ============================================================

df = pd.read_csv(CSV_FILE)

print(f"Articles loaded: {len(df)}")


# ============================================================
# 3. CREATE WEBSITE FOLDERS
# ============================================================

Path(OUTPUT_FOLDER).mkdir(exist_ok=True)
Path(ARTICLES_FOLDER).mkdir(exist_ok=True)


# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

def clean_value(value, default="Unknown"):
    """
    Convert missing values into a readable string.
    """
    if pd.isna(value) or str(value).strip() == "":
        return default

    return str(value).strip()


def create_slug(title, index):
    """
    Create a safe filename from the article title.
    """

    title = clean_value(title, "article")

    # Convert to lowercase
    slug = title.lower()

    # Remove characters that are not letters or numbers
    slug = re.sub(r"[^a-z0-9]+", "-", slug)

    # Remove extra hyphens
    slug = slug.strip("-")

    # Limit filename length
    slug = slug[:70]

    # Add article number to guarantee uniqueness
    return f"article-{index + 1:03d}-{slug}.html"


# ============================================================
# 5. CSS STYLE
# ============================================================

CSS = """
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, Helvetica, sans-serif;
    background: #f4f6f8;
    color: #1f2937;
}

.header {
    background: #111827;
    color: white;
    padding: 35px 20px;
}

.header-content {
    max-width: 1200px;
    margin: auto;
}

.header h1 {
    margin: 0;
    font-size: 32px;
}

.header p {
    margin-top: 10px;
    color: #cbd5e1;
}

.container {
    max-width: 1200px;
    margin: 35px auto;
    padding: 0 20px;
}

.stats {
    display: flex;
    gap: 15px;
    margin-bottom: 30px;
    flex-wrap: wrap;
}

.stat {
    background: white;
    padding: 15px 20px;
    border-radius: 10px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.06);
}

.stat strong {
    display: block;
    font-size: 22px;
    color: #111827;
}

.stat span {
    color: #6b7280;
    font-size: 13px;
}

.news-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: 22px;
}

.card {
    background: white;
    border-radius: 12px;
    padding: 22px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.07);
    transition: transform 0.2s, box-shadow 0.2s;
}

.card:hover {
    transform: translateY(-4px);
    box-shadow: 0 7px 20px rgba(0,0,0,0.12);
}

.category {
    display: inline-block;
    background: #e0f2fe;
    color: #0369a1;
    padding: 5px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: bold;
    margin-bottom: 12px;
}

.card h2 {
    margin: 0 0 12px;
    font-size: 20px;
    line-height: 1.4;
}

.card h2 a {
    color: #111827;
    text-decoration: none;
}

.card h2 a:hover {
    color: #2563eb;
}

.meta {
    color: #6b7280;
    font-size: 13px;
    margin-bottom: 15px;
}

.description {
    color: #4b5563;
    line-height: 1.6;
    font-size: 14px;
}

.read-more {
    display: inline-block;
    margin-top: 18px;
    color: #2563eb;
    text-decoration: none;
    font-weight: bold;
    font-size: 14px;
}

.read-more:hover {
    text-decoration: underline;
}

.footer {
    margin-top: 50px;
    padding: 25px;
    text-align: center;
    background: #111827;
    color: #9ca3af;
    font-size: 13px;
}


/* Article Page */

.article-container {
    max-width: 900px;
    margin: 45px auto;
    padding: 0 20px;
}

.article {
    background: white;
    padding: 45px;
    border-radius: 14px;
    box-shadow: 0 3px 15px rgba(0,0,0,0.07);
}

.article h1 {
    font-size: 38px;
    line-height: 1.25;
    margin: 15px 0;
}

.article-description {
    font-size: 19px;
    line-height: 1.7;
    color: #4b5563;
    margin-top: 25px;
}

.article-info {
    color: #6b7280;
    font-size: 14px;
    margin: 15px 0 25px;
}

.source-link {
    display: inline-block;
    margin-top: 25px;
    padding: 12px 18px;
    background: #2563eb;
    color: white;
    border-radius: 8px;
    text-decoration: none;
    font-weight: bold;
}

.source-link:hover {
    background: #1d4ed8;
}

.back-link {
    display: inline-block;
    margin-bottom: 20px;
    color: #2563eb;
    text-decoration: none;
    font-weight: bold;
}

@media (max-width: 600px) {

    .header h1 {
        font-size: 25px;
    }

    .article {
        padding: 25px;
    }

    .article h1 {
        font-size: 28px;
    }

}
"""


# ============================================================
# 6. CREATE INDIVIDUAL ARTICLE PAGES
# ============================================================

article_cards = []

for index, row in df.iterrows():

    title = clean_value(row.get("title"), "Untitled Article")
    description = clean_value(row.get("description"), "No description available.")
    category = clean_value(row.get("category"))
    published = clean_value(row.get("published"))
    scraped_at = clean_value(row.get("scraped_at"))
    url = clean_value(row.get("url"), "#")

    filename = create_slug(title, index)

    # Escape text before putting it into HTML
    safe_title = html.escape(title)
    safe_description = html.escape(description)
    safe_category = html.escape(category)
    safe_published = html.escape(published)
    safe_scraped_at = html.escape(scraped_at)
    safe_url = html.escape(url, quote=True)

    # --------------------------------------------------------
    # Individual article page
    # --------------------------------------------------------

    article_html = f"""<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>{safe_title}</title>

    <style>
        {CSS}
    </style>
</head>

<body>

<header class="header">
    <div class="header-content">
        <h1>BBC News Scraper</h1>
        <p>Scraped News Article</p>
    </div>
</header>

<main class="article-container">

    <a class="back-link" href="../index.html">
        ← Back to All Articles
    </a>

    <article class="article">

        <span class="category">
            {safe_category}
        </span>

        <h1>
            {safe_title}
        </h1>

        <div class="article-info">
            Published: {safe_published}
            &nbsp; • &nbsp;
            Scraped: {safe_scraped_at}
        </div>

        <p class="article-description">
            {safe_description}
        </p>

        <a
            class="source-link"
            href="{safe_url}"
            target="_blank"
            rel="noopener noreferrer"
        >
            View Original BBC Article →
        </a>

    </article>

</main>

<footer class="footer">
    BBC News Scraper • Article metadata collected using Python
</footer>

</body>
</html>
"""

    # Save article page
    article_path = os.path.join(ARTICLES_FOLDER, filename)

    with open(article_path, "w", encoding="utf-8") as file:
        file.write(article_html)

    # --------------------------------------------------------
    # Create card for index.html
    # --------------------------------------------------------

    article_card = f"""
    <article class="card">

        <span class="category">
            {safe_category}
        </span>

        <h2>
            <a href="articles/{filename}">
                {safe_title}
            </a>
        </h2>

        <div class="meta">
            {safe_published}
        </div>

        <p class="description">
            {safe_description}
        </p>

        <a
            class="read-more"
            href="articles/{filename}"
        >
            Read Article →
        </a>

    </article>
    """

    article_cards.append(article_card)


# ============================================================
# 7. CREATE INDEX PAGE
# ============================================================

total_articles = len(df)

categories = (
    df["category"]
    .dropna()
    .nunique()
    if "category" in df.columns
    else 0
)

index_html = f"""<!DOCTYPE html>
<html lang="en">

<head>

    <meta charset="UTF-8">

    <meta
        name="viewport"
        content="width=device-width, initial-scale=1.0"
    >

    <title>BBC News Scraper</title>

    <style>
        {CSS}
    </style>

</head>

<body>

<header class="header">

    <div class="header-content">

        <h1>BBC News Scraper</h1>

        <p>
            A collection of news articles scraped using Python
        </p>

    </div>

</header>


<main class="container">

    <section class="stats">

        <div class="stat">
            <strong>{total_articles}</strong>
            <span>Articles Collected</span>
        </div>

        <div class="stat">
            <strong>{categories}</strong>
            <span>Categories</span>
        </div>

        <div class="stat">
            <strong>Python</strong>
            <span>Scraping Tool</span>
        </div>

    </section>


    <section class="news-grid">

        {"".join(article_cards)}

    </section>

</main>


<footer class="footer">

    BBC News Scraper
    <br>
    Data collected using Python and BeautifulSoup

</footer>

</body>

</html>
"""


# ============================================================
# 8. SAVE INDEX.HTML
# ============================================================

index_path = os.path.join(OUTPUT_FOLDER, "index.html")

with open(index_path, "w", encoding="utf-8") as file:
    file.write(index_html)


 
# 9. FINAL MESSAGE
 

print("\n" + "=" * 50)
print("WEBSITE GENERATED SUCCESSFULLY")
print("=" * 50)

print(f"Articles: {total_articles}")
print(f"Website folder: {OUTPUT_FOLDER}")
print(f"Home page: {index_path}")
print(f"Article pages: {ARTICLES_FOLDER}")

print("\nOpen this file in your browser:")
print(os.path.abspath(index_path))