def search(arr,key):
    low=0
    high=len(arr)-1


    while low<=high:
        mid=(low+high)//2

        if arr[mid]==key:
            return mid
        elif arr[mid]>key:
            high=mid-1
        else:
            low=mid+1
    return -1
arr = [11, 22, 33, 44, 55, 66, 77, 88, 99]
key = 100
print(search(arr,key))