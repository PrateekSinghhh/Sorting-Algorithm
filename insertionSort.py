def insertionSort(arr):
    n=len(arr)
    
    for i in range(1,n):
        curr=i
        prev=i-1
        currValue=arr[i]
        
        while prev >=0 and currValue<arr[prev]:
            arr[prev+1]=arr[prev]
            prev-=1
            
        arr[prev+1]=currValue
        
    return arr
        
    
    # pass
    
arr=list(map(int,input().split()))

result=insertionSort(arr)

for i in result:
    print(i,end=" ")