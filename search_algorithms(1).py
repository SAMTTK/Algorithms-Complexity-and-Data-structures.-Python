import random # a package for generating random numbers

def linear_search(items, searchVal):
    for item in items:
        if item == searchVal:
            return True
    return False

def binary_search(items, searchVal):            
     left = 0
     right = len(items)-1

     while left < right:
         pivot = (left + right) // 2
         print(left, pivot, right)
         if searchVal == items[pivot]:
             return True
         elif searchVal > items[pivot]:
             left = pivot + 1
         else:
             right = pivot - 1
         
     return False

def is_sorted(items):
    for i in range(0,len(items)-1):
        if items[i]>items[i+1]:
            return False
    return True


def measure_performance():
    import time # module for clocking code
    
    # Generate array and search value
    n = 1000 # set array size
    arr = range(n)  # create an array of sorted integers of length n
    target = random.randint(0,n-1) # pick a integer value to search for
    
    # Measure linear search time
    start = time.perf_counter()
    linear_search(arr, target)
    print(f"Linear search took {time.time() - start} seconds.")
    
    # Measure binary search time
    start = time.perf_counter()
    binary_search(arr, target)
    print(f"Binary search took {time.time() - start} seconds.")
    
######
# Run code
#####

# q1 testing code
test_array = [0, 3, 5, 9, 12, 17, 22, 28, 29, 41] # example test array
found = binary_search(test_array,5) # search example array for some target value
print(found) # print the result of the search

test_array = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20] # example test array
found = binary_search(test_array,19) # search example array for some target value
print(found)
# q2 test code
measure_performance() # comment or uncomment this as you wish

# q3 testing code
test_array = [1, 3, 5, 9, 11, 17, 22, 28, 29, 33] # example test array
sorted = is_sorted(test_array) # check if example array is already sorted
print(sorted) # print the result of the sorted check
