def search(arr,target):
    for i in range(len(arr)):
        if arr[i]==target:
            print("Found",i)
            break
    else:
        print("Element Not Found")

arr=list(map(int,input("Enter Your Numbers For Arr:-").split()))
targrt=int(input("Enter Your Target:-"))
search(arr,targrt)