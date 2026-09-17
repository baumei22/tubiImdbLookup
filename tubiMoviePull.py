from bs4 import BeautifulSoup
from selenium import webdriver
import time
import re
import requests
import movieObj
#connect to tmdb api
url = "https://api.themoviedb.org/3/search/movie?query=green lantern&include_adult=false&language=en-US&page=1"
urlbeg = "https://api.themoviedb.org/3/search/movie?query="
urlend = "&include_adult=false&language=en-US&page=1"
urlbegShow = "https://api.themoviedb.org/3/search/tv?query="
urlendShow = "&include_adult=false&language=en-US&page=1"
headers = {
    "accept": "application/json",
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI4MzAyZjBiNTg4MmU2NGNlNGZmN2JhOGFkYzQ5ZTM3OCIsIm5iZiI6MTc4OTUzMTE3OC40NDksInN1YiI6IjZhYWExNDJhM2Y4YTM1YjQxMmU5NTE2YyIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.hQnFfNjklarSEbEWFakHmAahSWDtFsGiqYtnukKN7Kk"
}
#it's searching for the green lantern the show in the movies category
#probably need to look at the string from tubi that says "title the show" vs
#"title the movie"
#response = requests.get(url, headers=headers)

#response.json() is a dict, results is an array of dicts
#print(response.json().get('results')[0].get('id'))

#program start
driver = webdriver.Chrome()
url = "https://tubitv.com/category/action"
driver.get(url)

time.sleep(5)
#scroll down then pause 10 times
for i in range(15):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(1)

soup = BeautifulSoup(driver.page_source, 'lxml')
movieTitle = soup.find_all('a', attrs={'class': 'web-content-tile__title'})
cleanList = []
#cleanList [][title, TMDBid]
for i in range(0, len(movieTitle)):
    start = str(movieTitle[i]).find('">') + 2
    end = str(movieTitle[i]).find("</a>")

    cleanList.append(str(movieTitle[i])[start:end])

dataList = [[movie] for movie in cleanList]
#find imdb ids
for movie in dataList:
    url = urlbeg + movie[0] + urlend
    response = requests.get(url, headers=headers)
    idurlStart = "https://api.themoviedb.org/3/movie/"
    idurlEnd = "/external_ids"

    try:
        movie.append(str(response.json().get('results')[0].get('id')))
        idurl = idurlStart + movie[1] + idurlEnd
        imdbId = requests.get(idurl, headers=headers)
        movie.append(str(imdbId.json().get('imdb_id')))
        print(movie[2])
    except IndexError:
        #doesnt work, show it probably formatted different in api
        try:
            url = urlbegShow + movie[0] + urlendShow
            movie.append(str(response.json().get('results')[0].get('id')))
        except:
           movie.append('could not find movie or show') 
    print(movie)
driver.quit()
