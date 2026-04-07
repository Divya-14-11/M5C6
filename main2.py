list = [2,4,7,1]
subset = [[]]
for i in list:
    newsubset=[]
    for j in subset:
        newsubset.append(j+[i])
    subset.extend(newsubset)
for i in subset:
    print(i)
    