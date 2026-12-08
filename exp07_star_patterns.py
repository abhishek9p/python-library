print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


for i in range(1, 4):
    for j in range(1, 4):
        if i >= j:
            print('*', end=' ')
    print()

for i in range(1, 4):
    for j in range(1, 4):
        if i <= j:
            print('*', end=' ')
    print()
