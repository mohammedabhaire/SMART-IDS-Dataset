# The network and the scenarios

## Network

One Open vSwitch switch in Mininet 2.3.0, network 10.0.0.0/24. Every link has 100 Mbit/s and a delay of 5 ms.

| Host | Address | Role |
|---|---|---|
| h1, h2, h6 | 10.0.0.11, .12, .13 | benign clients |
| h3 | 10.0.0.21 | attacker, source of every attack |
| h4, h5 | 10.0.0.22, .23 | further attackers, only in the DDoS |
| hsrv | 10.0.0.50 | server: HTTP 80, FTP 21, SSH 22 |
| hdns | 10.0.0.53 | DNS server, used on the benign day |

The traffic was recorded with tcpdump at the network interface of `hsrv` (and of `hdns` for the benign day), and turned into flows with CICFlowMeter.

## Scenarios

Each scenario was recorded five times. Every run has its own seed, and its own strength of the attack or pace of the clients. The values of runs 4 and 5 lie inside the range
of runs 1 to 3. The numbers below are the base values.

| Scenario | Class | How it was made |
|---|---|---|
| D1-BENIGN | BENIGN | h1, h2 and h6 use HTTP, FTP, SSH, DNS and ping for 10 minutes, each at its own pace |
| D2-FTP | FTP-Patator | 1,000 FTP logins, all with a wrong password but the last one |
| D2-SSH | SSH-Patator | the same with SSH |
| D3-HULK | DoS Hulk | HTTP flood, 20 threads, 15 s, a new address in every request |
| D3-GOLDENEYE | DoS GoldenEye | HTTP flood, 20 threads, 15 s, long random queries and no-cache headers |
| D3-DDOS | DDoS | HTTP flood from h3, h4 and h5 together, 15 s, many requests per connection |
| D3-SLOWLORIS | DoS Slowloris | 400 connections with a request that never ends, 20 s |
| D3-SLOWHTTP | DoS Slowhttptest | 400 connections that send the body of a POST a few bytes at a time, 20 s |
| D4-BRUTE | Web Attack Brute Force | 600 login attempts on a web form |
| D4-XSS | Web Attack XSS | 600 requests with script code in a search field |
| D4-SQLI | Web Attack Sql Injection | 600 requests with SQL in a parameter |
| D5-SYN, FIN, NULL, XMAS, ACK | PortScan | Nmap scans `-sS`, `-sF`, `-sN`, `-sX`, `-sA` of ports 1 to 1024 |
| D5-UDP | PortScan | Nmap scan `-sU` of ports 1 to 200 |

In the brute-force, DoS, DDoS and web scenarios h1 uses the web server normally at the same time. So these recordings hold a few benign flows too.
The letters D1 to D5 group the scenarios like the days of CICIDS2017.

## Labels

The generator of an attack writes down its source, target, protocol, start and end (`data/attack_windows.csv`). A flow gets the label of the attack when its addresses, protocol and
time fit. A flow between attacker and server outside that time would be "uncertain" and would never be called benign; there was none.
90 rows are not real connections: CICFlowMeter makes them from ARP packets. They are only in `audit.csv`.
