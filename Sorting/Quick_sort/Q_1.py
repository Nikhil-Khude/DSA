def quicksort(arr,left,right):
    if left<right:
        p=partition(arr,left,right)
        quicksort(arr,left,p-1)
        quicksort(arr,p+1,right)

def partition(arr,left,right):
    pivot=arr[left]
    i=left+1
    j=right

    while True:
        while i<=j and arr[i]<=pivot:
            i+=1

        while i<=j and arr[j]> pivot:
            j-=1

        if (i<j):
            arr[i],arr[j]=arr[j],arr[i]
        else:
            break

    arr[left],arr[j]=arr[j],arr[left]
    return j


arr = list(map(int, input("Enter array elements: ").split()))

quicksort(arr, 0, len(arr)- 1)

print("Sorted Array:", arr)