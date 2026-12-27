class Node:
    def __init__(self,value):
        self.data=value
        self.next=None

class sll:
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

    def insert(self,new_node,pos):
        if pos==1:
            new_node.next=self.head
            self.head=new_node
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                temp=temp.next
                p+=1
            new_node.next=temp.next
            temp.next=new_node
    
    def delete(self,value):
        temp=self.head
        prev=None
        if temp.data==value:
            self.head=self.head.next
            return  
        else:
            while temp and temp.data != value:
                prev=temp
                temp=temp.next
                if temp==None:
                    print("Value is not Present in List")
                    return
            prev.next=temp.next
            temp=None

    def print(self):
        print("List Elements:")
        temp=self.head
        while temp:
            print(temp.data,end=" ")
            temp=temp.next

s=sll()
s.append(Node(10))
s.append(Node(20))
s.append(Node(30))
s.append(Node(40))
s.append(Node(50))
s.append(Node(60))
s.print()
s.insert(Node(34),4)
s.print()
s.delete(40)
s.print()