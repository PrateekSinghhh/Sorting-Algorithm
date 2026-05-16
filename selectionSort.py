def selectionSort(arr):
    n=len(arr)
    
    for i in range(n):
        minIndex=i
        for j in range(i+1,n):
            if arr[j]<arr[minIndex]:
                minIndex=j
        arr[minIndex],arr[i]=arr[i],arr[minIndex]
        
    return arr
        

arr=list(map(int,input().split()))

result=selectionSort(arr)

for i in result:
    print(i,end=" ")