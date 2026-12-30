d = {1: 31, 2: 12, 3: 26,4:91,5:87,6:34,7:19}
print(d)
#arranged in ascending.
print(dict(sorted(d.items(), key=lambda x: x[1])))
#arranged in descending .
print(dict(reversed(sorted(d.items(), key=lambda x: x[1]))))



