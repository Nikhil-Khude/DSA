def search(arr):
    n=len(arr)
    for i in range(n):
        for j in range(n-i-1):

            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr = [29, 10, 14, 37, 13, 5, 42]
print(search(arr))