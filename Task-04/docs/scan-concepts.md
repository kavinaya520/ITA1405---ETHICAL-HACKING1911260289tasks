# Nmap Scan Concepts – Task 04

## TCP Connect (-sT)
Completes the TCP three-way handshake. It is straightforward but creates a completed connection that can be visible to services and monitoring.

## SYN scan (-sS)
Begins a TCP handshake but does not complete a normal connection. It is often called half-open. It is not invisible: IDS/firewalls can log SYN probes. Elevated privileges are commonly required.

## UDP scan (-sU)
Uses UDP probes and infers port state from service replies or ICMP errors. Silence is ambiguous and may mean filtering, packet loss, or an open service that does not reply.

## Timing comparison
The assignment asks for T2, T3, and T4 comparisons. T2 is slower/cautious, T3 is the default balance, and T4 is more aggressive. Measure actual duration and accuracy in the same authorized lab conditions; do not invent results.
