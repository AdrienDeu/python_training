
class hachage_direct:
    def __init__(self, taille):
        self.hach = [None] * taille
        
    def hachage(self, cle):
        return cle % len(self.hach)
    
    
    def add(self, cle, val):
        index = self.hachage(cle)
        if (self.hach[index]==None):
            self.hach[index] = (cle, val)
        else :
            i = 1
            while (self.hach[index+i] is not None):
                i=i+1
            self.hach[index + i] = (cle, val)
    
    def chercher(self, cle):
        index = self.hachage(cle)
        if self.hach[index] is None:
            return None
        else:
            if self.hach[index][0]==cle:
                return self.hach[index][1]
            else:
                i = 1
                while self.hach[index + i] is not None and self.hach[index + i][0] != cle:
                    i += 1
                if self.hach[index + i] is None:
                    return None
                else:
                    return self.hach[index + i][1]

class TableHachageIndirect:
    def __init__(self, taille):
        self.hach = [None] * taille
        self.taille = taille
    def hachage(self, cle):
        return cle % self.taille
    def add(self, cle, val):
        index = self.hachage(cle)
        if self.hach[index] is None:
            self.hach[index] = [(cle, val)]
        else:
            self.hach[index].append((cle, val))
    def rechercher(self, cle):
        index = self.hachage(cle)
        if self.hach[index] is None:
            return None
        else:
            for i in range(len(self.hach[index])):
                if self.hach[index][i][0] == cle:
                    return self.hach[index][i][1]
            return None


table = TableHachageIndirect(10)
table.add(1, 1)
table.add(1, 2)
table.add(11, 3)
table.add(2, 1)
table.add(8, 4)
print(table.rechercher(1))