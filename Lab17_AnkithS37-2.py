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

# Process overall results.
response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")

# Process repository information.
repo_dicts = response_dict["items"]
repo_links, stars, hover_texts = [], [], []
for repo_dict in repo_dicts:
    # Turn repo names into active links.
    repo_name = repo_dict["name"]
    repo_url = repo_dict["html_url"]
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)
    stars.append(repo_dict["stargazers_count"])

    # Build hover text with the owner and description.
    owner = repo_dict["owner"]["login"]
    description = repo_dict["description"]
    hover_text = f"{owner}<br />{description}"
    hover_texts.append(hover_text)

print(f"Repositories found: {len(repo_links)}")