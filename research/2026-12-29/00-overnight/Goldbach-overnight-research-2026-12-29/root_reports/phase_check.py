"""Finite numerical check of Stirling corrections and the Beta kernel obstruction.
Uses synthetic ordinates, not an uploaded zeta-zero dataset. No numerical test
is used as a proof. Requires mpmath.
"""
import mpmath as mp

mp.mp.dps = 60
N = mp.mpf(10)**6
for a, b in [(14, 21), (100, 120), (1000, 1300), (10000, 10001)]:
    t, u = mp.mpf(a), mp.mpf(b)
    z, w = mp.mpf("0.5") + 1j*t, mp.mpf("0.5") + 1j*u
    S = t+u
    exact = mp.loggamma(z)+mp.loggamma(w)-mp.loggamma(z+w)+(z+w-1)*mp.log(N)
    phi = S*mp.log(N)+t*mp.log(t/S)+u*mp.log(u/S)-mp.pi/4
    delta = 1/(24*t)+1/(24*u)+1/(12*S)
    err = lambda phase: mp.arg(mp.exp(1j*(mp.im(exact)-phase)))
    det_normalized = 1 - 1/abs(mp.gamma(1+1j*(t-u)))**2
    print(a,b,mp.nstr(err(phi),10),mp.nstr(err(phi+delta),10),mp.nstr(det_normalized,7))
    assert det_normalized < 0
    assert abs(err(phi+delta)) < abs(err(phi))
