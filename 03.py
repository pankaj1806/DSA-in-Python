# Linked Lists in Python
class Node:
    def __init__(self,info,next=None):       #constructor function with parameter
        self.data = info
        self.next = next
        
class SinglyLinkedList:           
    def __init__(self,head=None):
        self.head = head
    
    def insertAtEnd(self,value):
        temp = Node(value)       #with default parameter(next) as none 
        if(self.head != None):
            t1 = self.head
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp
        else:
            self.head = temp 
            
    def printLL(self):    #function to print Linked List 
            t1 = self.head
            while(t1.next != None):
                print(t1.data)
                t1 = t1.next
            print(t1.data)    #to print last location data
    
    def insertAtBeg(self,val):
        temp = Node(val)
        temp.next = self.head
        self.head = temp
         
    def insertAtMid(self,value,x):
        temp = Node(value)
        t1 = self.head
        while(t1.next != None):
            if(t1.data == x):
                temp.next = t1.next 
                t1.next = temp 
            t1 = t1.next
    
    def deleteElem(self,value):
        t1 = self.head
        prev = t1 
        if(self.head.data == value):     #first element ko hi delete krna h
            self.head = t1.next
        while(t1.next != None):
            if(t1.data == value):
                prev.next = t1.next
                break
            else:
                prev = t1
                t1 = t1.next
        if(t1.data == value):
            prev.next = None
            
obj = SinglyLinkedList()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtBeg(5)
obj.insertAtMid(40,20)
obj.deleteElem(30)
obj.printLL()