import heapq


priority_queue = []

heapq.heappush(priority_queue, (3, "Patient A"))
heapq.heappush(priority_queue, (1, "Patient B"))
heapq.heappush(priority_queue, (2, "Patient C"))

print("Priority Queue:", priority_queue)

while priority_queue:

    priority, patient = heapq.heappop(priority_queue)

    print("Serving:", patient, "Priority:", priority)