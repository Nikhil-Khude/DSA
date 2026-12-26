def bubble(arr):
    n=len(arr)-1

    for i in range(n):
        for j in range(n-i-1):

            if arr[j]<arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

    print(arr)
arr = [45, 12, 89, 33, 21, 5]
bubble(arr)