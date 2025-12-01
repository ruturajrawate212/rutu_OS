def is_safe_state(n, r, alloc, maxm, avail):
    need = [[maxm[i][j] - alloc[i][j] for j in range(r)] for i in range(n)]

    finish = [False] * n   
    safe_seq = []          
    work = avail[:]        

    while len(safe_seq) < n:
        allocated = False
        for i in range(n):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(r)):
                    work = [work[j] + alloc[i][j] for j in range(r)]
                    finish[i] = True
                    safe_seq.append(i)
                    allocated = True
        if not allocated:
            break 

    if len(safe_seq) == n:
        print("\nSystem is in a SAFE state")
        print("Safe Sequence:", " -> ".join(f"P{p}" for p in safe_seq))
    else:
        print("\nSystem is in an UNSAFE state")

def main():
    n = int(input("Enter number of processes: "))
    r = int(input("Enter number of resources: "))

    print("\nEnter Allocation Matrix:")
    alloc = [list(map(int, input(f"P{i}: ").split())) for i in range(n)]

    print("\nEnter Max Matrix:")
    maxm = [list(map(int, input(f"P{i}: ").split())) for i in range(n)]

    avail = list(map(int, input("\nEnter Available Resources: ").split()))

    is_safe_state(n, r, alloc, maxm, avail)

if __name__ == "__main__":
    main()
