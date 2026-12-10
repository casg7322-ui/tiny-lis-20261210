import os, bisect
name, = os.listdir('/input')
for line in list(open('/input/'+name))[2::2]:
    values = []
    for value in [int(token) for token in line.split()]:
        j = bisect.bisect_left(values, value)
        values[j:j + 1] = [value]
    print(len(values), file=open('/output/'+name[:-2]+'out', 'a'))
