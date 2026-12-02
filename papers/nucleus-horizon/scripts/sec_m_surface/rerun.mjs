// Re-runs the two modules of the author's earlier work (imp-142, imp-143) and prints their own test output.
// usage: node rerun.mjs <directory holding vacuum-bubbles.js and surface-tension-hamiltonian.js, with a trailing slash>
const Z=process.argv[2];
const {vacuumBubblesTest}=await import(Z+'vacuum-bubbles.js');
const {surfaceTensionHamiltonianTest}=await import(Z+'surface-tension-hamiltonian.js');
const v=vacuumBubblesTest();
console.log(JSON.stringify({radii:{...v.bubbleRadii,samples:v.bubbleRadii.samples.slice(0,5)},landscape:v.freeEnergyLandscape,top:v.topologicalTension},null,1));
const s=surfaceTensionHamiltonianTest();
console.log(JSON.stringify({harm:s.harmonicProperty.tests.map(t=>[t.name,t.laplacian,t.logModulus]),near:s.surfaceTensionNearZeros,ham:s.zeroHamiltonian},null,0));
