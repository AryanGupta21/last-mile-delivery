// Pure cost/emission arithmetic (no DOM). Unit-tested in dashboard/tests/calc.test.mjs
// All inputs are per-month or per-km; every result is "model result under stated assumptions".

export function monthlyKm(dailyKm, daysPerMonth) { return dailyKm * daysPerMonth; }

// Energy cost for a petrol vehicle: km / (km per litre) * INR per litre
export function petrolEnergyCost(km, kmPerL, pricePerL) { return km / kmPerL * pricePerL; }
// CNG vehicle: km / (km per kg) * INR per kg
export function cngEnergyCost(km, kmPerKg, pricePerKg) { return km / kmPerKg * pricePerKg; }
// EV: km * Wh/km / 1000 / (1 - loss) * INR per kWh. `loss` = charging loss fraction (0 = Wh/km measured at the wall)
export function evEnergyKwh(km, whPerKm, loss = 0) { return km * whPerKm / 1000 / (1 - loss); }
export function evEnergyCost(km, whPerKm, tariff, loss = 0) { return evEnergyKwh(km, whPerKm, loss) * tariff; }

export function co2PetrolKg(km, kmPerL, kgPerL) { return km / kmPerL * kgPerL; }
// grid factor in t/MWh == kg/kWh
export function co2EvKg(km, whPerKm, gridKgPerKwh, loss = 0) { return evEnergyKwh(km, whPerKm, loss) * gridKgPerKwh; }

export function scenario(p) {
  const km = monthlyKm(p.dailyKm, p.daysPerMonth);
  const base = p.baseline; // {type:'petrol'|'cng', kmPer, price, maintPerKm, kgCo2PerUnit|null, purchase|null}
  const baseEnergy = base.type === "petrol" ? petrolEnergyCost(km, base.kmPer, base.price) : cngEnergyCost(km, base.kmPer, base.price);
  const baseMaint = km * base.maintPerKm;
  const evEnergy = evEnergyCost(km, p.ev.whPerKm, p.ev.tariff, p.ev.loss || 0);
  const evMaint = km * p.ev.maintPerKm;
  const baseMonthly = baseEnergy + baseMaint;
  const evMonthly = evEnergy + evMaint;
  const savingMonthly = baseMonthly - evMonthly;
  const out = {
    km, baseEnergy, baseMaint, baseMonthly, evEnergy, evMaint, evMonthly, savingMonthly,
    savingAnnual: savingMonthly * 12,
    baseShare: p.earningsMonthly ? baseMonthly / p.earningsMonthly : null,
    evShare: p.earningsMonthly ? evMonthly / p.earningsMonthly : null,
    co2Base: base.kgCo2PerUnit != null && base.type === "petrol" ? co2PetrolKg(km, base.kmPer, base.kgCo2PerUnit) : null,
    co2Ev: co2EvKg(km, p.ev.whPerKm, p.gridKgPerKwh, p.ev.loss || 0),
    payback: null, premium: null
  };
  out.co2Saving = out.co2Base != null ? out.co2Base - out.co2Ev : null;
  if (base.purchase != null && p.ev.purchase != null) {
    out.premium = p.ev.purchase - base.purchase - (p.incentive || 0);
    out.payback = out.premium <= 0 ? 0 : (savingMonthly > 0 ? out.premium / savingMonthly : Infinity);
  }
  return out;
}

// Break-even km/day: parity = F / (D * s)  (reports/simulation_methods.md)
// F annual EV fixed premium (INR/yr), D working days per year, s per-km variable saving (INR/km)
export function breakEvenKmPerDay(F, D, s) {
  if (s <= 0) return F > 0 ? null : 0; // no positive crossing
  if (F <= 0) return 0;
  return F / (D * s);
}
