def partition(arr,low,high):
    pivot=arr[low]
    i=low+1
    j=high
    while (i<= j):
        while (i<=j and arr[i]<pivot):
            i+=1
            
        while (i<=j and arr[j] > pivot):
            j-=1
        
        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[low],arr[j]=arr[j],arr[low]
    
    return j
    
def quick_sort(arr,low,high):
    
    if low<high:
        p=partition(arr,low,high)
        
        quick_sort(arr,low,p-1)
        
        quick_sort(arr,p+1,high)
    
arr=[6,3,70,30,2,24,56,2,45]
quick_sort(arr,0,len(arr)-1)
print("Sorted array:",arr)
    