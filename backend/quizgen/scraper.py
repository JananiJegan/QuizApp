import requests
from bs4 import BeautifulSoup

def scrape_wikipedia(url):
    resp = requests.get(url, headers={'User-Agent':'wiki-quiz-bot/1.0'})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, 'html.parser')
    title_tag = soup.find('h1', id='firstHeading')
    title = title_tag.get_text(strip=True) if title_tag else url
    content = soup.find('div', class_='mw-parser-output')
    summary = ''
    paragraphs = []
    sections = []
    if content:
        for child in content.children:
            if child.name == 'p' and child.get_text(strip=True):
                if not summary:
                    summary = child.get_text(strip=True)
                paragraphs.append(child.get_text(strip=True))
            if child.name and child.name.startswith('h'):
                sections.append(child.get_text(strip=True))
    text = '\n\n'.join(paragraphs)
    return title, summary, text, sections
