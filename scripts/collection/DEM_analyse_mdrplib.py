"""DEM track: summarise the 10 base Grubhub MDRP instances (Reyes et al. 2018).
Outputs per-instance stats: orders, hourly arrival profile (share by clock hour, minute 0 = start of day),
preparation time (ready - placement) moments/percentiles and lognormal/gamma MoM fits, and instance parameters.
Usage: python3 -I DEM_analyse_mdrplib.py <instances_dir>"""
import sys, os, csv, math, statistics as st, json
root = sys.argv[1]
allprep, allhours = [], {}
res = {}
def pct(xs, p):
    xs = sorted(xs); k = (len(xs)-1)*p; f = math.floor(k); c = math.ceil(k)
    return xs[f] + (xs[c]-xs[f])*(k-f)
for d in sorted(os.listdir(root)):
    p = os.path.join(root, d)
    if not os.path.isdir(p): continue
    rows = list(csv.DictReader(open(os.path.join(p, "orders.txt")), delimiter="\t"))
    par = list(csv.reader(open(os.path.join(p, "instance_parameters.txt")), delimiter="\t"))[1]
    cour = list(csv.DictReader(open(os.path.join(p, "couriers.txt")), delimiter="\t"))
    nrest = sum(1 for _ in open(os.path.join(p, "restaurants.txt"))) - 1
    pl = [int(r["placement_time"]) for r in rows]; prep = [int(r["ready_time"]) - int(r["placement_time"]) for r in rows]
    allprep += prep
    hrs = {}
    for t in pl: hrs[t//60] = hrs.get(t//60, 0) + 1
    for h, c in hrs.items(): allhours[h] = allhours.get(h, 0) + c
    # dispersion of 10-min counts within the 2 busiest hours (Poisson => ~1)
    top = sorted(hrs, key=hrs.get, reverse=True)[:2]
    bins = {}
    for t in pl:
        if t//60 in top: bins[t//10] = bins.get(t//10, 0) + 1
    cnts = [bins.get(b, 0) for h in top for b in range(h*6, h*6+6)]
    disp = st.pvariance(cnts)/st.mean(cnts)
    m, s = st.mean(prep), st.pstdev(prep)
    sig2 = math.log(1 + (s/m)**2)
    res[d] = dict(orders=len(rows), restaurants=nrest, couriers=len(cour), first=min(pl), last=max(pl),
        params=dict(zip(["m_per_min","pickup_svc","dropoff_svc","target_ctd","max_ctd","pay_order","pay_hour"], par)),
        hourly_share={h: round(hrs[h]/len(rows), 3) for h in sorted(hrs)},
        peak_hour=max(hrs, key=hrs.get), peak_share=round(max(hrs.values())/len(rows), 3),
        peak_to_mean_hourly=round(max(hrs.values())/st.mean(hrs.values()), 2),
        dispersion_10min_peak=round(disp, 2),
        prep=dict(mean=round(m, 2), sd=round(s, 2), min=min(prep), p10=pct(prep, .1), median=pct(prep, .5), p90=pct(prep, .9), max=max(prep),
                  lognorm_mu=round(math.log(m) - sig2/2, 3), lognorm_sigma=round(math.sqrt(sig2), 3),
                  gamma_shape=round((m/s)**2, 2), gamma_scale=round(s*s/m, 2)))
for d, r in res.items():
    print(d, json.dumps({k: v for k, v in r.items() if k != "hourly_share"}))
    print("   hourly:", r["hourly_share"])
m, s = st.mean(allprep), st.pstdev(allprep)
print("POOLED prep n=%d mean=%.2f sd=%.2f p10=%s med=%s p90=%s min=%d max=%d" % (len(allprep), m, s, pct(allprep,.1), pct(allprep,.5), pct(allprep,.9), min(allprep), max(allprep)))
sig2 = math.log(1+(s/m)**2); print("  lognormal mu=%.3f sigma=%.3f ; gamma k=%.2f theta=%.2f" % (math.log(m)-sig2/2, math.sqrt(sig2), (m/s)**2, s*s/m))
tot = sum(allhours.values()); print("POOLED hourly share:", {h: round(allhours[h]/tot, 3) for h in sorted(allhours)})
