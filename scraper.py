import requests
from bs4 import BeautifulSoup


def fetch_live_data():
    url = "https://news.ycombinator.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')

    articles = []
    links = soup.select(".titleline > a")
    subtext = soup.select(".subtext")

    for idx, item in enumerate(links):
        title = item.getText
        href = item.get('href', None)
        vote = subtext[idx].select('.score')

        if len(vote):
            points = int(vote[0].getText.replace(' points', ''))
            if points > 50:  # Filter for "Trending" content
                articles.append({'title': title, 'link': href, 'votes': points})

    return articles