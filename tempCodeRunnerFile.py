print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


nums = eval(input('enter the list :'))
count = 1
longest = 1 if nums else 0
for i in range(1, len(nums)):
    if nums[i] == nums[i-1] + 1:
        count = count + 1
    else:
        count = 1

    if count > longest:
        longest = count

print(f'length of longest consecutive sequence : {longest}')
