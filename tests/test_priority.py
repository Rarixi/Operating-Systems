"""Regression tests: priority scheduling against the project's own example
workload (Silberschatz, Galvin & Gagne, 10th ed., p. 327), where a higher
priority value means a higher priority, and against a hand-worked
preemption example.
"""
from scheduler_sim.process import Process
from scheduler_sim.schedulers import schedule_priority_nonpreemptive, schedule_priority_preemptive


def test_priority_nonpreemptive_higher_value_runs_first():
    # T1-T5 from the project spec, all arriving at time 0. T5 (priority 10)
    # should run first, then T1 (priority 4), then the priority-3 tie
    # (T3 before T4, broken by original order), then T2 (priority 2) last.
    procs = [
        Process(pid=1, arrival_time=0.0, burst_time=20.0, priority=4),
        Process(pid=2, arrival_time=0.0, burst_time=25.0, priority=2),
        Process(pid=3, arrival_time=0.0, burst_time=25.0, priority=3),
        Process(pid=4, arrival_time=0.0, burst_time=15.0, priority=3),
        Process(pid=5, arrival_time=0.0, burst_time=10.0, priority=10),
    ]

    schedule_priority_nonpreemptive(procs)
    by_pid = {p.pid: p for p in procs}

    assert by_pid[5].finish_time == 10.0
    assert by_pid[1].finish_time == 30.0
    assert by_pid[3].finish_time == 55.0
    assert by_pid[4].finish_time == 70.0
    assert by_pid[2].finish_time == 95.0


def test_priority_preemptive_higher_arrival_preempts_lower():
    # P1 (priority 2) starts immediately; P2 (priority 9) arrives at t=3
    # and, having the higher priority value, preempts P1 until P2 finishes.
    procs = [
        Process(pid=1, arrival_time=0.0, burst_time=10.0, priority=2),
        Process(pid=2, arrival_time=3.0, burst_time=4.0, priority=9),
    ]

    schedule_priority_preemptive(procs)
    by_pid = {p.pid: p for p in procs}

    assert by_pid[2].start_time == 3.0
    assert by_pid[2].finish_time == 7.0
    assert by_pid[1].finish_time == 14.0
