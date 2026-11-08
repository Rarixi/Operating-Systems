"""Regression test: Priority with Round Robin against the project's own
example workload (Silberschatz, Galvin & Gagne, 10th ed., p. 327).
"""
from scheduler_sim.process import Process
from scheduler_sim.schedulers import schedule_priority_rr


def test_priority_rr_round_robins_within_a_tied_priority_level():
    # Same T1-T5 workload as test_priority.py. T5 (priority 10, alone at
    # its level) and T1 (priority 4, alone at its level) behave exactly
    # like plain priority scheduling. T3 and T4 share priority 3, so they
    # round robin against each other once every higher-priority task has
    # finished, which finishes T4 (the shorter job) before T3.
    procs = [
        Process(pid=1, arrival_time=0.0, burst_time=20.0, priority=4),
        Process(pid=2, arrival_time=0.0, burst_time=25.0, priority=2),
        Process(pid=3, arrival_time=0.0, burst_time=25.0, priority=3),
        Process(pid=4, arrival_time=0.0, burst_time=15.0, priority=3),
        Process(pid=5, arrival_time=0.0, burst_time=10.0, priority=10),
    ]

    schedule_priority_rr(procs)
    by_pid = {p.pid: p for p in procs}

    assert by_pid[5].finish_time == 10.0
    assert by_pid[1].finish_time == 30.0
    assert by_pid[4].finish_time == 65.0
    assert by_pid[3].finish_time == 70.0
    assert by_pid[2].finish_time == 95.0
