import ast

with open('moviesWithIds.txt', 'r', encoding = 'utf-8') as f:
        myList = [ast.literal_eval(line.strip()) for line in f]
        print(len(myList))
