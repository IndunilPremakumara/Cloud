# Network Intrusion Detection Log Analyzer using MapReduce

> **Large-Scale Data Analysis using Apache Hadoop MapReduce**  
> Security Analytics Project | Distributed Computing

# Team Members

|Name            |  Student ID |
|----------------|-------------|
|Premakumara Y.I.| EG/2021/4894|
|Lorensuhewa S.J.| EG/2021/4648|
|Sachinthana K.  | EG/2021/4770|

---

## Project Overview

This project implements **four Apache Hadoop MapReduce jobs** to analyze **125,973 network connection records** from the NSL-KDD intrusion detection dataset.

The system analyzes:

- **Attack Type Distribution** — DoS, Probe, R2L, U2R
- **Protocol Vulnerabilities** — TCP, UDP, ICMP
- **Most Targeted Services** — HTTP, FTP, SMTP
- **Suspicious Connection Flags** — S0, REJ, RSTO

This simulates a **Security Operations Center (SOC)** log analysis pipeline used in real cybersecurity environments.

---

## System Architecture

```
NSL-KDD Dataset
        │
        ▼
HDFS Storage
        │
        ▼
Apache Hadoop MapReduce
        │
 ┌──────────┬──────────┬──────────┬
 ▼          ▼          ▼          ▼
Job 1      Job 2      Job 3      Job 4
Attack     Protocol   Service    Flag
Distribut  Analysis   Targeting  Anomaly
 │          │          │          │
 └──────────┴──────────┴──────────┘
                |
                ▼
         Security Insights
```

---

## Project Structure

```

CLOUD/
│
├── job1_attack_distribution/
│   ├── mapper.py          # Maps connections to attack categories
│   └── reducer.py         # Counts per attack type
│
├── job2_protocol_analysis/
│   ├── mapper.py          # Maps connections to protocol + normal/attack
│   └── reducer.py         # Counts attacks per protocol
│
├── job3_service_targeting/
│   ├── mapper.py          # Maps connections to service + normal/attack
│   └── reducer.py         # Counts attacks per service
│
├── job4_flag_anomaly/
│   ├── mapper.py          # Maps connections to flag + normal/attack
│   └── reducer.py         # Counts anomalies per flag type
│
├── outputs/
│   ├── input_sample.txt
│   ├── job1_attack_distribution.txt
│   ├── job2_protocol_analysis.txt
│   ├── job3_service_targeting.txt
│   └── job4_flag_anomaly.txt
│
├── screenshots/
│   ├── hadoop_version.png
│   ├── jps_running.png
│   ├── hdfs_upload.png
|   ├── input_sample.png
│   ├── job_running_1.png
|   ├── job_running_2.png
│   ├── output_attack_distribution.png
│   ├── output_flag_anomaly.png
│   ├── output_protocol_analysis.png
│   ├── output_service_targeting.png
├── mapper_job1.py
├── mapper_job2.py
├── mapper_job3.py
├── mapper_job4.py
├── .gitignore
├── README.md
└── reducer.py
```

---

## Dataset

| Property | Details |
|----------|---------|
| **Dataset** | NSL-KDD |
| **Source** | [Kaggle](https://www.kaggle.com/datasets/hassan06/nslkdd) |
| **File Used** | KDDTrain+.txt |
| **Records** | 125,973 |
| **Features** | 41 network features + attack label + difficulty level |
| **Attack Label** | Multi-class (normal, DoS, Probe, R2L, U2R) |


### Key Features Used

| Index | Feature | Description |
|-------|---------|-------------|
| 1 | protocol_type | Network protocol (tcp, udp, icmp) |
| 2 | service | Network service (http, ftp, smtp) |
| 3 | flag | Connection status flag (SF, S0, REJ, RSTO) |
| 41 | attack_type | normal, neptune, smurf |

### Dataset Download

Download dataset from Kaggle:
https://www.kaggle.com/datasets/hassan06/nslkdd

Download **`KDDTrain+.txt`** and place it in the project root directory.

> Dataset is not included in this repository due to file size limitation.

---

## Environment Requirements

| Tool | Version |
|------|---------|
| Java | OpenJDK 11 |
| Hadoop | 3.4.1 |
| Python | 3.x |
| OS | Ubuntu / WSL |

---

## Running the Project

### 1. Start Hadoop

```bash
start-all.sh
jps
```

Expected processes:
```
NameNode
DataNode
SecondaryNameNode
ResourceManager
NodeManager
```

### 2️. Fix Line Endings (WSL Only)

```bash
for job in job1_attack_distribution job2_protocol_analysis job3_service_targeting job4_flag_anomaly; do
    tr -d '\r' < $job/mapper.py > tmp && mv tmp $job/mapper.py
    tr -d '\r' < $job/reducer.py > tmp && mv tmp $job/reducer.py
    chmod +x $job/mapper.py $job/reducer.py
done
```

### 3️. Upload Dataset to HDFS

```bash
hdfs dfs -mkdir -p /user/intrusion/input
hdfs dfs -put KDDTrain+.txt /user/intrusion/input/
hdfs dfs -ls /user/intrusion/input/
```

### 4️. Copy Mappers to Home Directory

```bash
cp job1_attack_distribution/mapper.py ~/mapper_job1.py
cp job2_protocol_analysis/mapper.py ~/mapper_job2.py
cp job3_service_targeting/mapper.py ~/mapper_job3.py
cp job4_flag_anomaly/mapper.py ~/mapper_job4.py
cp job1_attack_distribution/reducer.py ~/reducer.py
```

### 5️. Run All 4 MapReduce Jobs

**Job 1 — Attack Type Distribution:**
```bash
hdfs dfs -rm -r /user/intrusion/output/job1
hadoop jar $HADOOP_STREAMING -D mapreduce.job.reduces=1 \
  -input /user/intrusion/input/KDDTrain+.txt \
  -output /user/intrusion/output/job1 \
  -mapper "python3 mapper_job1.py" \
  -reducer "python3 reducer.py" \
  -file ~/mapper_job1.py \
  -file ~/reducer.py \
  -cmdenv PATH=/usr/bin:/usr/local/bin
```

**Job 2 — Protocol Vulnerability Analysis:**
```bash
hdfs dfs -rm -r /user/intrusion/output/job2
hadoop jar $HADOOP_STREAMING -D mapreduce.job.reduces=1 \
  -input /user/intrusion/input/KDDTrain+.txt \
  -output /user/intrusion/output/job2 \
  -mapper "python3 mapper_job2.py" \
  -reducer "python3 reducer.py" \
  -file ~/mapper_job2.py \
  -file ~/reducer.py \
  -cmdenv PATH=/usr/bin:/usr/local/bin
```

**Job 3 — Most Targeted Services:**
```bash
hdfs dfs -rm -r /user/intrusion/output/job3
hadoop jar $HADOOP_STREAMING -D mapreduce.job.reduces=1 \
  -input /user/intrusion/input/KDDTrain+.txt \
  -output /user/intrusion/output/job3 \
  -mapper "python3 mapper_job3.py" \
  -reducer "python3 reducer.py" \
  -file ~/mapper_job3.py \
  -file ~/reducer.py \
  -cmdenv PATH=/usr/bin:/usr/local/bin
```

**Job 4 — Connection Flag Anomaly Detection:**
```bash
hdfs dfs -rm -r /user/intrusion/output/job4
hadoop jar $HADOOP_STREAMING -D mapreduce.job.reduces=1 \
  -input /user/intrusion/input/KDDTrain+.txt \
  -output /user/intrusion/output/job4 \
  -mapper "python3 mapper_job4.py" \
  -reducer "python3 reducer.py" \
  -file ~/mapper_job4.py \
  -file ~/reducer.py \
  -cmdenv PATH=/usr/bin:/usr/local/bin
```

### 6️. View Results

```bash
echo "=== JOB 1 - ATTACK DISTRIBUTION ===" 
hdfs dfs -cat /user/intrusion/output/job1/part-00000 | sort -t$'\t' -k2 -nr

echo "=== JOB 2 - PROTOCOL ANALYSIS ===" 
hdfs dfs -cat /user/intrusion/output/job2/part-00000 | sort -t$'\t' -k2 -nr

echo "=== JOB 3 - TOP TARGETED SERVICES ===" 
hdfs dfs -cat /user/intrusion/output/job3/part-00000 | sort -t$'\t' -k2 -nr | head -15

echo "=== JOB 4 - FLAG ANOMALY ===" 
hdfs dfs -cat /user/intrusion/output/job4/part-00000 | sort -t$'\t' -k2 -nr
```

### 7️. Save Results Locally

```bash
mkdir -p outputs
hdfs dfs -get /user/intrusion/output/job1/part-00000 outputs/job1_attack_distribution.txt
hdfs dfs -get /user/intrusion/output/job2/part-00000 outputs/job2_protocol_analysis.txt
hdfs dfs -get /user/intrusion/output/job3/part-00000 outputs/job3_service_targeting.txt
hdfs dfs -get /user/intrusion/output/job4/part-00000 outputs/job4_flag_anomaly.txt
```

---
## Local Testing (Without Hadoop)

```bash
echo "=== JOB 1 ===" && head -1000 KDDTrain+.txt | python3 job1_attack_distribution/mapper.py | sort | python3 job1_attack_distribution/reducer.py

echo "=== JOB 2 ===" && head -1000 KDDTrain+.txt | python3 job2_protocol_analysis/mapper.py | sort | python3 job2_protocol_analysis/reducer.py

echo "=== JOB 3 ===" && head -1000 KDDTrain+.txt | python3 job3_service_targeting/mapper.py | sort | python3 job3_service_targeting/reducer.py | head -10

echo "=== JOB 4 ===" && head -1000 KDDTrain+.txt | python3 job4_flag_anomaly/mapper.py | sort | python3 job4_flag_anomaly/reducer.py
```

---

## Results Summary

### Job 1 — Attack Type Distribution

| Attack Category | Count | Percentage |
|----------------|-------|------------|
| normal | 67,343 | 53.5% |
| DoS_Attack | 45,927 | 36.5% |
| Probe_Attack | 11,656 | 9.3% |
| R2L_Attack | 995 | 0.6% |
| U2R_Attack | 52 | 0.04% |

### Job 2 — Protocol Vulnerability Analysis

| Protocol | Type | Count |
|----------|------|-------|
| tcp | normal | 53,600 |
| tcp | attack | 49,089 |
| udp | normal | 12,434 |
| icmp | attack | 6,982 |
| udp | attack | 2,559 |
| icmp | normal | 1,309 |

### Job 3 — Most Targeted Services

| Service | Type | Count |
|---------|------|-------|
| http | normal | 38,049 |
| private | attack | 20,871 |
| domain_u | normal | 9,034 |
| smtp | normal | 7,029 |
| ftp_data | normal | 4,984 |
| eco_i | attack | 4,089 |
| ecr_i | attack | 2,887 |
| other | normal | 2,604 |
| http | attack | 2,289 |
| ftp_data | attack | 1,876 |
| other | attack | 1,755 |
| telnet | attack | 1,436 |
| finger | attack | 1,222 |
| private | normal | 982 |
| ftp | normal | 918 |

### Job 4 — Connection Flag Anomaly Detection

| Flag | Type | Count | Meaning |
|------|------|-------|---------|
| SF | normal | 63,393 | Normal established connection |
| S0 | attack | 34,497 | SYN sent, no response — DoS indicator |
| SF | attack | 11,552 | Completed but malicious |
| REJ | attack | 8,540 | Connection rejected — scan indicator |
| REJ | normal | 2,693 | Connection rejected — scan indicator |
| RSTR | attack | 2,275 | RST sent during attack — abnormal reset |
| RSTO | attack | 1,343 | RST received — DoS / connection abort |
| S1 | normal | 361 | SYN sent, FIN or ACK received — unusual but normal |
| S0 | normal | 354 | SYN sent, no response — rare normal |
| SH | attack | 269 | SYN + FIN + ACK — stealth scan or attack |
| RSTO | normal | 219 | RST received — normal reset connection |
| RSTR | normal | 146 | RST sent during normal connection |
| S2 | normal | 119 | SYN sent, SYN+ACK received — normal handshake |
| RSTOS0 | attack | 103 | RST + SYN combination — abnormal / DoS |
| S3 | normal | 45 | SYN sent, partial handshake — normal |
| OTH | attack | 35 | Other unusual flag combinations — attacks |
| OTH | normal | 11 | Other unusual flag combinations — normal |
| S2 | attack | 8 | Partial handshake, abnormal — attack |
| S3 | attack | 4 | Partial handshake, abnormal — attack |
| S1 | attack | 4 | SYN sent, abnormal response — attack |
| SH | normal | 2 | SYN+FIN+ACK — very rare normal |

---

## Key Insights

- **DoS attacks dominate** — 36.5% of all traffic is Denial of Service
- **TCP is most exploited** — 47.8% of TCP connections are malicious
- **Primary services are most targeted** — “private” service had the highest number of attacks (20,871)
- **HTTP traffic is mostly normal** — 38,049 normal connections vs 2,289 attacks
- **S0 flag = guaranteed attack** — 98.9% of S0 connections are malicious

---

## References

- NSL-KDD Dataset: https://www.kaggle.com/datasets/hassan06/nslkdd
- Apache Hadoop: https://hadoop.apache.org/

---

## License

This project is submitted for academic purposes only.
