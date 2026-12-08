print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


addition = lambda a, b: a + b
print(addition(10, 20))

sq = lambda n: n * n
print(sq(23))

greater = lambda a, b: a if a > b else b
print(greater(10, 2))

l1 = [5, 6, 7, 8, 9]
print(list(map(lambda n: n * n, l1)))
print(list(filter(lambda n: n % 2 == 0, l1)))
