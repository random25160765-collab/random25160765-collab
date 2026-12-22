# Hi, I'm rd

I build **systems software and developer tools** in C, C++ and Python. I work on GPU simulators and Linux drivers, write parsers and code generators, and develop self-hosting build tools.

## GPU systems

**[RISC-V GPU in QEMU](https://github.com/random25160765-collab/qemu-riscv-simt-gpu)** · I wrote a Linux guest driver and connected a virtual GPU to the Vortex SimX simulator. While integrating OpenCL, I tracked down a disagreement over what counted as a valid address. The allocator could return offset zero, but PoCL read it as a null pointer. I reserved the first block on both initialization and reset.

[Guest driver](https://github.com/random25160765-collab/qemu-riscv-simt-gpu/blob/44a02da688f15457b20a4576531fda070ec9405d/hw/gpgpu/guest/driver/gpgpu.c#L263-L374) · [Simulator bridge](https://github.com/random25160765-collab/qemu-riscv-simt-gpu/blob/44a02da688f15457b20a4576531fda070ec9405d/hw/gpgpu/vortex_bridge.cpp#L123-L180) · [Allocator fix](https://github.com/random25160765-collab/qemu-riscv-simt-gpu/commit/d260abb954f8a61393ad23b6a36856f8d48f008b)

**[Little GPU CModel](https://github.com/random25160765-collab/little-gpu-cmodel)** · An experimental RISC-V GPU interpreter. I use Python to [generate dispatch tables](https://github.com/random25160765-collab/little-gpu-cmodel/blob/main/inst/gen_dispatch.py) and instruction handlers from machine-readable descriptions. The [C execution engine](https://github.com/random25160765-collab/little-gpu-cmodel/blob/main/core/engine.c) tracks which lanes participate in each instruction.

## Languages and developer tools

**[neoweb](https://github.com/random25160765-collab/neoweb)** · I keep the source of this literate programming tool in the book that explains it. A Python bootstrap extracts the C++ source from the chapters. The compiled tool then reads the same chapters and regenerates all 29 files, byte for byte. [How the build works](https://github.com/random25160765-collab/neoweb/blob/main/book/Appendix%20A/1-construct.nw)

**[PTX Explainer](https://github.com/random25160765-collab/ptx-explainer)** · A C++20 front end that explains NVIDIA GPU assembly and points to the relevant rules in the manual. To check compatibility, it [models each GPU target as a set of devices](https://github.com/random25160765-collab/ptx-explainer/blob/19a61089d4a9e7db0e41c4f969b5ecd07235ee99/src/inst/requirements.cpp#L213-L227) and checks whether every device supports the instruction. [Run a comparison with NVIDIA's assembler](https://github.com/random25160765-collab/random25160765-collab/tree/main/samples)

**[SASS Lifter](https://github.com/random25160765-collab/sass-toolkit)** · A discontinued Rust experiment in translating NVIDIA machine instructions back into PTX. One kernel matched the reference output even though the translation had three errors. I wrote a [postmortem in Chinese](https://random25160765-collab.github.io/posts/qemu-camp/cxl_blog_rd/) about how the tests missed them and why I stopped.

## Personal software

**[QFStudio](https://github.com/random25160765-collab/QFStudio)** · My local-first AI workspace for notes, reading and study. In the [agent loop](https://github.com/random25160765-collab/QFStudio/blob/89d6267a63f21f330e6b542fd8e05764f845628f/backend/modules/chat/agent_loop.py#L846-L927), a batch of read-only calls can run in parallel and share duplicate results. A write keeps the whole batch in order. [Concurrency tests](https://github.com/random25160765-collab/QFStudio/blob/89d6267a63f21f330e6b542fd8e05764f845628f/backend/tests/chat/test_tool_concurrency.py)

I'm open to work on simulators, Linux device integration, parsers and build tools. I write in English and Chinese.
