"""Independent checks of the seven numerical prompts and the balanced phasors."""
from cmath import phase, rect
from math import cos, degrees, isclose, pi, radians, sin, sqrt


def check(actual, expected, tolerance=0.00051):
    assert isclose(actual, expected, abs_tol=tolerance), (actual, expected)


# Sample a full cycle to check the mean, RMS and power factor independently.
angles = [2*pi*k/10000 for k in range(10000)]
mean = sum(abs(sin(t)) for t in angles)/len(angles)
rms = sqrt(sum(sin(t)**2 for t in angles)/len(angles))
check(rms/mean, 1.111)
check(1/rms, 1.414)
power = sum(300*sin(t+radians(15))*25*sin(t-radians(30))
            for t in angles)/len(angles)
check(power/(300*25/2), 0.7071)
check(250*sin(100*pi*0.010), 0)
check(250*sin(100*pi*0.013), -202.25, 0.005)

# Use complex current and conjugate power with RMS voltages.
for voltage, omega, resistance, inductance, capacitance, expected in [
    (311/sqrt(2), 314, 5, 0.02, 0, (27.395, 0.6229, 3752.46, 4713.09)),
    (280/sqrt(2), 314, 5, 0.025, 0, (21.273, 0.5372, 2262.69, 3552.43)),
    (20/sqrt(2), 300, 3, 0.025, 0, (1.751, 0.3714, 9.20, 22.99)),
    (200, 100*pi, 7, 0.03, 0.0001, (8.520, 0.2982, 508.13, -1626.47)),
]:
    zl = 1j*omega*inductance
    zc = 1/(1j*omega*capacitance) if capacitance else 0
    current = voltage/(resistance+zl+zc)
    power = voltage*current.conjugate()
    check(abs(current), expected[0])
    check(power.real/abs(power), expected[1], 0.00005)
    check(power.real, expected[2], 0.005)
    check(power.imag, expected[3], 0.005)
    check(abs(current*resistance+current*zl+current*zc), voltage)
    if capacitance:
        check(abs(current*zl), 80.30, 0.005)
        check(abs(current*zc), 271.20, 0.005)
        check(abs(power), 1704, 0.01)
    elif resistance == 3:
        check(abs(current)*sqrt(2), 2.476)
        check(degrees(phase(current)), -68.20, 0.005)
    elif inductance == 0.02:
        check(abs(current)*sqrt(2), 38.743)
        check(abs(current*zl), 172.04, 0.005)
        check(abs(current*resistance), 136.98, 0.005)

# RC inverse problem checked by applying the supply to the reported load.
current = 120/(25+1/(1j*100*pi*58.35884e-6))
check(abs(current), 2)
check(120*current.real, 100)
check(cos(phase(current)), 0.4167)
assert phase(current) > 0

# Positive sequence, separately referenced star voltages and delta currents.
phases = [rect(1, radians(a)) for a in (0, -120, 120)]
for i, value in enumerate(phases):
    for step, angle in [(1, 30), (-1, -30)]:
        ratio = (value-phases[(i+step) % 3])/value
        check(abs(ratio), sqrt(3))
        check(degrees(phase(ratio)), angle)
print('AC numerical and phasor checks passed')
