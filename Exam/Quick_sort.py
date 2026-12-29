def QuickSort(arr,start,end):
    if start<end:
        p=partition(arr,start,end)
        QuickSort(arr,start,p-1)
        QuickSort(arr,p+1,end)

def partition(arr,start,end):
    pivot=arr[start]
    i=start+1
    j=end

    while True:
        while i<=j and arr[i]<=pivot:
            i+=1

        while i<=j and arr[j]>pivot:
            j-=1

        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
        else:
            break

    arr[start],arr[j]=arr[j],arr[start]
    return j
arr = list(map(int, input("Enter array elements: ").split()))

QuickSort(arr, 0, len(arr)- 1)

print("Sorted Array:", arr)