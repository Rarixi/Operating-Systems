"""Priority scheduling with Round Robin tie-breaking.

Tasks are scheduled by priority, with a higher priority value meaning a
higher priority (range 1-10), matching the project specification
(Silberschatz, Galvin & Gagne, 10th ed., p. 327). Tasks that share a
priority level are scheduled round robin against each other, using the
same quantum rule as plain Round Robin (default 10 milliseconds).
"""
from collections import defaultdict, deque
from typing import List

from ..process import Process


def schedule_priority_rr(procs: List[Process], quantum: float = 10.0) -> None:
    for p in procs:
        p.remaining_time = p.burst_time

    order = sorted(procs, key=lambda p: p.arrival_time)
    queues = defaultdict(deque)
    clock = 0.0
    next_to_admit = 0
    completed = 0
    n = len(procs)

    def admit_arrivals() -> None:
        nonlocal next_to_admit
        while next_to_admit < n and order[next_to_admit].arrival_time <= clock:
            p = order[next_to_admit]
            queues[p.priority].append(p)
            next_to_admit += 1

    def has_waiting() -> bool:
        return any(queues[prio] for prio in queues)

    admit_arrivals()
    if not has_waiting() and next_to_admit < n:
        clock = order[next_to_admit].arrival_time
        admit_arrivals()

    while completed < n:
        # always run from the highest priority queue that still has work,
        # re-checked every quantum so a newly arrived higher-priority task
        # gets the next slice
        active_priority = max(prio for prio in queues if queues[prio])
        queue = queues[active_priority]
        p = queue.popleft()

        if not p.started:
            p.start_time = clock
            p.started = True

        run_for = min(p.remaining_time, quantum)
        clock += run_for
        p.remaining_time -= run_for

        # newly arrived tasks join their own priority's queue before the
        # just-run task rejoins its queue, the same tie-break rule plain
        # Round Robin uses
        admit_arrivals()

        if p.remaining_time <= 1e-9:
            p.finish_time = clock
            completed += 1
        else:
            queue.append(p)

        if not has_waiting() and completed < n and next_to_admit < n:
            clock = order[next_to_admit].arrival_time
            admit_arrivals()
