def find_and_replace(lst, find_val, replace_val):

    if not isinstance(lst, list):
        print("Error: The first argument must be a list.")
        return None

    modified_list = []

    for item in lst:
        if item == find_val:
            modified_list.append(replace_val)
        else:
            modified_list.append(item)
    return modified_list


print("--- Scenario 1: Replacing 2 with 5 in a numeric list ---")
list_1 = [1, 2, 3, 4, 2, 2]
print(f"Original list: {list_1}")
result_1 = find_and_replace(list_1, 2, 5)
print(f"Modified list: {result_1}")
print("-" * 40)

print("--- Scenario 2: Replacing 'apple' with 'orange' in a string list ---")
list_2 = ["apple", "banana", "apple"]
print(f"Original list: {list_2}")
result_2 = find_and_replace(list_2, "apple", "orange")
print(f"Modified list: {result_2}")
print("-" * 40)