def read_processes(filename):
    processes = []

    try:
        with open(filename, "r") as file:
            for line_number, line in enumerate(file, 1):
                data = line.split()

                if not data or line.startswith("#"):
                    continue

                if len(data) != 4:
                    raise ValueError(
                        f"Invalid data at line {line_number}"
                    )

                pid = data[0]
                arrival = int(data[1])
                burst = int(data[2])
                priority = int(data[3])

                if arrival < 0 or burst <= 0:
                    raise ValueError(
                        f"Invalid arrival or burst for {pid}"
                    )

                processes.append({
                    "pid": pid,
                    "arrival": arrival,
                    "burst": burst,
                    "priority": priority
                })

    except FileNotFoundError:
        print("Error: input.txt file not found!")
        return []

    return processes


# FCFS Scheduling Algorithm
def fcfs(processes):
    ordered = sorted(
        processes,
        key=lambda p: p["arrival"]
    )

    current_time = 0
    results = []
    gantt = []

    for process in ordered:
        start = max(current_time, process["arrival"])
        finish = start + process["burst"]

        if start > current_time:
            gantt.append(("IDLE", current_time, start))

        waiting = start - process["arrival"]
        turnaround = finish - process["arrival"]
        response = waiting

        results.append({
            "pid": process["pid"],
            "finish": finish,
            "waiting": waiting,
            "turnaround": turnaround,
            "response": response
        })

        gantt.append((process["pid"], start, finish))
        current_time = finish

    return results, gantt


# Non-Preemptive Priority Scheduling Algorithm
def priority_scheduling(processes):
    remaining = processes.copy()

    current_time = 0
    results = []
    gantt = []

    while remaining:

        available = [
            p for p in remaining
            if p["arrival"] <= current_time
        ]

        if not available:
            next_arrival = min(
                p["arrival"] for p in remaining
            )

            gantt.append(
                ("IDLE", current_time, next_arrival)
            )

            current_time = next_arrival

            available = [
                p for p in remaining
                if p["arrival"] <= current_time
            ]

        process = min(
            available,
            key=lambda p: (p["priority"], p["arrival"])
        )

        start = current_time
        finish = start + process["burst"]

        waiting = start - process["arrival"]
        turnaround = finish - process["arrival"]
        response = waiting

        results.append({
            "pid": process["pid"],
            "finish": finish,
            "waiting": waiting,
            "turnaround": turnaround,
            "response": response
        })

        gantt.append((process["pid"], start, finish))

        current_time = finish
        remaining.remove(process)

    return results, gantt


# Display Gantt Chart
def display_gantt(gantt):
    if not gantt:
        print("No processes to display.")
        return

    print("\nGantt Chart:")

    print("+", end="")
    for pid, start, finish in gantt:
        print("--------+", end="")

    print()

    print("|", end="")
    for pid, start, finish in gantt:
        label = pid.center(8)
        print(label + "|", end="")

    print()

    print("+", end="")
    for pid, start, finish in gantt:
        print("--------+", end="")

    print()

    print(gantt[0][1], end="")
    for pid, start, finish in gantt:
        print(" " * 7 + str(finish), end="")

    print()


# Display Process Results
def display_results(results):
    print(
        f"{'Process':<10}"
        f"{'Finish':<10}"
        f"{'Turnaround':<14}"
        f"{'Waiting':<10}"
        f"{'Response':<10}"
    )

    print("-" * 54)

    for result in results:
        print(
            f"{result['pid']:<10}"
            f"{result['finish']:<10}"
            f"{result['turnaround']:<14}"
            f"{result['waiting']:<10}"
            f"{result['response']:<10}"
        )


# Calculate Average Times
def calculate_averages(results):
    count = len(results)

    return {
        "waiting": sum(r["waiting"] for r in results) / count,
        "turnaround": sum(r["turnaround"] for r in results) / count,
        "response": sum(r["response"] for r in results) / count
    }


# Display Average Times
def display_averages(averages, algorithm):
    print(f"\n{algorithm} Average Waiting Time: {averages['waiting']:.2f}")
    print(f"{algorithm} Average Turnaround Time: {averages['turnaround']:.2f}")
    print(f"{algorithm} Average Response Time: {averages['response']:.2f}")


# Compare Algorithms
def compare_algorithms(fcfs_avg, priority_avg):
    print("\n========== Comparison ==========")

    metrics = [
        ("Waiting Time", "waiting"),
        ("Turnaround Time", "turnaround"),
        ("Response Time", "response")
    ]

    for name, key in metrics:
        print(f"\n{name}:")

        if priority_avg[key] < fcfs_avg[key]:
            print("Priority has lower", name)

        elif priority_avg[key] > fcfs_avg[key]:
            print("FCFS has lower", name)

        else:
            print("Both algorithms have equal", name)


# Main Program
def main():
    processes = read_processes("input.txt")

    if not processes:
        print("No valid processes found.")
        return

    print("\n========== CPU Scheduling Simulator ==========")

    # FCFS
    print("\n========== FCFS Results ==========")

    fcfs_results, fcfs_gantt = fcfs(processes)

    display_results(fcfs_results)
    display_gantt(fcfs_gantt)

    fcfs_avg = calculate_averages(fcfs_results)
    display_averages(fcfs_avg, "FCFS")

    # Priority
    print("\n========== Priority Scheduling Results ==========")

    priority_results, priority_gantt = priority_scheduling(processes)

    display_results(priority_results)
    display_gantt(priority_gantt)

    priority_avg = calculate_averages(priority_results)
    display_averages(priority_avg, "Priority")

    # Comparison
    compare_algorithms(fcfs_avg, priority_avg)


if __name__ == "__main__":
    main()