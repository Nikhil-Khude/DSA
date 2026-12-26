def search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2

        if key==arr[mid]:
            print("Element Found",mid)
            break
        elif arr[mid]>key:
            high=mid-1
        else:
            low=mid+1
    else:
        print("Element Not Found")

arr = [10, 20, 30, 40, 50, 60, 70]
key = 60
search(arr,key)