class node:
    def __init__(self,value):
        self.data=value
        self.left=None
        self.right=None

class BST:
    def __init__(self):
        self.root=None

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new_node
                        return
                    else:
                        temp=temp.right

    def del_node(self,rt,val):
        if rt is None:
            return
        if val<rt.data:
            rt.left=self.del_node(rt.left,val)
        elif val>rt.data:
            rt.right=self.del_node(rt.right,val)
        else:
            if rt.left is None:
                return rt.right
            if rt.right is None:
                return rt.left
            succ=self.get_succsor(rt)
            rt.data=succ.data
            rt.right=self.del_node(rt.right,succ.data)

    def get_succsor(self,temp):
        temp=temp.right
        while temp.left is not None:
            temp=temp.left
        return temp

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left)
            print(rt.data,end=" ")
            self.inorder(rt.right)

    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end=" ")

    def count(self,rt):
        if rt is None:
            return
        else:
            self.count(rt.left)
            self.count+=1
            self.count(rt.right)

    def search(self,key):
        temp=self.root
        while temp:
            if temp.data==key:
                return True
            elif key<temp.data:
                temp=temp.left
            else:
                temp=temp.right
        return False

    def minmax(self,rt):
        temp=rt
        while temp.left:
            temp=temp.left
            print("\nMin Value:-",temp.data)

        temp=rt
        while temp.right:
            temp=temp.right
            print("\nMax Value:-",temp.data)

b1=BST()
b1.insert(node(10))
b1.insert(node(20))
b1.insert(node(30))
b1.insert(node(40))
b1.insert(node(50))
b1.insert(node(60))
b1.insert(node(70))
b1.insert(node(80))
b1.inorder(b1.root)
print("\nPostorder")
b1.postorder(b1.root)
print("\nPreorder")
b1.preorder(b1.root)