#Stacks in python

class Stack:
    def __init__(self):
        self.s = []       #Creating an empty list
    
    def length(self):
        return len(self.s)
    
    def push(self,value):
        self.s.insert(0,value)
    
    def peek(self):
        if(len(self.s) == 0):
            raise Exception("Stack is empty")   #if stack is empty then it will raise an error
        else:
            return self.s[0]
    
    def pop(self):
        if(len(self.s) == 0):
            raise Exception("Stack is empty")   #if stack is empty then it will raise an error
        else:
            return self.s.pop(0)      #delete first element which is added in last
        
stk = Stack()
stk.push(10)
stk.push(20)
stk.push(30)
stk.push(40)
print(stk.peek())
print(stk.pop())
print(stk.peek())