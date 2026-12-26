def search(arr,key):
    low=0
    high=len(arr)-1
    while low<= high:
        mid=(low+high)//2

        if key==arr[mid]:
            return mid  
        elif key<arr[mid]:
            high=mid-1
        else:
            low=mid+1

    return -1
    
arr = [5, 15, 25, 35, 45, 55, 65, 75]
key = 55
search(arr,key)

print(search(arr, key))