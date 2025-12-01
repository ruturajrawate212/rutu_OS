import threading
import time
import random

buffer = []
BUFFER_SIZE = 5
NUM_ITEMS = 5
NUM_PRODUCERS = 2
NUM_CONSUMERS = 2

mutex = threading.Lock()
not_full = threading.Condition(mutex)
not_empty = threading.Condition(mutex)

def producer(producer_id, produced_done):
    for i in range(NUM_ITEMS):
        item = random.randint(1, 100)
        with not_full:
            while len(buffer) == BUFFER_SIZE:
                print(f"[Producer {producer_id}] Buffer full, waiting...")
                not_full.wait()
            buffer.append(item)
            print(f"[Producer {producer_id}] Produced: {item} | Buffer: {buffer}")
            not_empty.notify()
        time.sleep(random.uniform(0.2, 0.8))
    produced_done[producer_id] = True
    print(f"[Producer {producer_id}] Finished producing all items.")

def consumer(consumer_id, produced_done):
    while True:
        with not_empty:
            while len(buffer) == 0:
                if all(produced_done):
                    print(f"[Consumer {consumer_id}] No more items to consume. Exiting.")
                    return
                print(f"[Consumer {consumer_id}] Buffer empty, waiting...")
                not_empty.wait(timeout=0.5)
                if all(produced_done) and len(buffer) == 0:
                    print(f"[Consumer {consumer_id}] No more items to consume. Exiting.")
                    return

            item = buffer.pop(0)
            print(f"[Consumer {consumer_id}] Consumed: {item} | Buffer: {buffer}")
            not_full.notify()
        time.sleep(random.uniform(0.3, 0.9))

def run_producer_consumer():
    print("\n--PRODUCER–CONSUMER PROBLEM--\n")
    global buffer
    buffer = []
    produced_done = [False] * NUM_PRODUCERS

    producers = []
    consumers = []

    for i in range(NUM_PRODUCERS):
        t = threading.Thread(target=producer, args=(i, produced_done))
        producers.append(t)
        t.start()

    for i in range(NUM_CONSUMERS):
        t = threading.Thread(target=consumer, args=(i + 1, produced_done))
        consumers.append(t)
        t.start()

    for t in producers:
        t.join()
    for t in consumers:
        t.join()

    print("\n--Producer–Consumer Simulation Ended--\n")

read_count = 0
mutex_rw = threading.Lock()
rw_mutex = threading.Lock()
NUM_READERS = 3
NUM_WRITERS = 2
READS_PER_READER = 3
WRITES_PER_WRITER = 3

def reader(reader_id):
    global read_count
    for _ in range(READS_PER_READER):
        with mutex_rw:
            read_count += 1
            if read_count == 1:
                rw_mutex.acquire()
        print(f"[Reader {reader_id}] Reading data...")
        time.sleep(random.uniform(0.5, 1))
        with mutex_rw:
            read_count -= 1
            if read_count == 0:
                rw_mutex.release()
        print(f"[Reader {reader_id}] Finished reading.")
        time.sleep(random.uniform(0.3, 0.7))
    print(f"[Reader {reader_id}] Done reading.")

def writer(writer_id):
    for _ in range(WRITES_PER_WRITER):
        rw_mutex.acquire()
        print(f"[Writer {writer_id}] Writing data...")
        time.sleep(random.uniform(0.8, 1.5))
        print(f"[Writer {writer_id}] Finished writing.")
        rw_mutex.release()
        time.sleep(random.uniform(0.5, 1))
    print(f"[Writer {writer_id}] Done writing.")

def run_reader_writer():
    print("\n--READER–WRITER PROBLEM--\n")
    threads = []
    for i in range(NUM_READERS):
        t = threading.Thread(target=reader, args=(i+1,))
        threads.append(t)
        t.start()
    for i in range(NUM_WRITERS):
        t = threading.Thread(target=writer, args=(i+1,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    print("\n--Reader–Writer Simulation Ended--\n")

NUM_PHILOSOPHERS = 5
EAT_LIMIT = 3
forks = [threading.Lock() for _ in range(NUM_PHILOSOPHERS)]

def philosopher(phil_id):
    left = phil_id
    right = (phil_id + 1) % NUM_PHILOSOPHERS
    for i in range(EAT_LIMIT):
        print(f"[Philosopher {phil_id}] Thinking...")
        time.sleep(random.uniform(0.5, 1))
        print(f"[Philosopher {phil_id}] Tries to pick forks.")
        first, second = (left, right) if left < right else (right, left)
        with forks[first]:
            with forks[second]:
                print(f"[Philosopher {phil_id}] Eating ({i+1}/{EAT_LIMIT})...")
                time.sleep(random.uniform(0.5, 1))
        print(f"[Philosopher {phil_id}] Finished eating {i+1} times.")
    print(f"[Philosopher {phil_id}] Done eating.")

def run_dining_philosophers():
    print("\n--DINING PHILOSOPHERS PROBLEM--\n")
    threads = []
    for i in range(NUM_PHILOSOPHERS):
        t = threading.Thread(target=philosopher, args=(i,))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()
    print("\n--Dining Philosophers Simulation Ended--\n")

def main():
    while True:
        print("\n== CLASSICAL SYNCHRONIZATION PROBLEMS ==")
        print("1. Producer–Consumer Problem")
        print("2. Reader–Writer Problem")
        print("3. Dining Philosophers Problem")
        print("4. Exit")
        choice = input("Enter your choice (1–4): ")

        if choice == '1':
            run_producer_consumer()
        elif choice == '2':
            run_reader_writer()
        elif choice == '3':
            run_dining_philosophers()
        elif choice == '4':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
