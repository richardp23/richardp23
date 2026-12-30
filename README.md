![Richard Perez Jr. — RP / Systems](assets/header.svg)

## Who I am

I am a software engineer and graduate student in New York City. I am interested in how far we can push AI on hardware people can actually own. My work spans CPU inference, agentic software, developer tooling and infrastructure.

I measure before optimizing, keep the evidence needed to reproduce results, and document failed hypotheses alongside successful ones.

## 01 / Featured research

### [Workload-dependent CPU embedding inference](https://github.com/richardp23/x3d-inference-research)

Independent research preprint · AMD Ryzen 9 9950X3D · llama.cpp / GGML · C++ / Python

I investigated processor affinity and request grouping for EmbeddingGemma 2 on asymmetric Zen 5 chiplets. Against clean historical upstream, processing eight requests sequentially reduced mean batch latency at 512 tokens by **12.47% on the V-Cache CCD** and **17.27% on the frequency CCD**. At 24 tokens, latency instead increased by 28.21% and 35.99%, respectively.

Learned chiplet placement was not established: all 36 placement decisions tied on the original split. The results concern one processor and workload; retrieval equivalence and transfer to other systems remain open.

[Research repository](https://github.com/richardp23/x3d-inference-research) · [Version 1.0.0](https://github.com/richardp23/x3d-inference-research/releases/tag/v1.0.0) · [Preprint PDF](https://github.com/richardp23/x3d-inference-research/releases/download/v1.0.0/X3D_Preprint_v1.0.0.pdf)

## 02 / Selected engineering

### Developer tools and computational applications

| Project | Technical focus |
| --- | --- |
| [GitStart Lite](https://github.com/richardp23/gitstart-lite) | Bash-based interactive Git instruction using real local commands, automated lesson tests and checksum-verifiable distribution. |
| [L Lang / Gödel encoder](https://github.com/richardp23/l_lang-godel-encoder) | Collaborative theory-of-computation project. I implemented the browser UI; Jacob Montufar authored the backend encoder. React, TypeScript and Pyodide execute the Python logic client-side. |
| [Roblox morph autorigger](https://github.com/richardp23/roblox-morph-autorigger) | Batch rigging utility for R15 avatars using template limb transfer and position-only alignment in Roblox Studio. |

### Infrastructure and operational automation

| Project | Technical focus |
| --- | --- |
| [Panopto updater](https://github.com/richardp23/panopto-software-updater) | PowerShell version checks, silent installer handling, logging and error handling for Windows endpoints. |
| [Lenovo warranty checker](https://github.com/richardp23/lenovo-warranty-checker) | Python batch warranty lookup and CSV reporting for device inventory workflows. |
| [Wake-on-LAN server](https://github.com/richardp23/home-rpi-WoL) | Lightweight Python HTTP service for Raspberry Pi, with systemd integration. Inspired by an existing open-source Wake-on-LAN project. |

## 03 / The rig

![Personal development hardware](assets/rig.svg)

| System | Configuration |
| --- | --- |
| Workstation | Ryzen 9 9950X3D · RTX 4070 Ti 12 GB · 32 GB DDR5-6000 · Samsung 990 Pro |
| Virtualization lab | ThinkCentre M70q Gen 4 · Core i5-13400T · 16 GB RAM · Proxmox |
| Mobile development | 14-inch MacBook Pro · M1 Pro · 16 GB unified memory |

## 04 / Background

**St. John's University** — B.S. Computer Science; M.S. Artificial Intelligence and Data Science (expected May 2027).

My interests span ML systems, agentic software, evaluation infrastructure, systems administration and technical education. I use AI-assisted development as a tool, with an emphasis on understanding, testing and taking responsibility for the resulting engineering work.

[GitHub](https://github.com/richardp23)
