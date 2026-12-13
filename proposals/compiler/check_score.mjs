// Independent count and one-use regression check. Run with Node.js 18+.
function checkR1(csv, plan, overlays) {
  function check(value, message) {
    if (!value) throw Error(message)
  }
  function parse(line) {
    const cells = []
    let field = "", quoted = false
    for (let i = 0; i < line.length; i++) {
      const c = line[i]
      if (c === '"') {
        if (quoted && line[i+1] === '"') { field += c; i++ }
        else quoted = !quoted
      } else if (c === "," && !quoted) {
        cells.push(field)
        field = ""
      } else field += c
    }
    cells.push(field)
    check(cells.length === 6 && !quoted, "malformed inventory row " + line)
    return cells
  }
  const table = new Map()
  for (const line of csv.trim().split(/\r?\n/).slice(1)) {
    const [key,,,cases] = parse(line)
    check(!table.has(key), "repeated key " + key)
    table.set(key, cases.split("|"))
  }
  check(table.size === 228 && [...table.values()].flat().length === 366, "R1 changed")
  function count(restored, layers) {
    const live = new Map([...table].map(([k,ts]) => [k,new Set(ts)]))
    for (const [k,ts] of Object.entries(plan.extend)) {
      for (const t of ts) {
        check(!live.get(k).has(t), "duplicate extension " + k)
        live.get(k).add(t)
      }
    }
    for (const e of plan.edits) {
      for (const [k,ts] of Object.entries(e.remove)) {
        for (const t of ts) check(live.get(k).delete(t), "unknown use " + k + "/" + t)
      }
    }
    if (restored) live.get(restored[0]).add(restored[1])
    const retired = [...live].filter(([,s])=>!s.size).map(([k])=>k).sort()
    const added = new Set()
    for (const group of [plan,...layers]) {
      check(group.baseline === plan.baseline && !(group.restore || []).length,"bad overlay")
      for (const k of Object.keys(group.add)) {
        check(!table.has(k) && !added.has(k), "duplicate addition " + k)
        added.add(k)
      }
    }
    for (const e of plan.edits) for (const k of e.by) {
      check(live.get(k)?.size || added.has(k), "replacement not active " + k)
    }
    const ids = [...table.keys()].filter(k=>!retired.includes(k)).concat([...added])
    const after = [..."ABRIP"].map(a=>ids.filter(id=>id.startsWith(a+".")).length)
    return {retired, added:added.size, after, net:table.size-ids.length}
  }
  const base = count(null,[])
  check(base.retired.join() === [...plan.claim].sort().join(), "last use")
  check(base.after.join() === "54,32,4,26,72", "axis totals")
  for (const k of ["A.cleanup","I.floor","A.prescribe","I.prescribed","R.left",
                   "P.signs","P.refund","I.density","P.merge","P.exceptional"]) {
    check(table.has(k) && !base.retired.includes(k), "unexpected credit " + k)
  }
  let restored = 0
  for (const k of base.retired) for (const t of table.get(k)) {
    const trial = count([k,t],[])
    check(!trial.retired.includes(k) && trial.net === base.net-1,"single use " + k + "/" + t)
    restored++
  }
  const savings = [0,1,2,3].map(i=>count(null,overlays.slice(0,i)).net)
  check(savings.join() === "40,35,30,25","sensitivity")
  return {retired:base.retired.length,added:base.added,after:base.after,savings,restored}
}

import { readFileSync } from "node:fs"
const read = file => readFileSync(new URL(file,import.meta.url),"utf8")
const json = file => JSON.parse(read(file))
console.log("Conditional inventory only",checkR1(read("../../rubric/inventory.csv"),
  json("change.json"),[json("../two-child/strict.json"),json("../two-child/stress.json"),json("sensitivity.json")]))
