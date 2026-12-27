class node:
    def __init__(self,value):
        self.next=None
        self.data=value
        self.prev=None

class Dll:
    def __init__(self):
        self.head=None

    def append(self,new_node):
        if self.head==None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node
            new_node.prev=temp

    def insert(self,new_node,pos):

            if pos==1:
                new_node.next=self.head
                self.head.prev=new_node
                self.head=new_node
                return
            else:
                p=1
                temp=self.head
                while(p!=pos-1):
                    temp=temp.next
                    p+=1
                new_node.next=temp.next
                if temp.next:
                    temp.next.prev=new_node
                temp.next=new_node
                new_node.prev=temp
                return

    def delete(self,value):
        if self.head==None:
            return
        else:
            temp=self.head
            if temp.data==value:
                self.head=self.head.next
                self.head.prev=None
            else:
                while temp and temp.data != value:
                    temp=temp.next
                    if temp==None:
                        print("List Is Empty")
                        return
                temp.prev.next=temp.next
                if temp.next:
                    temp.next.prev=temp.prev
                temp=None

    def print(self):
        temp=self.head
        print("List Elemnt:-")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next



