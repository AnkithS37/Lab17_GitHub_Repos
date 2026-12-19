"""
Program Name: Lab17_AnkithS37-2.py
Author: Ankith Srivathsan
Purpose: Use the GitHub API to find the most-starred JavaScript
    repositories and plot them as an interactive bar chart with plotly.
Starter Code Links: Python Crash Course 3rd Edition, Chapter 17
(python_repos_visual.py) https://github.com/ehmatthes/pcc_3e
Date: December 18, 2026
"""

import requests

# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:javascript+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")