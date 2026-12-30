# Columns

Written from the files themselves by the script that built this repository.

## `train.csv.gz`, `val.csv.gz`, `test.csv.gz`

81 columns: 77 features of CICFlowMeter, and:

| Column | Meaning |
|---|---|
| `row_id` | number of the flow; the same in `audit.csv.gz` |
| `Label` | one of the 12 classes |
| `BinaryLabel` | BENIGN or ATTACK |
| `Split` | train, val or test |

Fwd is the direction of the first packet of a flow, Bwd the other one. IAT is the time between two packets. Times are microseconds, lengths are bytes.

| Feature | Group | Used by the baseline |
|---|---|---|
| `Protocol` | protocol | yes |
| `Flow Duration` | duration | yes |
| `Total Fwd Packet` | packet counts | yes |
| `Total Bwd packets` | packet counts | yes |
| `Total Length of Fwd Packet` | packet sizes | yes |
| `Total Length of Bwd Packet` | packet sizes | yes |
| `Fwd Packet Length Max` | packet sizes | yes |
| `Fwd Packet Length Min` | packet sizes | yes |
| `Fwd Packet Length Mean` | packet sizes | yes |
| `Fwd Packet Length Std` | packet sizes | yes |
| `Bwd Packet Length Max` | packet sizes | yes |
| `Bwd Packet Length Min` | packet sizes | yes |
| `Bwd Packet Length Mean` | packet sizes | yes |
| `Bwd Packet Length Std` | packet sizes | yes |
| `Flow Bytes/s` | rates | yes |
| `Flow Packets/s` | rates | yes |
| `Flow IAT Mean` | time between packets | yes |
| `Flow IAT Std` | time between packets | yes |
| `Flow IAT Max` | time between packets | yes |
| `Flow IAT Min` | time between packets | yes |
| `Fwd IAT Total` | time between packets | yes |
| `Fwd IAT Mean` | time between packets | yes |
| `Fwd IAT Std` | time between packets | yes |
| `Fwd IAT Max` | time between packets | yes |
| `Fwd IAT Min` | time between packets | yes |
| `Bwd IAT Total` | time between packets | yes |
| `Bwd IAT Mean` | time between packets | yes |
| `Bwd IAT Std` | time between packets | yes |
| `Bwd IAT Max` | time between packets | yes |
| `Bwd IAT Min` | time between packets | yes |
| `Fwd PSH Flags` | TCP flags | yes |
| `Bwd PSH Flags` | TCP flags | no: constant in the training data |
| `Fwd URG Flags` | TCP flags | yes |
| `Bwd URG Flags` | TCP flags | no: constant in the training data |
| `Fwd Header Length` | headers | yes |
| `Bwd Header Length` | headers | yes |
| `Fwd Packets/s` | rates | yes |
| `Bwd Packets/s` | rates | yes |
| `Packet Length Min` | packet sizes | yes |
| `Packet Length Max` | packet sizes | yes |
| `Packet Length Mean` | packet sizes | yes |
| `Packet Length Std` | packet sizes | yes |
| `Packet Length Variance` | packet sizes | yes |
| `FIN Flag Count` | TCP flags | yes |
| `SYN Flag Count` | TCP flags | yes |
| `RST Flag Count` | TCP flags | yes |
| `PSH Flag Count` | TCP flags | yes |
| `ACK Flag Count` | TCP flags | yes |
| `URG Flag Count` | TCP flags | yes |
| `CWR Flag Count` | TCP flags | no: constant in the training data |
| `ECE Flag Count` | TCP flags | no: constant in the training data |
| `Down/Up Ratio` | rates | yes |
| `Average Packet Size` | packet sizes | yes |
| `Fwd Segment Size Avg` | TCP window and segments | yes |
| `Bwd Segment Size Avg` | TCP window and segments | yes |
| `Fwd Bytes/Bulk Avg` | bulk transfer | no: constant in the training data |
| `Fwd Packet/Bulk Avg` | bulk transfer | no: constant in the training data |
| `Fwd Bulk Rate Avg` | bulk transfer | no: constant in the training data |
| `Bwd Bytes/Bulk Avg` | bulk transfer | yes |
| `Bwd Packet/Bulk Avg` | bulk transfer | yes |
| `Bwd Bulk Rate Avg` | bulk transfer | yes |
| `Subflow Fwd Packets` | subflows | yes |
| `Subflow Fwd Bytes` | subflows | yes |
| `Subflow Bwd Packets` | subflows | yes |
| `Subflow Bwd Bytes` | subflows | yes |
| `FWD Init Win Bytes` | TCP window and segments | yes |
| `Bwd Init Win Bytes` | TCP window and segments | yes |
| `Fwd Act Data Pkts` | packet counts | yes |
| `Fwd Seg Size Min` | TCP window and segments | yes |
| `Active Mean` | active and idle times | yes |
| `Active Std` | active and idle times | no: constant in the training data |
| `Active Max` | active and idle times | yes |
| `Active Min` | active and idle times | yes |
| `Idle Mean` | active and idle times | yes |
| `Idle Std` | active and idle times | no: constant in the training data |
| `Idle Max` | active and idle times | yes |
| `Idle Min` | active and idle times | yes |

## `audit.csv.gz`

One row per flow, and also the 90 rows that are not real connections.

| Column | Meaning | Value in the first row |
|---|---|---|
| `row_id` | number of the flow; the same in train, val and test | 0 |
| `scenario_id` | scenario, see `SCENARIOS.md` | D1-BENIGN |
| `run_id` | recording of that scenario, run1 to run5 | run1 |
| `day_id` | group of scenarios, D1 to D5 | D1 |
| `src_ip` | address that sent the first packet | 10.0.0.12 |
| `src_port` | its port | 49492 |
| `dst_ip` | the other address | 10.0.0.50 |
| `dst_port` | its port | 80 |
| `protocol` | IP protocol: 6 TCP, 17 UDP, 1 ICMP | 6 |
| `timestamp` | start of the flow, in whole seconds; local time (UTC+2) | 29/11/2026 09:39:18 PM |
| `window_id` | number of the attack in its recording; benign flows have none | (empty) |
| `label` | one of the 12 classes, or EXCLUDED_ARTIFACT | BENIGN |
| `binary` | benign or attack | BENIGN |
| `split` | train, val or test | train |
| `included` | whether the flow is in train, val or test | True |

## `attack_windows.csv`

One row per attack. Times are UTC. `duration_s` is in seconds.

| Column | Value in the first row |
|---|---|
| `scenario` | D2-FTP |
| `run` | run1 |
| `split` | train |
| `label` | FTP-Patator |
| `attack_type` | FTP Brute Force |
| `source_hosts` | h3 |
| `source_ips` | 10.0.0.21 |
| `dst_host` | hsrv |
| `dst_ip` | 10.0.0.50 |
| `protocol` | tcp |
| `dst_ports` | 21 |
| `start_utc` | 2026-11-28T21:58:52.950937+00:00 |
| `end_utc` | 2026-11-28T22:00:09.422104+00:00 |
| `duration_s` | 76.471168 |
