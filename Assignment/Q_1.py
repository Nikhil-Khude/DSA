
partitions = 0
comparisons = 0


def merge_sort(arr, start, mid, end):
    global partitions, comparisons

    i = start
    j = mid + 1
    temp = []

    partitions += 1

    while i <= mid and j <= end:

        comparisons += 1

        if arr[i] < arr[j]:
            temp.append(arr[i])
            i += 1

        else:
            temp.append(arr[j])
            j += 1

    while i <= mid:
        temp.append(arr[i])
        i += 1

    while j <= end:
        temp.append(arr[j])
        j += 1

    for k in range(len(temp)):
        arr[start + k] = temp[k]


def merge(arr, start, end):

    if start >= end:
        return

    mid = (start + end) // 2

    merge(arr, start, mid)
    merge(arr, mid + 1, end)

    merge_sort(arr, start, mid, end)


arr = [28, 17, 44, 5, 10, 81, 11]

merge(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)
print("Number of Partitions:", partitions)
print("Number of Comparisons:", comparisons)
