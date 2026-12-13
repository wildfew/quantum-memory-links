// Run with node check_routes.cjs. No packages or external inputs.
// This finite check illustrates Appendix C.2. The proof is independent of it.
'use strict';
const assert = require('node:assert/strict');

function* permutations(xs) {
  if (!xs.length) yield [];
  for (const x of xs) {
    for (const tail of permutations(xs.filter(y => y !== x))) yield [x, ...tail];
  }
}
function arm(path, port) {
  const i = path.indexOf(port);
  return path.length - i >= i + 1 ? path.slice(i) : path.slice(0, i + 1).reverse();
}
function sortPath(state, path, target) {
  const ticks = [];
  for (let t = 0; t < 2 * path.length; ++t) {
    const pairs = [];
    for (let i = t % 2; i + 1 < path.length; i += 2) {
      const [j,k] = path.slice(i, i+2);
      if (target.indexOf(state[j]) > target.indexOf(state[k])) {
        pairs.push([j,k]);
        [state[j],state[k]] = [state[k],state[j]];
      }
    }
    ticks.push({swap: true, pairs});
  }
  assert.deepEqual(path.map(i => state[i]), target);
  return ticks;
}
function route(H, leftPort, rightPort, target) {
  const slots = Array.from({length:2*H}, (_,i) => i);
  const state = [...slots], ticks = [];
  const L = slots.slice(0,H), R = slots.slice(H);
  const A = arm(L,leftPort), B = arm(R,rightPort);
  function both(left,right) {
    const x = sortPath(state,L,left), y = sortPath(state,R,right);
    ticks.push(...x.map((t,i) => ({swap:true, pairs:t.pairs.concat(y[i].pairs)})));
  }
  const X = L.filter(x => target.indexOf(x) >= H);
  const Y = R.filter(y => target.indexOf(y) < H);
  assert.equal(X.length,Y.length);
  while (X.length) {
    const j = Math.min(X.length, Math.ceil(H/2));
    function placement(path, side, selected) {
      const rest = path.map(i => state[i]).filter(x => !selected.includes(x));
      return path.map(i => side.slice(0,j).includes(i) ? selected[side.indexOf(i)] : rest.shift());
    }
    both(placement(L,A,X.splice(0,j)), placement(R,B,Y.splice(0,j)));
    const segment = A.slice(0,j).reverse().concat(B.slice(0,j));
    ticks.push(...sortPath(state, segment, segment.map(i => state[i]).reverse()));
  }
  both(target.slice(0,H),target.slice(H));
  assert.deepEqual(state,target);
  assert(ticks.length <= 14*H);
  return ticks;
}
function check(H,l,r,ticks,expectedPairs) {
  const state = Array.from({length:2*H}, (_,i) => i), actualPairs = [];
  for (const tick of ticks) {
    assert.equal(new Set(tick.pairs.flat()).size, 2*tick.pairs.length);
    for (const [j,k] of tick.pairs) {
      assert((Math.abs(k-j)===1 && Math.max(k,j)!==H) ||
             (j===l && k===r) || (k===l && j===r));
      if (tick.swap) [state[j],state[k]] = [state[k],state[j]];
      else actualPairs.push([state[j],state[k]]);
    }
  }
  assert(state.every((v,i) => v===i));
  assert.deepEqual(actualPairs,expectedPairs);
}
// Track one support from every site at every cut. At a gate, both operands
// may acquire the incoming support. At a SWAP, supports exchange places.
let peak = 0, intervals = 0;
function spread(H,ticks) {
  for (let i=0; i<ticks.length; ++i) {
    const sources = Array.from({length:2*H}, (_,j) => 1<<j);
    for (const tick of ticks.slice(i)) {
      for (const [j,k] of tick.pairs) {
        if (tick.swap) [sources[j],sources[k]] = [sources[k],sources[j]];
        else sources[j] = sources[k] = sources[j] | sources[k];
      }
      for (let bit=1; bit<(1<<(2*H)); bit*=2) {
        const size = sources.filter(mask => mask & bit).length;
        assert(size<=2);
        peak = Math.max(peak,size);
      }
      ++intervals;
    }
  }
}
let routed=0, layers=0;
for (let H=1; H<=3; ++H) {
  const slots = Array.from({length:2*H}, (_,i) => i);
  const L = slots.slice(0,H), R = slots.slice(H);
  for (const l of L) for (const r of R) {
    for (const target of permutations(slots)) {
      const ticks = route(H,l,r,target);
      check(H,l,r,[...ticks,...ticks.reverse()],[]);
      ++routed;
    }
    // Every perfect cross-group matching, with the odd leftover at the ports.
    for (const dest of permutations(R)) {
      const wanted = L.map(i => [i,dest[i]]), ticks = [];
      const adjacent = [];
      for (const path of [L,R]) {
        for (let i=0; i+1<H; i+=2) adjacent.push(path.slice(i,i+2));
      }
      let first = 0;
      for (const pairs of [adjacent, H%2 ? [[l,r]] : []]) {
        if (!pairs.length) continue;
        const target = Array(2*H).fill(null);
        for (const [j,k] of pairs) [target[j],target[k]] = wanted[first++];
        const rest = slots.filter(x => !target.includes(x));
        const forward = route(H,l,r,target.map(x => x ?? rest.shift()));
        ticks.push(...forward,{swap:false,pairs},...forward.reverse());
      }
      assert(ticks.length<=58*H);
      check(H,l,r,ticks,wanted);
      spread(H,ticks);
      spread(H,ticks.reverse());
      ++layers;
    }
  }
}
assert.deepEqual([routed, layers, intervals, peak], [6578, 63, 121978, 2]);
console.log(JSON.stringify({H:[1,2,3],routed,layers,intervals,peak}));
