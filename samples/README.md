# Check a PTX target requirement

The sample holds the PTX version, instruction sequence and operand types constant. The script changes only the module target and the matching assembler flag. It checks the JSON binding on the positive path and inspects both tools’ diagnostics on the negative path. A generic nonzero exit cannot pass the negative test.

Use Linux with a C++20 toolchain, Make, GNU Readline development headers, Python 3.10+ and NVIDIA ptxas with sm_75 and sm_80 support. Run these commands from this directory. All assembly outputs go in a temporary directory. The script never launches a kernel.

~~~sh
git clone https://github.com/random25160765-collab/ptx-explainer.git
git -C ptx-explainer checkout --detach 19a61089d4a9e7db0e41c4f969b5ecd07235ee99
make -C ptx-explainer -j4 all test PTXAS_REQUIRED=1
python3 check.py ptx-explainer/build/ptx-explain
~~~

Observed on GCC 15.2 and ptxas 13.3.73

~~~text
sm_80   bound to section 9.7.10.28.3.1   | ptxas accepted
sm_75   target requirement diagnosed     | ptxas rejected
~~~

[Suite output](checks.txt) records 34 test executables reporting 12,104 passed checks in total and 22 assembled fixture files. Those checks include repeated assertions across instruction forms. The comparison here probes one architecture requirement. It makes no claims about execution, memory ordering or overall ISA coverage.

The minimal test and profile copy were prepared with AI assistance.
