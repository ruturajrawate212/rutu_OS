import threading
import time
import random

BUFFER_SIZE = 5
NUM_ITEMS = 5
buffer = []

empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)
mutex = threading.Semaphore(1)

def producer(producer_id):
    for i in range(NUM_ITEMS):
        item = random.randint(1, 100)
        empty.acquire()
        mutex.acquire()
        buffer.append(item)
        print(f"[Producer {producer_id}] Produced: {item} | Buffer: {buffer}")
        mutex.release()
        full.release()
        time.sleep(random.uniform(0.2, 0.8))
    print(f"[Producer {producer_id}] Finished producing all items.")

def consumer(consumer_id, total_items):
    consumed_count = 0
    while consumed_count < total_items:
        full.acquire()
        mutex.acquire()
        if buffer:
            item = buffer.pop(0)
            consumed_count += 1
            print(f"[Consumer {consumer_id}] Consumed: {item} | Buffer: {buffer}")
        mutex.release()
        empty.release()
        time.sleep(random.uniform(0.3, 1))
    print(f"[Consumer {consumer_id}] Finished consuming {consumed_count} items.")

def run_producer_consumer():
    print("\n--- PRODUCER–CONSUMER PROBLEM (Using Semaphores) ---\n")
    global buffer
    buffer = []
    num_producers = 2
    num_consumers = 2
    total_items = NUM_ITEMS * num_producers // num_consumers

    producers = [threading.Thread(target=producer, args=(i+1,)) for i in range(num_producers)]
    consumers = [threading.Thread(target=consumer, args=(i+1, total_items)) for i in range(num_consumers)]

    for t in producers + consumers:
        t.start()
    for t in producers + consumers:
        t.join()
    print("\n--- Producer–Consumer Simulation Ended ---\n")

rw_mutex = threading.Semaphore(1)
mutex_rw = threading.Semaphore(1)
read_count = 0
NUM_READERS = 3
NUM_WRITERS = 2
READS_PER_READER = 3
WRITES_PER_WRITER = 3

def reader(reader_id):
    global read_count
    for _ in range(READS_PER_READER):
        mutex_rw.acquire()
        read_count += 1
        if read_count == 1:
            rw_mutex.acquire()
        mutex_rw.release()

        print(f"[Reader {reader_id}] Reading data...")
        time.sleep(random.uniform(0.5, 1))

        mutex_rw.acquire()
        read_count -= 1
        if read_count == 0:
            rw_mutex.release()
        mutex_rw.release()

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
    print("\n--- READER–WRITER PROBLEM (Using Semaphores) ---\n")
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
    print("\n--- Reader–Writer Simulation Ended ---\n")

NUM_PHILOSOPHERS = 3
EAT_LIMIT = 3
forks = [threading.Semaphore(1) for _ in range(NUM_PHILOSOPHERS)]

def philosopher(phil_id):
    left = phil_id
    right = (phil_id + 1) % NUM_PHILOSOPHERS
    for i in range(EAT_LIMIT):
        print(f"[Philosopher {phil_id}] Thinking...")
        time.sleep(random.uniform(0.5, 1))
        print(f"[Philosopher {phil_id}] Tries to pick forks.")
        first, second = (left, right) if left < right else (right, left)
        forks[first].acquire()
        forks[second].acquire()
        print(f"[Philosopher {phil_id}] Eating ({i+1}/{EAT_LIMIT})...")
        time.sleep(random.uniform(0.5, 1))
        forks[second].release()
        forks[first].release()
        print(f"[Philosopher {phil_id}] Finished eating {i+1} times.")
    print(f"[Philosopher {phil_id}] Done eating.")

def run_dining_philosophers():
    print("\n--- DINING PHILOSOPHERS PROBLEM (Using Semaphores) ---\n")
    threads = []
    for i in range(NUM_PHILOSOPHERS):
        t = threading.Thread(target=philosopher, args=(i,))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("\n---Dining Philosophers Simulation Ended\n")

def main():
    while True:
        print("\n= CLASSICAL SYNCHRONIZATION PROBLEMS =")
        print("1. Producer–Consumer Problem (Semaphores)")
        print("2. Reader–Writer Problem (Semaphores)")
        print("3. Dining Philosophers Problem (Semaphores)")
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
