import { runReplications } from "./sim.js";
self.onmessage = e => {
  const { params, reps, seed } = e.data;
  const res = runReplications(params, reps, seed, (i, n) => { if (i % 5 === 0 || i === n) self.postMessage({ progress: i / n }); });
  self.postMessage({ done: true, summary: res.summary, ordersMean: res.ordersMean, reps });
};
