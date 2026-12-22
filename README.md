# Hi, I'm rd

I build GPU developer tools, literate programming tools and a personal AI workspace. My favorite debugging task starts with a compiler diagnostic and ends with a small, repeatable regression test.

### A debugging example · What changes when you switch GPU targets?

```ptx
cp.async.ca.shared.global [%r1], [%rd1], 16;
```

This instruction copies 16 bytes from global memory to shared memory. I tried the same PTX 8.0 module with two targets.

| Target | [ptx-explainer](https://github.com/random25160765-collab/ptx-explainer) | NVIDIA ptxas 13.3 |
| --- | --- | --- |
| sm_80 | Bound to PTX ISA §9.7.10.28.3.1 | Accepted |
| sm_75 | Reported the minimum architecture | Rejected |

[Run the comparison](https://github.com/random25160765-collab/random25160765-collab/tree/main/samples) · [Read the C++ target checks](https://github.com/random25160765-collab/ptx-explainer/blob/19a61089d4a9e7db0e41c4f969b5ecd07235ee99/src/inst/requirements.cpp)

### GPU tooling and simulation

- **[PTX Explainer](https://github.com/random25160765-collab/ptx-explainer)** — A C++20 front end and CLI. It maps instruction forms, operands and architecture requirements to references in the PTX ISA. The JSON output lets other tools inspect those decisions.
- **[Little GPU CModel](https://github.com/random25160765-collab/little-gpu-cmodel)** — An early RISC-V SIMT model in C. I'm exploring how to represent warps, divergence and memory behavior. The repository documents incomplete subsystems.
- **[SASS Lifter](https://github.com/random25160765-collab/sass-toolkit)** · Discontinued — A Rust experiment in translating SASS to PTX, with per-opcode rules. I wrote a [postmortem in Chinese](https://random25160765-collab.github.io/posts/qemu-camp/cxl_blog_rd/) about where the approach broke down.

### Tools I use to write and study

- **[neoweb](https://github.com/random25160765-collab/neoweb)** — A literate programming tool that builds its own source and documentation from the same book. Start with the [book layout](https://github.com/random25160765-collab/neoweb/blob/main/book/skeleton.nw) or the [bootstrap code](https://github.com/random25160765-collab/neoweb/blob/main/bootstrap.py).
- **[QFStudio](https://github.com/random25160765-collab/QFStudio)** — My local-first personal AI workspace for notes, study materials and practice questions. It grew out of my daily workflow. Explore the [agent loop](https://github.com/random25160765-collab/QFStudio/blob/main/backend/modules/chat/agent_loop.py), [Obsidian extensions](https://github.com/random25160765-collab/QFStudio/tree/main/extensions) and [web, desktop and mobile apps](https://github.com/random25160765-collab/QFStudio/tree/main/apps).

I’m interested in focused work on C++ developer tools, parsers, test harnesses and reproducible bug reports. I write in English and Chinese.
