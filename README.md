# Simhash Based Webpage Similarity Checker

## Overview

This project is a Python program that fetches the body content of two webpages, computes their Simhash values, and compares them to find how similar the two pages are.

Simhash is a hashing technique commonly used in search engines to detect near-duplicate documents. In this project, I implemented the complete process starting from web scraping to hash comparison.

The program takes two URLs as command line input and prints their Simhash values and the number of common bits between them.

---

## Features

* Fetches webpage content using HTTP request
* Extracts clean body text from HTML
* Counts frequency of each word (case insensitive)
* Implements 64-bit Polynomial Rolling Hash
* Computes Simhash of the document
* Compares Simhash of two webpages
* Displays similarity in terms of common bits

---

## Technologies Used

* Python 3
* requests library
* BeautifulSoup (bs4)
* Regular Expressions (re)
* Command Line Interface

---

## How It Works

The project works in the following steps:

1. The program fetches the webpage body using the requests library.
2. HTML is parsed using BeautifulSoup.
3. All words are extracted and converted to lowercase.
4. Frequency of each word is calculated.
5. Each word is converted into a 64-bit hash using polynomial rolling hash function.
6. Simhash is computed using the weighted hash values.
7. Simhash of both URLs is compared using XOR operation.
8. The program prints how many bits are common.

More common bits means more similar webpages.

---

## How to Run

### Step 1: Install dependencies

```bash
pip install requests beautifulsoup4
```

### Step 2: Run the program

```bash
python simhash_compare.py URL1 URL2
```

Example:

```bash
python simhash_compare.py https://example.com https://example.org
```

---

## Example Output

```
Simhash 1: 123456789012345
Simhash 2: 123456789045678

Common bits: 52
```

---

## Project Structure

```
simhash_compare.py
README.md
```

---

## Learning Outcome

Through this project, I learned:

* How to fetch and parse webpages
* How hashing works
* Implementation of polynomial rolling hash
* Concept of Simhash
* How search engines detect similar pages



## Author

Rahul Kumar


