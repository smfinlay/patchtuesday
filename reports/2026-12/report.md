# Patch Tuesday RCE report — December 2026

**Release:** 2026-12-08 · **MSRC document last updated:** 2026-12-22 08:00 · **Generated:** 2026-12-22 23:55 UTC

**Filter:** AV:N, PR:N, UI:N · Impact = Remote Code Execution · CVSS base ≥ 8.0

## Summary

| CVEs in release | Matches | Exploited (MSRC) | In CISA KEV | Publicly disclosed | Critical | Near misses |
|---|---|---|---|---|---|---|
| 3847 | **50** | 2 | 2 | 1 | 30 | 437 |

## Exploited in the wild

- [CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748) — .NET Framework Remote Code Execution Vulnerability (CVSS 9.8; flagged by MSRC and CISA KEV, KEV due 2026-12-12)
- [CVE-2026-105519](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519) — Microsoft Internet Information Services Remote Code Execution Vulnerability (CVSS 8.1; flagged by MSRC and CISA KEV, KEV due 2026-12-13)

## Matches

| CVE | Title | CVSS | Severity | Exploited | KEV | EPSS | MSRC exploitability | Affected | KBs |
|---|---|---|---|---|---|---|---|---|---|
| [CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748) | .NET Framework Remote Code Execution Vulnerability | 9.8 | Critical | **YES** | **YES** | 99.8% (pctl 100.0) | Exploitation More Likely | .NET Framework (20 products) | 5134786, 5137282, 5137284 … |
| [CVE-2026-105519](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-105519) | Microsoft Internet Information Services Remote Code Execution Vulnerability | 8.1 | Critical | **YES** | **YES** | 99.2% (pctl 99.9) | Exploitation Detected | Microsoft Internet Information Services (31 products) | 5143578, 5143579, 5143580 … |
| [CVE-2026-133300](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133300) | Azure Center for SAP Solutions Remote Code Execution Vulnerability | 10.0 | Critical | No | No | 4.5% (pctl 92.0) | N/A | Azure Center for SAP Solutions | — |
| [CVE-2026-130196](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130196) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 10.6% (pctl 96.0) | Exploitation More Likely | Microsoft SharePoint Server Subscription Edition | 5002953 |
| [CVE-2026-135353](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135353) | Windows OLE Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 5.6% (pctl 93.3) | Exploitation More Likely | Windows OLE (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-118158](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118158) | Microsoft Exchange Server Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 5.5% (pctl 93.2) | Exploitation Less Likely | Microsoft Exchange Server Subscription Edition CU1; Microsoft Exchange Server Subscription Edition RTM | 5133455, 5133456 |
| [CVE-2026-132575](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132575) | Microsoft Exchange Server Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 5.5% (pctl 93.2) | Exploitation Less Likely | Microsoft Exchange Server Subscription Edition CU1; Microsoft Exchange Server Subscription Edition RTM | 5133455, 5133456 |
| [CVE-2026-136562](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-136562) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 5.2% (pctl 92.9) | Exploitation More Likely | Microsoft SharePoint Server Subscription Edition | 5002953 |
| [CVE-2026-128173](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128173) | Microsoft Exchange Online Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 4.7% (pctl 92.3) | Exploitation Less Likely | Microsoft Exchange Online | — |
| [CVE-2026-141666](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141666) | Windows Imaging Component Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 2.8% (pctl 87.0) | Exploitation Less Likely | Microsoft Office for Android | — |
| [CVE-2026-136561](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-136561) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 2.7% (pctl 86.9) | Exploitation More Likely | Microsoft SharePoint Online | — |
| [CVE-2026-135352](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135352) | Microsoft QUIC Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 2.7% (pctl 86.9) | Exploitation Less Likely | Microsoft QUIC (17 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-135332](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135332) | Microsoft Defender Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 1.9% (pctl 80.4) | Exploitation Less Likely | Windows Defender | — |
| [CVE-2026-145700](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145700) | Microsoft Intune Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 1.6% (pctl 77.0) | Exploitation Less Likely | Microsoft Tunnel VPN Gateway | — |
| [CVE-2026-125570](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125570) | Microsoft OpenSSH for Windows Remote Code Execution Vulnerability | 9.8 | Important | No | No | 1.0% (pctl 64.5) | Exploitation Less Likely | OpenSSH for Windows (22 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-131664](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-131664) | Microsoft Exchange Online Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 1.0% (pctl 64.5) | Exploitation Less Likely | Microsoft Exchange Online | — |
| [CVE-2026-132566](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132566) | Windows Kerberos Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 1.0% (pctl 64.5) | Exploitation Less Likely | Windows Kerberos (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-130095](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130095) | Microsoft Office Visio Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 1.0% (pctl 63.9) | Exploitation Less Likely | Microsoft Office Visio (6 products) | — |
| [CVE-2026-130098](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130098) | Microsoft Office Visio Remote Code Execution Vulnerability | 9.8 | Critical | No | No | 1.0% (pctl 63.9) | Exploitation Less Likely | Microsoft Office Visio (6 products) | — |
| [CVE-2026-132569](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132569) | Microsoft Exchange Server Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 2.7% (pctl 87.0) | Exploitation More Likely | Microsoft Exchange Server Subscription Edition CU1; Microsoft Exchange Server Subscription Edition RTM | 5133455, 5133456 |
| [CVE-2026-132572](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132572) | Microsoft Exchange Server Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 1.6% (pctl 77.7) | Exploitation Less Likely | Microsoft Exchange Server Subscription Edition CU1; Microsoft Exchange Server Subscription Edition RTM | 5133455, 5133456 |
| [CVE-2026-139922](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139922) | Microsoft QUIC Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 1.4% (pctl 73.9) | Exploitation Less Likely | Microsoft QUIC (17 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-125554](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125554) | NetBIOS Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.9% (pctl 60.7) | Exploitation Less Likely | Windows NetBIOS (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-129213](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129213) | Microsoft Office Visio Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.9% (pctl 60.2) | Exploitation Less Likely | Microsoft Office Visio (6 products) | — |
| [CVE-2026-133293](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133293) | .NET Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.8% (pctl 59.1) | Exploitation Less Likely | .NET (5 products) | 5137382, 5137383 |
| [CVE-2026-128304](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128304) | Windows Fax and Scan Service Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.8% (pctl 58.5) | Exploitation Unlikely | Windows Fax and Scan Service (20 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-124137](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124137) | Windows Deployment Services Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.8% (pctl 58.0) | Exploitation Less Likely | Windows Deployment Services (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-124096](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124096) | Microsoft Windows Search Component Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.8% (pctl 57.5) | Exploitation Less Likely | Microsoft SharePoint Server Subscription Edition | 5002953 |
| [CVE-2026-122199](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122199) | Windows Routing and Remote Access Service (RRAS) Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.7% (pctl 55.8) | Exploitation Less Likely | Windows Routing and Remote Access Service (RRAS) (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-125548](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125548) | Windows Point of Service Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.8) | Exploitation Less Likely | Windows Point of Service (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-125602](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125602) | Windows Routing and Remote Access Service (RRAS) Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.7% (pctl 55.8) | Exploitation Less Likely | Windows Routing and Remote Access Service (RRAS) (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-128008](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128008) | Windows Internet Information Services Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.8) | Exploitation Less Likely | Windows Internet Information Services (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-128142](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128142) | Windows Internet Information Services Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.8) | Exploitation Less Likely | Windows Internet Information Services (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-129192](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129192) | Line Printer Daemon Service (LPD) Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.7% (pctl 55.8) | Exploitation Less Likely | Line Printer Daemon Service (LPD) (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-137207](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-137207) | Windows Distributed Transaction Coordinator Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.8) | Exploitation Less Likely | Windows Distributed Transaction Coordinator (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-122941](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122941) | Windows DNS Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.6) | Exploitation Less Likely | Windows DNS (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-122206](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122206) | Windows DNS Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows DNS (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-122207](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122207) | Windows DNS Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows Server 2025; Windows Server 2025 (Server Core installation) | 5134633, 5134635 |
| [CVE-2026-122277](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122277) | Windows Hyper-V Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows Hyper-V (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-122781](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122781) | Windows DHCP Server Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows DHCP Server (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-122879](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122879) | Windows DNS Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows DNS (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-122917](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122917) | Windows DHCP Server Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows DHCP Server (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-122975](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122975) | Windows DNS Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows Server 2025; Windows Server 2025 (Server Core installation) | 5134633, 5134635 |
| [CVE-2026-128170](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128170) | Windows Internet Information Services Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 55.2) | Exploitation Less Likely | Windows Internet Information Services (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-130273](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130273) | Microsoft Office Outlook Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.7% (pctl 54.7) | Exploitation Less Likely | Microsoft Office Outlook (6 products) | — |
| [CVE-2026-144362](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-144362) | Visual Studio Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.7% (pctl 53.7) | Exploitation Less Likely | Microsoft Visual Studio 2022 version 17.14; Microsoft Visual Studio 2026 version 18.11; Microsoft Visual Studio 2026 version 18.12 | — |
| [CVE-2026-70061](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-70061) | Windows iSCSI Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.6% (pctl 48.8) | Exploitation Less Likely | Windows iSCSI (26 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-128005](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128005) | Windows Network File System Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.6% (pctl 47.8) | Exploitation Less Likely | Windows Network File System (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-142747](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142747) | Windows DNS Remote Code Execution Vulnerability | 8.1 | Critical | No | No | 0.5% (pctl 47.4) | Exploitation Less Likely | Windows DNS (8 products) | 5133464, 5134633, 5134635 … |
| [CVE-2026-70002](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-70002) | Remote Desktop Services Remote Code Execution Vulnerability | 8.1 | Important | No | No | 0.3% (pctl 26.4) | Exploitation Unlikely | Windows Remote Desktop Services (22 products) | 5133464, 5134633, 5134635 … |

## Near misses

CVEs that fail exactly one condition.

| CVE | Title | CVSS | Severity | Exploited | KEV | Missed condition |
|---|---|---|---|---|---|---|
| [CVE-2026-139934](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139934) | Azure API Management Elevation of Privilege Vulnerability | 9.8 | Critical | **YES** | **YES** | Impact: Elevation of Privilege |
| [CVE-2026-45493](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-45493) | Microsoft Identity manager (MIM) Remote Code Execution Vulnerability | 9.9 | Important | No | No | PR:L |
| [CVE-2026-143129](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143129) | net/sched: act_ife: require a full Ethernet header on egress | 9.9 | Critical | No | No | Impact: none listed |
| [CVE-2026-137827](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-137827) | Apache HTTP Server: mod_http2 RCE via host name lookups | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-120506](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-120506) | Out-of-bounds write vulnerability in orjson's compact serializer | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-132092](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-132092) | Potential SQL injection in range and in lookups | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-125148](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125148) | Microsoft Purview Elevation of Privilege Vulnerability | 9.8 | Critical | No | No | Impact: Elevation of Privilege |
| [CVE-2026-147383](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147383) | Wasmtime: cranelift spillslot offsets wrap for very large function frames | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-130807](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130807) | Apache HTTP Server: mod_ssl UAF in connection shutdown with HTTP/2 | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143152](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143152) | tcp: do not coalesce segments after FIN | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147386](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147386) | Wasmtime: cranelift: various jump offsets could overflow at extreme ends of ranges. | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143522](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143522) | net: prevent receive header offset overflow during decapsulation | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143754](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143754) | net: bcm4908_enet: order the TX ring index accesses | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-130001](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130001) | Mustache: RCE using built-in method access | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143156](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143156) | xprtrdma: serialize unmap_sync with xprt_disconnect | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147502](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147502) | NFS-Ganesha V4.0 through V15.14 Heap Buffer Overflow via NFSACL SETACL xdr_setaclargs | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-138046](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-138046) | Apache Tomcat: Trailing slash on WebDAV PUT/DELETE/PROPPATCH bypasses exact-path and extension constraints | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-122851](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122851) | Windows DNS Elevation of Privilege Vulnerability | 9.8 | Important | No | No | Impact: Elevation of Privilege |
| [CVE-2026-136824](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-136824) | Apache Tomcat: WebSocket permessage-deflate LZ77 window de-sync | 9.8 | — | No | No | Impact: none listed |
| [CVE-2026-146045](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-146045) | nvme: reject a controller type change on reinitialization | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-116375](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-116375) | TLS 1.3 HRR can bypass SNI-based client authentication | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-135902](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135902) | Apache Tomcat: Remote*Valve invalidAuthenticationWhenDeny no longer triggers authentication | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-136989](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-136989) | Apache Tomcat: HTTP/2 stream close during async processing can lead to request/response mix-up | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143046](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143046) | smb: client: compare owner and group SIDs using their encoded lengths | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143047](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143047) | smb: client: bound invalid NTLMSSP signature diagnostic | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-136767](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-136767) | Apache Tomcat: HTTP request smuggling due to processing of bare LF | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143050](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143050) | ovl: reject different lower idmaps on the same fs | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-145679](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145679) | PgBouncer authentication bypass for replication connections with LDAP HBA rules | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-145680](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145680) | PgBouncer SCRAM authentication accepts empty password | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-94232](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-94232) | Apache Tomcat: Absolute domain name bypass of strict SNI validation | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147124](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147124) | Mitigation bypass in the DOM: Web Authentication component | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147121](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147121) | Mitigation bypass in the DOM: Web Authentication component | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-151128](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-151128) | Module::Load versions before 0.40 for Perl allow code injection through the package, module and import names passed to load_remote and autoload_remote | 9.8 | Important | No | No | Impact: none listed |
| [CVE-2026-143284](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143284) | nvmet-tcp: limit the connections accepted per work run | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147123](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147123) | Mitigation bypass in the DOM: Networking component | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147130](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147130) | Mitigation bypass in the CSS Parsing and Computation component | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147131](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147131) | Mitigation bypass in the DOM: Core & HTML component | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143068](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143068) | wifi: mac80211: drain link readers before stopping removed links | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147660](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147660) | Hickory DNS 0.26.0-beta.1 before 0.26.4 DNSSEC Validation Bypass via Cache Hash Collision | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143273](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143273) | net: 8139cp: keep Rx masked while NAPI is scheduled | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143159](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143159) | net/smc: fix link group ownership in handshake abort | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143289](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143289) | ipmr, ip6mr: queue netlink route queries out of band | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143150](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143150) | tcp: fix request_sock use-after-free during Fast Open accept() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143231](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143231) | ice: xsk: fix leaking Rx buffers in multi-buffer path | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143262](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143262) | tcp: ipv6: free ireq->ipv6_opt after an RCU grace period | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143201](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143201) | net: gro: compare skb->protocol in gro_list_prepare() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143148](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143148) | mptcp: reject DATA_ACKs against a reversed send interval | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143228](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143228) | i40e: xsk: fix multi-buffer XDP_PASS skb construction | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143230](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143230) | ice: xsk: do not free in-flight frags on XDP_TX completion | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-147665](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147665) | Hickory DNS 0.26.0-beta.1 before 0.26.4 DNSSEC Validation Bypass via DS/DNSKEY Name Mismatch | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143372](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143372) | tipc: reject attaching bearer of different media to the same occupied device | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143045](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143045) | smb: client: don't block dying tasks waiting for writeback on fsync | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143022](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143022) | dm persistent data: don't leak bufio buffer if find_leaf fails | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143024](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143024) | dm-sysfs: fix misbehavior if kobject_init_and_add fails | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143031](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143031) | dm log userspace: drop the device reference on error | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143081](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143081) | sctp: reset stored flag for each association | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143084](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143084) | sctp: abort unordered partial delivery when its message is skipped | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143107](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143107) | fs/proc: fix the write length returned by proc_sys_call_handler() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143032](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143032) | smb: client: don't write back through O_DIRECT handles | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143035](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143035) | smb: client: validate descriptor headers before query result allocation | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143070](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143070) | wifi: cfg80211: preserve mesh A-MSDU lengths when adding mesh headers | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143335](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143335) | vdpa: invalidate DMA mappings before releasing memory | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143350](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143350) | bpf: lwt: Free the skb when bpf_xmit() fails to expand the headroom | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143017](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143017) | dm zoned: do not reclaim a random zone into another random zone | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143019](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143019) | dm snapshot: fix discard writing into the next COW chunk | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143061](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143061) | wifi: mac80211: bound pending OCB station allocations | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143062](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143062) | wifi: mac80211: bound pending IBSS station allocations | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143071](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143071) | wifi: cfg80211: release rejected nontransmitted BSS reference | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143010](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143010) | dm-thin: fix data corruption if discard races with regular I/O | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143020](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143020) | dm snapshot: split discards on chunk boundaries | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143073](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143073) | wifi: mac80211_hwsim: ignore non-generic netlink releases | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143088](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143088) | hwmon: (scmi) Check channel config allocation | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143097](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143097) | tpm: flush timeout work outside buffer_mutex to avoid deadlock | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143108](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143108) | fs/adfs: bound directory entry name length in adfs_fplus_getnext() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143075](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143075) | tracing/probes: Fix BTF bitfield parsing and out-of-bounds buffer write | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143375](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143375) | ptp: drain virtual clock sysfs operations before unregistering children | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143056](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143056) | gpio: sodaville: fix use-after-free bug when registering the irqchip | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143058](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143058) | gpio: brcmstb: fix UAF after IRQ domain setup failure | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143082](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143082) | sctp: fix I-FORWARD-TSN handling of fragments on other streams | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143308](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143308) | Bluetooth: validate retained LE Create CIS command length | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143336](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143336) | vdpa_sim: serialize IOTLB updates with dataplane access | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143341](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143341) | net: stmmac: fix XDP RX buffer DMA sync length | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143342](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143342) | net: stmmac: fix VLAN tag stripping on short and non-linear RX frames | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143346](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143346) | net: stmmac: take ownership of saved RX state at poll entry | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143353](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143353) | bpf: Don't let lwt_in progs call into IPv6 when it is disabled | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143358](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143358) | bpf: Set a dst for test runs of lwt_in progs | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143361](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143361) | bpf, cgroup: Keep the skb network offset signed | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143362](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143362) | bpf: Require prog fd or capability for cgroup detach | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-146213](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-146213) | nvmet-tcp: reserve connect header digest and align PDUs | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143089](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143089) | xen/pvcalls: destroy the per-socket workqueue on release | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143204](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143204) | tcp: Do not allow buggy transitions between ehash and lhash2. | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143069](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143069) | wifi: mac80211: fix use-after-free when MLO link setup is rolled back | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143093](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143093) | x86/mm: Ensure write visibility during LDT installation | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143091](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143091) | xen/privcmd: fix double free when an irqfd is shut down twice | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143352](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143352) | bpf: Move the transport header with the moved headers | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143360](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143360) | bpf: Don't let bpf_skb_adjust_room() raise gso_size to GSO_BY_FRAGS | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143083](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143083) | sctp: avoid requeueing pending control chunks | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143351](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143351) | bpf: Check the offset in bpf_skb_generic_{push,pop}() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143319](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143319) | Bluetooth: hci_core: Initialize IRK before publication | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143327](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143327) | regulator: qcom_spmi: don't take a sleeping lock in the SAW IPI | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143331](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143331) | vhost: reject invalid IOTLB update permissions | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142961](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142961) | iio: humidity: hid-sensor-humidity: Use per-instance callbacks | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143216](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143216) | wifi: mac80211: mesh: don't linearize SKBs unnecessarily | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143376](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143376) | net: ethernet: mtk_wed: free up rings during detach | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143322](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143322) | ASoC: meson: axg-fifo: request the irq with the clock enabled | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143325](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143325) | gpio: mpc8xxx: Fix potential use-after-free of IRQ domain | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143326](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143326) | net: sparx5/lan969x: release the in-flight slot of a stale TX skb | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143345](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143345) | net: stmmac: drop split frames on AF_XDP zero-copy RX | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143354](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143354) | bpf: Require BPF_LWT_REROUTE when an lwt_in prog changes the protocol | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143357](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143357) | bpf: Don't look for the SRH again in the End.BPF helpers | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143349](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143349) | net/mlx5: macsec: free struct mlx5_fs_id after an RCU grace period | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143023](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143023) | dm persistent data: don't ignore writeback errors | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143394](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143394) | xfrm: zero-initialise km_event in the replay-notify path | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143399](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143399) | udf: validate vat20->lengthHeader and VAT inode size in udf_load_vat() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143397](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143397) | 9p: use fc->net_ns for network namespace in RDMA and socket transports | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143147](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143147) | ipv4: keep XFRM headers out of corked skb lengths | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143286](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143286) | nvmet-auth: keep the old keys if the new ones fail | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143123](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143123) | openvswitch: advance by the real header length in get_ipv6_ext_hdrs() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143145](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143145) | ipv6: fix cached route reuse for control messages | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142985](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142985) | usb: gadget: u_serial: fix NULL deref in gs_close() after failed open | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143143](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143143) | ipvs: Defer application parent freeing until after RCU readers | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142988](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142988) | usb: xhci: disable the correct slot on alloc_dev failure | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143127](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143127) | NFSv4: Prevent indefinite waits for out-of-order OPEN stateids | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143162](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143162) | net/mlx5e: SHAMPO, Disable end padding when relaxed ordering is supported | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142995](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142995) | serial: samsung: put the previous baud clock | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143000](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143000) | serial: 8250_lpss: don't divide by 0 above 6.25 Mbaud | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143130](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143130) | net/sched: act_ife: encode configured zero metadata values | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143271](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143271) | bonding: fix missing down path on speed/duplex failure after FAIL->UP | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143267](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143267) | netfilter: bridge: use DEBUG_NET_WARN_ON_ONCE in nf_ct_bridge_refrag() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143269](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143269) | tcp: initialize send sequence numbers before deferring TFO | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142989](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142989) | usb: typec: ucsi: Set ucsi->connector before enabling notifications | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143003](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143003) | misc: bcm-vk: fix DMA allocation memory leak | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143007](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143007) | comedi: ni_660x: don't poll without a DMA channel | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143118](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143118) | Bluetooth: L2CAP: Keep recvmsg from resuming a closed channel | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143176](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143176) | errseq: don't let errseq_check_and_advance() hide later errors | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143274](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143274) | Bluetooth: L2CAP: Clear request identifiers on incoming LE connections | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143264](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143264) | netfilter: nf_tables: fix memleak when rule deletion fails with hardware offload | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143164](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143164) | macsec: reject frames that decapsulate into runt Ethernet frames | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142956](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142956) | iio: trigger: Return an error when the trigger has no free irq | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142960](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142960) | iio: imu: kmx61: reject duplicate event disable | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142962](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142962) | iio: gyro: bmg160: reject duplicate event disable | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142964](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142964) | USB: serial: io_edgeport: fix potential use-after-free on disconnect | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142974](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142974) | w1: w1_therm: leave the slaves of other families alone | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142978](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142978) | w1: ds28e04: use the bus mutex to talk on the bus | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142979](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142979) | w1: ds2805: use the bus mutex to talk on the bus | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142986](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142986) | usb: gadget: f_midi: fix UAF race during IN request handling | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143134](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143134) | netfilter: xt_recent: do not call remove_proc_entry() under recent_lock | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143154](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143154) | tls: only install push_pending_record for a TX context | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143256](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143256) | net/mlx5e: IPoIB, Fix QPN lookup race | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143277](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143277) | ipv4: Call rt_add_uncached_list() if !do_cache in ip_route_input_slow(). | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142983](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142983) | usb: dwc3: gadget: Recover from End Transfer timeout | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142984](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142984) | usb: gadget: u_serial: pin ports while TTYs are installed | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143141](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143141) | gtp: free the skb after handling an echo response | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143153](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143153) | tcp: free saved_syn after an RCU grace period | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143179](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143179) | mmc: omap: synchronize clock timer before disabling fclk | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143217](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143217) | ipvlan: make outbound skb headers writable | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143241](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143241) | btrfs: zoned: don't wait for ordered extents in do_zone_finish() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143242](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143242) | btrfs: zoned: fix possible UAF in wait_eb_writebacks() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143208](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143208) | net/mlx5e: Fix ipsec core device access during profile changes | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143232](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143232) | i40e: xsk: fix xsk_buff_add_frag() error handling in Rx | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143227](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143227) | ice: xsk: free stashed Rx frame when cleaning the ring | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143243](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143243) | btrfs: zoned: only change active zone counter on successful (de)activation | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143158](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143158) | net: bridge: use one headroom snapshot for ND replies | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142992](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142992) | USB: serial: oti6858: fix the teardown order in close | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143142](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143142) | ipvs: fix protocol data lifetime during namespace teardown | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143160](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143160) | net/smc: fix lgr/lnk lifetime vs diag reader race | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143210](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143210) | net: skbuff: uncharge trimmed zerocopy frags on error | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143135](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143135) | netfilter: nf_dup: preserve guard across NFQUEUE reinjection | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143183](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143183) | KEYS: Reject descriptions larger than KEY_MAX_DESC_SIZE | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143219](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143219) | net: protect negative destination advice with RCU | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143292](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143292) | tcp: wait for TIME_WAIT teardown before freeing per-netns ehash | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142965](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142965) | USB: serial: io_edgeport: fix potential fifo corruption | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142966](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142966) | USB: serial: io_edgeport: fix potential NULL-deref at open | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142968](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142968) | USB: serial: io_edgeport: fix NULL-deref on early status | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142970](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142970) | USB: serial: sierra: validate URB length in instat callback | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142976](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142976) | w1: remove the master's files before taking its locks | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143257](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143257) | locking/osq: Fix unlink queue corruption | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143258](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143258) | net/mlx5e: TC, Fix double free of branch in failure | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142982](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142982) | usb: dwc3: gadget: Reject requests to a disabled endpoint | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143275](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143275) | firmware: cs_dsp: Fix memory leak on cs_dsp_power_up() error path | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143113](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143113) | crypto: caam - reject overlong RSA CRT parameters | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142952](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142952) | accel/ivpu: Defer recovery until probe completes | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142972](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142972) | drm/amdgpu: fix the error handling of amdgpu_vm_init_entities() | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143207](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143207) | net/mlx5e: Block E-Switch mode changes during IPsec policy creation | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143212](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143212) | net/mlx5: macsec: Don't remove fs_id when adding a rule fails | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143279](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143279) | cpufreq: Hold the policy write lock when changing boost state | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143272](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143272) | ip6mr: Serialize multicast router socket ownership | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143253](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143253) | ipv6: Check the Home Address option again before its address is used | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-142967](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142967) | USB: serial: io_edgeport: fix potential close() use-after-free | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143234](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143234) | net: skbuff: preserve fclone lifetime when freeing stolen heads | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-143296](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143296) | virtio-blk: Fix zone append sector reporting in batched completion | 9.8 | Critical | No | No | Impact: none listed |
| [CVE-2026-109470](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-109470) | Remote Desktop Client Remote Code Execution Vulnerability | 9.6 | Important | No | No | UI:R |
| [CVE-2026-146174](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-146174) | usbip: clear actual_length after a failed receive | 9.4 | Critical | No | No | Impact: none listed |
| [CVE-2026-143551](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143551) | RDMA/srpt: widen the indirect RDMA context counters | 9.4 | Critical | No | No | Impact: none listed |
| [CVE-2026-151077](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-151077) | Clone versions before 0.53 for Perl leave data held in threads::shared arrays shared with the clone, so writes to the clone change the original | 9.4 | Critical | No | No | Impact: none listed |
| [CVE-2026-122186](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122186) | Microsoft Dataverse Elevation of Privilege Vulnerability | 9.3 | Critical | No | No | Impact: Elevation of Privilege |
| [CVE-2026-145989](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145989) | smb: client: retry writeback after losing the connection, share or handle | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-139933](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139933) | Microsoft Teams SDK Spoofing Vulnerability | 9.1 | Critical | No | No | Impact: Spoofing |
| [CVE-2026-151078](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-151078) | Clone versions before 0.53 for Perl give new data a stale clone when a tied FETCH frees data already cloned and the new data reuses its address | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-145952](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145952) | NFSv4/flexfiles: Hold a device node reference for layoutstats encoding | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-135281](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135281) | Apache Tomcat: AJP response mix-up | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-137115](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-137115) | Apache Tomcat: AsyncContext.dispatch() connection leak | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-151129](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-151129) | Module::Load versions from 0.22 before 0.40 for Perl allow files outside of @INC to be loaded via module names with repeated leading separators | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-146029](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-146029) | xfrm: fix selector matching for IPv6 atomic fragments | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-149921](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-149921) | Improper input validation in GridFS file operations in the MongoDB Python Driver | 9.1 | Important | No | No | Impact: none listed |
| [CVE-2026-135329](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135329) | Apache Tomcat: AJP request smuggling | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-115493](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-115493) | Spectre-PHT bypass of hardware AES and GCM | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-118580](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-118580) | Apache Tomcat: LockOutRealm bypass via leading and/or trailing space | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-145678](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145678) | PgBouncer accepts "md5" as password when auth_query returns NULL password | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-115488](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-115488) | TLS 1.2 renegotiation can disclose memory during output buffer resize | 9.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143575](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143575) | ipvs: validate cport in received sync records | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-115490](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-115490) | TLS client completes a TLS 1.3 handshake without secret keying material | 9.1 | Important | No | No | Impact: none listed |
| [CVE-2026-116462](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-116462) | Strict name matching in certificate revocation | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-125130](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125130) | OFFIS DCMTK (DICOM Toolkit) Missing Authorization | 9.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143359](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143359) | bpf: Reject non-IPv6 packets in BPF_LWT_ENCAP_SEG6 | 9.1 | Important | No | No | Impact: none listed |
| [CVE-2026-147105](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-147105) | Same-origin policy bypass in the Reader Mode component in Firefox for Android | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-140028](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-140028) | Apache Tomcat: TLS-mode cluster accepts unauthenticated channel messages over UDP | 9.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-144371](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-144371) | Windows Hyper-V Elevation of Privilege Vulnerability | 9.0 | Critical | No | No | Impact: Elevation of Privilege |
| [CVE-2026-148002](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-148002) | Chromium CVE-2026-148002: Use after free in Network in Google Chrome | 9.0 | Moderate | No | No | Impact: none listed |
| [CVE-2026-148058](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-148058) | Chromium CVE-2026-148058: Use after free in Network in Google Chrome | 9.0 | Low | No | No | Impact: none listed |
| [CVE-2026-153263](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-153263) | Chromium CVE-2026-153263: Incorrect reference resolution in Desktop in Google Chrome | 9.0 | Important | No | No | Impact: none listed |
| [CVE-2026-134144](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134144) | Microsoft Dynamics 365 On-Premises Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-141571](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141571) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-126528](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126528) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-129203](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129203) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-122205](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122205) | Microsoft Windows Codecs Library Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-142658](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142658) | PowerShell Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-124101](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124101) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-134143](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134143) | Microsoft Dynamics 365 On-Premises Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-134103](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134103) | Microsoft SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-134121](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134121) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-136576](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-136576) | Visual Studio Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-139915](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139915) | Microsoft Management Infrastructure Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-124208](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124208) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-125555](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125555) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-139931](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139931) | Visual Studio Code Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-135338](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135338) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-139925](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-139925) | Visual Studio Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-134077](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134077) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-133392](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133392) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-122613](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122613) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-124232](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124232) | Microsoft Office SharePoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-141661](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141661) | Microsoft Office Visio Remote Code Execution Vulnerability | 8.8 | Critical | No | No | PR:L |
| [CVE-2026-124234](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124234) | Microsoft SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-141670](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141670) | Windows Imaging Component Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-141671](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141671) | Windows Text Shaping Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-142730](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142730) | Microsoft Windows Codecs Library Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-135314](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135314) | Windows Storage Spaces Controller Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130097](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130097) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130122](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130122) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130128](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130128) | Microsoft Office Access Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130133](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130133) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130142](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130142) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130181](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130181) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141582](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141582) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141586](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141586) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141649](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141649) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141650](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141650) | Microsoft Office Outlook Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141652](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141652) | Microsoft Office Outlook Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141656](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141656) | Microsoft Office Outlook Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141657](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141657) | Microsoft Office Outlook Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141660](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141660) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141662](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141662) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141664](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141664) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-124080](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124080) | Windows SNMP Service Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-124085](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124085) | Windows SNMP Service Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-124240](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124240) | Microsoft SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-134076](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134076) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-134100](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134100) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-134115](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134115) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-67640](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-67640) | Microsoft SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-122732](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122732) | Visual Studio Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122208](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122208) | Windows App Client for Windows Desktop Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-124157](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124157) | Windows BitLocker Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-125558](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125558) | Windows PowerShell Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-125567](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125567) | Windows PowerShell Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-126515](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126515) | Windows Imaging Component Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-126516](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-126516) | Microsoft Graphics Component Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-128149](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128149) | Windows Storage Spaces Controller Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130228](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130228) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-122481](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122481) | Microsoft Trace Data Helper Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122505](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122505) | Windows EAP-TTLS Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122597](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122597) | Internet Explorer Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122599](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122599) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122600](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122600) | Internet Explorer Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122899](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122899) | Microsoft Windows Search Component Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122907](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122907) | Windows Shell Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122940](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122940) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-122945](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122945) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-124139](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124139) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-125145](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125145) | Microsoft Windows Media Foundation Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-125156](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125156) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-125488](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125488) | Microsoft Windows Media Foundation Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-128283](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-128283) | Microsoft Graphics Component Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-129205](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129205) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-129207](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129207) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-129209](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129209) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-129210](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129210) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-129212](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129212) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-129214](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129214) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-129216](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-129216) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130101](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130101) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130103](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130103) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130105](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130105) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130106](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130106) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130107](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130107) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130108](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130108) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130109](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130109) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130110](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130110) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130113](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130113) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130116](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130116) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130117](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130117) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130119](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130119) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130120](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130120) | Microsoft Office Access Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130123](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130123) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130124](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130124) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130125](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130125) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130127](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130127) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130129](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130129) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130130](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130130) | Microsoft Office Access Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130135](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130135) | Microsoft Office Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130137](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130137) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130140](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130140) | Microsoft Office Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130145](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130145) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130183](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130183) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-130189](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130189) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130193](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130193) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130198](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130198) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-130202](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130202) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130204](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130204) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130205](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130205) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130207](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130207) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130213](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130213) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130215](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130215) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130220](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130220) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130222](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130222) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130225](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130225) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130227](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130227) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130229](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130229) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130232](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130232) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130238](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130238) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130239](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130239) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130240](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130240) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130244](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130244) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130245](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130245) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130249](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130249) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130251](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130251) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130252](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130252) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130255](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130255) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130256](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130256) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130257](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130257) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130260](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130260) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130261](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130261) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130265](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130265) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130266](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130266) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130267](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130267) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130268](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130268) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130269](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130269) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130270](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130270) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130271](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130271) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130272](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130272) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130275](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130275) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130277](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130277) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130278](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130278) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130279](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130279) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130281](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130281) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130284](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130284) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130285](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130285) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130286](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130286) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130287](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130287) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130288](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130288) | Microsoft Office Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130289](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130289) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130293](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130293) | Microsoft Office Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-131662](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-131662) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-133373](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133373) | Microsoft Office Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-133375](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133375) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Critical | No | No | UI:R |
| [CVE-2026-135336](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135336) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-135344](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-135344) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141667](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141667) | Windows Imaging Component Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141668](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141668) | Windows Imaging Component Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-142712](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142712) | Microsoft Failover Cluster Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-142713](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142713) | Microsoft Failover Cluster Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122789](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122789) | Visual Studio Code Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141581](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141581) | Microsoft Office Outlook Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141653](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141653) | Microsoft Office Outlook Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141659](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141659) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141665](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141665) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-141672](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-141672) | Microsoft Office Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-122618](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122618) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-67634](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-67634) | Microsoft SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-122630](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122630) | Windows Remote Assistance Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-144354](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-144354) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | PR:L |
| [CVE-2026-145706](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145706) | Microsoft Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-142744](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142744) | SQL Server ODBC driver Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-142762](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142762) | SQL Server Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130216](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130216) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130219](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130219) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130237](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130237) | Microsoft Office PowerPoint Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130246](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130246) | Microsoft Office Word Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130248](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130248) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-130314](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-130314) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-131661](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-131661) | Microsoft Office Excel Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-145312](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145312) | Windows Fax Compose Form Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-145323](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145323) | Windows Redirected Drive Buffering Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-145335](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-145335) | Remote Desktop Client Remote Code Execution Vulnerability | 8.8 | Important | No | No | UI:R |
| [CVE-2026-146431](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-146431) | Dropbear SSH before 2026.95 allows rapid extraction of private keys over a network, in part because ECDSA signing in libtomcrypt leaks information through timing. This can allow extracting host private keys or user authentication keys, by making a number of connections and observing timing differences. On 32-bit systems about 1500 connections are required, and on 64-bit systems about 1.5 million, for nistp256. The timing difference is feasible to observe over a network. (If Dropbear SSH is linked against libtomcrypt from an OS, then a patched libtomcrypt is required to address this issue.) | 8.7 | Important | No | No | Impact: none listed |
| [CVE-2026-124115](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-124115) | M365 Copilot Information Disclosure Vulnerability | 8.6 | Critical | No | No | Impact: Information Disclosure |
| [CVE-2026-125568](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-125568) | Microsoft Defender for Identity Denial of Service Vulnerability | 8.6 | Important | No | No | Impact: Denial of Service |
| [CVE-2026-116716](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-116716) | Azure AI Foundry Information Disclosure Vulnerability | 8.6 | Critical | No | No | Impact: Information Disclosure |
| [CVE-2026-8246](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-8246) | XML::LibXML versions before 2.0210_11 for Perl abort on an integer overflow when joining more than 2 GiB of SAX character data | 8.6 | Important | No | No | Impact: none listed |
| [CVE-2026-137717](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-137717) | In MIT krb5 (aka Kerberos 5) 1.10 through 1.22.x before 1.22.4, an unauthenticated attacker can crash the KDC by exhausting its stack, by using many padata elements in an AS-REQ. | 8.6 | Important | No | No | Impact: none listed |
| [CVE-2026-144714](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-144714) | In MIT krb5 (aka Kerberos 5) before 1.22.4, an authenticated attacker can exhaust the memory resources of a KDC via a single request, due to quadratic memory consumption in the process of looking for an alternate cross-realm TGS principal. | 8.6 | Important | No | No | Impact: none listed |
| [CVE-2026-133381](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133381) | SQL Server Remote Code Execution Vulnerability | 8.5 | Important | No | No | PR:L |
| [CVE-2026-143540](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143540) | scsi: sd_zbc: Cap zone report count by buffer size | 8.2 | Important | No | No | Impact: none listed |
| [CVE-2026-154165](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-154165) | libexpat through 2.11.0 Out-of-Bounds Write in doProlog via Shared DTD Scaffold | 8.2 | Important | No | No | Impact: none listed |
| [CVE-2026-111182](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-111182) | JSON Key Substitution Through Hash Collisions | 8.2 | Important | No | No | Impact: none listed |
| [CVE-2026-140370](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-140370) | ImageMagick before 7.1.2-36 Heap Buffer Overflow in MAC Decoder | 8.2 | Important | No | No | Impact: none listed |
| [CVE-2026-146010](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-146010) | mptcp: fix dummy mapping of overlapping segments | 8.2 | Important | No | No | Impact: none listed |
| [CVE-2026-121666](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-121666) | Azure CycleCloud Elevation of Privilege Vulnerability | 8.1 | Important | No | No | Impact: Elevation of Privilege |
| [CVE-2026-143757](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143757) | net: bcm4908_enet: fix the TX ring wrap | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143042](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143042) | smb: client: hold server ref while queueing reconnect work | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143755](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143755) | net: bcm4908_enet: publish the buffer address before OWN | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-151236](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-151236) | Libtalloc: talloc array functions truncate large element counts to 32 bits | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-149676](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-149676) | dnsmasq 2.93 Signal Handler Race Condition in DNSSEC TCP Child Pipe | 8.1 | Critical | No | No | Impact: none listed |
| [CVE-2026-146221](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-146221) | tcp: do not pass a BPF reqsk to an MPTCP listener | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-150139](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-150139) | Gstreamer1-plugins-good: gstreamer1-plugins-good: integer overflow leading to an out-of-bounds write in the iir equalizer plugins | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143136](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143136) | net: gro: invalidate frag0 after a pull | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-122217](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122217) | Windows Hyper-V Elevation of Privilege Vulnerability | 8.1 | Critical | No | No | Impact: Elevation of Privilege |
| [CVE-2026-122275](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122275) | Windows Hyper-V Elevation of Privilege Vulnerability | 8.1 | Critical | No | No | Impact: Elevation of Privilege |
| [CVE-2026-122283](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-122283) | Windows DNS Elevation of Privilege Vulnerability | 8.1 | Important | No | No | Impact: Elevation of Privilege |
| [CVE-2026-149018](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-149018) | SQL injection through values the driver puts into SQL text | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143229](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143229) | libeth: xsk: do not free in-flight frags on XDP_TX completion | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143594](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143594) | gve: fix RX page refcount overflow from INT_MAX pagecnt_bias | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-143753](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-143753) | net/mlx5e: SHAMPO: Do not merge packets with different kTLS RX state | 8.1 | Important | No | No | Impact: none listed |
| [CVE-2026-133382](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133382) | SQL Server Remote Code Execution Vulnerability | 8.0 | Important | No | No | PR:H |
| [CVE-2026-133383](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-133383) | SQL Server Remote Code Execution Vulnerability | 8.0 | Important | No | No | PR:H |
| [CVE-2026-134137](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-134137) | SQL Server Remote Code Execution Vulnerability | 7.5 | Important | No | No | Base score 7.5 |

## Files

- `matches.csv` / `near_misses.csv` — full rows including every affected product and KB
- `report.html` — standalone version of this report for email or sharing
- `changes.md` — what changed between runs as Microsoft revised the release
