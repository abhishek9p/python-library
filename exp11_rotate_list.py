print('Abhishek Pal, Sem V')
print('Enrollment No. = 0863CS241012')


nums = [5, 6, 7, 4, 2, 3, 5, 8, 4]
k = int(input('enter k rotate :'))
k = k % len(nums)     
print(nums)
rotated = nums[-k:] + nums[:-k]
print(rotated)
