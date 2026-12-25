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
