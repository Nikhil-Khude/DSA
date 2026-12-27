class node:
    def __init__(self,value):
        self.data=value
        self.next=None

class stack:
    def __init__(self):
        self.top=None


    def isempty(self):
        return self.top==None

    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node

    def pop(self):
        if self.isempty():
            print("Stack is Empty")

        else:
            temp=self.top
            print("Popped Element",temp.data)
            self.top=self.top.next
            temp=None
    def print(self):
        temp=self.top
        print("Stacks Elements:-")
        while temp:
            print(temp.data)
            temp=temp.next


s=stack()
s.push(node(10))
s.push(node(20))
s.push(node(30))
s.push(node(40))
s.push(node(50))
s.push(node(60))
s.print()
s.pop()
s.print()