from collections import deque
import copy

def print_table(processes):
    print("\nProcess\tArrival\tBurst\tPriority\tStart\tCompletion\tTAT\tWaiting")
    for p in processes:
        print(f"{p['id']}\t{p['arrival']}\t{p['burst']}\t{p.get('priority','-')}\t\t"
              f"{p['start']}\t{p['completion']}\t\t{p['tat']}\t{p['wt']}")

def print_gantt_chart(processes):
    print("\nGantt Chart:")
    chart = ""
    for p in processes:
        block_width = 6
        chart += "|" + p['id'].center(block_width, '-')
    chart += "|"
    print(chart)

    timeline = ""
    for p in processes:
        timeline += str(p['start']).ljust(7)
    timeline += str(processes[-1]['completion'])
    print(timeline)

def calc_avg(processes):
    avg_tat = sum(p['tat'] for p in processes) / len(processes)
    avg_wt = sum(p['wt'] for p in processes) / len(processes)
    print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time: {avg_wt:.2f}")

def fcfs(processes):
    processes.sort(key=lambda x: x['arrival'])
    time = 0
    for p in processes:
        if time < p['arrival']:
            time = p['arrival']
        p['start'] = time
        time += p['burst']
        p['completion'] = time
        p['tat'] = p['completion'] - p['arrival']
        p['wt'] = p['tat'] - p['burst']
    print("\n=== First Come First Serve ===")
    print_table(processes)
    calc_avg(processes)
    print_gantt_chart(processes)

def sjf_non_preemptive(processes):
    time = 0
    completed = []
    proc = copy.deepcopy(processes)
    while proc:
        available = [p for p in proc if p['arrival'] <= time]
        if available:
            p = min(available, key=lambda x: x['burst'])
            p['start'] = time
            time += p['burst']
            p['completion'] = time
            p['tat'] = p['completion'] - p['arrival']
            p['wt'] = p['tat'] - p['burst']
            completed.append(p)
            proc.remove(p)
        else:
            time += 1
    print("\n=== SJF Non-Preemptive ===")
    print_table(completed)
    calc_avg(completed)
    print_gantt_chart(completed)

def sjf_preemptive(processes):
    time = 0
    n = len(processes)
    remaining = {p['id']: p['burst'] for p in processes}
    completed_count = 0
    start_times = {}
    while completed_count < n:
        available = [p for p in processes if p['arrival'] <= time and remaining[p['id']] > 0]
        if available:
            p = min(available, key=lambda x: remaining[x['id']])
            if p['id'] not in start_times:
                start_times[p['id']] = time
            remaining[p['id']] -= 1
            if remaining[p['id']] == 0:
                p['completion'] = time + 1
                p['tat'] = p['completion'] - p['arrival']
                p['wt'] = p['tat'] - p['burst']
                p['start'] = start_times[p['id']]
                completed_count += 1
        time += 1
    print("\n=== SJF Preemptive ===")
    print_table(processes)
    calc_avg(processes)

def priority_non_preemptive(processes):
    time = 0
    completed = []
    proc = copy.deepcopy(processes)
    while proc:
        available = [p for p in proc if p['arrival'] <= time]
        if available:
            p = min(available, key=lambda x: x['priority'])
            p['start'] = time
            time += p['burst']
            p['completion'] = time
            p['tat'] = p['completion'] - p['arrival']
            p['wt'] = p['tat'] - p['burst']
            completed.append(p)
            proc.remove(p)
        else:
            time += 1
    print("\n=== Priority Non-Preemptive ===")
    print_table(completed)
    calc_avg(completed)
    print_gantt_chart(completed)

def priority_preemptive(processes):
    time = 0
    n = len(processes)
    remaining = {p['id']: p['burst'] for p in processes}
    completed_count = 0
    start_times = {}
    while completed_count < n:
        available = [p for p in processes if p['arrival'] <= time and remaining[p['id']] > 0]
        if available:
            p = min(available, key=lambda x: x['priority'])
            if p['id'] not in start_times:
                start_times[p['id']] = time
            remaining[p['id']] -= 1
            if remaining[p['id']] == 0:
                p['completion'] = time + 1
                p['tat'] = p['completion'] - p['arrival']
                p['wt'] = p['tat'] - p['burst']
                p['start'] = start_times[p['id']]
                completed_count += 1
        time += 1
    print("\n=== Priority Preemptive ===")
    print_table(processes)
    calc_avg(processes)

def round_robin(processes, quantum):
    time = 0
    proc = copy.deepcopy(processes)
    proc.sort(key=lambda x: x['arrival'])
    q = deque()
    remaining = {p['id']: p['burst'] for p in proc}
    i = 0
    completed = []
    while len(completed) < len(proc):
        while i < len(proc) and proc[i]['arrival'] <= time:
            q.append(proc[i])
            i += 1
        if q:
            p = q.popleft()
            if 'start' not in p:
                p['start'] = time
            if remaining[p['id']] <= quantum:
                time += remaining[p['id']]
                remaining[p['id']] = 0
                p['completion'] = time
                p['tat'] = p['completion'] - p['arrival']
                p['wt'] = p['tat'] - p['burst']
                completed.append(p)
            else:
                remaining[p['id']] -= quantum
                time += quantum
                while i < len(proc) and proc[i]['arrival'] <= time:
                    q.append(proc[i])
                q.append(p)
        else:
            time += 1
    print("\n=== Round Robin ===")
    print_table(completed)
    calc_avg(completed)
    print_gantt_chart(completed)

def main():
    n = int(input("Enter number of processes: "))
    processes = []
    for i in range(n):
        pid = f"P{i+1}"
        at = int(input(f"Enter arrival time of {pid}: "))
        bt = int(input(f"Enter burst time of {pid}: "))
        pr = int(input(f"Enter priority of {pid}: "))
        processes.append({'id': pid, 'arrival': at, 'burst': bt, 'priority': pr})

    fcfs(copy.deepcopy(processes))
    sjf_non_preemptive(copy.deepcopy(processes))
    sjf_preemptive(copy.deepcopy(processes))
    priority_non_preemptive(copy.deepcopy(processes))
    priority_preemptive(copy.deepcopy(processes))
    q = int(input("\nEnter time quantum for Round Robin: "))
    round_robin(copy.deepcopy(processes), q)

if __name__ == "__main__":
    main()
