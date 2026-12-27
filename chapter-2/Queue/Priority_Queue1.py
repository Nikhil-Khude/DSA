class node:
    def __init__(self,value,pr):
        self.next=None
        self.data=value
        self.priority=pr

class Queue:
    def __init__(self):
        self.rare=None
        self.front=None

    def isempty(self):
        return True if self.front is None else False

    def enqueue(self,new_node):
        if self.isempty()==True:
            self.front=new_node
            return
        else:
            if self.front.priority>new_node.priority:
                new_node.next=self.front
                self.front=new_node
                return
            else:
                temp=self.front
                while temp.next: 
                    if new_node.priority<temp.next.priority:
                        break
                    temp=temp.next
                new_node.next=temp.next
                temp.next=new_node
                return

    def dequeue(self):
        if self.isempty()==True:
            print("Queue Is Empty")
            return
        else:
            self.front=self.front.next
            return

    def print(self):
        if self.isempty()== True:
            print("Queue Is Empty")
        else:
            temp=self.front
            print("Queue Elements")
            while temp:
                print(temp.data,end=" ")
                temp=temp.next
            print()

pq=Queue()
pq.enqueue(node(10,5))
pq.enqueue(node(20,1))
pq.enqueue(node(30,0))
pq.enqueue(node(40,2))
pq.enqueue(node(50,3))
pq.enqueue(node(60,4))
pq.print()