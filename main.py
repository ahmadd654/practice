def is_in_list(ordered_list, number):
    return number in ordered_list


numbers = [1, 3, 5, 7, 9]  
num_to_check = int(input("Enter a number to check: "))

result = is_in_list(numbers, num_to_check)

print("Is the number in the list?", result)
