import bisect, os
name,=os.listdir('/input')
for line in list(open('/input/' + name))[2::2]:
    tails = []
    for x in map(int, line.split()):
        j = bisect.bisect_left(tails, x)
        tails[j:j + 1] = [x]
    print(len(tails), file=open('/output/' + name[:-2] + 'out', 'a'))