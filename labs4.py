from collections import deque
import copy
def display_table(processes):
    print("PID\tAT\tBT\tPT\tFT\tTAT\tWT")
    for p in processes:
        print(f"{p['pid']}\t{p['at']}\t{p['bt']}\t{p.get('priority','-')}\t{p['ft']}\t{p['tat']}\t{p['wt']}")
    avg_tat = sum(p['tat'] for p in processes) / len(processes)
    avg_wt = sum(p['wt'] for p in processes) / len(processes)
    print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time   : {avg_wt:.2f}")

def display_gantt(gantt):
    print("\nGantt Chart:")
    for p in gantt:
        print(f"|  {p[0]}  ", end="")
    print("|")
    print(f"{gantt[0][1]:<3}", end="")
    for p in gantt:
        end_time = p[2] if p[2] is not None else ''
        print(f"    {end_time:<3}", end="")
    print()

def fix_gantt_end_times(gantt, final_time):
    for i in range(len(gantt)):
        if gantt[i][2] is None:
            next_start = gantt[i+1][1] if i+1 < len(gantt) else final_time
            gantt[i] = (gantt[i][0], gantt[i][1], next_start)

def fcfs(processes):
    time = 0
    gantt = []
    processes.sort(key=lambda x: x['at'])
    for p in processes:
        if time < p['at']:
            time = p['at']
        start = time
        time += p['bt']
        p['ft'] = time
        p['tat'] = p['ft'] - p['at']
        p['wt'] = p['tat'] - p['bt']
        gantt.append((p['pid'], start, time))
    print("\n--- First Come First Serve ---")
    display_table(processes)
    display_gantt(gantt)

def sjf_non_preemptive(processes):
    time = 0
    completed = []
    gantt = []
    processes_copy = processes.copy()
    while processes_copy:
        available = [p for p in processes_copy if p['at'] <= time]
        if available:
            p = min(available, key=lambda x: x['bt'])
            start = time
            time += p['bt']
            p['ft'] = time
            p['tat'] = p['ft'] - p['at']
            p['wt'] = p['tat'] - p['bt']
            completed.append(p)
            gantt.append((p['pid'], start, time))
            processes_copy.remove(p)
        else:
            time += 1
    print("\n--- SJF Non-Preemptive ---")
    display_table(completed)
    display_gantt(gantt)

def sjf_preemptive(processes):
    time = 0
    n = len(processes)
    gantt = []
    remaining_bt = {p['pid']: p['bt'] for p in processes}
    completed_count = 0
    prev = None
    while completed_count < n:
        available = [p for p in processes if p['at'] <= time and remaining_bt[p['pid']] > 0]
        if available:
            p = min(available, key=lambda x: remaining_bt[x['pid']])
            if prev != p['pid']:
                gantt.append((p['pid'], time, None))
            remaining_bt[p['pid']] -= 1
            if remaining_bt[p['pid']] == 0:
                p['ft'] = time + 1
                p['tat'] = p['ft'] - p['at']
                p['wt'] = p['tat'] - p['bt']
                completed_count += 1
                gantt[-1] = (gantt[-1][0], gantt[-1][1], time + 1)
            prev = p['pid']
        time += 1
    fix_gantt_end_times(gantt, time)
    print("\n--- SJF Preemptive ---")
    display_table(processes)
    display_gantt(gantt)

def priority_non_preemptive(processes):
    time = 0
    completed = []
    gantt = []
    processes_copy = processes.copy()
    while processes_copy:
        available = [p for p in processes_copy if p['at'] <= time]
        if available:
            p = min(available, key=lambda x: x['priority'])
            start = time
            time += p['bt']
            p['ft'] = time
            p['tat'] = p['ft'] - p['at']
            p['wt'] = p['tat'] - p['bt']
            completed.append(p)
            gantt.append((p['pid'], start, time))
            processes_copy.remove(p)
        else:
            time += 1
    print("\n--- Priority Non-Preemptive ---")
    display_table(completed)
    display_gantt(gantt)

def priority_preemptive(processes):
    time = 0
    n = len(processes)
    gantt = []
    remaining_bt = {p['pid']: p['bt'] for p in processes}
    completed_count = 0
    prev = None
    while completed_count < n:
        available = [p for p in processes if p['at'] <= time and remaining_bt[p['pid']] > 0]
        if available:
            p = min(available, key=lambda x: x['priority'])
            if prev != p['pid']:
                gantt.append((p['pid'], time, None))
            remaining_bt[p['pid']] -= 1
            if remaining_bt[p['pid']] == 0:
                p['ft'] = time + 1
                p['tat'] = p['ft'] - p['at']
                p['wt'] = p['tat'] - p['bt']
                completed_count += 1
                gantt[-1] = (gantt[-1][0], gantt[-1][1], time + 1)
            prev = p['pid']
        time += 1
    fix_gantt_end_times(gantt, time)
    print("\n--- Priority Preemptive ---")
    display_table(processes)
    display_gantt(gantt)

def round_robin(processes, quantum):
    time = 0
    q = deque()
    gantt = []
    remaining_bt = {p['pid']: p['bt'] for p in processes}
    processes.sort(key=lambda x: x['at'])
    i = 0
    n = len(processes)
    completed = 0
    while completed < n:
        while i < n and processes[i]['at'] <= time:
            q.append(processes[i])
            i += 1
        if q:
            p = q.popleft()
            start = time
            if remaining_bt[p['pid']] <= quantum:
                time += remaining_bt[p['pid']]
                remaining_bt[p['pid']] = 0
                p['ft'] = time
                p['tat'] = p['ft'] - p['at']
                p['wt'] = p['tat'] - p['bt']
                completed += 1
                gantt.append((p['pid'], start, time))
            else:
                remaining_bt[p['pid']] -= quantum
                time += quantum
                gantt.append((p['pid'], start, time))
                while i < n and processes[i]['at'] <= time:
                    q.append(processes[i])
                    i += 1
                q.append(p)
        else:
            time += 1
    print("\n--- Round Robin ---")
    display_table(processes)
    display_gantt(gantt)

def main():
    processes = []
    n = int(input("Enter number of processes: "))
    for i in range(n):
        pid = f"P{i+1}"
        at = int(input(f"Enter arrival time of {pid}: "))
        bt = int(input(f"Enter burst time of {pid}: "))
        priority = int(input(f"Enter priority of {pid}: "))
        processes.append({'pid': pid, 'at': at, 'bt': bt, 'priority': priority})
    quantum = int(input("Enter time quantum for Round Robin: "))
    fcfs(copy.deepcopy(processes))
    sjf_non_preemptive(copy.deepcopy(processes))
    sjf_preemptive(copy.deepcopy(processes))
    priority_non_preemptive(copy.deepcopy(processes))
    priority_preemptive(copy.deepcopy(processes))
    round_robin(copy.deepcopy(processes), quantum)

if __name__ == "__main__":
    main()
