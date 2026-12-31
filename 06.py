#Queue in python

class Queue:
    def __init__(self):
        self.items = []
    
    def isEmpty(self):       #To check is self.items is empty or not
        return (len(self.items) == 0)
    
    def insert(self,value):
        self.items.append(value)     #Inserting at rear
    
    def delete(self):
        if(self.isEmpty()):
            raise Exception("Queue is empty")
        else:
            return self.items.pop(0)        #delete from first/front
    
queue = Queue()
queue.insert(10)
queue.insert(20)
queue.insert(30)

print(queue.delete())
print(queue.delete())
print(queue.delete())