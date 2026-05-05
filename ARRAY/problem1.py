arr=[3, 9, 12, 16, 20]
s=len(arr)
k=2
res=arr[s-1]-arr[0]
for i in range(1,s-1):
    if arr[i]-k<0:
        continue
    minH=min(arr[0],arr[i+1]+k)
    maxH=max(arr[i-1],arr[s-1]-k)
    res=min(res,maxH-minH)
print(res)