#Circular queue
# Empty => front = rear = -1
# Full => rear + 1 = front
# front = rear => only one element is present
# print([None]*6)

class CircularQueue:
    def __init__(self,size):
        self.size = size
        self.front = self.rear = -1
        self.items = [None]*self.size 
    
    def enqueue(self,value):
        if((self.rear+1)%self.size == self.front):
            print("Circular Queue is full")
        elif(self.front == -1):
            self.rear = self.front = 0
            self.items[self.rear] = value 
        else:
            self.rear = (self.rear+1)%self.size
            self.items[self.rear] = value
        
    def dequeue(self):
        if(self.front == -1):
            print("Circular Queue is empty")
        elif(self.front == self.rear):
            print(self.items[self.front])
            self.front = self.rear = -1
        else:
            print(self.items[self.front],"is deleted")
            self.front = (self.front+1)%self.size
            
cq = CircularQueue(5)
cq.enqueue(10)
cq.enqueue(20)
cq.enqueue(30)
cq.enqueue(40)
cq.enqueue(50)
# cq.enqueue(60)     # => Circular Queue is full
cq.dequeue()
cq.enqueue(60)      #Now we can add 60 cause we deleted 10
# cq.enqueue(70)    #This cant be added cause circular queue is full
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()
cq.dequeue()       #Now circular queue is empty