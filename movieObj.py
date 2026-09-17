#binary tree with nodes sorted by tmdbId
class movTree:
    def __init__(self, root):
        self.root = root
    def sort(self):

    def addMovie(self, movie):
        

#binary node with more info
class movie:
    def __init__(self, title, tmdbId, imdbId = None, left = None, right = None):
        self.title= title
        self.tmdbId = tmdbId
        self.imdbId = imdbId
        self.left = left
        self.right = right

    def getRight(self):
        return self.right
    def getLeft(self):
        return self.left
    def getTitle(self):
        return self.title
    def gettmdbId(self):
        return tmdbId
    def getimdbId(self):
        return imdbId

    #will need to trigger a search for the two ids and re-sort
    def setTitle(self, newTitle):
        self.title = newTitle
        return newTitle
    def settmbdId(self, newId):
        self.tmdbId = newId
    def setimdbId(self, newId):
        self.imdbId = newId
