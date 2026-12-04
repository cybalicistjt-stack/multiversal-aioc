# VCAM-R11 — Simulation Mathematics & Reference Verification
2026-12-03 | on-demand research-evaluation | predecessor R10 25e67b906ac98a490e96eb659eef9fcccece3241 | CURRENT 84f137a2bcc0d27e3123b36c13e75ce829eecc42. Proposal branch only. Candidate mathematical architecture, not canon or production implementation. Original small JavaScript analytic fixtures executed in isolated runtime; no external engines installed or game/HTML test executed.

## 1. Source evidence and scope
Public documentation retrieved 2026-12-03; source summaries from indexed results, not full engine source inspection:
- NASA NAIF SPICE Reference Frames https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/req/frames.html and https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/MATLAB/req/frames.html ; distinction between position-only rotation and full Cartesian state transformation. https://naif.jpl.nasa.gov/pub/naif/toolkit_docs/C/cspice/rav2xf_c.html documents angular velocity and state transform. Adopt underlying mathematical distinction, not SPICE dependency or its frame conventions.
- SciPy Rotation.from_quat and as_quat https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.from_quat.html and https://docs.scipy.org/doc/scipy/reference/generated/scipy.spatial.transform.Rotation.as_quat.html : active rotation, scalar-last option and q/-q double cover. Choose explicit VCAM convention below, not external source code.
- REBOUND leapfrog documentation https://rebound.hanno-rein.de/integrators/leapfrog/ : second-order standard integrator. Independent original implementation of kick-drift-kick for position-dependent force only, not imported REBOUND.
- NASA Glenn https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/drag-equation/ and https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/lift-equation/ : density, speed squared, reference area and empirically determined coefficients. https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/flight-to-orbit/ : circular-orbit reference. Not a full flight model.
- ROS2 Control wheeled mobile robot kinematics (Kilted) https://control.ros.org/kilted/doc/ros2_controllers/doc/mobile_robot_kinematics.html and MathWorks https://www.mathworks.com/help/nav/ref/bicyclekinematics.html : wheelbase/steer-dependent car-like kinematics. No library dependency.
- Box2D collision docs https://box2d.org/documentation/md_collision.html : swept/time-of-impact geometry and tunneling, rotation limitations. Original slab test below only; no Box2D code or physics engine.
- Godot large world coordinates https://docs.godotengine.org/en/stable/tutorials/physics/large_world_coordinates.html : precision degradation with large coordinate magnitudes and tradeoffs. Independent binary64 test below; not proof Godot or Unity integration.
- OpenStax University Physics 14.4 https://openstax.org/books/university-physics-volume-1/pages/14-4-archimedes-principle-and-buoyancy : buoyancy equals displaced fluid weight. No universal seawater density selected.
Internal exact reports R02, R05, R10 and program re-opened. R02 source gaps G01–G10, R03 station priority, R04 native commands, R05 compressed Cosmos visual positions/raw access debt, R06–09 interface requirements remain. No PDF analyzed in R11. No claims of direct external source code inspection.

## 2. Unit and authority gates
Keep source-native units (ft/round, ft/round², modifiers, ordinal speed, abstract gap, EP/PW/CP) dimensionally separate from physical SI meters/seconds/kg/radians. Feet↔meters 0.3048 exact only for distance; speed/acceleration round conversion needs defined seconds per round. A +2 handling/accel modifier is not m/s²; Speed3 not physical speed. Unknown != zero. No default round duration or physical mass. Do not derive force from game power rating or use Newtons as game damage. Each quantity typed with dimension, unit, kind, frame and timeKind/source; missing mappings reject physical preview while leaving native declarations available. Model/version/parameter provenance, approved interval, validity and numeric error bounds in every result. Separate accepted owner state, draft state, forecast and render interpolation. Native owner resolves actions/costs/time; no physics receipt substitutes for native owner receipt. R16 decides allowed profiles, I01 schema. All SI math here illustrative bounded Euclidean fixture; no automatic MSLR/FTL conversion.

## 3. Motion and orientation conventions (proposed)
Right-handed Cartesian computational frame, +X forward, +Y left, +Z up in vehicle-body coordinates. This is a proposal; adapters must explicitly map native source axes and Unity/render handedness. Use quaternion [x,y,z,w] active body-to-parent orientation, Hamilton product; rotate v as q*(v,0)*conj(q). For body-frame angular increment q_next=normalize(q * delta_q), parent-frame increment left multiplies. delta_q=(axis*sin(theta/2),cos(theta/2)), theta=norm(omega)*dt, identity for zero rate. Validate finite nonzero quaternion, normalize near-unit input under documented tolerance; reject invalid/ambiguous convention. q and -q same orientation; sign continuity for interpolation and canonical serialization with deterministic tie rule. Euler yaw/pitch/roll display only, singularity handled; no additive Euler integration. Angular rate rad/s, translation separate. Prescribed angular rate isn't torque; no rigid-body inertia tensor dynamics until source evidence. Constant-rate exponential exact for frozen body-axis angular velocity; time-varying rates need integration/error checks. 
For constant acceleration in declared inertial frame: p_next=p+v dt+0.5 a dt²; v_next=v+a dt. Coast is a=0 only if no other acceleration. Braking request targets relative motion in named frame; no automatic zeroing, overshoot or hidden resource use. Actual game move declared via native rule, not inferred from physical preview. Momentum p_m=m v requires known physical mass.

## 4. Moving reference frames and large worlds
For position r_parent = o + R r_local, velocity v_parent = o_dot + R v_local + omega_parent × (R r_local), where o is local origin in parent and R rotates local axes into parent; omega is angular rate of local frame expressed in parent. Inverse subtract origin and rotational term then inverse rotate. Frame time and epoch must match; state transform needs origin velocity and angular rate, not only position rotation. Orientation compose q_parentFrame*q_bodyLocal. For acceleration, if needed include origin acceleration, 2 omega×R v_local, angular acceleration term and omega×(omega×Rr); do not omit these in rotating-frame force equations. Initial design integrates physical state in declared inertial/local-inertial frame and transforms display; no general non-inertial acceleration integration yet. Separate geological age, orbital seconds, simulation time and campaign clock. MSLR semantic metric/topology/containment distinct from Cartesian coordinates.
Binary64 spacing grows with magnitude: spacing near |x| is 2^(floor(log2(abs(x)))-52) away from subnormal values. At 30000 ly absolute meters a 1m displacement vanishes; fixture measures spacing estimate below. Store galaxy placement with declared unit/frame, separate system-local origin and local offsets; avoid flattening all offsets into galaxy meters before subtraction. Use hierarchical transforms and local origin rebasing, relative coordinates for nearby objects, render float32 only after camera-relative transform. Rebase changes presentation origin only, never ID, pinned coordinate or history. Do not claim centimeter precision across galaxy; M12/R13 choose per-scale budgets, high/low or integer tile/local offsets if needed. Quantize serialization only under explicit error budget; do not repeatedly round simulation state. R05 Cosmos graph projection has compressed orbital scales; read underlying physical values and stable system/body IDs, never pixel distances. Unknown frame/epoch/transform fails closed.

## 5. Integrator choices and determinism
- Constant velocity/acceleration segments: analytic update above.
- Position-only conservative gravity with known mu: kick-drift-kick (velocity Verlet form): half kick v+=0.5 a(r)dt, drift r+=v dt, half kick with new position. Second-order, bounded energy error in suitable fixed-step conservative problems; not generally symplectic with arbitrary thrust, drag, varying timestep, collisions or control discontinuity. Do not apply conservative claims to dissipative forces.
- For general bounded position/velocity-dependent acceleration, candidate explicit midpoint/RK2 with half-step evaluation and step refinement; not implemented/tested in this cycle. Nonconstant attitude/thrust and transitions require coupled integration or validated splitting. No implicit stiff solver, N-body or high-order ephemeris selected.
- Use fixed integer tick index and explicit step size per model; deterministic input event order, command boundaries, versioned model, no wall-clock dependency for accepted progression. Preview uses bounded steps and elapsed horizon; split exactly at approved event boundaries; render interpolate independently (shortest quaternion path). When time cap exceeded or unresolved event, stop and surface incomplete forecast, no silent giant timestep or time skip. Live simulation time control only changes preview pacing until approved owner advancement. Time step chosen by convergence and scale tests, not universal 60Hz physics assumption.
- Numerical validation: compare step h/h/2/h/4 against analytic reference or independently validated high-accuracy benchmark, report position/velocity/orientation and applicable invariant drift, absolute+relative tolerances with domain-specific floors. For second-order smooth problem error ratio about 4, not universal near discontinuities. Deterministic same-runtime result not cross-engine bitwise guarantee; use explicit canonical order, version, tolerances, reproducible fixtures and event receipts. No render-frame RNG, no fresh roll on replay. Fixed seed and recorded roll provenance via native owner.
- Guard nonfinite values, missing fields, zero denominator, negative time outside approved reverse diagnostics, domain limits, invalid geometry and overflow. Define max step count, preview horizon and memory budgets at implementation; no silent clipping of canonical state. Numerical error and model uncertainty are different; label both. No physical precision claim outside validated fixture.

## 6. Ground, air, water and gravity models
Ground bicycle model rear-axle datum, no slip, flat plane: xdot=v cos psi, ydot=v sin psi, psidot=v tan(delta)/L. L>0, bounded steering |delta|<pi/2, signed v (reverse). For constant steer/speed, integrate circular arc analytically; straight limit handled without cancellation. This is geometry preview, not traction, suspension, articulated trailer or crash solver. Track/walker/hover use their own capabilities and source geometry; no universal sideways movement or friction. Stopping envelope only with explicitly known acceleration and valid model; don't infer from source modifiers.
Central gravity a=-mu r/|r|³, known positive mu, nonzero r outside declared body radius; optional constant local gravity with defined domain. Circular reference speed sqrt(mu/r), period 2pi sqrt(r³/mu); fixture normalized mu=r=1. Orbit is only a bounded two-body preview, not N-body ephemeris or universal Multiversal gravity. When additional forces, unusual spatial law or body intersection, stop/review or use validated appropriate model. 
Air/water drag vector -0.5 rho Cd A |v_rel| v_rel; divide by mass for acceleration only with valid positive mass and coefficient/area/rho. Lift magnitude 0.5 rho Cl A |v_rel|², direction/Cl from approved model, not inferred from pitch alone. v_rel = v - fluid velocity same frame/epoch. No fixed global coefficients, stall or supersonic model; zero density produces zero aerodynamic force only for explicit conventional fluid model. Density, gravity, temperature and wind/current from accepted environment snapshot, PWS diagnostics not certified local forecasts. Buoyancy F_b=rho g V_displaced opposite gravity for uniform fluid; net ideal vertical force F_b-mg if no other forces; no hull displacement, ballast control, wave stability or flooding inferred. Hydrostatic gauge pressure rho g depth only incompressible uniform fluid; absolute requires surface reference. No real craft operating limits or injury/damage formula. R02 native game modifiers/EP still authoritative.
For noncombat rendezvous diagnostics in shared frame, relative displacement r and relative velocity v, distance norm(r), range rate dot(r,v)/norm(r) when nonzero; direction and rate withheld at degeneracy. Constant relative velocity closest distance time clamp(-dot(r,v)/dot(v,v),0,horizon); co-moving gives no unique time. Not a prediction under acceleration or moving unknown frame. No weapon targeting/ballistic solution.

## 7. Swept geometry, uncertainty, and boundaries
Endpoint-only collision fails when a moving point crosses a thin obstacle within one step. Slab interval intersection along straight segment against static axis-aligned box, start-inside gives fraction 0, parallel outside misses, boundary contact inclusive in fixture. For translating fixed-orientation AABB, expand obstacle by half extents (Minkowski sum) and test center segment, only with same frame and exact compatible geometry; rotating/nonconvex/moving or curved sweeps require conservative bounds, subdivisions or later validated continuous geometry; broad phase yields candidate only. Do not equate box hit to exact hull collision; no automated damage/impact impulse. Relative linear sweep possible for matching translating objects, not tested. Distinguish contact candidate, uncertain geometry, verified clear within model, blocked native rule. MSLR non-Euclidean graph traversal not inferred from Euclidean contact; MEX source map revisions and role-safe projection. Collision candidate stops preview and requests native owner adjudication. No hidden obstacle or sensor truth exposed in unauthorized result; GM owner resolves privately.

## 8. Executed original analytic fixtures
Executed the embedded function below in JavaScript isolated runtime. 22/22 checks passed. Measured normalized circular orbit over one period (unit radius and gravitational parameter); position/velocity errors relative to exact start state; absolute specific-energy error measured throughout trajectory. These are dimensionless research numbers, not accuracy in actual gameplay.
- N=128, dt=0.049087385, final position error=5.041977e-3, final velocity error=5.041213e-3, max energy error=7.231411e-7
- N=256, dt=0.024543693, final position error=1.261359e-3, final velocity error=1.261312e-3, max energy error=4.531870e-8
- N=512, dt=0.012271846, final position error=3.153941e-4, final velocity error=3.153911e-4, max energy error=2.834339e-9
- N=1024, dt=0.0061359232, final position error=7.885191e-5, final velocity error=7.885172e-5, max energy error=1.771751e-10
Observed refinement ratio (256/512 position error) 3.9993118. Galaxy example estimated binary64 spacing 32768 m at 283821914177424000000 m; 1m lost in absolute representation, retained as local offset. Tested tolerance values are fixture-specific, not adopted universal acceptance budgets.
Complete machine-readable result:
```json
{
  "runtime": "JavaScript binary64; analytic research fixtures; no product code",
  "tests": [
    {
      "name": "90-degree right-handed yaw maps +X to +Y",
      "value": 2.220446049250313e-16,
      "expected": 0,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "q and -q represent same rotation",
      "value": 0,
      "expected": 0,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "1000 increments produce half-turn",
      "value": 5.26488574958961e-16,
      "expected": 0,
      "tolerance": 1e-11,
      "pass": true
    },
    {
      "name": "orientation remains unit norm",
      "value": 1,
      "expected": 1,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "moving rotating frame velocity round trip",
      "value": 4.440892098500626e-16,
      "expected": 0,
      "tolerance": 1e-11,
      "pass": true
    },
    {
      "name": "rotating frame contributes tangential velocity",
      "value": 8,
      "expected": 8,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "constant acceleration position over 10 seconds",
      "value": 0,
      "expected": 0,
      "tolerance": 1e-11,
      "pass": true
    },
    {
      "name": "constant acceleration velocity",
      "value": 0,
      "expected": 0,
      "tolerance": 1e-11,
      "pass": true
    },
    {
      "name": "bounded closest approach",
      "value": 3,
      "expected": 3,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "co-moving closest approach undefined",
      "value": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "thin static obstacle crossed between endpoints",
      "value": 0.49000000000000005,
      "expected": 0.49,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "parallel outside slab rejected",
      "value": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "start inside obstacle",
      "value": 0,
      "expected": 0,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "second order observed refinement ratio",
      "value": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "normalized orbit at 1024 steps position error",
      "value": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "normalized orbit energy absolute error",
      "value": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "bicycle quarter circle x",
      "value": 4.000000000000001,
      "expected": 4,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "bicycle quarter circle y",
      "value": 4,
      "expected": 4,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "neutral buoyancy ideal fixture",
      "value": 0,
      "expected": 0,
      "tolerance": 1e-9,
      "pass": true
    },
    {
      "name": "zero density drag magnitude",
      "value": 0,
      "expected": 0,
      "tolerance": 1e-12,
      "pass": true
    },
    {
      "name": "one metre lost at large galactic absolute coordinate",
      "value": true,
      "expected": true,
      "pass": true
    },
    {
      "name": "one metre retained in local coordinates",
      "value": 1,
      "expected": 1,
      "tolerance": 0,
      "pass": true
    }
  ],
  "orbits": [
    {
      "N": 128,
      "dt": 0.04908738521234052,
      "positionError": 0.005041976738235064,
      "velocityError": 0.005041213343929789,
      "maxEnergy": 7.231411346952932e-7
    },
    {
      "N": 256,
      "dt": 0.02454369260617026,
      "positionError": 0.0012613591610128561,
      "velocityError": 0.0012613116075776538,
      "maxEnergy": 4.531869512991449e-8
    },
    {
      "N": 512,
      "dt": 0.01227184630308513,
      "positionError": 0.00031539405190578987,
      "velocityError": 0.0003153910822939212,
      "maxEnergy": 2.8343388192020313e-9
    },
    {
      "N": 1024,
      "dt": 0.006135923151542565,
      "positionError": 0.00007885190745967612,
      "velocityError": 0.0000788517218966389,
      "maxEnergy": 1.7717505240710807e-10
    }
  ],
  "precision": {
    "galaxyMeters": 283821914177424000000,
    "spacingEstimateMeters": 32768,
    "localOffsetMeters": 1
  },
  "passed": 22,
  "total": 22
}
```
Reproduce with Node or other compatible JS runtime, copy this original dependency-free code to a .js file and run; no external SDK or tester dependency:
```javascript
"use strict";
function runReferenceChecks(){
 const tests=[],assert=(name,value,expected,tolerance)=>{let pass=typeof expected==="boolean"?value===expected:Number.isFinite(value)&&Math.abs(value-expected)<=tolerance;tests.push({name,value,expected,tolerance,pass})};
 const add=(a,b)=>a.map((x,i)=>x+b[i]),sub=(a,b)=>a.map((x,i)=>x-b[i]),scale=(a,k)=>a.map(x=>x*k),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),norm=a=>Math.hypot(...a),cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
 const qmul=(a,b)=>{const u=a.slice(0,3),v=b.slice(0,3);return [...add(add(scale(v,a[3]),scale(u,b[3])),cross(u,v)),a[3]*b[3]-dot(u,v)]},conj=q=>[-q[0],-q[1],-q[2],q[3]],rotate=(q,v)=>qmul(qmul(q,[...v,0]),conj(q)).slice(0,3),qnorm=q=>scale(q,1/norm(q));
 const q=[0,0,Math.SQRT1_2,Math.SQRT1_2];
 assert("90-degree right-handed yaw maps +X to +Y",norm(sub(rotate(q,[1,0,0]),[0,1,0])),0,1e-12);
 assert("q and -q represent same rotation",norm(sub(rotate(q,[1,2,3]),rotate(scale(q,-1),[1,2,3]))),0,1e-12);
 let q1=[0,0,0,1],dq=[0,0,Math.sin(Math.PI/2000),Math.cos(Math.PI/2000)];for(let i=0;i<1000;i++)q1=qnorm(qmul(q1,dq));assert("1000 increments produce half-turn",norm(sub(rotate(q1,[1,0,0]),[-1,0,0])),0,1e-11);assert("orientation remains unit norm",norm(q1),1,1e-12);
 const r=[0,2,0],v=[3,0,0],origin=[100,200,300],ov=[5,6,7],omega=[0,0,.5],rr=rotate(q,r),rw=add(origin,rr),vw=add(add(ov,rotate(q,v)),cross(omega,rr)),back=rotate(conj(q),sub(sub(vw,ov),cross(omega,sub(rw,origin))));
 assert("moving rotating frame velocity round trip",norm(sub(back,v)),0,1e-11);assert("rotating frame contributes tangential velocity",vw[1],8,1e-12);
 let a=[2,-1,0],p=[0,0,0],vel=[3,4,0],h=.125;for(let i=0;i<80;i++){p=add(add(p,scale(vel,h)),scale(a,.5*h*h));vel=add(vel,scale(a,h))}
 assert("constant acceleration position over 10 seconds",norm(sub(p,[130,-10,0])),0,1e-11);assert("constant acceleration velocity",norm(sub(vel,[23,-6,0])),0,1e-11);
 const approach=(r,v,T)=>{let d=dot(v,v);return d===0?null:Math.max(0,Math.min(T,-dot(r,v)/d))};assert("bounded closest approach",approach([3,4,0],[-1,0,0],10),3,1e-12);assert("co-moving closest approach undefined",approach([3,4,0],[0,0,0],10)===null,true);
 const slab=(start,end,lo,hi)=>{let a=0,b=1;for(let i=0;i<start.length;i++){let d=end[i]-start[i];if(d===0){if(start[i]<lo[i]||start[i]>hi[i])return null;continue}let l=(lo[i]-start[i])/d,u=(hi[i]-start[i])/d;a=Math.max(a,Math.min(l,u));b=Math.min(b,Math.max(l,u));if(a>b)return null}return a};
 assert("thin static obstacle crossed between endpoints",slab([0,0,0],[10,0,0],[4.9,-1,-1],[5.1,1,1]),.49,1e-12);assert("parallel outside slab rejected",slab([0,2,0],[10,2,0],[4.9,-1,-1],[5.1,1,1])===null,true);assert("start inside obstacle",slab([5,0,0],[10,0,0],[4.9,-1,-1],[5.1,1,1]),0,1e-12);
 const orbit=N=>{let r=[1,0,0],v=[0,1,0],dt=2*Math.PI/N,acc=r=>scale(r,-1/norm(r)**3),maxEnergy=0;for(let i=0;i<N;i++){v=add(v,scale(acc(r),dt/2));r=add(r,scale(v,dt));v=add(v,scale(acc(r),dt/2));maxEnergy=Math.max(maxEnergy,Math.abs((dot(v,v)/2-1/norm(r))+.5))}return {N,dt,positionError:norm(sub(r,[1,0,0])),velocityError:norm(sub(v,[0,1,0])),maxEnergy}};
 const orbits=[128,256,512,1024].map(orbit);assert("second order observed refinement ratio",orbits[1].positionError/orbits[2].positionError>3.8&&orbits[1].positionError/orbits[2].positionError<4.2,true);assert("normalized orbit at 1024 steps position error",orbits[3].positionError<1e-4,true);assert("normalized orbit energy absolute error",orbits[3].maxEnergy<1e-8,true);
 const R=4/Math.tan(Math.PI/4),theta=Math.PI/2;assert("bicycle quarter circle x",R*Math.sin(theta),4,1e-12);assert("bicycle quarter circle y",R*(1-Math.cos(theta)),4,1e-12);
 const g=9.81,rho=1000,V=2,m=2000;assert("neutral buoyancy ideal fixture",rho*V*g-m*g,0,1e-9);
 assert("zero density drag magnitude",.5*0*10**2*1*2,0,1e-12);
 const ly=9.4607304725808e15,galaxy=30000*ly;assert("one metre lost at large galactic absolute coordinate",galaxy+1===galaxy,true);assert("one metre retained in local coordinates",1000+1-1000,1,0);
 return {runtime:"JavaScript binary64; analytic research fixtures; no product code",tests,orbits,precision:{galaxyMeters:galaxy,spacingEstimateMeters:2**(Math.floor(Math.log2(galaxy))-52),localOffsetMeters:1},passed:tests.filter(t=>t.pass).length,total:tests.length};
}
const result=runReferenceChecks();
console.log(JSON.stringify(result,null,2));
if(result.passed!==result.total)throw Error("Reference checks failed");

```

## 9. Remaining validation / decisions
Fixture tests do not validate an actual controller, swept volume under rotation/acceleration, atmospheric flight, general drag integration, rigid-body dynamics, non-Euclidean transforms, ephemeris accuracy, sensor uncertainty, cross-platform serialization, gameplay permissions or browser performance. Specific sample thresholds chosen by assistant for normalized smooth fixtures only. R11 proposes exact convention, analytic segment method, conservative fixed-step integrator and bounded previews; R16/I01 owner review required before adoption. Test moving-frame orientation inverse/composition, near-zero angular limits, nonfinite and invalid input rejection, randomized frame roundtrips, long-duration orbit/elliptic and perturbation benchmarks, dissipative convergence, discontinuity event ordering, collision shape uncertainty, CPU/memory limits, replay and role projections in later C/I/M/Q cycles. No HTML creation during research, no product code/main selector edits. R05 Cosmos raw access and native mechanics gaps remain. Next VCAM-R12 — Target UI/GM orchestration: depth cues, orthographic projections, bearing/range, known contacts, LOS and movement preview, accessible declarative controls.
