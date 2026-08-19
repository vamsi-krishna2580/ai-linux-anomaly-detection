# AI-Based Linux System Call Anomaly Detection

## Overview

AI-Based Linux System Call Anomaly Detection is an Operating Systems project that identifies unusual process behavior by monitoring and analyzing Linux system calls.

The project uses `strace` to collect real system call traces from programs running on Linux. These traces are parsed and converted into OS-level behavioral features such as system call frequency, failed calls, error rate, process-related calls, file operations, memory operations, and network activity.

An Isolation Forest machine learning model is trained using normal system behavior and is used to detect traces that significantly differ from the learned normal behavior.

The project combines important Operating Systems concepts with Artificial Intelligence and Machine Learning for intelligent behavioral monitoring.

---

## Main Achievements

### 1. Real Linux System Call Collection

Successfully collected real system call traces using `strace` in Ubuntu running through WSL2.

Different Linux workloads were executed and monitored to capture actual OS-level behavior.

### 2. Normal Behavior Dataset Created

Created a dataset containing **60 normal system call samples**.

The normal dataset includes:

- 20 CPU workload samples
- 20 file operation samples
- 20 Python workload samples

### 3. Anomalous Behavior Dataset Created

Created **60 anomalous system call samples** representing different unusual behaviors.

The anomaly dataset includes:

- 20 process-related anomaly samples
- 20 permission-related anomaly samples
- 20 network-related anomaly samples

### 4. System Call Parser Developed

Developed a Python-based parser to convert raw `strace` output into structured CSV files.

Each parsed system call contains information such as:

- Process ID
- Timestamp
- System call name
- Result
- Success or failure status

### 5. OS-Level Feature Extraction

Extracted **54 behavioral features** from system call traces.

The features include:

- Total system calls
- Unique system calls
- Failed system calls
- Error rate
- File operation calls
- Process management calls
- Memory management calls
- Network and socket calls
- Permission-related calls

### 6. Machine Learning Model Implemented

Implemented an **Isolation Forest** anomaly detection model.

The model learns the characteristics of normal Linux process behavior and detects unusual system call patterns.

### 7. Successful Detection of Anomalies

The system successfully detected all three tested anomaly categories:

- Process behavior anomaly
- Permission-related anomaly
- Network syscall anomaly

Example results:

```text
Network anomaly    → ANOMALY
Permission anomaly → ANOMALY
Process anomaly    → ANOMALY