#binary tree with nodes sorted by tmdbId
class movTree:
    def __init__(self, root):
        self.root = root
    def sort(self, node):
        if(node.left != None):
            #correct ordering
            if(node.left.id <= node.id):
                node.left.sort()
            #incorrect ordering; node.left.id > node.id
            else:
                #swap places
                larger = node.left
                if(node.parent != None):
                    if(node.parent.left == node):
                        node.parent.left == larger
                    else:
                        node.parent.right == larger
                larger.parent = node.parent
                node.parent = larger

                node.left = larger.left
                node.left.parent = node
                larger.left = node

                temp = larger.right
                larger.right = node.right
                larger.right.parent = larger
                node.right = temp
                node.right.parent = node
                #need to keep going up if it's also larger than it's grandparent
                if(larger.parent != None):
                    larger.parent.sort()
                node.left.sort()
        if(node.right != None):
            #correct ordering
            if(node.right.id >= node.id):
                node.right.sort()
            #incorrect ordering
            else:
                #swap places
                smaller = node.right
                if(node.parent != None):
                    if(node.parent.right == node):
                        node.parent.right = smaller
                    else:
                        node.parent.left = smaller
                smaller.parent = node.parent
                node.parent = smaller

                node.right = smaller.right
                smaller.right = node
                node.right.parent = node

                temp = smaller.left
                smaller.left = node.left
                smaller.left.parent = smaller
                node.left = temp
                node.left.parent = node

    def addMovie(self, movie):
        #movie not already in structure
        exists = search(movie.id)
        if(exists == None):
            root.parent = movie
            movie.left = root
            self.root = movie
            sort(self, self.root)
            return movie
        else:
            return exists

    def removeMovie(self, movie):
        if(movie.parent == None):
            if(movie.right == None):
                
            cur = movie.right
            if(cur.left == None):
                cur.left = movie.left
            while(cur.left != None):
                cur = cur.left
            cur.left = movie.left
            cur.right = movie.right


    def search(self, idNum):
        cur = self.root
        while(cur != None && cur.id != idNum):
            if(cur.id < idNum):
                cur = cur.right
            elif(cur.id > idNum):
                cur = cur.left
        if(cur.id == idNum):
            return cur
        else:
            return None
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
