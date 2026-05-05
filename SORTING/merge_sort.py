
def spliter(arr):
    if len(arr)==1:
        return arr
    mid=len(arr)//2
    left_arr=arr[:mid]
    ryt_arr=arr[mid:]
    left=spliter(left_arr)
    ryt=spliter(ryt_arr)
    print(left)
    return merge(left,ryt)
def merge(left,ryt):
    i=0
    j=0
    n=[]
    while(i<len(left)and j<len(ryt)):
        if left[i]<=ryt[j]:
            n.append(left[i])
            i+=1
        else:
            n.append(ryt[j])
            j+=1
    n.extend(left[i:])
    n.extend(ryt[j:])
    return n
arr=[3,2,1,4,2,5,6]
data=spliter(arr)
print(data)