print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


def insertion_sort(arr):
    for i in range(1, len(arr)):
        pos = i - 1
        temp = arr[i]
        while pos >= 0 and temp < arr[pos]:
            arr[pos+1] = arr[pos]
            pos = pos - 1
        arr[pos+1] = temp

arr = eval(input('enter the elements :'))
print(f'unsorted array {arr}')
insertion_sort(arr)
print(f'sorted array {arr}')
