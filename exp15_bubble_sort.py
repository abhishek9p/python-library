print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


def bubble_sort(arr):
    for i in range(len(arr) - 1):
        for j in range(len(arr) - 1 - i):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

arr = eval(input('enter the elements :'))
print(f'unsorted array {arr}')
bubble_sort(arr)
print(f'sorted array {arr}')
