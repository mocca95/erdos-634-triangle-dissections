"""Audit the inequalities and repeat the exterior enumeration at b = 19."""
from fractions import Fraction as Q
import os
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory


def bounds(d):
    double = d == 9
    pi_floor = Q(3141, 1000)
    sine_squared = 1 - Q(19-d, 2*d)**2
    t = Q(423, 4) if double else Q(126)
    assert (19-d)**2 - d**2 in (-19, 19)
    assert (pi_floor * 45)**2 * sine_squared > t**2
    c = Q(323, 4) if double else Q(97)
    assert 19*d-Q((19+d)**2, 4)+t >= c
    half = Q(19-d, 2*d)
    b = Q(1, 5) if double else Q(9, 50)
    assert 3*half-4*half**3 > 1-b*b/2+b**4/24
    # (upper M for the projection, k, lower M for isoperimetry, target)
    rows = ([(18, 9, 20, 71), (28, 5, 29, c)] if double
            else [(20, 10, 22, 83), (34, 8, 35, c)])
    for m, k, n, lower in rows:
        x = k*b/2
        cos_floor = 1-x*x/2+x**4/24-x**6/720
        assert Q(344*d, 19) * cos_floor - m > lower
        assert n < t and 4*t*n > (n+lower)**2
    if double:
        for m in (38, 165):
            assert 4*t*m > (m+Q(355,4))**2

    # A direct scan, without the multiple-of-D shortcut in the proof.
    values = {}
    for j in range(1, 18):
        values[j] = min(h+sum(max(0, 9-h//d-a) for a in range(j))
                        for h in range(9*d+1) if 2*h+d*j > c)
    expected = ([41, 43, 42, 45, 43, 45, 44, 45, 45] if double
                else [49, 49, 49, 48, 49, 47, 48, 46, 46])
    assert list(values.values()) == expected+[45]*8
    for s in range(12, 18):
        for j in range(2, s-1):
            assert values[j]+values[s-j]-(171-10*s) >= (36 if double else 42)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    for d in (10, 9):
        bounds(d)
    source = Path(__file__).with_name('check.cpp')
    with TemporaryDirectory() as work:
        exe = Path(work)/'check'
        flags = ['-std=c++17', '-Wall', '-Wextra', '-O3']
        if sys.platform == 'darwin':
            sdk = Path(check_output(['xcrun', '--show-sdk-path'], text=True).strip())
            headers = sdk/'usr/include/c++/v1'
            if headers.is_dir():
                flags.extend(['-isystem', str(headers)])
        run([os.environ.get('CXX', 'c++'), *flags, source, '-o', exe], check=True)
        output = check_output([exe], text=True)
    print(output, end='')
    assert output.splitlines() == [
        'D=10 profiles=957440 minimum=80 attaining=358 below 8D=0',
        '  cost=63 lo=-7 J= 4 1 1 2 1 1 9',
        '  cost=63 lo=-7 J= 5 1 1 1 1 1 9',
        '  cost=63 lo=-2 J= 9 1 1 1 1 1 5',
        '  cost=63 lo=-2 J= 9 1 1 2 1 1 4',
        'D=9 profiles=957440 minimum=63 attaining=4 below 8D=4']
