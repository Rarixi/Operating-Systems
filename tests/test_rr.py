"""Regression test: Round Robin against a hand-worked three-process
example, using the project's 10-millisecond default quantum.
"""
from scheduler_sim.process import Process
from scheduler_sim.schedulers import schedule_rr


def test_rr_default_quantum_cycles_every_ten_ms():
    # P1, P2, P3 all arrive at t=0 with bursts 20, 25, 25. With the default
    # 10ms quantum, each gets a 10ms slice in turn: P1 finishes on its
    # second slice (t=40), then P2 and P3 alternate down to zero.
    procs = [
        Process(pid=1, arrival_time=0.0, burst_time=20.0),
        Process(pid=2, arrival_time=0.0, burst_time=25.0),
        Process(pid=3, arrival_time=0.0, burst_time=25.0),
    ]

    schedule_rr(procs)
    by_pid = {p.pid: p for p in procs}

    assert by_pid[1].start_time == 0.0
    assert by_pid[2].start_time == 10.0
    assert by_pid[3].start_time == 20.0
    assert by_pid[1].finish_time == 40.0
    assert by_pid[2].finish_time == 65.0
    assert by_pid[3].finish_time == 70.0
