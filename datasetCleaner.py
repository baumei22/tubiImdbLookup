import ast
import pandas as pd
def main():
    with open('moviesWithIds.txt', 'r', encoding = 'utf-8') as f:
            myList = [ast.literal_eval(line.strip()) for line in f]
    
    myList = validate(myList)

    myList = toCSV(myList)

def clean(myList):
    #sometimes tmdb returns 'None' and sometimes it returns None
    for movie in myList:
        if(movie[2] == '' or movie[2] == 'None'):
            #print(movie)
            movie[2] = 'imdbIdNotFound'
            #print(movie)
    return myList

def validate(myList):
    for movie in myList: 
        if(movie[0] == '' or len(movie) < 3 or movie[1] == ''):
            answer = str(input("would you like to remove " + str(movie)))
            if(answer == "yes"):
                myList.remove(movie)
    clean(myList)
    mergeSort(myList)
    return myList

def toCSV(myList):
    dFrame = pd.DataFrame(myList, columns=['Title', 'TMDB_ID', 'IMDB_ID'])
    dFrame.to_csv('movies.csv', index = False)

def mergeSort(myList):
    return
main()
