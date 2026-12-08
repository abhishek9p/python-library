print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


r = int(input('enter rows :'))
for i in range(r):
    for j in range(r):
        if i == j or j == 0 or i == r-1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
