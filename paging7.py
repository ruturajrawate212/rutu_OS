def find_optimal(pages, n, frame, frame_count, index):
    farthest = index
    pos = -1
    for i in range(frame_count):
        found = False
        for j in range(index, n):
            if frame[i] == pages[j]:
                found = True
                if j > farthest:
                    farthest = j
                    pos = i
                break
        if not found:  
            return i
    return 0 if pos == -1 else pos

def find_lru(time, frame_count):
    minimum = time[0]
    pos = 0
    for i in range(1, frame_count):
        if time[i] < minimum:
            minimum = time[i]
            pos = i
    return pos

def fifo(pages, n, frame_count):
    frame = [-1] * frame_count
    front = 0
    page_faults = 0
    page_hits = 0

    for i in range(n):
        if pages[i] in frame:
            page_hits += 1
        else:
            frame[front] = pages[i]
            front = (front + 1) % frame_count
            page_faults += 1

    print("\nFIFO Algorithm:")
    print(f"Page Faults = {page_faults}")
    print(f"Page Hits = {page_hits}")

def lru(pages, n, frame_count):
    frame = [-1] * frame_count
    time = [0] * frame_count
    counter = 0
    page_faults = 0
    page_hits = 0

    for i in range(n):
        if pages[i] in frame:
            counter += 1
            time[frame.index(pages[i])] = counter
            page_hits += 1
        else:
            if -1 in frame:
                pos = frame.index(-1)
            else:
                pos = find_lru(time, frame_count)

            frame[pos] = pages[i]
            counter += 1
            time[pos] = counter
            page_faults += 1

    print("\nLRU Algorithm:")
    print(f"Page Faults = {page_faults}")
    print(f"Page Hits = {page_hits}")

def optimal(pages, n, frame_count):
    frame = [-1] * frame_count
    page_faults = 0
    page_hits = 0

    for i in range(n):
        if pages[i] in frame:
            page_hits += 1
        else:
            if -1 in frame:
                pos = frame.index(-1)
            else:
                pos = find_optimal(pages, n, frame, frame_count, i + 1)

            frame[pos] = pages[i]
            page_faults += 1

    print("\nOptimal Algorithm:")
    print(f"Page Faults = {page_faults}")
    print(f"Page Hits = {page_hits}")

def main():
    n = int(input("Enter the number of pages: "))
    pages = list(map(int, input("Enter the reference string: ").split()))
    frame_count = int(input("Enter the number of frames: "))

    fifo(pages, n, frame_count)
    lru(pages, n, frame_count)
    optimal(pages, n, frame_count)

if __name__ == "__main__":
    main()
