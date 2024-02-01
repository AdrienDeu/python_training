# -*- coding: utf-8 -*-
"""
Created on Thu Feb  1 08:12:51 2024

@author: Deu
"""

class elem:
    def __init__(self, value):
        self.value = value
        self.next = None

class liste_chainee:
    def __init__(self):
        self.head = None

    
    def append(self, value):
        if(self.head is None):
            self.head = elem(value)
        else :
            element = self.head
            while(element.next is not None):
                element = element.next
            element.next = elem(value)


    def add_first(self, value):
        if (self.head is None) :
            self.head = elem(value)
            return
        else :
            temp = self.head
            self.head = elem(value)
            self.head.next = temp
        
    def get_first(self):
        if self.head is None :
            return None
        return self.head.value
    
    def get_last(self) :
        if self.head is None:
            return None
        element = self.head
        while(element.next is not None):
            element = element.next
        return element.value

lst = liste_chainee()
lst.append(2)
lst.append(3)
lst.append(5)
print(lst.get_first())
print(lst.get_last())
lst.add_first(6)
print(lst.get_first())
print(lst.get_last())
