from bs4 import BeautifulSoup
from selenium import webdriver
import time
import re
import requests
#import movieObj
def main():
    headers = startUp('eyJhbGciOiJIUzI1NiJ9.eyJhdWQiOiI4MzAyZjBiNTg4MmU2NGNlNGZmN2JhOGFkYzQ5ZTM3OCIsIm5iZiI6MTc4OTUzMTE3OC40NDksInN1YiI6IjZhYWExNDJhM2Y4YTM1YjQxMmU5NTE2YyIsInNjb3BlcyI6WyJhcGlfcmVhZCJdLCJ2ZXJzaW9uIjoxfQ.hQnFfNjklarSEbEWFakHmAahSWDtFsGiqYtnukKN7Kk')
    #myList = ripTubi()
    myList = ripTubiSitemap()
    findtmdbId(myList, headers)
    findimdbId(myList, headers)
    #create and write file
    writeTo('fromSitemap', myList)
    print(myList)
#logs into tmdb api
def startUp(key):
    keyHeader = "Bearer " + key
    headers = {
        "accept": "application/json",
        "Authorization": keyHeader
    }
    return headers

#returns 2d array with just movie title in each sub array, also writes list to txt
def ripTubi():
    driver = webdriver.Chrome()
    url = "https://tubitv.com/category/action"
    driver.get(url)
    #wait for page to load
    time.sleep(5)
    #scroll down then pause 10 times
    for i in range(15):
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
    #add all unclean titles to movieTitle[]
    soup = BeautifulSoup(driver.page_source, 'lxml')
    movieTitle = soup.find_all('a', attrs={'class': 'web-content-tile__title'})
    cleanList = []
    #fill cleanList with all clean titles
    for i in range(0, len(movieTitle)):
        start = str(movieTitle[i]).find('">') + 2
        end = str(movieTitle[i]).find("</a>")

        cleanList.append(str(movieTitle[i])[start:end])
    #create new 2d array to hold more movie attributes
    dataList = [[movie] for movie in cleanList]
    #write movie titles to txt file
    writeTo('testMovFile', cleanList)
    driver.quit()
    return dataList

def ripTubiSitemap():
    driver = webdriver.Chrome()
    url = "https://tubitv.com/sitemaps/sitemap/movies/"
    driver.get(url)
    soup = BeautifulSoup(driver.page_source, 'lxml')
    fullList = []
    newMovTitle = soup.find_all('li')
    print(newMovTitle)
    for i in range(0, len(newMovTitle)):
        start = str(newMovTitle[i]).find('">') + 2
        end = str(newMovTitle[i]).find("</a>")
        
        fullList.append([str(newMovTitle[i])[start:end]])
    driver.quit()
    return fullList

def findtmdbId(dataList, headers):
    apiurlbeg = "https://api.themoviedb.org/3/search/movie?query="
    apiurlend = "&include_adult=false&language=en-US&page=1"
    for movie in dataList:
        url = apiurlbeg + movie[0] + apiurlend
        response = requests.get(url, headers=headers)

        try:
            movie.append(str(response.json().get('results')[0].get('id')))
        except IndexError:
            movie.append('tmdbIdNotFound')
    return dataList

def findimdbId(dataList, headers):
    idurlStart = "https://api.themoviedb.org/3/movie/"
    idurlEnd = "/external_ids"    
    for movie in dataList:
        idurl = idurlStart + movie[1] + idurlEnd
        imdbId = requests.get(idurl, headers=headers)
        
        try:    
            movie.append(str(imdbId.json().get('imdb_id')))
        except IndexError:
            movie.append('imdbIdNotFound')
    return dataList

def writeTo(fileName, cleanList):
    with open(fileName + '.txt', "w") as f:
        for item in cleanList:
            f.write(f"{item}\n")
main()
