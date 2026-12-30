# Smart-IDS Dataset

A labelled network-flow dataset for intrusion detection, recorded in a Mininet network. **253,947 flows, 12 classes, 85 recordings, split by recording.**

It was built for the graduation project *Smart Intrusion Detection based on Machine Learning and open-source IDS*, University of Benghazi,
Faculty of Information Technology. The class names follow CICIDS2017, but **no CICIDS2017 data is in it**: all traffic was generated and recorded for this project.

| | |
|---|---|
| Version | 1.0, frozen on 30 November 2026 |
| Recorded | 28 and 29 November 2026 |
| Flows | 253,947: 181,302 attack (71.4%) and 72,645 benign (28.6%) |
| Classes | benign and 11 attack classes of 5 families |
| Features | 77 columns of CICFlowMeter; 68 of them are used by the baseline |
| Recordings | 17 scenarios, 5 runs each |
| Labels | from the traffic generators: they wrote down who attacked whom and when |

## Files

| File | Content |
|---|---|
| `data/train.csv.gz` | 152,632 flows, runs 1 to 3 |
| `data/val.csv.gz` | 46,053 flows, run 4 |
| `data/test.csv.gz` | 55,262 flows, run 5 |
| `data/audit.csv.gz` | who, when and in which recording, for every flow: addresses, ports, times. **Not for training** |
| `data/attack_windows.csv` | the ground truth: start, end, source and target of every attack |
| `metadata/feature_contract.json` | the 68 features of the baseline, in order |
| `metadata/dataset_manifest.json` | the 85 recordings with their hashes and class counts |
| `docs/COLUMNS.md` | every column of every file |
| `docs/SCENARIOS.md` | the network, and how each scenario was generated |
| `verify.py` | checks the files, the rows and the classes. Needs Python only |

## Use

```python
import json
import numpy as np
import pandas as pd

train = pd.read_csv("data/train.csv.gz")
features = json.load(open("metadata/feature_contract.json"))["features"]

X = train[features].replace([np.inf, -np.inf], np.nan)    # 5 flows of zero duration have an infinite rate
y_binary = train["BinaryLabel"]                           # BENIGN or ATTACK
y_class = train["Label"]                                  # one of 12 classes
```

```bash
python3 verify.py        # VERDICT: DATASET OK
```

**Three rules for a fair result**

1. Keep the split. It is made by recording, so the test data comes from recordings that the model has never seen. A random split would mix flows of one attack into training and test.
2. Do not train on `audit.csv`. Addresses, ports and times give the answer away. For the same reason the destination port is not a feature.
3. Choose everything on the validation data, and use the test data once.

## Classes

| Class | Family | Train | Validation | Test | Total |
|---|---|---:|---:|---:|---:|
| BENIGN | Benign | 43,772 | 13,215 | 15,658 | 72,645 |
| DoS Hulk | DoS | 34,711 | 10,091 | 12,732 | 57,534 |
| DoS GoldenEye | DoS | 33,756 | 10,202 | 12,649 | 56,607 |
| PortScan | Reconnaissance | 15,383 | 5,127 | 5,127 | 25,637 |
| DDoS | DoS | 6,919 | 1,984 | 2,658 | 11,561 |
| FTP-Patator | Brute force | 5,875 | 1,694 | 2,229 | 9,798 |
| SSH-Patator | Brute force | 3,000 | 850 | 1,150 | 5,000 |
| DoS Slowloris | DoS | 1,880 | 680 | 527 | 3,087 |
| DoS Slowhttptest | DoS | 1,936 | 680 | 462 | 3,078 |
| Web Attack Brute Force | Web attack | 1,800 | 510 | 690 | 3,000 |
| Web Attack Sql Injection | Web attack | 1,800 | 510 | 690 | 3,000 |
| Web Attack XSS | Web attack | 1,800 | 510 | 690 | 3,000 |
| **Total** | | **152,632** | **46,053** | **55,262** | **253,947** |

## Baseline

XGBoost 3.4.1 with the 68 features: a first model decides attack or benign, a second one names the attack. Measured on the test data.

| Attack or benign | Value |
|---|---:|
| Attack recall | 0.965 |
| Benign false-positive rate | 0.030 |
| Precision | 0.988 |
| F1 | 0.976 |
| **All 12 classes, both models together** | |
| Accuracy | 0.942 |
| Macro F1 | 0.933 |

## What you should know before you use it

- **Fragments of closed connections.** CICFlowMeter cuts the last 2 to 4 packets of many connections into a flow of their own, without a SYN. Such a fragment
  can look exactly the same for benign and for attack traffic. They are in the dataset with their real label, because live traffic has them too. They set a limit:
  about 3.0% of all rows (2.4% for attack or benign) can not be classified correctly by any model. Complete connections have no such conflict.
- **The classes are not balanced.** The largest attack class is 19 times the smallest.
- **Some test rows equal a training row:** 27.4%. Nearly all are those fragments; for complete connections it is 1.7% of the test data.
- **9 of the 77 columns are constant** in the training data. The baseline leaves them out.
- **5 benign flows have an infinite value** in `Flow Bytes/s` and `Flow Packets/s`, because their duration is zero.

## Limitations

- One simulated network with one switch, scripted benign clients and five protocols (HTTP, FTP, SSH, DNS, ICMP). Good results here do not show how a model
  behaves in a real company network.
- The attacks come from controlled generators in the style of the named tools (Hulk, GoldenEye, Patator ...), not from the original tools. The port scans are real Nmap scans.
- Heartbleed, botnet and infiltration traffic are not included.

## Licence and citation

The data is available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): use it freely, also in your own work, and name the source. `CITATION.cff` has the reference;
on GitHub use "Cite this repository".

> Mohammed Aiad Mousa Ali and Moad Ismael Ibrahim Aljaly. *Smart-IDS Dataset*, version 1.0. University of Benghazi, 2026.

The attack traffic was recorded in a closed, simulated network. The dataset holds no traffic of real people and no attack tools.
