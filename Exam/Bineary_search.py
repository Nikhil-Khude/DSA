def search(arr,key):
    start=0
    end=len(arr)-1
    while start<=end:
        mid=(start+end)//2

        if arr[mid]==key:
            print("Value Founded At index",mid)
            return
        elif arr[mid]<key:
            start=mid+1
        else:
            end=mid-1

        
    print("Value Not Founded")
arr=list(map(int,input("Enter Your Number For List:-").split()))
key=int(input("Enter Your Number For Search:-"))
search(arr,key)