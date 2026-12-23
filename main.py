
import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

RH2, G0 = 4124.0, 9.80665
CP_T = [20, 300, 1000, 2000, 2500, 3000, 3200]                  # K
CP_V = [10000, 14300, 15000, 17000, 17900, 18500, 18800]        # J/kg/K (approx.)

def isp(Tc, area_ratio=200.0, nozzle_eff=0.95):
    cp = np.interp(Tc, CP_T, CP_V)
    g = cp / (cp - RH2)
    def eps(pr):   # area ratio for pressure ratio pe/pc
        return ((2/(g+1))**(1/(g-1)) /
                np.sqrt((g+1)/(g-1) * pr**(2/g) * (1 - pr**((g-1)/g))))
    pr = brentq(lambda p: eps(p) - area_ratio, 1e-8, 0.3)
    cf_v = np.sqrt(2*g/(g-1) * RH2*Tc * (1 - pr**((g-1)/g)))    # exit velocity
    cstar = np.sqrt(RH2*Tc/g) * ((g+1)/2)**((g+1)/(2*(g-1)))
    return nozzle_eff * (cf_v + pr*area_ratio*cstar) / G0       # vacuum Isp, s

def reactor_power(thrust, Tc):
    mdot = thrust / (isp(Tc) * G0)
    T = np.linspace(20, Tc, 500)
    return mdot, mdot * (np.trapezoid(np.interp(T, CP_T, CP_V), T) + 4.5e5)

# ---------- Mission: 400 km LEO -> elliptical Mars orbit (Hohmann) ----------
MU_S, AU = 1.327e20, 1.496e11
MU_E, MU_M = 3.986e14, 4.283e13

def delta_vs():
    r1, r2 = AU, 1.524*AU
    a = (r1 + r2) / 2
    vinf1 = np.sqrt(MU_S*(2/r1 - 1/a)) - np.sqrt(MU_S/r1)
    vinf2 = np.sqrt(MU_S/r2) - np.sqrt(MU_S*(2/r2 - 1/a))
    rp = 6778e3
    dv1 = np.sqrt(vinf1**2 + 2*MU_E/rp) - np.sqrt(MU_E/rp)
    rpm, ram = 3640e3, 37200e3
    dv2 = np.sqrt(vinf2**2 + 2*MU_M/rpm) - np.sqrt(2*MU_M*(1/rpm - 1/(rpm+ram)))
    return dv1, dv2, np.pi*np.sqrt(a**3/MU_S)/86400

def stage(payload, Isp, engine, tank_frac, dv):
    R = np.exp(dv / (Isp*G0))
    if tank_frac*(R-1) >= 1:
        return np.nan, np.nan
    mp = (payload + engine) * (R-1) / (1 - tank_frac*(R-1))
    return mp, payload + engine + (1+tank_frac)*mp              # propellant, initial mass

if __name__ == "__main__":
    dv1, dv2, days = delta_vs()
    dv = (dv1 + dv2) * 1.05                                     # 5% margin
    Tc, F, payload = 2700.0, 333e3, 60e3                        # K, N, kg
    mdot, P = reactor_power(F, Tc)
    print(f"Isp={isp(Tc):.0f} s, H2 flow={mdot:.1f} kg/s, reactor power={P/1e6:.0f} MWt")
    print(f"dv depart={dv1:.0f}, capture={dv2:.0f}, total+margin={dv:.0f} m/s, transit={days:.0f} d")
    systems = {"NTP": (isp(Tc), 12e3, 0.20), "Chemical LOX/LH2": (450, 3e3, 0.10)}
    for name, args in systems.items():
        mp, m0 = stage(payload, *args, dv)
        extra = f", burn {mp/mdot/60:.0f} min" if name == "NTP" else ""
        print(f"{name}: propellant {mp/1e3:.0f} t, initial mass {m0/1e3:.0f} t{extra}")

    fig, (a, b, c) = plt.subplots(1, 3, figsize=(15, 4.5))
    T = np.linspace(2000, 3200, 60)
    for e in (100, 200, 300):
        a.plot(T, [isp(t, e) for t in T], label=f"Area ratio {e}")
    a.set(xlabel="Chamber temperature (K)", ylabel="Isp (s)", title="Engine performance")
    d = np.linspace(3000, 8000, 100)
    for name, args in systems.items():
        b.plot(d/1000, [stage(payload, *args, x)[1]/1e3 for x in d], label=name)
    b.set(xlabel="Delta-v (km/s)", ylabel="Initial mass (t)", title="Mass vs delta-v")
    pl = np.linspace(10e3, 120e3, 50)
    for name, args in systems.items():
        c.plot(pl/1e3, [stage(p, *args, dv)[1]/1e3 for p in pl], label=name)
    c.set(xlabel="Payload (t)", ylabel="Initial mass (t)", title="Mass vs payload")
    for ax in (a, b, c):
        ax.legend(); ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig("ntp_results.png", dpi=140)
