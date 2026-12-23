from collections import deque

def reverse_queue(queue):
    stack=[]

    while queue:
        stack.append(queue.popleft())
    while stack:
        queue.append(stack.pop())

    return queue

q=deque([1,2,3,4])

r=reverse_queue(q)
print(r)

