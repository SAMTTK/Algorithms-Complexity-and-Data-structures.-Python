
########
# question 5
########
def shell_sort(data):
    max = len(data)
    for h in range(4,0,-1):
        for marker in range(h, len(data)):
            temp = data[marker]
            in_idx = marker
            while in_idx>=h and data[in_idx - h] >= temp:
                data[in_idx] = data[in_idx - h]  # data movement
                in_idx -= h
            data[in_idx] = temp
    
        
array = [108,393,29,175,102,487,252,349,224,9,107,48,147,259,46,28,125,282,250,29,177,45,141,270,56,181,268,64,362,531,7,12,332,494,312,133,685,81,203,11,103,31,182,51,93,2,369,164,233,119,530,97,205,19,131,379,566,35,65,337,114,94,207,144,136,193,53,3,237,148,300,671,340			
]
shell_sort(array)
for i in range(0,len(array)):
    print(i,") ",array[i])



########
# question 6
########
def count_sort(data):
    # Implement count sort algorithm here
    pass


