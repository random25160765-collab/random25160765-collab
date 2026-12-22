# Hi, I'm rd

I build C++ and Python tools for GPU development. I like taking a compiler diagnostic, reducing it to a small input, and turning that input into a regression test.

### What changes when you flip one line of PTX?

```ptx
cp.async.ca.shared.global [%r1], [%rd1], 16;
```

This instruction copies 16 bytes from global memory to shared memory. I tried the same PTX 8.0 module with two targets.

| Target | [ptx-explainer](https://github.com/random25160765-collab/ptx-explainer) | NVIDIA ptxas 13.3 |
| --- | --- | --- |
| sm_80 | Bound to PTX ISA §9.7.10.28.3.1 | Accepted |
| sm_75 | Reported the minimum architecture | Rejected |

[Run the comparison](https://github.com/random25160765-collab/random25160765-collab/tree/main/samples) · [Read the C++ target checks](https://github.com/random25160765-collab/ptx-explainer/blob/19a61089d4a9e7db0e41c4f969b5ecd07235ee99/src/inst/requirements.cpp)

### Selected work

- **[PTX Explainer](https://github.com/random25160765-collab/ptx-explainer)** — A C++20 front end and CLI. It maps instruction forms, operands and architecture requirements to references in the PTX ISA. The JSON output lets other tools inspect those decisions.
- **[Little GPU CModel](https://github.com/random25160765-collab/little-gpu-cmodel)** — An early RISC-V SIMT model in C. I'm exploring how to represent warps, divergence and memory behavior. The repository documents incomplete subsystems.
- **[Engineering postmortem · 中文](https://random25160765-collab.github.io/posts/qemu-camp/cxl_blog_rd/)** — Where a SASS lifting project ran into trouble, and what I learned about testing the assumptions behind a simulator.

I’m interested in focused work on C++ developer tools, parsers, test harnesses and reproducible bug reports. I write in English and Chinese.
