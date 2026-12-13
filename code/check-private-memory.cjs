// Node.js 18+. Run with node check-private-memory.cjs.
// Finite identities only. No code construction or asymptotic simulation.
'use strict';
const assert = require('node:assert/strict');

// Real amplitudes, bit masks A=1 and B=2 for the two processor wires,
// E=4 for hostile memory and R=8 for an untouched reference.
// X^x Z^z represents all Paulis up to a global phase.
const dim = 16;
const bits = n => n ? 1 + bits(n & (n - 1)) : 0;
const init = Array.from({length: dim}, (_, i) =>
  !!(i&1) === !!(i&8) && !!(i&2) === !!(i&4) ? 0.5 : 0);
function pauli(v, x, z) {
  return v.map((_, i) => (bits((i ^ x) & z) % 2 ? -1 : 1) * v[i ^ x]);
}
function pad(v, key, inverse = false) {
  const x = key & 3, z = key >> 2;
  const sign = inverse && bits(x & z) % 2 ? -1 : 1;
  return pauli(v, x, z).map(a => a * sign);
}
const swap = v => v.map((_, i) => v[(i & 12) | ((i & 1)<<1) | ((i & 2)>>1)]);
const resetA = (v, r) => v.map((_, i) => i & 1 ? 0 : v[i | r]);

// The two summands in each attack anticommute, so their normalized
// sum is unitary. Their ordered memory factors are X_E and (X_E+Z_E)/sqrt(2).
// After the first unitary a binary weak measurement on E gives j.
// Its effects sum to identity. The next attack uses that private j.
function attack(v, tick, j, term) {
  const x = pauli(v, 2|4, 0), z = pauli(v, 2, 4);
  const a = tick === 1 ? x : x.map((t,i) => (t+z[i])/Math.sqrt(2));
  const b = pauli(v, 0, 2);
  return a.map((value, i) => {
    const sign = tick === 2 && j ? -1 : 1;
    const amp = (term === 1 ? 0 : value) + (term === 0 ? 0 : sign * b[i]);
    const weak = tick === 2 ? 1 : (Number(!!(i & 4)) === j ? 0.8 : 0.6);
    return amp * weak / Math.sqrt(2);
  });
}
const blank = () => Array.from({length: 2}, () => Array(dim * dim).fill(0));
const fresh = blank(), mixture = blank(), reused = blank();
function add(output, j, v, weight) {
  v.forEach((a, i) => v.forEach((b, k) => {output[j][dim*i+k] += weight*a*b;}));
}
for (const j of [0,1]) for (const r of [0,1]) {
  // First tick relocates A to B. The second resets A and idles B.
  // No reset label r is exposed. Compare subnormalized joint operators
  // separately for each j, retaining E and R rather than tracing them away.
  for (let p = 0; p < 16; ++p) for (let q = 0; q < 16; ++q) {
    let v = attack(pad(swap(init), p), 1, j);
    v = attack(pad(resetA(pad(v, p, true), r), q), 2, j);
    v = pad(v, q, true);
    add(fresh, j, v, 1/256);
    if (p === q) add(reused, j, v, 1/16);
  }
  for (const a of [0,1]) for (const b of [0,1]) {
    const v = attack(swap(init), 1, j, a);
    add(mixture, j, attack(resetA(v, r), 2, j, b), 1);
  }
}
function err(x, y) {
  const entries = y.flat();
  return Math.max(...x.flat().map((v, i) => Math.abs(v-entries[i])));
}
const trace = a => a.reduce((total, branch) =>
  total + branch.reduce((s, x, i) => s + (i % (dim+1) === 0 ? x : 0), 0), 0);
for (const a of [fresh, mixture, reused]) assert(Math.abs(trace(a)-1) < 1e-12);
assert(err(fresh, mixture) < 1e-12);
assert(err(reused, mixture) > 1e-4);

// Exhaust all attacks on a reused hidden four-subset of a 12-site pool
// inside 16 wires. A slot fails at two or more distinct active hits.
// The union bound only needs uniform marginals, not independent placements.
function masks(n, k) {
  return Array.from({length: 1<<n}, (_, i) => i).filter(i => bits(i) === k);
}
const locations = masks(12,4), supports = masks(16,2);
let maxBad = 0, maxRepeated = 0;
for (const first of supports) for (const next of supports) {
  let bad = 0;
  for (const a of locations) if ((a & first) === first || (a & next) === next) ++bad;
  maxBad = Math.max(maxBad, bad);
  if (first === next) maxRepeated = Math.max(maxRepeated, bad);
}
assert.equal(maxRepeated, 45);
assert.equal(maxBad, 89);
assert(maxBad/locations.length <= 2*6*(2/12)**2);
// Extra depolarization on R=3 of N=6 sites. Condition on the full
// six-letter Pauli word produced by choosing the subset then twirling
// uniformly there. The guard pair is a deterministic function of the word.
const words = new Map();
for (const set of masks(6,3)) {
  const sites = [0,1,2,3,4,5].filter(i => set & (1<<i));
  for (let code = 0; code < 64; ++code) {
    let word = 0;
    sites.forEach((site, j) => {word |= ((code >> (2*j)) & 3) << (2*site);});
    if (!words.has(word)) words.set(word, []);
    words.get(word).push(set);
  }
}
const choose = (n,k) => masks(n,k).length;
let histories = 0;
for (const [word, sets] of words) {
  let support = 0;
  for (let j = 0; j < 6; ++j) if ((word >> (2*j)) & 3) support |= 1<<j;
  const expected = masks(6,3).filter(a => (a & support) === support);
  assert.deepEqual(sets, expected); // every compatible subset occurs exactly once
  const guard = (1 << (word % 6)) | (1 << ((word+1) % 6));
  const required = bits(guard | support);
  assert.equal(sets.filter(a => (a & guard) === guard).length,
    choose(6-required, 3-required));
  histories += sets.length;
}
assert.equal(histories, 1280);
assert.equal(words.size, 694);
console.log({
  depolarizationHistories: histories, distinctPauliWords: words.size,
  padPairs: 256, privateOutcomes: 2, maxEntryError: err(fresh, mixture),
  reusedKeyError: err(reused, mixture), placements: locations.length,
  supportPairs: supports.length ** 2, maxRepeated, maxBad,
  unionBound: 2*6*(2/12)**2
});
