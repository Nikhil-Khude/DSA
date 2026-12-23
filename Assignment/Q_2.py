
partitions = 0
comparisons = 0


def quick_sort(arr, low, high):
    global partitions, comparisons

    if low < high:

        pivot = arr[high]
        i = low - 1

        partitions += 1

        for j in range(low, high):

            comparisons += 1

            if arr[j] < pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]

        pi = i + 1

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


arr = list(map(int, input("Enter array elements: ").split()))

quick_sort(arr, 0, len(arr) - 1)

print("Sorted Array:", arr)
print("Number of Partitions:", partitions)
print("Number of Comparisons:", comparisons)
