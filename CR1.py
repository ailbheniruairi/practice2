n = int(input())
for k in {3,5,7}:
    print(f'Is {n} a multiple of {k}?', n%k == 0)