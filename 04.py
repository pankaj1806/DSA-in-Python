#Double Link List

class Node:
    def __init__(self, value=None):
        self.data = value 
        self.next = None 
        self.prev = None

class DoubleLL:
        def __init__(self):
            self.head = None
            
        def insertAtEnd(self,value):
            temp = Node(value)
            if(self.head == None):
                self.head = temp 
                return 
            
            t1 = self.head 
            while(t1.next != None):
                t1 = t1.next
            t1.next = temp
            temp.prev = t1 
            
        def printDLL(self):
            t1 = self.head
            while(t1.next != None):
                print(t1.data,end='<-->')
                t1 = t1.next 
            print(t1.data)
            
        def insertAtBeg(self,value):
            temp = Node(value)
            
            if(self.head == None):
                self.head = temp
                return 
            else:
                temp.next = self.head 
                self.head.prev = temp
                self.head = temp
        
        def insertAtMid(self,value,x):
            t1 = self.head 
            temp = Node(value)

            while(t1.next != None):
                if(t1.data == x):
                    break 
                else:
                    t1 = t1.next 
            
            temp.next = t1.next
            t1.next.prev = temp
            t1.next = temp
            temp.prev = t1
            
        def deleteElem(self,value):
            if(self.head == None):
                print("Double Link List is empty")
            
            t1 = self.head
            if(self.head.data == value):
                self.head = t1.next 
                self.head.prev = None 
                return 
            while(t1.next != None):
                if(t1.data == value):
                    t1.next.prev = t1.prev
                    t1.prev.next = t1.next
                    return
                t1 = t1.next
            if(t1.data == value):
                t1.prev.next = None

                
obj = DoubleLL()
obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtEnd(40)
obj.insertAtBeg(5)
obj.insertAtMid(50,20)
obj.deleteElem(40)
obj.printDLL()