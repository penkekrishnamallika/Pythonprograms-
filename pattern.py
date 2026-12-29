n=int(input())
for i in range(1,n+1):
    count=1
    for j in range(1,n+1):
        if j<=n-i:
            print(" ",end=" ")
        else:
            print(count,end=" ")
            count+=1
        if j!=n:
            print(" ",end=" ")
    print()