# Queue using collections.deque

from collections import deque

queue = deque()
queue.append(10)
queue.append(20)
print(queue)

print(queue.popleft())

'''
	used in:
		1.BFS
		2.Sensor Pipeline
		3.Message Handling
'''


