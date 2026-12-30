![Richard Perez Jr. — Where is the limit?](assets/limits.svg)

I’m Richard Perez Jr., a software engineer and independent researcher in New York City. I build tools for people learning to program, test how AI systems behave and study how software uses hardware.

When someone says a model needs a bigger machine, I want to know what would happen if we kept the machine and changed the software. I want more people to be able to run and study AI on hardware they can afford. The first step is figuring out which limits we wrote into the code ourselves.

## Eight requests, one at a time

In [X3D Inference Research](https://github.com/richardp23/x3d-inference-research), I ran eight EmbeddingGemma 2 requests on each chiplet of a Ryzen 9 9950X3D. I timed the whole batch, comparing my sequential implementation with a clean build of upstream llama.cpp that processed all eight together.

**Changing the input length reversed the result.** At 24 tokens, mean batch latency rose by 28.21% on the V-Cache chiplet and 35.99% on the frequency chiplet. At 512 tokens, it fell by 12.47% and 17.27%, respectively.

![Mean batch latency relative to upstream. Both chiplets took longer at 24 tokens and less time at 512 tokens.](assets/latency.svg)

At 24 tokens, none of the eight embeddings matched the upstream batch byte for byte. Then I ran the same inputs one at a time **on upstream itself**. All eight matched my vectors exactly. I still don’t know whether the difference matters for retrieval.

**What I measured.** The controlled comparison used 216 timings, separate from 21,600 historical timing observations. An earlier exact-length test recorded 1,010 byte-for-byte matches in the key and value (K/V) data. Those were intermediate values, distinct from the final embeddings.

I couldn’t show that my scheduler learned which chiplet to use. All 36 predictions on the original split tied, leaving placement to the tie-breaker. The results are specific to this processor and workload.

[Independent preprint (PDF)](https://github.com/richardp23/x3d-inference-research/releases/download/v1.0.0/X3D_Preprint_v1.0.0.pdf) · [Research release v1.0.0](https://github.com/richardp23/x3d-inference-research/releases/tag/v1.0.0) · [Validation data](https://github.com/richardp23/x3d-inference-research/blob/main/validation/results/summary.csv)

## How do I know a change helped?

My work spans contract software engineering at **Virgent.ai**, language model evaluation and regression testing. With AI agents, I’m interested in testing the steps between a request and a result. If an agent gets the right answer after a tool fails, can I tell how it recovered? Can I reproduce that failure after I change the code?

In university IT at **St. John’s**, I supported classroom technology and automated Windows tasks. My [Panopto updater](https://github.com/richardp23/panopto-software-updater) checks installed versions against the required ones and logs what happened during an update.

I also served as project manager and Agile lead for [VCRTS](https://github.com/richardp23/group4-vcrts), a seven-person software engineering capstone. We simulated a cloud built from the spare computing capacity of parked vehicles. I kept the team’s branches in sync and maintained the build and run scripts across platforms.

## Coming back to teach

I learned the basics of web development at **All Star Code**. I returned as a Teaching Fellow and later became a Lead Instructor, leading an instructional team and teaching web development, Git and API integration.

Teaching changed what I want from a tool. If a student can follow the steps but can’t explain what changed, I want to make that change visible.

- [**GitStart Lite**](https://github.com/richardp23/gitstart-lite) guides learners through real Git commands in a local repository. I wrote tests for situations that can derail a lesson, including missing Git identity and remote errors.
- [**L Lang ↔ Gödel Encoder**](https://github.com/richardp23/l_lang-godel-encoder) lets you turn a program into a number and decode it back into instructions. I built the browser interface. Jacob Montufar wrote the Python encoder, which runs locally through Pyodide.

## Where I’m headed

My workstation doubles as a test bench. Alongside the 9950X3D, it has an RTX 4070 Ti with 12 GB of VRAM, 32 GB of DDR5-6000 and a Samsung 990 Pro. I run a Proxmox lab on a ThinkCentre M70q Gen 4 (i5-13400T, 16 GB) and develop on a 14-inch M1 Pro MacBook Pro with 16 GB of unified memory.

I earned my B.S. in Computer Science at St. John’s University, where I’m pursuing an M.S. in Artificial Intelligence and Data Science, expected May 2027.

Next, I want to study how a model moves data through caches and main memory. **Can I predict when to split a batch on a machine I’ve never tested?** I’d like someone else to be able to check that prediction on their own computer.
