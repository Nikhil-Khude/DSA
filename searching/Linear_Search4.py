def search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return print(i)

    return-1
arr = [12, 24, 36, 48, 60]
key = 48
search(arr,key)
