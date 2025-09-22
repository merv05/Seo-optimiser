"""
Python SEO Suggester 🕵️‍♂️
---------------------------

A simple tool to analyze a website URL and provide SEO optimization suggestions.

Features:
- Checks Title tag presence and length
- Checks Meta Description presence and length
- Checks H1 tag presence (and warns if multiple)
- Detects images missing ALT text
- Finds broken external links
- Checks for missing canonical link

Requirements:
- Python 3.x
- requests
- beautifulsoup4

Install dependencies:
    pip install requests beautifulsoup4

Usage:
    1. Run the script:
        python seo_suggester.py
    2. Enter the URL when prompted:
        Enter a website URL: https://example.com
    3. See SEO suggestions in terminal

Future Improvements:
- Keyword density analysis
- Page speed insights integration
- Mobile-friendly check
- Export suggestions to JSON/CSV
"""
