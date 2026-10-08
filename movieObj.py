#testing, make tree with root 1, add 11, add 4, 11 disappears


#binary tree with nodes sorted by tmdbId
class movTree:
    def __init__(self, root):
        self.root = root
        #param self, starting position of sorting
    def sort(self, node):
        if(node.left != None):
            #correct ordering
            if(node.left.id <= node.id):
                ##node.left.sort()
                self.sort(node.left)
            #incorrect ordering; node.left.id > node.id
            else:
                #swap places
                larger = node.left
                if(node.parent != None):
                    if(node.parent.left == node):
                        node.parent.left == larger
                    else:
                        node.parent.right == larger
                else:
                    self.root = larger
                larger.parent = node.parent
                node.parent = larger

                node.left = larger.left
                node.left.parent = node
                larger.left = node

                temp = larger.right
                larger.right = node.right
                if(node.right != None):
                    larger.right.parent = larger
                    
                node.right = temp
                
                if(node.right != None):
                    node.right.parent = node
                #need to keep going up if it's also larger than it's grandparent
                if(larger.parent != None):
                    ##larger.parent.sort()
                    self.sort(larger.parent)
                ##node.left.sort()
                self.sort(node.left)
        if(node.right != None):
            #correct ordering
            if(node.right.id >= node.id):
                ##node.right.sort()
                self.sort(node.right)
            #incorrect ordering
            else:
                #swap places
                smaller = node.right
                if(node.parent != None):
                    if(node.parent.right == node):
                        node.parent.right = smaller
                    else:
                        node.parent.left = smaller
                else:
                    self.root = node.right
                smaller.parent = node.parent
                node.parent = smaller

                node.right = smaller.right
                smaller.right = node
                node.right.parent = node

                ########FIX INCASE NODE.left or right are None
                temp = smaller.left
                smaller.left = node.left
                smaller.left.parent = smaller
                node.left = temp
                node.left.parent = node

    def addMovie(self, movie):
        #movie not already in structure
        exists = self.search(movie.id)
        if(exists == None):
            self.root.parent = movie
            movie.left = self.root
            self.root = movie
            print("sorting")
            self.sort(self.root)
            return movie
        else:
            return exists
    #returns node that replaced the removed node
    def removeMovie(self, movie):
        if(movie.parent == None):
            if(movie.right == None):
                if(movie.left == None):
                    return None
            cur = movie.right
            if(cur.left == None):
                cur.left = movie.left
            while(cur.left != None):
                cur = cur.left
            cur.left = movie.left
            cur.right = movie.right


    def search(self, idNum):
        cur = self.root
        while(cur != None and cur.id != idNum):
            if(cur.id < idNum):
                cur = cur.right
            elif(cur.id > idNum):
                cur = cur.left
        if(cur != None and cur.id == idNum):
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
