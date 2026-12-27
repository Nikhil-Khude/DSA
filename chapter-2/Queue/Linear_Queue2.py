class node:
    def __init__(self,value):
        self.next=None
        self.data=value

class queue:
    def __init__(self):
        self.front=None
        self.rare=None

    def enqueue(self,new_node):
        if self.rare is None:
            self.front=self.rare=new_node
            return
        else:
            self.rare.next=new_node
            self.rare=new_node

    def dequeue(self):
        if self.front is None:
            print("Queue Is Empty")
        else:
            temp=self.front
            self.front=temp.next
            if self.front==None:
                self.rare = None
            print(temp.data)

    def print(self):
        temp=self.front
        print("Queue Element:-")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
        print()

q=queue()
q.enqueue(node(10))
q.enqueue(node(20))
q.enqueue(node(30))
q.enqueue(node(40))
q.enqueue(node(50))
q.enqueue(node(60))
q.enqueue(node(70))
q.print()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.print()