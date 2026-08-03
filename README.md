# week-1
# Amazon Real-Time Log Aggregation Engine

This project simulates Amazon service servers generating real-time logs.
The system collects logs using TCP socket connections and multithreading.
It validates incoming logs using regular expressions.
Valid logs are converted into structured records.
Logs are dynamically stored into binary partition files.
Each service and log level has a separate partition.
The system handles multiple services simultaneously.
Binary files can be decoded back into readable log data.
This project demonstrates socket programming, threading, and binary storage.



# Distributed MapReduce Engine with Hash Partitioning

## Overview
This project implements a simple MapReduce Engine from scratch using Python.

The engine demonstrates the basic workflow of MapReduce:
- Splitting input data
- Mapping data into key-value pairs
- Hash-based partitioning
- Sorting intermediate data
- Reducing values to generate final output

## Project Flow
Input Data
↓
Splitter
↓
Mapper
↓
Partitioner
↓
Sorter
↓
Reducer
↓
Final Output

## Technologies Used
- Python
- File Handling
- Hash Partitioning
- MapReduce Concepts



# week-2

# Real-Time Parallel Log Aggregation Engine with Custom Socket Slicing

## Project Description

This project implements a real-time log aggregation system using Python. It collects log messages from multiple warehouse servers simultaneously using multithreading and TCP sockets. The incoming log stream is divided into individual messages, validated using regular expressions, organized into partitions based on warehouse and log level, and stored in binary files.

## Technologies Used

* Python 3
* Socket Programming
* Multithreading
* Regular Expressions (Regex)
* Binary File Handling
* Struct Module

## Files

* **log_server_simulator.py** – Simulates warehouse servers sending log messages.
* **log_harvester_daemon.py** – Collects, validates, partitions, and stores logs.
* **read_binary_logs.py** – Reads and displays binary log files.
* **partitions/** – Stores the generated binary log files.

## Features

* Collects logs from multiple servers at the same time.
* Uses TCP sockets for communication.
* Splits the incoming data stream into complete log messages.
* Validates log messages using regular expressions.
* Creates partition files dynamically based on warehouse and log severity.
* Stores logs in binary format for efficient storage.
* Supports thread-safe file writing.

## How to Run

### Step 1

Start the server simulator:

```bash
python3 log_server_simulator.py
```

### Step 2

Open another terminal and run the log harvester:

```bash
python3 log_harvester_daemon.py
```

### Step 3

To view the stored logs:

```bash
python3 read_binary_logs.py partitions/flipkart-bangalore_ERROR.bin
```

## Project Workflow

1. Start the warehouse server simulator.
2. Connect to all servers using TCP sockets.
3. Receive log data continuously.
4. Split the stream into complete log messages.
5. Validate each log using regex.
6. Partition logs based on warehouse and severity.
7. Store logs in binary files.
8. Read binary files using the reader program.



# week-3
# MiniSparkRDD

MiniSparkRDD is a Python project that demonstrates the basic concepts of Apache Spark's Resilient Distributed Dataset (RDD). It provides a simple custom RDD implementation to perform data processing without using Apache Spark.

## Features
- Load CSV datasets
- Custom RDD implementation
- Filter and Map transformations
- Simple DAG execution
- Easy to understand

## Project Structure
```
MiniSparkRDD/
│── Data/
│── src/
│── main.py
│── README.md
```

## Requirements
- Python 3.x
- VS Code (Optional)

## How to Run
1. Clone the repository.
2. Open the project in VS Code or any Python IDE.
3. Run the following command:

```bash
python main.py
```

## Output
The program loads a CSV dataset, applies RDD transformations like filtering and mapping, and displays the processed results.

## Technologies Used
- Python
- CSV
- Object-Oriented Programming (OOP)
- RDD Concepts
## Conclusion

This project demonstrates the concepts of multithreading, socket programming, regular expression validation, binary file handling, and dynamic log partitioning. It provides a simple simulation of a real-time distributed log aggregation system.

