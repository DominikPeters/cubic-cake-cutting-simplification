// Run with node proposals/directed/check_approx.mjs.
// Finite identities and examples for approx.md. No oracle simulation is needed.
function checkApprox() {
  let checks = 0;
  function verify(test, message) {
    ++checks;
    if (!test) throw new Error(message);
  }
  function near(a, b, message, tol = 1e-11) {
    verify(Math.abs(a - b) <= tol * Math.max(1, Math.abs(a), Math.abs(b)), message);
  }
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1];
  const sub = (a, b) => [a[0] - b[0], a[1] - b[1]];
  const sq = a => dot(a, a);
  const sum = a => a.reduce((x, y) => x + y, 0);

  const p = 192, b = 2, gap = 1 / 8;
  const d = gap / 16, eta = d / (100 * p ** 2);
  const theta = y => 1 + eta * sq(y) / 2;
  for (const a of [[0, 0], [1, 2], [p, p], [7, 1 / 4]]) {
    for (const z of [[1, 0], [0, p], [2, 1 / 2]]) {
      near(theta(z) + eta * dot(sub(a, z), z), theta(a) - eta * sq(sub(a, z)) / 2,
           "fixed point identity");
    }
  }

  // Each reader takes two goods of its favored sign. Check the marginal
  // prices on every good, the pairwise margins and the resulting cut.
  const side = i => i < p / 2 ? 0 : 1;
  const sign = g => g < p ? 0 : 1;
  const value = (i, g) => (1 + (side(i) === sign(g) ? 1 : -1) * gap / 4) / (2 * p);
  const y = i => side(i) === 0 ? [2, 0] : [0, 2];
  const grant = (i, j) => value(i, 2 * j) + value(i, 2 * j + 1);
  const slope = (i, g) => theta(y(i)) * value(i, g) / grant(i, i) - eta * y(i)[sign(g)];
  const delta = eta / (2 ** 16 * p ** 3);
  for (let i = 0; i < p; ++i) {
    for (let g = 0; g < 2 * p; ++g) {
      verify(slope(i, g) <= slope(Math.floor(g / 2), g) + 1e-13, "supporting price");
    }
    for (let j = 0; j < p; ++j) {
      const margin = grant(i, i) - grant(i, j);
      verify(margin >= eta * sq(sub(y(i), y(j))) / (4 * p), "EF margin");
      verify((margin < delta) === (side(i) === side(j)), "vulnerable graph");
    }
  }
  verify(2 * p <= 5 * p, "support size");
  verify(Math.sqrt(8 * p * delta / eta) < 1 / (64 * p), "edge length with additive error");
  verify(p / (p - b) + 1 / 64 < 2, "large component quantity");
  verify(1 / 64 + b * (2 / p + delta) < 1 / 8, "large component contradiction");

  // Public cells of the lower bound. Increase the gap for these floating
  // point tests so that the two listed means stay numerically distinct.
  const smallGap = 1 / (1000 * p);
  const goods = Array.from({length: 2 * p}, (_, g) => ({
    s: g < p ? 1 : -1,
    w: g % p < p / 3 ? 3 / (4 * p) : 3 / (8 * p)
  }));
  const levels = [-1, 1];
  const mass = (t, a) => (1 + t * a * smallGap) / 2;
  const bands = levels.flatMap(a => goods.map(({w}) => mass(1, a) * w));
  near(sum(bands), 1, "band masses");
  verify(Math.max(...bands) <= 1 / p, "single band mass");
  for (const t of levels) {
    for (const a of levels) {
      near(sum(goods.map(({s}) => (1 + a * s / 4) / (2 * p))), 1, "conditional masses");
    }
    for (const {s, w} of goods) {
      near(sum(levels.map(a => mass(1, a) * w)), w, "unlisted measured good");
      const listed = sum(levels.map(a => mass(t, a) * (1 + s * a / 4) / (2 * p)));
      near(listed, (1 + t * s * smallGap / 4) / (2 * p), "listed measured good");
    }
  }
  for (let q = 0; q <= 8 * p; ++q) {
    verify(Math.abs(q * 3 / (16 * p) - 1 / p) - smallGap > 1 / (20 * p), "whole band gap");
  }
  verify(3 * (p - 2 * b) / (8 * p) - eta * p > 1 / 4, "price floor");
  verify(p / 12 > 2 * b, "a type costs more than the listed budgets");
  const regularization = 1 / (1600 * p ** 20); // eta * p^2 at the actual gap
  verify(2 * regularization / ((1 - regularization) * p) < p ** -6, "utility error");
  const m = Math.floor((p - 2 * b) / 2) - 1;
  const sigma = 2 ** -Math.ceil(Math.log2(p));
  verify((1 + 2 * m / sigma) * 6 * p ** -5 < 1e-3, "aggregate error");

  for (const shares of [[0, 1], [1 / 3, 2 / 3], [0.2, 0.3, 0.4, 0.1]]) {
    const count = 2 ** shares.length;
    let expected = 0;
    for (let mask = 0; mask < count; ++mask) {
      const z = sum(shares.filter((_, j) => (mask >> j) & 1));
      expected += z * (1 - z) / count;
      const after = shares.map((x, j) => x * (1 + z - ((mask >> j) & 1)));
      near(sum(after), 1, "tilt keeps mass");
      near(z - sum(after.filter((_, j) => (mask >> j) & 1)), z * (1 - z), "tilt loss");
    }
    near(expected, (1 - sum(shares.map(x => x * x))) / 4, "coin expectation");
    verify(expected + 1e-14 >= (1 - Math.max(...shares)) / 4, "nonmajority lower bound");
  }
  verify(((1 / 20 - 1e-3) / 2 - 1 / 100) / 4 > 0.003, "terminal tilt contradiction");
  return checks + " finite checks passed";
}
console.log(checkApprox());
