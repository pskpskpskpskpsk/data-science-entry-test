def find_first_negative(lst):

    index = 0
    while index < len(lst):

        num = lst[index]

        if isinstance(num, (int, float)) and num < 0:
            return num
        
        index += 1
    
    return "No negatives"


list_with_negatives = [3, 5, -1, 7, -2, 8]
print(f"List: {list_with_negatives}")
result_1 = find_first_negative(list_with_negatives)
print(f"First negative number: {result_1}")
print("-" * 30)

list_without_negatives = [2, 10, 7, 0]
print(f"List: {list_without_negatives}")
result_2 = find_first_negative(list_without_negatives)
print(f"First negative number: {result_2}")
print("-" * 30)