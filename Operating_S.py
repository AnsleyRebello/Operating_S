# FCFS Scheduling 

print("FIRST COME FIRST SERVE SCHEDULING")

n = int(input("Enter number of processes: "))
d = dict()

for i in range(n):
    key = "P" + str(i + 1)
    a = int(input("Enter arrival time of process " + str(i + 1) + ": "))
    b = int(input("Enter burst time of process " + str(i + 1) + ": "))
    d[key] = [a, b]

d = sorted(d.items(), key=lambda item: item[1][0])

CT = [0] * n
for i in range(n):
    if i == 0:
        CT[i] = d[i][1][1]
    else:
        CT[i] = CT[i - 1] + d[i][1][1]

TAT = []
WT = []
for i in range(n):
    TAT.append(CT[i] - d[i][1][0])
    WT.append(TAT[i] - d[i][1][1])

avg_TAT = sum(TAT) / n
avg_WT = sum(WT) / n

print("\nProcess | Arrival | Burst | Completion | Turnaround | Waiting time")
for i in range(n):
    print(f"{d[i][0]:^8} | {d[i][1][0]:^7} | {d[i][1][1]:^5} | {CT[i]:^10} | {TAT[i]:^9} | {WT[i]:^6}")

print("\nAverage Turnaround Time:", avg_TAT)
print("Average Waiting Time:", avg_WT)

# SJF Scheduling 
print("SHORTEST JOB FIRST SCHEDULING")

n = int(input("Enter number of processes: "))
d = dict()

for i in range(n):
    key = "P" + str(i + 1)
    a = int(input("Enter arrival time of process " + str(i + 1) + ": "))
    b = int(input("Enter burst time of process " + str(i + 1) + ": "))
    d[key] = [a, b]

d = sorted(d.items(), key=lambda item: item[1][1])

CT = [0] * n
for i in range(n):
    if i == 0:
        CT[i] = d[i][1][1]
    else:
        CT[i] = CT[i - 1] + d[i][1][1]

TAT = []
WT = []
for i in range(n):
    TAT.append(CT[i] - d[i][1][0])
    WT.append(TAT[i] - d[i][1][1])

avg_TAT = sum(TAT) / n
avg_WT = sum(WT) / n

print("\nProcess | Arrival | Burst | Completion | Turnaround | Waiting time")
for i in range(n):
    print(f"{d[i][0]:^8} | {d[i][1][0]:^7} | {d[i][1][1]:^5} | {CT[i]:^10} | {TAT[i]:^9} | {WT[i]:^6}")

print("\nAverage Turnaround Time:", avg_TAT)
print("Average Waiting Time:", avg_WT)

# Round Robin
print("ROUND ROBIN SCHEDULING")

n = int(input("Enter number of processes: "))
quantum = int(input("Enter time quantum: "))

d = dict()
for i in range(n):
    key = "P" + str(i + 1)
    a = int(input("Enter arrival time of process " + str(i + 1) + ": "))
    b = int(input("Enter burst time of process " + str(i + 1) + ": "))
    d[key] = [a, b]

d = sorted(d.items(), key=lambda item: item[1][0])

CT = [0] * n
rem_bt = [process[1][1] for process in d]

t = 0
while True:
    done = True
    for i in range(n):
        if rem_bt[i] > 0:
            done = False
            if rem_bt[i] > quantum:
                t += quantum
                rem_bt[i] -= quantum
            else:
                t += rem_bt[i]
                CT[i] = t
                rem_bt[i] = 0
    if done:
        break

TAT = []
WT = []
for i in range(n):
    TAT.append(CT[i] - d[i][1][0])
    WT.append(TAT[i] - d[i][1][1])

avg_TAT = sum(TAT) / n
avg_WT = sum(WT) / n

print("\nProcess | Arrival | Burst | Completion | Turnaround | Waiting time")
for i in range(n):
    print(f"{d[i][0]:^8} | {d[i][1][0]:^7} | {d[i][1][1]:^5} | {CT[i]:^10} | {TAT[i]:^9} | {WT[i]:^6}")

print("\nAverage Turnaround Time:", avg_TAT)
print("Average Waiting Time:", avg_WT)

# First Fit
def first_fit(memory, processes):
    allocations = [-1] * len(processes)
    for i, process in enumerate(processes):
        for j, block in enumerate(memory):
            if block >= process:
                allocations[i] = j
                memory[j] -= process
                break
    return allocations, memory

def main():
    num_blocks = int(input("Enter total memory blocks: "))
    memory = [int(input(f"Block {i+1}: ")) for i in range(num_blocks)]

    num_processes = int(input("Enter number of processes: "))
    processes = [int(input(f"Process {i+1}: ")) for i in range(num_processes)]

    occupied = [int(input("Enter occupied block index: ")) for _ in range(int(input("Enter number of occupied blocks: ")))]
    for index in occupied:
        memory[index] = 0

    allocations, remaining = first_fit(memory, processes)

    print("\nMemory Allocation:")
    for i, a in enumerate(allocations):
        if a != -1:
            print(f"Process {i+1} allocated to Block {a+1}")
        else:
            print(f"Process {i+1} could not be allocated")

    print("\nRemaining Memory:")
    for i, block in enumerate(remaining):
        print(f"Block {i+1}: {block}")

if __name__ == "__main__":
    main()

# FIFO Page Replacement
from collections import deque

class FIFO:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = deque()
        self.page_set = set()

    def refer_page(self, page):
        if page not in self.page_set:
            if len(self.queue) == self.capacity:
                removed_page = self.queue.popleft()
                self.page_set.remove(removed_page)
            self.queue.append(page)
            self.page_set.add(page)
            return True
        return False

if __name__ == "__main__":
    capacity = int(input("Enter memory frame capacity: "))
    fifo = FIFO(capacity)

    pages = list(map(int, input("Enter page reference string: ").split()))

    faults = 0
    for page in pages:
        if fifo.refer_page(page):
            faults += 1
            print(f"Page {page} caused a fault")
        else:
            print(f"Page {page} already in memory")

    print("Total page faults:", faults)

# Banker's Algorithm
def is_safe(processes, avail, maxm, allot):
    P = len(processes)
    R = len(avail)

    need = [[maxm[i][j] - allot[i][j] for j in range(R)] for i in range(P)]
    finish = [0]*P
    safe = []
    work = avail[:]

    for _ in range(P):
        found = False
        for p in range(P):
            if finish[p] == 0 and all(need[p][j] <= work[j] for j in range(R)):
                for k in range(R):
                    work[k] += allot[p][k]
                safe.append(p)
                finish[p] = 1
                found = True
                break
        if not found:
            print("System is NOT safe")
            return False

    print("System is SAFE")
    print("Safe sequence:", safe)
    return True

if __name__ == "__main__":
    P = int(input("Enter no. of processes: "))
    R = int(input("Enter no. of resources: "))

    avail = list(map(int, input("Enter available resources: ").split()))
    maxm = [list(map(int, input(f"Max for P{i}: ").split())) for i in range(P)]
    allot = [list(map(int, input(f"Allocated to P{i}: ").split())) for i in range(P)]

    is_safe(range(P), avail, maxm, allot)

# BEST FIT
def best_fit(memory, processes):
    allocations = [-1] * len(processes)

    for i in range(len(processes)):
        best_index = -1
        for j in range(len(memory)):
            if memory[j] >= processes[i]:
                if best_index == -1 or memory[j] < memory[best_index]:
                    best_index = j

        if best_index != -1:
            allocations[i] = best_index
            memory[best_index] -= processes[i]  # Reduce available memory

    return allocations, memory


def main():
    num_blocks = int(input("Enter total number of memory blocks: "))
    available_memory = [int(input(f"Memory Block {i + 1}: ")) for i in range(num_blocks)]

    num_processes = int(input("Enter number of processes: "))
    processes = [int(input(f"Process {i + 1}: ")) for i in range(num_processes)]

    occupied_count = int(input("Enter number of occupied blocks: "))
    occupied_memory = [int(input(f"Enter occupied block index: ")) for _ in range(occupied_count)]

    for index in occupied_memory:
        available_memory[index] = 0

    allocations, remaining = best_fit(available_memory, processes)

    print("\nMemory Allocation:")
    for i, alloc in enumerate(allocations):
        if alloc != -1:
            print(f"Process {i + 1} allocated to Memory Block {alloc + 1}")
        else:
            print(f"Process {i + 1} could not be allocated")

    print("\nRemaining Memory Blocks:")
    for i, block in enumerate(remaining):
        print(f"Block {i + 1}: {block}")


if __name__ == "__main__":
    main()

# WORST FIT
def worst_fit(memory, processes):
    allocations = [-1] * len(processes)

    for i in range(len(processes)):
        worst_index = -1
        for j in range(len(memory)):
            if memory[j] >= processes[i]:
                if worst_index == -1 or memory[j] > memory[worst_index]:
                    worst_index = j

        if worst_index != -1:
            allocations[i] = worst_index
            memory[worst_index] -= processes[i]  # Reduce available memory

    return allocations, memory


def main():
    num_blocks = int(input("Enter total number of memory blocks: "))
    available_memory = [int(input(f"Memory Block {i + 1}: ")) for i in range(num_blocks)]

    num_processes = int(input("Enter number of processes: "))
    processes = [int(input(f"Process {i + 1}: ")) for i in range(num_processes)]

    occupied_count = int(input("Enter number of occupied blocks: "))
    occupied_memory = [int(input("Enter occupied block index: ")) for _ in range(occupied_count)]

    for index in occupied_memory:
        available_memory[index] = 0

    allocations, remaining = worst_fit(available_memory, processes)

    print("\nMemory Allocation:")
    for i, alloc in enumerate(allocations):
        if alloc != -1:
            print(f"Process {i + 1} allocated to Memory Block {alloc + 1}")
        else:
            print(f"Process {i + 1} could not be allocated")

    print("\nRemaining Memory Blocks:")
    for i, block in enumerate(remaining):
        print(f"Block {i + 1}: {block}")


if __name__ == "__main__":
    main()