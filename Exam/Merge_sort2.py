def merge(arr,start,mid,end):
    i=start
    j=mid+1
    temp=[]

    while i<=mid and j<=end:
        if arr[i]<arr[j]:
            temp.append(arr[i])
            i+=1
        else:
            temp.append(arr[j])
            j+=1

        while i<=mid:
            temp.append(arr[i])
            i+=1
        while j<=end:
            temp.append(arr[j])
            j+=1

        for k in range(len(temp)):
            arr[start+k]=temp[k]

def sort(arr,start,end):
    if start>=end:
        return
    else:
        mid=(start+end)//2

        sort(arr,start,mid)
        sort(arr,mid+1,end)

        merge(arr,start,mid,end)

arr=list(map(int,input("Enter Your Numbers:-").split()))
sort(arr,0,len(arr)-1)
print("Sorted Array:-",arr)