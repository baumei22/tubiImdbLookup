#binary tree with nodes sorted by tmdbId
class movTree:
    def __init__(self, root):
        self.root = root
    def sort(self):
        if(self.left != None):
            #correct ordering
            if(self.left.id <= self.id):
                self.left.sort()
            #incorrect ordering; self.left.id > self.id
            else:
                #swap places
                larger = self.left
                if(self.parent != None):
                    if(self.parent.left == self):
                        self.parent.left == larger
                    else:
                        self.parent.right == larger
                larger.parent = self.parent
                self.parent = larger

                self.left = larger.left
                self.left.parent = self
                larger.left = self

                temp = larger.right
                larger.right = self.right
                larger.right.parent = larger
                self.right = temp
                self.right.parent = self
                #need to keep going up if it's also larger than it's grandparent
                if(larger.parent != None):
                    larger.parent.sort()
                self.left.sort()
        if(self.right != None):
            #correct ordering
            if(self.right.id >= self.id):
                self.right.sort()
            #incorrect ordering
            else:
                #swap places
                smaller = 
    def addMovie(self, movie):
        
    def removeMovie(self, movie):
        
#binary node with more info
class movie:
    def __init__(self, title, tmdbId, imdbId = None, left = None, right = None, parent = None):
        self.title = title
        self.tmdbId = tmdbId
        self.imdbId = imdbId
        self.left = left
        self.right = right
        self.parent = parent
        #id for sorting tree
        self.id = tmdbId
        
    def getRight(self):
        return self.right
    def getLeft(self):
        return self.left
    def getTitle(self):
        return self.title
    def gettmdbId(self):
        return self.tmdbId
    def getimdbId(self):
        return self.imdbId
    def getParent(self):
        return self.parent
    #will need to trigger a search for the two ids and re-sort
    def setTitle(self, newTitle):
        self.title = newTitle
        return newTitle
    def settmbdId(self, newId):
        self.tmdbId = newId
    def setimdbId(self, newId):
        self.imdbId = newId
