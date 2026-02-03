from typing import List, Dict

# Each process: {'name': str, 'arrival': float, 'burst': float}
# Schedule returned as list of {'name': str, 'start': float, 'end': float}

def schedule_fcfs(processes: List[Dict]) -> List[Dict]:
    procs = sorted(processes, key=lambda p: p['arrival'])
    t = 0
    schedule = []
    for p in procs:
        if t < p['arrival']:
            t = p['arrival']
        start = t
        end = start + p['burst']
        schedule.append({'name': p['name'], 'start': start, 'end': end})
        t = end
    return schedule

def schedule_sjf(processes: List[Dict]) -> List[Dict]:
    # non-preemptive SJF with arrival times
    procs = sorted(processes, key=lambda p: p['arrival'])
    schedule = []
    t = 0
    remaining = procs.copy()
    while remaining:
        # get arrived processes
        arrived = [p for p in remaining if p['arrival'] <= t]
        if not arrived:
            # jump to next arrival
            t = remaining[0]['arrival']
            continue
        # pick shortest burst
        p = min(arrived, key=lambda x: x['burst'])
        start = t
        end = start + p['burst']
        schedule.append({'name': p['name'], 'start': start, 'end': end})
        t = end
        remaining.remove(p)
    return schedule


def schedule_rr(processes: List[Dict], quantum: float = 2.0) -> List[Dict]:
    # Round Robin scheduler (preemptive). We produce a list of executed slices.
    procs = sorted(processes, key=lambda p: p['arrival'])
    t = 0
    queue = []
    remaining = [{'name': p['name'], 'arrival': p['arrival'], 'burst': p['burst']} for p in procs]
    schedule = []
    while remaining or queue:
        # enqueue newly arrived
        while remaining and remaining[0]['arrival'] <= t:
            queue.append(remaining.pop(0))
        if not queue:
            # fast-forward
            t = remaining[0]['arrival']
            continue
        p = queue.pop(0)
        run = min(quantum, p['burst'])
        start = t
        end = t + run
        schedule.append({'name': p['name'], 'start': start, 'end': end})
        t = end
        p['burst'] -= run
        # enqueue newly arrived during run
        while remaining and remaining[0]['arrival'] <= t:
            queue.append(remaining.pop(0))
        if p['burst'] > 1e-9:
            queue.append(p)
    return schedule
