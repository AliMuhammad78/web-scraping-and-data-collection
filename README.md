# 🌐 Web Scraping & APIs

> 🐍 **A practical journey into web scraping, web data extraction, and APIs with Python.**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge\&logo=python\&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge\&logo=pandas\&logoColor=white)](https://pandas.pydata.org/)
[![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-HTML%20Parsing-4B8BBE?style=for-the-badge)](https://www.crummy.com/software/BeautifulSoup/)
[![Requests](https://img.shields.io/badge/Requests-HTTP%20Requests-2C3E50?style=for-the-badge)](https://requests.readthedocs.io/)
[![APIs](https://img.shields.io/badge/APIs-Data%20Access-6C5CE7?style=for-the-badge)](#web-scraping-vs-apis)

---

This repository documents my hands-on exploration of collecting information from websites, processing the extracted data, storing it in different formats, and presenting it through a custom-generated website.

The goal was not simply to scrape a website, but to understand the complete flow:

**🌐 Web Page → 🔎 Extract Data → ⚙️ Process Data → 💾 Store Data → 🖥️ Generate Website → 📊 Present Information**

---

## 📚 What I Practiced

### 1. 🕷️ Web Scraping Fundamentals

I started by building a foundation around the concepts involved in web scraping, including:

* What web scraping is
* How websites deliver information
* HTML structure and elements
* Selecting and extracting useful information
* Structured vs unstructured data
* Practical considerations when collecting web data
* Responsible and legal use of web scraping

The introductory notebook contains Markdown-based explanations of the important concepts before moving into implementation.

---

## 2. 🐼 Web Scraping with Pandas

The first practical implementation uses **Pandas** to read tabular information directly from a web page.

This section covers:

* Reading HTML tables
* Extracting tables from web pages
* Working with scraped DataFrames
* Cleaning and organizing extracted data
* Saving scraped data into CSV files

### 📊 Example Dataset

The project includes a World Population dataset collected through Pandas:

`world_population_12-08-26.csv`

---

## 3. 📰 News Web Scraping with Requests & BeautifulSoup

The next step was moving beyond HTML tables and extracting information from a real news website.

Using:

* **Requests** for making HTTP requests
* **BeautifulSoup** for parsing HTML
* **Pandas** for structured data handling
* Python file handling for storing extracted information

I scraped BBC News articles and collected information such as article titles, links, and other relevant content.

The collected news data is stored in:

`bbc_news_2026_08_12.csv`

This represents a snapshot of the news collected on **12 August 2026**.

---

## 4. 📄 From Scraped Data to Text Files

Instead of stopping after collecting the data, I explored another step in the data pipeline.

The extracted article information was processed and stored in text-based files.

This helped me understand how scraped information can move through different storage and processing stages before being presented to users.

---

## 5. 🖥️ Automatically Generating an HTML News Website

One of the main parts of this project was turning the scraped data into a small, custom news website.

The workflow became:

```text
BBC News
   ↓
Requests
   ↓
BeautifulSoup
   ↓
Extract Article Data
   ↓
Store Data
   ↓
Generate HTML
   ↓
Custom News Website
```

The `generate_website.py` script automatically creates the website from the collected article data.

The generated website contains:

* A main `index.html`
* Individual article pages
* Article titles
* Important article information
* Links to the original BBC articles
* A clean browser-based presentation

This means the scraped information can be viewed locally through a browser instead of simply reading raw CSV or text files.

---

## 6. 📰 Individual Article Pages

The project also generates separate HTML pages for individual articles.

Each article page provides the main extracted information in a more readable format and includes a link to the **original source website**.

This was an important step in understanding how scraped data can be transformed into a user-facing application.

---

## 📁 Project Structure

The repository is organized into progressive stages:

```text
web-scraping-and-apis/
│
├── 00_introduction.ipynb
│
├── 01_pandas/
│   ├── 01_webscraping_by_pandas.ipynb
│   └── world_population_12-08-26.csv
│
├── 02_news_webscraping/
│   ├── 01_bbc_new_scraping.ipynb
│   ├── bbc_news_2026_08_12.csv
│   ├── generate_website.py
│   └── bbc_news_website/
│       ├── index.html
│       └── articles/
│           ├── article-001-....html
│           ├── article-002-....html
│           └── ...
│
└── 03_getting_data_through_apis/
```

The structure follows the learning progression rather than separating everything into unrelated scripts.

---

## 🛠️ Technologies & Libraries

### 🐍 Python

The main programming language used throughout the project.

### 🐼 Pandas

Used for:

* Reading HTML tables
* Data manipulation
* Structuring scraped information
* Saving data to CSV

### 📡 Requests

Used for:

* Sending HTTP requests
* Retrieving web pages
* Working with web resources

### 🍲 BeautifulSoup

Used for:

* Parsing HTML
* Navigating HTML structures
* Extracting specific elements and information

### 🎨 HTML & CSS

Used to transform collected information into browser-readable pages.

### 🔌 APIs

The final section begins exploring another major approach to data collection: **APIs**.

---

## 🔄 Web Scraping vs APIs

An important part of this learning process is understanding that web scraping is not always the best way to obtain data.

When a website provides an appropriate API, using the API can provide a cleaner and more structured approach to data access.

I am therefore continuing from traditional web scraping into:

* API fundamentals
* HTTP requests
* JSON responses
* API endpoints
* Parameters
* Authentication concepts
* Processing API data
* Working with different APIs

The `03_getting_data_through_apis` section is where this exploration continues.

---

## ⚖️ Responsible Web Scraping

Web scraping is not simply about writing code that extracts information.

Before scraping a website, it is important to understand the relevant:

* Terms of service
* `robots.txt`
* Copyright considerations
* Rate limits
* Website policies
* Data ownership
* Privacy considerations
* Appropriate request frequency

This project is intended for **learning, experimentation, and responsible data collection**.

When presenting scraped content, the generated article pages retain links to the original sources.

---

## 📈 Learning Progression

This repository represents my progression through several levels of web data collection:

```text
Web Scraping Concepts
        ↓
Pandas HTML Scraping
        ↓
Requests
        ↓
BeautifulSoup
        ↓
News Article Extraction
        ↓
CSV / Text Storage
        ↓
Automated HTML Generation
        ↓
Individual Article Pages
        ↓
APIs
        ↓
Further Exploration
```

The objective is to understand the concepts behind each stage rather than relying only on ready-made scraping tools.

---

## 🚀 Current Progress

At this stage, I have built a solid foundation in the **core concepts of web scraping and data collection**.

I have practiced:

* Scraping HTML tables with Pandas
* Sending HTTP requests
* Parsing HTML with BeautifulSoup
* Extracting real-world news data
* Storing scraped information
* Generating HTML pages programmatically
* Building a local news-style website from scraped data
* Linking processed content back to original sources
* Understanding the responsible and legal considerations of web scraping
* Beginning exploration of APIs

There is still much more to explore, especially around APIs, dynamic websites, advanced parsing, automation, error handling, and larger-scale data collection.

---

## 🎯 Purpose of This Repository

This repository is part of my ongoing journey of learning **Python, data collection, data analysis, and practical automation**.

Rather than learning each library in isolation, I am trying to connect the concepts into complete workflows that resemble real-world applications.

The BBC News project was particularly useful because it allowed me to go beyond simply extracting data and build a complete pipeline from **web page → scraped data → processed information → generated website**.

More experiments and API-based projects will be added as I continue exploring the field.

---

## 💡 Key Takeaway

The biggest lesson from this project is that web scraping is not just about extracting information.

It is about understanding the entire data pipeline:

> **🌐 Collect → 🔎 Parse → ⚙️ Process → 💾 Store → 🔄 Transform → 🖥️ Present**

And when an API is available, understanding when to use:

> **🔌 API → 📦 Structured Data → ⚙️ Process → 🖥️ Present**

This repository is my practical foundation for exploring both approaches further.

---

<div align="center">

### 🌐 From Web Pages to Structured Data

**🐍 Python • 🕷️ Web Scraping • 📊 Data Processing • 🔌 APIs • 🖥️ Automation**

</div>
