n=int(input())
arr=[]
for i in range(0,n):
    a=int(input())
    arr.append(a)
print(arr)
                    # 0   1   2   3   4   5 -->IDX  
                    #{5   2   0   1   3   4}--? ARRAY 

for i in range(0,n-2):
    mini=i
    for j in range(i+1,n):
        if(arr[mini]>arr[j]):
            mini = j
    arr[mini],arr[i]=arr[i],arr[mini]
print(arr)
