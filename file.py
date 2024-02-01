# -*- coding: utf-8 -*-
"""
Created on Thu Feb  1 09:54:06 2024

@author: Deu
"""

class elem:
    def __init__(self, value):
        self.value = value
        self.next = None

class pile:
    def __init__(self):
        self.head = None

    
    def add(self, value):
        if(self.head is None):
            self.head = elem(value)
        else :
            element = self.head
            while (not element.next is None):
                element = element.next
            element.next = elem(value)
           
            
        
    def pop(self):
        if (self.head is None):
            return
        after_head = self.head.next
        head = self.head.value
        self.head = after_head
        return head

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
