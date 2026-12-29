def search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            print("Value Is Found At Index",i)
            return
    print("Value Not Found")

arr=list(map(int,input("Enter Your Number For List:-").split()))
key=int(input("Enter Your Number For Search"))
search(arr,key)