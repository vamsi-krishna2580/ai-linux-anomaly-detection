import os
import time
import math

print("Python workload started")

data = []

for i in range(100000):
    data.append(math.sqrt(i))

with open("python_output.txt", "w") as file:
    file.write(str(sum(data)))

print("Process ID:", os.getpid())

time.sleep(1)

print("Python workload completed")
