def calculate_times(processes):
    processes.sort(key=lambda x: x['arrival'])
    current_time = 0
    for p in processes:
        arrival = p['arrival']
        burst = p['burst']
        if current_time < arrival:
            current_time = arrival
        p['start'] = current_time
        p['completion'] = current_time + burst
        p['turnaround'] = p['completion'] - arrival
        p['waiting'] = p['turnaround'] - burst
        current_time += burst

def print_symmetric_gantt_chart(processes):
    print("\nGantt Chart:")

    chart = ""
    for p in processes:
        block_width = 6  
        chart += "|" + p['id'].center(block_width, '-')
    chart += "|"
    print(chart)

    timeline = ""
    for i, p in enumerate(processes):
        timeline += str(p['start']).ljust(7)
    timeline += str(processes[-1]['completion'])
    print(timeline)

def main():
    processes = []
    n = int(input("Enter number of processes: "))
    
    for i in range(n):
        pid = f"P{i+1}"
        arrival = int(input(f"Enter arrival time of {pid}: "))
        burst = int(input(f"Enter CPU burst time of {pid}: "))
        processes.append({
            'id': pid,
            'arrival': arrival,
            'burst': burst
        })

    calculate_times(processes)

    print("\nProcess\tArrival\tBurst\tStart\tCompletion\tTAT\tWaiting")
    for p in processes:
        print(f"{p['id']}\t{p['arrival']}\t{p['burst']}\t{p['start']}\t{p['completion']}\t\t{p['turnaround']}\t{p['waiting']}")

    avg_tat = sum(p['turnaround'] for p in processes) / n
    avg_wt = sum(p['waiting'] for p in processes) / n

    print(f"\nAverage Turnaround Time: {avg_tat:.2f}")
    print(f"Average Waiting Time: {avg_wt:.2f}")

    print_symmetric_gantt_chart(processes)

if __name__ == "__main__":
    main()
