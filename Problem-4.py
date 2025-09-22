numbers = list(map(int,input("Enter numbers separated by spaces: ").split()))
count_dict = {}
for i in range(1, 10):
    count = 0
    for num in numbers:
        if num % i == 0:
            count += 1
    count_dict[i] = count
print(count_dict)
