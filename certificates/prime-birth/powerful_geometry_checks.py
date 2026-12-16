#!/usr/bin/env python3
"""Independent, denser end-to-end regression tests for both lattice searches.

In a temporary directory only, relax b|h and the two modulo-9 shortcuts.
The comparison then includes many more twists, discriminants and classes.
This test checks the geometric enumeration, including trace target 2.
The production filters are checked separately by the direct scripts.
"""
import argparse
from collections import Counter
from math import isqrt
from pathlib import Path
import subprocess
import tempfile


def change(s, old, new):
    if s.count(old) != 1:
        raise ValueError(f'expected one instance of {old}')
    return s.replace(old, new)


def instrument(source, four):
    s = source.read_text()
    if four:
        s = change(s, 'if(bits) return (Big(1)<<bits)/power;',
                   'if(bits) return Big(1)<<bits;')
        s = change(s, 'h<Big(D)*b*b*(D%2?4:1)', 'h<Big(D)*(D%2?4:1)')
        s = change(s, 'n%(Big(D)*b*b)!=0', 'n%D!=0')
        s = change(s, 'n%9!=(e==1?4:5)', 'n%3!=(e==1?1:2) || n%9==8')
        s = change(s, 'if(e==1 && m%9!=2 && m%9!=7) return;', '')
        s = change(s, 'if(e==3 && m%3!=2) return;', '')
    else:
        s = change(s, 'if(bits) return (Big(1)<<bits)/pow_small(Big(b),3);',
                   'if(bits) return Big(1)<<bits;')
        s = change(s, 'caps[b]<pow_small(Big(b),3)', 'caps[b]<b')
        s = change(s, 'n%pow_small(Big(ring.b),3)!=0', 'n%ring.b!=0')
    return s


def direct(limit, max_d, four):
    # Form every powerful neighbor explicitly, then every D times a square.
    powers = set()
    v = 1
    while v**3 <= limit+1:
        powers.update(v**3*u*u for u in range(1, isqrt((limit+1)//v**3)+1))
        v += 1
    if four:
        valid = {e*p-1 for p in powers if p%2 and p%3 for e in (1, 3)}
    else:
        valid = {e*p-1 for p in powers for e in (1, 2)}
    result = set()
    for d in range(1, max_d+1):
        if (not four and d%2 == 0) or (four and d%3 == 0):
            continue
        if any(d%(j*j)==0 for j in range(2, isqrt(d)+1)):
            continue
        for h in range(1, isqrt(limit//d)+1):
            n = d*h*h
            if n not in valid:
                continue
            if (four and n>=4 and n%2==0 and n%3) or (not four and n>1 and n%2):
                result.add((n, d))
    return result


def audit(args, four):
    parent = Path(__file__).resolve().parent
    engine = 'four' if four else 'odd'
    source = parent / f'{engine}_powerful_product.cpp'
    with tempfile.TemporaryDirectory() as folder:
        exe = Path(folder) / engine
        p = exe.with_suffix('.cpp')
        p.write_text(instrument(source, four))
        command = [args.cxx, '-std=c++20', '-O2', '-ftrapv', '-I', str(parent),
                   '-I', args.include, str(p), '-o', str(exe)]
        if args.sanitize:
            command.extend(['-fsanitize=undefined', '-fno-sanitize-recover=undefined'])
        subprocess.run(command, check=True)
        last = isqrt(4*args.d//3)
        log = subprocess.check_output([str(exe), '1', str(args.d), '1', str(last),
                                       str(args.bits)], text=True)
    hit = [list(map(int, s.split()[1:])) for s in log.splitlines() if s.startswith('hit ')]
    found = {(v[0], v[1]) for v in hit}
    expected = direct(1 << args.bits, args.d, four)
    if found != expected:
        print('Missing', sorted(expected-found)[:12], 'extras', sorted(found-expected)[:12])
        raise ValueError('Lattice and direct enumerations differ')
    print(f'{engine} matches {len(found)}  max a {max(v[2] for v in hit)}  '
          f'different D {len({v[1] for v in hit})}')
    print('Raw multiplicities by (D modulo 4, twist index, long degree)')
    print(sorted(Counter((v[1]%4, v[4], v[6]) for v in hit).items()))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bits', type=int, default=28)
    parser.add_argument('--d', type=int, default=5000)
    parser.add_argument('--cxx', default='c++')
    parser.add_argument('--include', default='/opt/homebrew/include')
    parser.add_argument('--sanitize', action='store_true')
    a = parser.parse_args()
    audit(a, False)
    audit(a, True)
