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

The Ryzen 9 9950X3D has two CPU chiplets. One has more cache and the other runs at higher clock speeds. I modified `llama.cpp` and GGML to test how chiplet placement and request grouping affect EmbeddingGemma 2 inference.

**The same change sped up long inputs and slowed down short ones.** I ran eight requests sequentially and measured the change in mean batch latency relative to a single fused batch of eight on a clean upstream build.

- **24 tokens** — Latency rose 28.21% on the V-Cache chiplet and 35.99% on the higher-frequency chiplet.
- **512 tokens** — Latency fell 12.47% and 17.27%, respectively.

The study covers **21,600 historical timing observations** and **216 separate controlled validation timings**. An earlier experiment recorded **1,010 exact-length K/V byte matches**. At 24 tokens, the final embedding bytes differed between execution strategies. In the learned scheduling experiment, all 36 original chiplet decisions came down to a tie-breaker.

[Preprint](https://github.com/richardp23/x3d-inference-research/releases/download/v1.0.0/X3D_Preprint_v1.0.0.pdf) · [Release](https://github.com/richardp23/x3d-inference-research/releases/tag/v1.0.0) · [Validation results](https://github.com/richardp23/x3d-inference-research/blob/main/validation/results/summary.csv) · [Scheduling analysis](https://github.com/richardp23/x3d-inference-research/blob/main/analysis/policy/README.md)

## Selected Engineering Projects

### AI & Agentic Systems

**[GlobalEdge — Master's Capstone PoC](https://github.com/decision-inference-research/globaledge-poc/)**  
An **agentic retrieval-augmented generation (RAG)** system designed to streamline financial market research for brokers. Built around **n8n**, the system combines **semantic retrieval** of financial news and SEC filings with structured historical market data to generate **citation-grounded** answers to natural-language questions. My contributions span engineering leadership, **agent orchestration**, evaluation infrastructure, **automated regression testing** and end-to-end system validation.

**[ShopNest — Decision Inference PoC](https://github.com/decision-inference-research/shopnest-poc/)**  
An applied AI research project exploring **decision inference** within e-commerce customer support operations. Built using **Python**, **FastAPI** and **n8n**, the system combines **semantic decision-making** with **LLM-powered** ticket summarization and customer response generation. Its architecture incorporates interchangeable decision providers, standardized API contracts, **deterministic grounding safeguards** and **automated evaluation** to investigate the reliability of AI-assisted business decisions.

**[GitHunter](https://github.com/richardp23/GitHunter)**  
An **AI-powered** technical recruitment platform that evaluates candidates against engineering role requirements. I extended the original application to incorporate job descriptions into its **evaluation pipeline**, enabling **role-specific assessment** and weighting of technical skills.

### Systems & Application Development

**[VCRTS — Bachelor's Capstone PoC](https://github.com/richardp23/group4-vcrts)**  
A **distributed computing** proof of concept exploring how parked and idle vehicles could collectively provide computational resources. Built in **Java**, the system simulates vehicle registration, computational job submission and **deadline-aware scheduling** through **concurrent TCP connections** and a centralized **MySQL-backed** controller.

**[Mock Student Information System](https://github.com/richardp23/mock-student-information-system)**  
A **full-stack** simulation of a university student information system, designed to model the administrative logic behind academic enrollment. Built with **Next.js**, **Node.js**, **TypeScript** and **MySQL**, it implements course registration, **prerequisite validation** and **waitlist management** within a **containerized** environment.

**[StormCard Reader](https://github.com/richardp23/stjohns-checkin-app)**  
An institutional attendance management application designed to streamline student check-in using university identification cards. Built with **Tauri** and **TypeScript**, it validates scanned student IDs against existing Excel rosters and records attendance directly into the original workbook, allowing institutions to retain their existing spreadsheet-based workflows.

### Education & Infrastructure Automation

**[GitStart Lite](https://github.com/richardp23/gitstart-lite)**  
An interactive educational tool designed to teach **version control** through hands-on experience with real Git repositories. Built entirely in **Bash**, it combines guided lessons, **command validation**, assisted learning modes and **context-aware diagnostics** to help students develop practical Git skills while preventing destructive operations.

**[Panopto Software Updater](https://github.com/richardp23/panopto-software-updater)**  
An enterprise IT automation tool developed for the Panopto Enterprise video platform. Built in **PowerShell**, it streamlines the maintenance of lecture capture infrastructure by automating version verification, **silent updates**, privilege management and **diagnostic logging** for Panopto Recorder and Remote Recorder across Windows environments.

## Teaching & Leadership

My experience in technical education began as a **student** learning software development. I later returned as a **Teaching Fellow** before becoming **Lead Instructor**, leading a **team of three instructors** responsible for teaching **50+ high school students**. I guided students through JavaScript, version control, APIs and Firebase, helping them progress from programming fundamentals to building and deploying their own web applications.

My interest in technical education also extends into software development itself. I developed **[GitStart Lite](https://github.com/richardp23/gitstart-lite)** to make version control more approachable for students, combining structured instruction with hands-on experience using real engineering tools.

Beyond the classroom, I've served as **Agile lead across multiple academic and professional engineering projects**, spanning distributed computing, agentic AI and applied AI research. My responsibilities include translating project objectives into actionable engineering tasks, coordinating parallel development workstreams, reviewing technical contributions, identifying integration risks and establishing clear acceptance criteria.

I remain an active technical contributor while leading teams, participating directly in software development, testing, debugging and integration.

## Development Environment

| Use | Hardware and platform |
|---|---|
| Research workstation | AMD Ryzen 9 9950X3D · NVIDIA RTX 4070 Ti (12 GB) · 32 GB DDR5-6000 · Samsung 990 Pro |
| Homelab | Lenovo ThinkCentre M70q Gen 4 · Intel Core i5-13400T · 16 GB RAM · Proxmox |
