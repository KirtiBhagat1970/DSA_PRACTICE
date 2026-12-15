arr=[10,20,30,40,50,60,70,80,100]

low=0
high=len(arr)-1
key=80

while low <= high:
    mid=(low+high)//2
    
    if arr[mid]==key:
        print("Key is found at position:",mid)
        break
    
    elif arr[mid] < key:
        low=mid+1
    else:
        high=mid-1
else:
    print("Key is not found")    
    