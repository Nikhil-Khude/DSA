def bubble(arr):
    n=len(arr)-1


    for i in range(n):
        for j in range(n-i-1):

            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

arr=list(map(int,input("Enter Your Numbes For List:-").split()))
bubble(arr)
print("Sorted Array:-",arr)
