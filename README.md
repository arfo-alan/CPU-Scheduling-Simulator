CPU Scheduling Simulator

Project Description

This project is a CPU Scheduling Simulator developed using Python for the Operating Systems 1 course.

It implements two CPU scheduling algorithms:

1. First Come First Served (FCFS)
2. Non-Preemptive Priority Scheduling

Scheduling Algorithms

1. FCFS

Processes are executed in the order of their arrival time. The process that arrives first is executed first.

2. Non-Preemptive Priority Scheduling

The process with the highest priority is executed first. A smaller priority number means a higher priority. Once a process starts executing, it continues until completion.

Input File Format

The program reads process information from input.txt.

Each line contains:

PID Arrival_Time Burst_Time Priority

Example:

P1 0 2 4

P2 1 2 1

P3 3 7 5

P4 4 9 5

P5 5 7 1

P6 7 2 1

Features

* Reads processes from an input file.
* Implements FCFS scheduling.
* Implements Non-Preemptive Priority scheduling.
* Displays a Gantt Chart.
* Calculates Finish Time, Turnaround Time, Waiting Time, and Response Time.
* Calculates average scheduling times.
* Compares the results of both algorithms.

How to Run

Make sure Python is installed.

Run the following command:

python main.py

Project Files

* main.py - Main Python program.
* input.txt - Input data for the processes.
* input_backup.txt - Backup input file.

Group Information

Group Code: CJ2T

Course: Operating Systems 1
