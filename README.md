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
