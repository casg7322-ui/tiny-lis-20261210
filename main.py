import os, bisect
for line in list(open('/input/'+os.listdir('/input')[0]))[2::2]:
    rows = []
    for value in [int(token) for token in line.split()]:
        rows[bisect.bisect(rows, value - 1): bisect.bisect(rows, value - 1) + 1]=(value,)
    print(len(rows), file=open('/output/'+os.listdir('/input')[0][:-2]+'out','a'))