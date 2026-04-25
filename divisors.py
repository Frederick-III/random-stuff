def dels(n):
    mn = set()
    for i in range(2, int(n**0.5)+1):
        if n%i == 0:
            mn.add(i)
            mn.add(n//i)
    return mn

for x in range(500000, 502000):
    a = dels(x)
    a = sorted(a)
    if len(a) > 0:
        r = sum(a)
        if str(r)[-1] == '9':
            print(x, r)
