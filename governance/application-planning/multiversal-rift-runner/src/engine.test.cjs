const assert=require('node:assert/strict'), test=require('node:test');
const m=require('./engine.cjs');
test('fixed step replay independent of presentation cadence',()=>{const run=chunks=>{let s=m.state(23), clock=m.clock();for(const n of chunks)clock.advance(n,()=>m.step(s));return s};assert.deepEqual(run(Array(120).fill(1/120)),run(Array(60).fill(1/60)));assert.equal(run(Array(60).fill(1/60)).tick,120)});
test('frame debt bounded and pause clears debt',()=>{let n=0,c=m.clock();c.advance(5,()=>n++);assert.equal(n,12);c.advance(.004,()=>n++);c.reset();c.advance(.005,()=>n++);assert.equal(n,12)});
test('seeded RNG preserves baseline sequence',()=>{const s=m.state(123);assert.equal(m.random(s),1218640798/4294967296);assert.equal(m.random(s),1868869221/4294967296)});
test('invalid scene cannot enter GPU submission',()=>{assert.throws(()=>m.pack([{center:[0,0,2],size:[1,0,1],color:[1,0,0]}]));assert.throws(()=>m.pack([{center:[NaN,0,2],size:[1,1,1],color:[1,0,0]}]));assert.throws(()=>m.pack(Array(513).fill({center:[0,0,2],size:[1,1,1],color:[1,0,0]})));assert.equal(m.pack([{center:[0,0,2],size:[1,1,1],color:[1,0,0]}]).length,9)});
test('diagnostic mesh is bounded and does not mutate state',()=>{const s=m.state(0),before=JSON.stringify(s);assert.ok(m.pack(m.scene(s)).length>0);assert.equal(JSON.stringify(s),before)});
