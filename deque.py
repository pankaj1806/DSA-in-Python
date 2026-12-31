#Double ended queue

class Deque:
    def __init__(self):
        self.items = []
    
    def isEmpty(self):       #To check is self.items is empty or not
        return (len(self.items) == 0)
    
    def insertEnd(self,value):
        self.items.append(value)     #Inserting at rear
    
    def deleteFront(self):
        if(self.isEmpty()):
            raise Exception("Queue is empty")
        else:
            return self.items.pop(0)        #delete from first/front
    
    def insertFront(self,value):
        self.items.insert(0,value)
    
    def deleteEnd(self):
        if(self.isEmpty()):
            raise Exception("Deque is empty")
        else:
            return self.items.pop()

deque = Deque()
deque.insertEnd(10)
deque.insertFront(20)
deque.insertEnd(30)
deque.insertEnd(40)
deque.insertFront(50)
print(deque.deleteEnd())
print(deque.deleteEnd())
print(deque.deleteFront())
print(deque.deleteFront())
print(deque.deleteEnd())
# print(deque.deleteFront())