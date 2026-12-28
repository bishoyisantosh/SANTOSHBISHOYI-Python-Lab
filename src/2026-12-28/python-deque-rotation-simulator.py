from collections import deque

queue = deque(["Asha", "Dev", "Ira", "Kiran"])
queue.rotate(2)
print("Queue:", list(queue))
