<picture>
  <source media="(max-width: 700px)" srcset="assets/mobile.webp">
  <img src="assets/banner.webp" width="100%" alt="Richard Perez Jr. — Software Engineering · Research. The Queensboro Bridge at dusk.">
</picture>

I'm Richard, a software engineer and independent researcher from Queens, New York.

Professionally, I develop agentic AI software and build the infrastructure to evaluate language models. I work on multi-agent orchestration and software reliability, diagnosing failures in agent workflows and building automated regression tests to catch them when they recur. My background also spans application development and infrastructure automation.

In my independent research, I study how CPU architecture and inference software shape machine learning performance. I want more people to be able to run advanced AI models on computers they already own.

## Education

**St. John's University**

- M.S. in Artificial Intelligence and Data Science — Expected May 2027
- B.S. in Computer Science — May 2026

## Technical Toolkit

**Languages**  
![Python](assets/python.svg) ![C++](assets/cplusplus.svg) ![TypeScript](assets/typescript.svg) ![JavaScript](assets/javascript.svg) ![Java](assets/java.svg) ![SQL](assets/sqlite.svg) ![Bash](assets/gnubash.svg) ![PowerShell](assets/powershell.svg)

**AI & Machine Learning**  
![scikit-learn](assets/scikitlearn.svg) ![llama.cpp](assets/llama.cpp.svg) ![GGML](assets/ggml.svg)

**AI Integration & Orchestration**  
![n8n](assets/n8n.svg) ![OpenAI API](assets/openai.svg)

**Scientific Computing & Data Analysis**  
![NumPy](assets/numpy.svg) ![pandas](assets/pandas.svg) ![SciPy](assets/scipy.svg) ![Matplotlib](assets/matplotlib.svg) ![Jupyter](assets/jupyter.svg) ![librosa](assets/librosa.svg)

**Application Development & Databases**  
![React](assets/react.svg) ![Next.js](assets/nextdotjs.svg) ![Node.js](assets/nodedotjs.svg) ![FastAPI](assets/fastapi.svg) ![Tauri](assets/tauri.svg) ![MySQL](assets/mysql.svg) ![Pydantic](assets/pydantic.svg)

**Systems & Infrastructure**  
![Linux](assets/linux.svg) ![Windows](assets/windows.svg) ![Docker](assets/docker.svg) ![Proxmox](assets/proxmox.svg)

**Engineering Tools**  
![Git](assets/git.svg) ![GitHub Actions](assets/githubactions.svg) ![CMake](assets/cmake.svg) ![pytest](assets/pytest.svg)

## Featured Research

### [X3D Inference Research](https://github.com/richardp23/x3d-inference-research)

I modified `llama.cpp` and GGML to test how CPU placement and request grouping affect EmbeddingGemma 2 inference on a Ryzen 9 9950X3D.

**The same change sped up long inputs and slowed down short ones.** Processing eight requests sequentially instead of in one fused batch raised latency at 24 tokens and lowered it at 512 tokens on both chiplets. At 24 tokens, the final embedding bytes also differed.

<details>
<summary>Latency by chiplet, output checks and scheduling results</summary>

One chiplet has more cache and the other runs at higher clock speeds. I compared mean batch latency against a clean upstream build processing all eight requests together.

- **24 tokens** — Latency rose 28.21% on the V-Cache chiplet and 35.99% on the higher-frequency chiplet.
- **512 tokens** — Latency fell 12.47% and 17.27%, respectively.

The study covers **21,600 historical timing observations** and **216 separate controlled validation timings**. An earlier experiment recorded **1,010 exact-length K/V byte matches**. Those intermediate matches do not establish final embedding equivalence.

The learned scheduling model tied on all 36 original chiplet decisions, leaving placement to a tie-breaker.

</details>

[Preprint](https://github.com/richardp23/x3d-inference-research/releases/download/v1.0.0/X3D_Preprint_v1.0.0.pdf) · [Release](https://github.com/richardp23/x3d-inference-research/releases/tag/v1.0.0) · [Validation results](https://github.com/richardp23/x3d-inference-research/blob/main/validation/results/summary.csv) · [Scheduling analysis](https://github.com/richardp23/x3d-inference-research/blob/main/analysis/policy/README.md)

## Selected Engineering Projects

### AI & Agentic Systems

**[GlobalEdge — Master's Capstone PoC](https://github.com/decision-inference-research/globaledge-poc/)**
<details>
<summary>Financial research with answers backed by citations</summary>

The **n8n** workflow combines semantic retrieval over financial news and SEC filings with historical market data to answer brokers’ questions. My contributions include engineering leadership, **agent orchestration**, evaluation infrastructure, automated regression tests and end-to-end validation.

</details>

**[ShopNest — Decision Inference PoC](https://github.com/decision-inference-research/shopnest-poc/)**
<details>
<summary>Testing AI decisions in e-commerce support</summary>

The team used **Python**, **FastAPI** and **n8n** to connect ticket summaries and generated replies to interchangeable decision providers. Standard API contracts, deterministic grounding checks and automated evaluations let us compare how reliably each provider handles support requests.

</details>

**[GitHunter](https://github.com/richardp23/GitHunter)**
<details>
<summary>Matching developer skills to job requirements</summary>

I extended this fork to accept job descriptions and changed the evaluation prompt so the model weights technical skills according to the role.

</details>

### Systems & Application Development

**[VCRTS — Bachelor's Capstone PoC](https://github.com/richardp23/group4-vcrts)**
<details>
<summary>Scheduling work on idle vehicles</summary>

Our **Java** simulation registers vehicles and schedules jobs against deadlines through concurrent TCP connections and a MySQL-backed controller. As Project Manager and Agile lead, I coordinated the seven-person team and maintained cross-platform build scripts.

</details>

**[Mock Student Information System](https://github.com/richardp23/mock-student-information-system)**
<details>
<summary>Simulating course enrollment and waitlists</summary>

The containerized **Next.js**, **Node.js** and **TypeScript** application uses **MySQL** to track registrations, validate prerequisites and manage waitlists.

</details>

**[StormCard Reader](https://github.com/richardp23/stjohns-checkin-app)**
<details>
<summary>Checking student IDs against Excel rosters</summary>

The **Tauri** and **TypeScript** desktop app validates scanned IDs and writes attendance timestamps directly into the original workbook so staff can keep using their existing spreadsheets.

</details>

### Education & Infrastructure Automation

**[GitStart Lite](https://github.com/richardp23/gitstart-lite)**
<details>
<summary>Learning Git in a real repository</summary>

I built this **Bash** tutor around guided exercises, command validation and optional assistance. Its diagnostics inspect branch state and remotes to help students understand what to do next.

</details>

**[Panopto Software Updater](https://github.com/richardp23/panopto-software-updater)**
<details>
<summary>Keeping Windows lecture recorders up to date</summary>

This **PowerShell** utility checks installed versions of Panopto Recorder and Remote Recorder, handles privilege checks, runs silent updates when needed and logs the results.

</details>

## Teaching & Leadership

I started as a programming student, returned as a **Teaching Fellow** and became **Lead Instructor**, leading a team of three instructors teaching **50+ high school students**.

I've also served as **Agile lead** across academic and professional projects in distributed computing, agentic AI and applied AI research.

<details>
<summary>What I taught and how I led engineering teams</summary>

**Teaching.** I guided students through JavaScript, version control, APIs and Firebase as they built and deployed their own web applications. I developed [GitStart Lite](https://github.com/richardp23/gitstart-lite) to make Git more approachable through hands-on practice.

**Engineering leadership.** I translated project goals into tasks and acceptance criteria, coordinated parallel development work, reviewed contributions and flagged integration risks. I also wrote, tested, debugged and integrated code alongside the team.

</details>

## Development Environment

| Use | Hardware and platform |
|---|---|
| Research workstation | AMD Ryzen 9 9950X3D · NVIDIA RTX 4070 Ti (12 GB) · 32 GB DDR5-6000 · Samsung 990 Pro |
| Homelab | Lenovo ThinkCentre M70q Gen 4 · Intel Core i5-13400T · 16 GB RAM · Proxmox |
