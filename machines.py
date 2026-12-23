# ============================================================
# Chapter 1: Taking Addition Apart
# ============================================================

# machines.py: add every listing to this file

def nor(*inputs):
    """0 if anything is coming in, 1 if nothing is"""
    return 0 if any(inputs) else 1


for a, b in [(0, 0), (0, 1), (1, 0), (1, 1)]:
    print(a, b, "->", nor(a, b))


# Needs: nor from Section 1.3

def full_adder(nor, a, b, c):
    """top a, bottom b, carry c -> (write, carry)"""
    n1 = nor(a, b)
    n2 = nor(a, n1)
    n3 = nor(b, n1)
    # n4 is 1 when a and b are the same
    n4 = nor(n2, n3)
    n5 = nor(n4, c)
    n6 = nor(n4, n5)
    n7 = nor(c, n5)
    write = nor(n6, n7)
    carry = nor(n1, n5)
    return write, carry


# Needs: full_adder, just above

for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            w, up = full_adder(nor, a, b, c)
            print(a, b, c, "->", w, up)


# Needs: full_adder from Section 1.4

def to_bits(n, size=4):
    """5 -> [1, 0, 1, 0], the 1s place first"""
    return [(n >> i) & 1 for i in range(size)]


def add(nor, xs, ys, c):
    """Add from the right: (digits, carries out)"""
    writes, carries = [], []
    for a, b in zip(xs, ys):
        w, c = full_adder(nor, a, b, c)
        writes.append(w)
        carries.append(c)
    return writes, carries


# Needs: add and to_bits, just above

def show(bits):
    """The usual order, highest place on the left"""
    return "".join(str(b) for b in reversed(bits))


writes, carries = add(nor, to_bits(5), to_bits(3), 0)
print(show(writes), "answer")
print(show(carries), "carries")


# Needs: nor from Section 1.3

class Memory:
    def __init__(self, nor):
        self.nor, self.q, self.other = nor, 0, 1

    def step(self, to1, to0):
        """to1 stores a 1, to0 stores a 0"""
        # go around until it settles
        for _ in range(3):
            self.q = self.nor(to0, self.other)
            self.other = self.nor(to1, self.q)
        return self.q


# Needs: Memory, just above

m = Memory(nor)
print("holds", m.step(1, 0), "(store a 1)")
print("holds", m.step(0, 0), "(do nothing)")
print("holds", m.step(0, 1), "(store a 0)")
print("holds", m.step(0, 0), "(do nothing)")


# ============================================================
# Chapter 2: Gears
# ============================================================

# Needs: to_bits and show from Chapter 1

def turn(wheels, place, base):
    """Turn a wheel by one mark. Returns kicks"""
    kicks = 0
    while place < len(wheels):
        wheels[place] += 1
        if wheels[place] < base:
            break
        # full turn: kick the neighbor
        wheels[place] = 0
        kicks += 1
        place += 1
    return kicks


# Needs: turn, just above

wheels = to_bits(5)
print(show(wheels), "start")
# 3 is 2 and 1
for place in (0, 1):
    kicks = turn(wheels, place, base=2)
    print(show(wheels), f"turn {2 ** place}s wheel,",
          "kicks:", kicks)


# Needs: turn, just above

wheels = [9, 9, 9, 0]
kicks = turn(wheels, 0, base=10)
print(show(wheels), "kicks:", kicks)


# Needs: show from Chapter 1

def foresee(xs, ys, base=10):
    """Decide every carry first, then move at once"""
    sums = [x + y for x, y in zip(xs, ys)]
    come = [0]
    for s in sums:
        if s == base - 1:
            # pass on whatever arrives
            come.append(come[-1])
        else:
            come.append(int(s >= base))
    return [(s + c) % base
            for s, c in zip(sums, come)]


print(show(foresee([9, 9, 9, 0], [1, 0, 0, 0])))
print("one by one:", [9 + n for n in (5, 20, 50)])
print("foreseeing:", [9 + 1 for n in (5, 20, 50)])


# ============================================================
# Chapter 3: Water and Air
# ============================================================

# Needs: add, to_bits, and show from Chapter 1

def air_nor(*inputs):
    """Pressure in, pressure out, inches of water"""
    pushed = max(inputs) >= 3.0
    return 0.0 if pushed else 20 * 0.30


# Needs: air_nor, just above

xs = [b * 6.0 for b in to_bits(5)]
ys = [b * 6.0 for b in to_bits(3)]
writes, carries = add(air_nor, xs, ys, 0.0)
print("pressures, highest place first:")
print(writes[::-1])
print(show([int(p >= 3.0) for p in writes]), "answer")


# Needs: show from Chapter 1

def flodac_add(xs, ys):
    acc = [a ^ b for a, b in zip(xs, ys)]
    print(show(acc), "stage 1")
    starts = [i for i, b in enumerate(ys)
              if b == 1 and acc[i] == 0]
    for i in starts:
        i += 1
        while i < len(acc):
            acc[i] ^= 1
            if acc[i] == 1:
                # it became 1, so stop
                break
            i += 1
    print(show(acc), "stage 2")
    return acc


# Needs: flodac_add, just above, and to_bits

result = flodac_add(to_bits(5), to_bits(3))


# ============================================================
# Chapter 4: Marbles
# ============================================================

# Needs: to_bits and show from Chapter 1

def drop(flips, place):
    """Drop a marble. Returns the places it visited"""
    path = []
    while place < len(flips):
        path.append(2 ** place)
        if flips[place] == 0:
            flips[place] = 1
            # the marble leaves the track
            break
        flips[place] = 0
        # on to the next place
        place += 1
    return path


# Needs: drop, just above

flips = to_bits(5)
print(show(flips), "start")
for place in (0, 1):
    path = drop(flips, place)
    print(show(flips), f"drop at the {2 ** place}s,",
          "visited", path)


# ============================================================
# Chapter 5: Relays
# ============================================================

# Needs: add, to_bits, and show from Chapter 1

def relay_nor(*inputs):
    """Inputs are (value, arrival time). 20 ms late"""
    value = 0 if any(v for v, t in inputs) else 1
    return value, max(t for v, t in inputs) + 20


xs = [(b, 0) for b in to_bits(5)]
ys = [(b, 0) for b in to_bits(3)]
writes, carries = add(relay_nor, xs, ys, (0, 0))
print(show([v for v, t in writes]), "answer")
for i, (v, t) in enumerate(writes):
    print(f"{2 ** i}s place settled at {t} ms")


def carry_line(xs, ys):
    """Carry arriving at each place, 0 at the 1s"""
    line = [0]
    for a, b in zip(xs, ys):
        if a == b:
            # both 1: the power supply
            line.append(a)
        else:
            # pass it through
            line.append(line[-1])
    return line


# Needs: carry_line, just above, and Chapter 1

xs, ys = to_bits(5), to_bits(3)
line = carry_line(xs, ys)
print(show(line[:4]), "carries arriving")
total = [a ^ b ^ c for a, b, c in zip(xs, ys, line)]
print(show(total), "answer")


class Relay:
    """Voltage: a fraction of the rated voltage"""
    def __init__(self, on=0.8, off=0.3):
        self.on, self.off, self.closed = on, off, 0

    def step(self, volt):
        if volt >= self.on:
            self.closed = 1
        elif volt <= self.off:
            self.closed = 0
        # in between: stay as you were
        return self.closed


# Needs: Relay, just above

r = Relay()
for volt in (0.0, 0.5, 1.0, 0.5, 0.0):
    print(f"{volt:>4.0%} voltage -> {r.step(volt)}")


import math


def leak(feet, closed):
    """Voltage left on the coil, switch open"""
    # 60 hertz
    w = 2 * math.pi * 60
    # the iron changes the inductance
    henry = 32.1 if closed else 19.2
    coil = complex(4430, w * henry)
    # the gap between the wires
    farad = 0.06e-6 * feet / 1000
    wire = 1 / (1j * w * farad)
    return abs(coil / (coil + wire))


# Needs: leak, just above

print("  wire   was off   was on")
for ft in (300, 600, 1000, 1400):
    before, after = leak(ft, 0), leak(ft, 1)
    print(f"{ft:>4} ft {before:>8.0%} {after:>8.0%}")


import random


def switch_over(rng):
    """When two relays finish moving, 5 to 20 ms"""
    return rng.uniform(5, 20), rng.uniform(5, 20)


# Needs: switch_over, just above

rng = random.Random(1)
trials = [switch_over(rng) for _ in range(1000)]
print("more than 1 ms apart:",
      sum(abs(a - b) > 1 for a, b in trials))
for look in (8, 12, 16, 20):
    wrong = sum(min(t) <= look < max(t)
                for t in trials)
    print(f"look at {look:>2} ms: {wrong:>3} wrong")


wave = [0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1]


def count(wave, wait):
    """A change counts after wait equal readings"""
    now, run, last, times = 0, 0, 0, 0
    for v in wave:
        run = run + 1 if v == last else 1
        last = v
        if run >= wait and v != now:
            now = v
            times += v
    return times


# Needs: wave and count, just above

print("count as is:", count(wave, 1))
print("wait for 4 in a row:", count(wave, 4))


# ============================================================
# Chapter 6: Vacuum Tubes
# ============================================================

# Needs: add, to_bits, and show from Chapter 1

def tube_nor(*inputs):
    """Takes and returns voltage: high 1.0, low 0.2"""
    flows = max(inputs) >= 0.5
    return 0.2 if flows else 1.0


# Needs: tube_nor, just above

xs = [1.0 if b else 0.2 for b in to_bits(5)]
ys = [1.0 if b else 0.2 for b in to_bits(3)]
writes, carries = add(tube_nor, xs, ys, 0.2)
sent = [int(v >= 0.5) for v in carries]
answer = [int(v >= 0.5) for v in writes]
print(show(sent), "carries")
print(show(answer), "answer")


def pulse(ring):
    """One pulse moves the 1 to the next position"""
    # 1 when going from 9 back to 0
    carry = ring[9]
    return [ring[9]] + ring[:9], carry


# Needs: pulse, just above

ring = [0] * 10
ring[5] = 1
for n in range(1, 4):
    ring, carry = pulse(ring)
    print(f"pulse {n} -> {ring.index(1)},",
          f"carry {carry}")
print("memory parts per decimal digit:", len(ring))


HOURS = 24 * 365


def between_failures(years, count):
    """Hours until the next of count parts fails"""
    return years * HOURS / count


print("tubes   hours between failures    days")
for count in (1, 100, 2000, 18000):
    h = between_failures(100, count)
    print(f"{count:>5} {h:>24,.0f} {h / 24:>7,.0f}")


# ============================================================
# Chapter 7: Transistors
# ============================================================

# Needs: add, to_bits, and show from Chapter 1

def cmos_nor(a, b):
    # two p-types, one after the other
    up = (a == 0) and (b == 0)
    # two n-types, side by side
    down = (a == 1) or (b == 1)
    # exactly one of them
    assert up != down
    return 1 if up else 0


xs, ys = to_bits(5), to_bits(3)
writes, carries = add(cmos_nor, xs, ys, 0)
print(show(writes), "answer")


import math


def inverter(v):
    """Drops steeply in the middle. v: 0.0 to 1.0"""
    return 1 / (1 + math.exp(12 * (v - 0.5)))


def chain(v, stages):
    seen = [v]
    for _ in range(stages):
        v = inverter(v)
        seen.append(v)
    return seen


# Needs: chain, just above

for start in (0.05, 0.30, 0.45):
    seen = chain(start, 6)
    print(" ".join(f"{v:.2f}" for v in seen))


# Needs: chain from Section 7.3

def stages_to_decide(start):
    """Stages until it is below 0.01 or above 0.99"""
    for n, v in enumerate(chain(start, 60)):
        if v <= 0.01 or v >= 0.99:
            return n
    return "never decides"


# Needs: stages_to_decide, just above

for gap in (0.1, 0.01, 0.0001, 0.00000001, 0):
    n = stages_to_decide(0.5 + gap)
    print(f"off center by {gap:<8g} {n}")


# ============================================================
# Chapter 8: Blocks in a Game
# ============================================================

# Needs: add, to_bits, and show from Chapter 1

def torch(*inputs):
    """Inputs are (value, arrival time in 0.1 s)"""
    value = 0 if any(v for v, t in inputs) else 1
    return value, max(t for v, t in inputs) + 1


xs = [(b, 0) for b in to_bits(5)]
ys = [(b, 0) for b in to_bits(3)]
writes, carries = add(torch, xs, ys, (0, 0))
print(show([v for v, t in writes]), "answer")
last = max(t for v, t in writes)
print("last place settled at", last / 10, "seconds")


def travel(blocks, repeater_every=None):
    """Strength after crossing blocks of dust"""
    power = 15
    for n in range(1, blocks + 1):
        power = max(0, power - 1)
        if repeater_every and n % repeater_every == 0:
            power = 15 if power > 0 else 0
    return power


# Needs: travel, just above

print("blocks   dust only   repeater every 10")
for blocks in (5, 14, 15, 40):
    plain, fixed = travel(blocks), travel(blocks, 10)
    print(f"{blocks:>6} {plain:>11} {fixed:>19}")


# ============================================================
# Chapter 9: Keeping 0 and 1 Apart
# ============================================================

import random


def send(stages, restore, rng):
    v = 1.0
    for _ in range(stages):
        v += rng.uniform(-0.2, 0.2)
        if restore:
            v = 1.0 if v >= 0.5 else 0.0
    return v >= 0.5


# Needs: send, just above

rng = random.Random(1)
for restore in (False, True):
    ok = sum(send(50, restore, rng)
             for _ in range(1000))
    name = "restored" if restore else "as is"
    print(f"{ok:>4} of 1000 arrived, {name}")


def shared_voltage(count):
    """Share of the voltage with count relays on"""
    # in parallel, the resistance goes down
    relays = 20 / count
    return relays / (relays + 1)


for count in (1, 2, 4, 6):
    v = shared_voltage(count)
    state = "turns on" if v >= 0.8 else "no guarantee"
    print(f"{count} at once: {v:.0%}, {state}")


# ============================================================
# Chapter 10: Throwing Away the Material
# ============================================================

def add_one(tape):
    """Start at the right end and follow the rules"""
    rules = {"1": ("0", "left"), "0": ("1", "stop")}
    cells, place, steps = list(tape), len(tape) - 1, 0
    while place >= 0:
        cells[place], move = rules[cells[place]]
        steps += 1
        if move == "stop":
            break
        place -= 1
    return "".join(cells), steps


# Needs: add_one, just above

tape = "0101"
for _ in range(3):
    tape, steps = add_one(tape)
    print(tape, "steps:", steps)


# Needs: add, to_bits, and show from Chapter 1

# choose the first
ONE = lambda a: lambda b: a
# choose the second
ZERO = lambda a: lambda b: b


def pure_nor(p, q):
    """ONE only if both are ZERO. No if, no numbers"""
    return p(ZERO)(q(ZERO)(ONE))


def look(p):
    """Turn it into a number, for us to read"""
    return p(1)(0)


# Needs: the functions just above

xs = [ONE if b else ZERO for b in to_bits(5)]
ys = [ONE if b else ZERO for b in to_bits(3)]
writes, carries = add(pure_nor, xs, ys, ZERO)
print(show([look(p) for p in writes]), "answer")


def times(n):
    """Make a function that applies f n times"""
    def number(f):
        def run(x):
            for _ in range(n):
                x = f(x)
            return x
        return run
    return number


# Needs: times, just above

plus = lambda m, n: lambda f: lambda x: m(f)(n(f)(x))
eight = plus(times(5), times(3))
print(eight(lambda k: k + 1)(0))
print(eight(lambda s: s + "|")(""))


def swap(pair):
    a, b = pair
    return b, a


print(swap(("proof of A", "proof of B")))
