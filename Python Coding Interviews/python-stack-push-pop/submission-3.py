from typing import List


def reverse_list(arr: List[int]) -> List[int]:
    new_list = []
    rev_list = []
    for i in arr:
        new_list.append(i)
    
    while len(new_list) > 0:
        rev_list.append(new_list.pop())
    
    return rev_list


# do not modify below this line
print(reverse_list([1, 2, 3]))
print(reverse_list([3, 2, 1, 4, 6, 2]))
print(reverse_list([1, 9, 7, 3, 2, 1, 4, 6, 2]))
