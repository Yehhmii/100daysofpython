from bs4 import BeautifulSoup
import lxml
import requests

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

google_form = ("https://docs.google.com/forms"
               "/d/e/1FAIpQLScQT1wWOF3WwvZTtb83Mb_RM6HRWUKgQaFijaDIOKQHoGFYVQ/viewform?usp=sf_link")
ZILLOW_URL = "https://appbrewery.github.io/Zillow-Clone/"

# creating a connection using requests to the site url
data = requests.get(ZILLOW_URL).text

# making a soup object
soup = BeautifulSoup(data, 'lxml')

my_links = []
all_li = soup.find("ul", class_="List-c11n-8-84-3-photo-cards")
for link in all_li.find_all('a', class_='property-card-link'):
    links = link.get('href')
    my_links.append(links)

print(my_links)
