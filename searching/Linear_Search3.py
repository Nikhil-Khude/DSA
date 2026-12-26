arr = [10, 20, 30, 20, 40, 20, 50]
target = 20
count=0
for i in range(len(arr)):
    if target==arr[i]:
        count+=1
print(count)
