class node:
    def __init__(self,value):
        self.left=None
        self.data=value
        self.right=None

class BST:
    def __init__(self):
        self.root=None
    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
            return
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

            succ=get_succsor(rt)
            rt.data=succ.data
            rt.right=self.del_node(rt.right,succ.data)
            return 

    def get_succsor(self,temp):
        temp=temp.right
        while temp.left is None:
            temp=temp.left
        return temp

    def search(self,key):
        temp=self.root
        while True:
            if temp.data==key:
                return True
            elif key<temp.data:
                temp=temp.left
                return

            else:
                temp=temp.right

    def 