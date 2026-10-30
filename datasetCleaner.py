import ast

def main():
    with open('moviesWithIds.txt', 'r', encoding = 'utf-8') as f:
            myList = [ast.literal_eval(line.strip()) for line in f]
    
    myList = validate(myList)

    print("Movies with no TMDB ID found: " + str(countNotFoundTMDB(myList)))
    print("Movies with no IMDB ID found: " + str(countNotFoundIMDB(myList)))

def clean(myList):
    #sometimes tmdb returns 'None' and sometimes it returns None
    for movie in myList:
        if(movie[2] == '' or movie[2] == 'None'):
            print(movie)
            movie[2] = 'imdbIdNotFound'
            print(movie)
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

def mergeSort(myList):
    return
main()
