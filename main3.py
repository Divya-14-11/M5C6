list = [1,2,3]
size = len(list)
for i in range(0,2**size):
    for j in range(0,size):
        if(i&(1<<j))>0:
            print(list[j],end=" ")
    print()