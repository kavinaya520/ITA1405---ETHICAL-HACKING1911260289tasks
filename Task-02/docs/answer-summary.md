# Task 2 – Passive, Semi-Passive and Active Reconnaissance

**Name:** Kavinaya A  
**Register Number:** 1911260289  
**Course:** ITA14 – Ethical Hacking

## 1. Introduction

Reconnaissance is the information-gathering stage of an ethical-hacking assessment. This answer compares passive OSINT, semi-passive reconnaissance and active footprinting. All practical work must remain inside a self-built, isolated lab and follow written Rules of Engagement (RoE).

## 2. Scope and safety

Use only student-owned virtual machines on an isolated host-only network, such as a Linux VM, Windows evaluation VM, local demo web application and DNS/file-service VM. Record the lab IP range, testing window, permitted activity and point of contact in the RoE. Do not test SentryCare Hospital, another hospital, public IP ranges or third-party systems.

## 3. A. Passive OSINT

Passive OSINT gathers information from existing public sources without sending packets to the target. Examples include WHOIS records, public DNS information, search-engine results and publicly indexed Shodan/Censys information. It is generally least detectable, but records may be stale or incomplete. Record each source and date. Do not collect personal information for this exercise.

## 4. B. Semi-passive reconnaissance

Semi-passive reconnaissance combines public-source research with limited, ordinary-looking interaction. The assignment gives a single normal page load alongside public breach-database and certificate-transparency lookups as examples. Use only a locally hosted demo page owned by the student. Do not search for, download or expose real people's breach records. Certificate data is metadata, not proof of vulnerability.

## 5. C. Active footprinting

Active footprinting directly contacts an in-scope system. The assignment names ping sweeps, DNS zone-transfer attempts and service-banner requests as examples. Such activity is more likely to appear in firewall, IDS or server logs. Because direct probing can affect systems or escape scope if misconfigured, this answer does not include executable probing commands. Use only instructor-approved evidence from the isolated lab; never target a live hospital.

## 6. Comparison

Passive OSINT has very low direct detectability and is usually quick, but may be incomplete or outdated. Semi-passive activity can look like normal browsing but may appear in access logs and provides limited validation. Active footprinting can reveal more direct, current technical information, but is more visible and has the greatest operational and legal risk if scope is wrong. Begin with passive sources and use the least intrusive method that answers the question.

## 7. Information revealed

Typical capabilities are summarized in the table. Results are not guaranteed and depend on public records and lab configuration. Employee names/emails are deliberately not collected.

## 8. Reconnaissance phases

Reconnaissance is broad information gathering. Footprinting narrows this into a profile of the target, such as domain and technology clues. Scanning identifies reachable in-scope hosts, ports or services. Enumeration gathers further details from an identified service. These phases may overlap, so document what was learned at each stage.

## 9. Detectability, accuracy, speed and legal risk

Passive OSINT is usually least visible to the target, but public data may be old. Semi-passive checks can confirm limited behaviour on a student-owned demo service and may create web logs. Active footprinting can provide direct observations but is more detectable and carries higher risk. Direct observations still do not automatically prove a vulnerability.

## 10. Legal and ethical justification

The assignment names the Indian IT Act 2000 (Sections 43, 66 and 66B–66F), CERT-In reporting guidance and the hospital's internal data-protection policy. Written authorization must identify the owner, exact lab IP range, time window, permitted methods and point of contact. Section 43 addresses specified unauthorized acts involving computer resources; Section 66 concerns acts described in Section 43 when done dishonestly or fraudulently. Verify exact statutory wording with the official Act and instructor. This is an academic summary, not legal advice. This assignment does not authorize testing the real hospital.

## 11. Findings and evidence

No live reconnaissance was executed while preparing this answer. Therefore, no actual IP addresses, subdomains, employee details, open ports or software versions are claimed. The repository contains templates to record actual instructor-approved lab observations. Label classroom examples as illustrative, not measured results.

## 12. Conclusion

A responsible assessment starts with passive public information, uses limited interaction only with a student-owned demo service, and reserves active footprinting for explicitly approved lab systems. The real hospital network must remain untouched. A completed RoE, evidence log and clear separation of observed and illustrative findings make the report safer and more reliable.

## Reconnaissance comparison

| Factor | Passive OSINT | Semi-passive | Active footprinting |
|---|---|---|---|
| Detectability | Usually very low | May appear as normal web access | Higher; direct probes may be logged |
| Information | Broad public data, sometimes stale | Limited validation | More direct technical observations |
| Speed | Usually quick | Usually quick | Depends on scope and response |
| Accuracy | Depends on source freshness | Confirms limited behaviour | Direct observations, not proof of vulnerability |
| Risk | Lowest of the three, but privacy/terms still matter | Moderate | Highest if scope is wrong |

## Legal framework
The assignment names the Indian IT Act 2000 (Sections 43, 66 and 66B–66F), CERT-In guidance and internal data-protection policy. Written authorization must specify owner, lab IP range, time window, permitted methods and contact. Section 43 addresses specified unauthorized acts involving computer resources; Section 66 concerns acts described in Section 43 when done dishonestly or fraudulently. Verify exact statutory wording with the official Act and instructor.

## Evidence status
No live reconnaissance was executed while preparing this answer. Do not invent IPs, ports, versions or tool output. Complete the evidence templates only with real observations from the isolated lab.
