"""Compare the front end and assembler on the same two PTX modules. Python 3.10+."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


def run(*args):
    return subprocess.run(args, capture_output=True, text=True, timeout=30)


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def check(binary):
    source = Path(__file__).with_name('copy.ptx').read_text(encoding='utf-8')
    require(source.count('.target sm_80') == 1, 'Unexpected module header')
    with TemporaryDirectory() as folder:
        for arch in ('sm_80', 'sm_75'):
            module = Path(folder) / 'copy.ptx'
            module.write_text(source.replace('.target sm_80', '.target '+arch), encoding='utf-8')
            front = run(str(binary), str(module), '--json')
            asm = run('ptxas', '-arch='+arch, str(module), '-o', str(Path(folder)/'sample.cubin'))
            if arch == 'sm_80':
                require(front.returncode == 0, front.stderr)
                require(asm.returncode == 0, asm.stderr)
                doc = json.loads(front.stdout)
                hits = [i['binding'] for e in doc['entries'] for i in e['instructions']
                        if i['statement']['opcode']=='cp.async.ca.shared.global']
                require(doc['target'] == arch and len(hits)==1 and hits[0]['kind']=='bound'
                        and hits[0]['section']=='9.7.10.28.3.1', 'Unexpected JSON binding')
                print('sm_80   bound to section 9.7.10.28.3.1   | ptxas accepted')
            else:
                for result in (front, asm):
                    require(result.returncode != 0 and 'sm_80' in result.stderr and 'cp.async' in result.stderr,
                            'Expected a cp.async architecture diagnostic, got '+result.stderr)
                print('sm_75   target requirement diagnosed     | ptxas rejected')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Pass the path to build/ptx-explain')
    check(Path(sys.argv[1]).resolve())
