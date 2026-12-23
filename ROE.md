# Rules of Engagement (RoE) – Student Isolated Lab

**Exercise:** SentryCare hospital network security assessment simulation  
**Course:** ITA14 – Ethical Hacking | Assignment 1 – CO1  
**Student / tester:** Kavinaya A (Register No. 1911260289)  
**Point of contact:** [Your name / lab supervisor]  
**Authorization date:** [DD-MM-YYYY]

## 1. Purpose
Identify and document security weaknesses in a self-built lab replica. This is an identification-only exercise; exploitation and remediation testing are not permitted.

## 2. Authorized scope
- Hypervisor: [VirtualBox / VMware]
- Lab subnet: [exact private IPv4 CIDR]
- Approved target IPs: [list each VM and IP]
- Assessment VM: [Kali VM IP]
- In-scope systems: student-owned Linux and Windows evaluation VMs, intentionally vulnerable web-app VM, and student-owned DNS/file-share VM.

**No other address or system is in scope.** Do not use a hospital, campus, public, or third-party network.

## 3. Time window
Start: [date and time]  
End: [date and time]  
Timezone: [timezone]

## 4. Permitted activities
- Host discovery within the exact approved private lab range.
- Basic service/version inventory using conservative scan settings.
- Manual configuration review and checklist-based assessment.
- Approved vulnerability scanning against the lab targets.
- Saving raw output and preparing a prioritized report.

## 5. Prohibited activities
- Exploitation or proof-of-compromise attempts.
- Denial-of-service or stress testing.
- Password guessing, credential attacks, or social engineering.
- Persistence, privilege escalation, or lateral movement.
- Data exfiltration or access to real patient/personal data.
- Changing target configurations or attempting remediation tests.
- Scanning outside the approved scope.

## 6. Safety controls and stop conditions
Use snapshots where possible. Stop immediately if an unexpected host appears, a VM becomes unstable, the scan reaches an out-of-scope address, or any real/third-party system may be affected. Preserve logs and report the issue to the point of contact.

## 7. Legal and policy context
The assignment refers to the Information Technology Act, 2000 (Sections 43, 66 and 66B–66F), CERT-In reporting guidelines, and the hospital's internal data-protection policy. This template is not legal advice and does not authorize testing real systems. Written permission from the relevant system owner is required for any real-world assessment.

## 8. Approval
Tester signature: ____________________  Date: __________  
Supervisor / owner approval (if applicable): ____________________  Date: __________
