class node:
    def __init__(self,value):
        self.data=value
        self.prev=None
        self.next=None

class dll:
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
        temp=self.head
        if pos==1:
            new_node.next=self.head
            self.head.prev=new_node
            self.head=new_node
            return
        else:
            p=1
            while p != pos-1 and temp.next:
                temp=temp.next
                p+=1
            new_node.next=temp.next
            if temp.next:
                temp.next.prev=new_node
            temp.next=new_node
            new_node.prev=temp
            return
        
    def delete(self,value):
        temp=self.head
        if temp is None:
            return
        if temp.data==value:
            self.head=self.head.next
            self.head.prev=None
        else:
            while temp and temp.data != value:
                temp=temp.next
                if temp==None:
                    print(("\nValue is not present in the list"))
                    return
            temp.prev.next=temp.next
            if temp.next:
                temp.next.prev=temp.prev
            temp=None

    def print(self):
        temp=self.head
        print("\nList elements:", end=" ")
        while temp:
            print(temp.data,end=" ")
            temp=temp.next
    def printrev(self):
        temp=self.head
        print("\nList elements:", end=" ")
        if temp is None:
            return
        while temp.next:
            temp=temp.next
        while temp:
            print(temp.data, end=" ")
            temp=temp.prev

d=dll()
d.append(node(10))
d.append(node(20))
d.append(node(30))
d.append(node(40))
d.append(node(50))
d.print()