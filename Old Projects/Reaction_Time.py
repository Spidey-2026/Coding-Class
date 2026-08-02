import time
import random

Bolt = 10.44
Cheetah = 33.33
Apollo_10 = 0.0111

print("Press ENTER as fast as you can when I say 'Go!'")

seconds = random.randint(1, 10)
time.sleep(seconds)  

start_time = time.time()
user = input("Go!")

while True:
    end_time = time.time()  
    break

total_time = end_time - start_time
print(f"\nIt took you {total_time:.4f} seconds to press enter.")


print(f"In the time it took you to react, here is how far these things could travel:")
print(f"Usain Bolt can run {Bolt * total_time:.2f} meters")
print(f"A Cheetah can sprint {Cheetah * total_time:.2f} meters")
print(f"Apollo 10 could travel {Apollo_10 * total_time:.2f} meters")