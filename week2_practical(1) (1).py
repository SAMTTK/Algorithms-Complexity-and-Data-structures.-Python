import time
import matplotlib.pyplot as plt

#################
# Q3: SINGLE FOR LOOP ANALYSIS
#################

# Function to measure single loop execution time
def measure_single_loop(n):
    start_time = time.perf_counter()
    for i in range(n):
        _ = i * 2  # this is just an arbitrary simple operation that depends on i
    return time.perf_counter() - start_time

# Various array lengths to test
loop_lengths = [10, 50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]

# Measure execution times
single_loop_times = [measure_single_loop(lengths) for lengths in loop_lengths]# write some code here to run the measure_single_loop function on each number in the loop_lengths array, and save the results to single_loop_times

# Plot results
fig1 = plt.figure(figsize=(5, 5))
plt.plot(loop_lengths, single_loop_times, marker='o', linestyle='-', color='b')
plt.title('Single for loop execution time')
plt.xlabel('Array Length')
plt.ylabel('Execution Time (seconds)')
plt.grid(True)
plt.tight_layout()

#####################
# Q4: NESTED FOR LOOP ANALYSIS
####################

#Function to measure nested loop execution time
#??? write a nested for loop here based on the measure_single_loop() function above.
def measure_nested_loop(n):
    start_time = time.perf_counter()
    for i in range(n):
        for j in range(n):
            _ = i * 2  # this is just an arbitrary simple operation that depends on i
    return time.perf_counter() - start_time
#Measure execution times of the nested for loop function for arrays of various lengths
nested_loop_times = [measure_nested_loop(lengths) for lengths in loop_lengths]

#Plot results
fig2 = plt.figure(figsize=(5, 5))
plt.plot(loop_lengths, nested_loop_times, marker='o', linestyle='-', color='r')
plt.title('Nested for loop execution time')
plt.xlabel('Array Length')
plt.ylabel('Execution Time (seconds)')
plt.grid(True)
plt.tight_layout()

plt.tight_layout()


################
# Q5: PREDICT RUNTIMES FOR UNTESTED ARRAY SIZE
################

# write some code here to run the measure_single_loop() and nested loop functions on an array of size 2000, and print the results to screen
print(measure_single_loop(20000000))
print(measure_nested_loop(20000000))
plt.show() # leave this line of code at the bottom of script to generate any plots made