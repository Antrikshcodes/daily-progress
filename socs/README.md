# SOCS — Security Operations & Cybersecurity Lab

## Session 1: Kali Linux Lab Setup

**Date:** December 24, 2026  
**Status:** Setup completed; paused before tool installation.

### Completed
- Installed UTM on macOS (Apple Silicon).
- Set up a Kali Linux ARM64 virtual machine in UTM.
- Selected the Xfce desktop environment.
- Selected Kali's default collection of tools during installation.
- Reached and completed the Kali Linux installation.

### Lab environment
| Component | Setup |
|---|---|
| Host machine | MacBook Pro M5 (Apple Silicon) |
| Virtualization | UTM |
| Guest OS | Kali Linux ARM64 |
| Desktop environment | Xfce |
| VM memory | 4 GB (configured) |

### Next steps (not yet completed)
- Update Kali packages: `sudo apt update && sudo apt full-upgrade -y`
- Install and verify Nmap, Wireshark, curl, and Git.
- Practice Nmap against localhost only.
- Set up OWASP Juice Shop as a deliberately vulnerable local target.
- Configure an isolated lab network before target exercises.

> This log records only the setup confirmed during this session. The update, tool installation, scan, and target setup are planned—not marked as completed.

---

## Session 2: Linux Fundamentals

**Date:** December 25, 2026  
**Status:** Lesson completed; terminal practice assigned.

### Topics covered
- Linux overview and its role in cybersecurity.
- Linux filesystem hierarchy: `/`, `/home`, `/root`, `/etc`, `/bin`, `/var`, `/tmp`, and `/usr`.
- Terminal navigation: `pwd`, `ls`, `ls -la`, `cd`, `cd ~`, and `cd ..`.
- Basic file/directory operations: `mkdir`, `touch`, `cat`, `cp`, `mv`, and `rm`.
- Assigned a hands-on exercise to create `~/cyber-lab/linux-basics/my-first-note.txt`.

### Knowledge check
- Quiz score: **3/5**
- Correctly answered: `pwd`, `mkdir`, and `cd ..` behavior.
- Review needed: root filesystem (`/`) and configuration directory (`/etc`).

### Next lesson
Linux users, permissions, and root privileges (`sudo`, permissions, access control).

> The terminal exercise is assigned but not marked completed until confirmed.

---

## Session 3: Linux Users, Permissions & Root Privileges

**Date:** December 25, 2026  
**Status:** Lesson covered; quiz completed.

### Topics covered
- Linux user accounts and the root account.
- User ID (UID); root's UID is `0`.
- Elevated privileges with `sudo`.
- File permission basics: read (`4`), write (`2`), execute (`1`).
- Numeric permission notation, including `chmod 600` (owner read/write; group and others no access).
- Viewing permissions with `ls -l`.

### Knowledge check
- Quiz score: **4/5**
- Correctly answered: purpose of `sudo`, read permission value, `chmod 600` meaning, and `ls -l`.
- Review needed: root UID is `0` (not `1000`).

### Next lesson
Networking Fundamentals: IP and MAC addresses, ports, DNS, TCP vs UDP.

---

## Session 4: Networking Fundamentals

**Date:** December 26, 2026  
**Status:** Lesson covered; quiz completed.

### Topics covered
- LAN and WAN concepts.
- IPv4 addresses; private vs public IP addresses and private address ranges.
- MAC addresses and their role in local link-layer delivery.
- Ports and common services: FTP, SSH (22), DNS (53), HTTP (80), HTTPS (443), SMTP (25).
- DNS name resolution.
- TCP vs UDP and their key characteristics.

### Knowledge check
- Quiz score: **4/5**
- Review needed: HTTPS uses port **443**.

### Practical exercises assigned
- Inspect interfaces with `ip a`.
- View routes with `ip route`.
- Inspect MAC addresses with `ip link`.
- Test DNS using `nslookup example.com`.
- Test connectivity with ping to `1.1.1.1` and `example.com`.

> These terminal exercises are assigned; completion has not yet been confirmed.

---

## Session 5: Network Tools & Nmap Basics

**Date:** December 26, 2026  
**Status:** Lesson covered; hands-on practice and quiz pending.

### Topics covered
- `ping` for connectivity checks and ICMP.
- `traceroute` for observing network hops.
- `ss` / `netstat` for inspecting sockets and listening services.
- Nmap basics: localhost scans, specifying ports with `-p`, service/version detection with `-sV`, and OS detection with `-O`.
- Nmap port states: open, closed, filtered, and open|filtered.
- Reminder to scan only systems owned by the learner or explicitly authorized for testing.

### Practical exercises assigned
- Test connectivity using `ping -c 4 1.1.1.1`.
- Inspect listening sockets using `ss -tuln`.
- Check Nmap installation with `nmap --version`.
- Scan localhost using `nmap 127.0.0.1`.
- Scan selected localhost ports using `nmap -p 22,80,443 127.0.0.1`.

> Commands are recorded as assigned, not confirmed executed. The Session 5 quiz is still pending.

### Next lesson
Wireshark & Packet Analysis.
