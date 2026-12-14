import bisect, glob
for line in [*open(glob.glob('/input/*')[0])][2: : 2]:
    rows = []
    for value in [int(token) for token in line.split()]: rows[bisect.bisect(rows, value-1): bisect.bisect(rows, value-1) + 1] = value,
    print(len(rows), file = open(glob.glob('/input/*')[0].replace('in','out'),'a'))