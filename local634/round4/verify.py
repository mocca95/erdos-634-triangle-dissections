"""Both integer projection monoids. Compile the accompanying C filter and verify."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from projection_input import inputs

# Actual coefficients n_2, n_3, ... in the positive sum. Here n_1=0.
WITNESSES = {
(9,10): {
    511: (0,351,0,38,152,38,38,0,0,19,171,38,19,19,0,1100),
    520: (0,242,0,38,171,19,19,171,19,38,0,19,0,0,0,1000,19,90),
    573: (0,270,0,38,152,57,38,19,0,19,171,57,19,38,0,1200),
    582: (0,261,0,57,171,57,19,0,0,38,0,38,171,180,0,1000),
    591: (0,152,0,57,0,109,0,171,0,38,0,109,0,90,0,1000),
},
(10,9): {
    282: (0,95,38,0,19,38,0,133,57,0,0,0,0,38,118278),
    303: (0,0,0,19,119,38,0,38,133,0,76,0,0,38,32985),
    310: (0,133,38,19,57,19,19,95,76,19,19,57,0,0,34992),
    331: (0,0,76,0,114,57,19,19,19,0,81,19,0,0,171315),
    349: (0,133,38,0,152,38,19,152,38,19,0,19,19,0,810),
    355: (0,95,76,0,238,19,0,0,0,0,19,95,19,76,30330),
    364: (0,109,0,19,81,57,0,38,57,0,114,38,19,57,14931),
    392: (0,95,19,0,133,76,0,109,0,0,0,133,0,109,84006),
}}


def monoid(gens, limit):
    mask = bytearray(limit + 1)
    mask[0] = 1
    for g in gens:
        for i in range(g, limit + 1):
            mask[i] |= mask[i-g]
    return {i for i in range(limit+1) if mask[i]}


def verify(exe, u, v, witnesses):
    scale = v**20
    t = [0, scale]
    while len(t) <= 19:
        t.append(u*t[-1]//v - t[-2])
    coins = monoid((19, u*v, v*v), max(max(row) for row in witnesses.values()))
    for d, row in witnesses.items():
        assert all(n in coins for n in row)
        assert sum(n*abs(t[k]) for k,n in enumerate(row,2)) == d*scale
    base = monoid((19,81,90), 810)
    assert 791 not in base and all(i in base for i in range(792,811))
    data = StringIO()
    with redirect_stdout(data):
        inputs(u, v, 791)
    line, stats = check_output([exe], input=data.getvalue(), text=True).splitlines()
    admitted = set(map(int,line.split()))
    generators = [19,81,90,*witnesses]
    exact = monoid(generators,791)
    assert admitted == exact
    assert all(not any(0 < x < g and g-x in exact for x in exact) for g in generators)
    print(stats)
    print("generators", *generators)
    print("conductor", 1+max(set(range(792))-exact))


def main():
    source = Path(__file__).with_name("projection_filter.c")
    with TemporaryDirectory() as tmp:
        exe = Path(tmp)/"projection_filter"
        run(["cc","-O3","-std=c99",source,"-o",exe], check=True)
        for (u,v), witnesses in WITNESSES.items():
            verify(exe, u, v, witnesses)


if __name__ == "__main__":
    main()
