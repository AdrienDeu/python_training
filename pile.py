# -*- coding: utf-8 -*-
"""
Created on Thu Feb  1 09:54:06 2024

@author: Deu
"""

class elem:
    def __init__(self, value):
        self.value = value
        self.prev = None

class pile:
    def __init__(self):
        self.head = None

    
    def add(self, value):
        if(self.head is None):
            self.head = elem(value)
        else :
            element = elem(value)
            last_head = self.head
            self.head = element
            element.prev = last_head
            
        
    def pop(self):
        before_head = self.head
        self.head = before_head.prev
        return before_head.value

lst = pile()
lst.add(2)
lst.add(3)
lst.add(5)
lst.add(7)
lst.add(9)
lst.add(11)
print(lst.pop())
print(lst.pop())
print(lst.pop())
print(lst.pop())
