<picture>
  <source media="(max-width: 700px)" srcset="assets/mobile.webp">
  <img src="assets/banner.webp" width="100%" alt="Richard Perez Jr. — Software Engineering · Research. The Queensboro Bridge at dusk.">
</picture>

I'm Richard, a software engineer and independent researcher from Queens, New York.

Professionally, I develop agentic AI software and build the infrastructure to evaluate language models. I work on multi-agent orchestration and software reliability, diagnosing failures in agent workflows and building automated regression tests to catch them when they recur. My background also spans application development and infrastructure automation.

In my independent research, I study how CPU architecture and inference software shape machine learning performance. I want more people to be able to run advanced AI models on computers they already own.

## Technical Toolkit

**Languages**  
![Python](assets/python.svg) ![C++](assets/cplusplus.svg) ![TypeScript](assets/typescript.svg) ![JavaScript](assets/javascript.svg) ![SQL](assets/sqlite.svg) ![Bash](assets/gnubash.svg) ![PowerShell](assets/powershell.svg)

**AI & Machine Learning**  
![scikit-learn](assets/scikitlearn.svg) ![llama.cpp](assets/llama.cpp.svg) ![GGML](assets/ggml.svg)

**Application Development**  
![React](assets/react.svg) ![Node.js](assets/nodedotjs.svg) ![Tauri](assets/tauri.svg)

**Systems & Infrastructure**  
![Linux](assets/linux.svg) ![Windows](assets/windows.svg) ![Docker](assets/docker.svg) ![Proxmox](assets/proxmox.svg)

**Engineering Tools**  
![Git](assets/git.svg) ![GitHub Actions](assets/githubactions.svg) ![CMake](assets/cmake.svg)

## Featured Research

### [X3D Inference Research](https://github.com/richardp23/x3d-inference-research)

The Ryzen 9 9950X3D has two CPU chiplets. One has more cache and the other runs at higher clock speeds. I modified `llama.cpp` and GGML to test how chiplet placement and request grouping affect EmbeddingGemma 2 inference.

**The same change sped up long inputs and slowed down short ones.** I ran eight requests sequentially and measured the change in mean batch latency relative to a single fused batch of eight on a clean upstream build.

- **24 tokens** — Latency rose 28.21% on the V-Cache chiplet and 35.99% on the higher-frequency chiplet.
- **512 tokens** — Latency fell 12.47% and 17.27%, respectively.

The study covers **21,600 historical timing observations** and **216 separate controlled validation timings**. An earlier experiment recorded **1,010 exact-length K/V byte matches**. At 24 tokens, the final embedding bytes differed between execution strategies. In the learned scheduling experiment, all 36 original chiplet decisions came down to a tie-breaker.

[Preprint](https://github.com/richardp23/x3d-inference-research/releases/download/v1.0.0/X3D_Preprint_v1.0.0.pdf) · [Release](https://github.com/richardp23/x3d-inference-research/releases/tag/v1.0.0) · [Validation results](https://github.com/richardp23/x3d-inference-research/blob/main/validation/results/summary.csv) · [Scheduling analysis](https://github.com/richardp23/x3d-inference-research/blob/main/analysis/policy/README.md)

## Selected Engineering Projects

**[GitStart Lite](https://github.com/richardp23/gitstart-lite)**  
An interactive Git tutor that teaches in a real local repository. Its diagnostics inspect the current branch, remotes and unpushed commits.

**[StormCard Reader](https://github.com/richardp23/stjohns-checkin-app)**  
A Tauri desktop app that checks scanned IDs against an Excel roster and writes attendance timestamps directly into the original workbook.

**[GitHunter](https://github.com/richardp23/GitHunter)**  
In this fork, I added job descriptions to the interface and updated the Node.js backend so the prompt asks the model to weight skills by role.

**[L Lang ↔ Gödel Encoder/Decoder](https://github.com/richardp23/l_lang-godel-encoder)**  
I built the React and TypeScript interface for this collaborative course project. Jacob Montufar’s Python encoder runs locally in the browser through Pyodide.

**[Panopto Software Updater](https://github.com/richardp23/panopto-software-updater)**  
A PowerShell utility that compares installed recorder versions with a target version, runs silent updates when needed and logs the results.

**[Roblox Morph Autorigger](https://github.com/richardp23/roblox-morph-autorigger)**  
A batch rigging tool for R15 characters. It transfers limb meshes from a template and aligns their positions while preserving each mesh’s orientation.

## Teaching & Leadership

I began learning software development as a student, returned as a Teaching Fellow, and eventually became **Lead Instructor**. I led a team of three instructors teaching 50+ high school students, guiding them through JavaScript, Git, APIs and Firebase as they built and deployed their own web applications.

Beyond the classroom, I’ve served as **Agile lead across multiple academic and professional engineering projects**, including AI proofs of concept. I coordinated development, reviewed contributions and managed technical integration.

As **Project Manager and Agile lead** for [VCRTS](https://github.com/richardp23/group4-vcrts), my undergraduate capstone, I led a seven-person team developing a Java simulation of distributed computing across idle vehicles. I coordinated development and branch integration and managed cross-platform build tooling.

## Development Environment

| Use | Hardware and platform |
|---|---|
| Research workstation | AMD Ryzen 9 9950X3D · NVIDIA RTX 4070 Ti (12 GB) · 32 GB DDR5-6000 · Samsung 990 Pro |
| Homelab | Lenovo ThinkCentre M70q Gen 4 · Intel Core i5-13400T · 16 GB RAM · Proxmox |

## Education

**St. John's University**

- M.S. in Artificial Intelligence and Data Science — Expected May 2027
- B.S. in Computer Science — May 2026
