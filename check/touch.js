// Exercise the actual shared input block in all copies without needing a browser.
// Browser tests separately verify real pointer dispatch, capture, and layout.
const assert = require('node:assert/strict'), fs = require('node:fs'), vm = require('node:vm');
let reference, count = 0;
class Target {
  constructor() {
    this.events = {}; this.style = {}; this.classes = new Set();
    this.classList = {add: x => this.classes.add(x), remove: x => this.classes.delete(x)};
  }
  addEventListener(n, fn) { (this.events[n] ||= []).push(fn); }
  emit(n, id = 0, x = 0, y = 0) {
    for (const fn of this.events[n] || []) fn({pointerId:id, clientX:x, clientY:y, preventDefault(){}});
  }
  getBoundingClientRect() { return {left:0,top:0,width:124,height:124}; }
  setPointerCapture() {}
}
for (const dir of fs.readdirSync('.')) {
  const path = dir + '/game.js';
  if (!fs.existsSync(path)) continue;
  const source = fs.readFileSync(path, 'utf8');
  const block = source.slice(source.indexOf('const touch ='), source.indexOf('/* ---------- game controller'));
  assert(block, path);
  if (reference === undefined) reference = block;
  assert.equal(block,reference,path + ': shared block drift');
  const d = new Target(), b = new Target(), knob = new Target(), win = new Target(), doc = new Target();
  const state = vm.createContext({$: k=>({'dpad':d,'knob':knob,'t-jump':b})[k],
    R:Math.round, held:{l:0,r:0,u:0,d:0,jump:0}, lastX:1, pad:{x:0,y:0,jump:false}, tapped:0,
    mode:'play', start:()=>{}, addEventListener:win.addEventListener.bind(win), document:doc});
  vm.runInContext(block,state);
  const buttons = () => JSON.parse(vm.runInContext('JSON.stringify(buttons())',state));
  d.emit('pointerdown',1,115,62); b.emit('pointerdown',2);
  assert.deepEqual(buttons(),{x:1,y:0,jump:true});
  d.emit('pointerdown',3,0,62); // third finger must not steal the pad
  assert.deepEqual(buttons(),{x:1,y:0,jump:true});
  b.emit('pointerup',2);
  assert.deepEqual(buttons(),{x:1,y:0,jump:false});
  d.emit('pointercancel',1);
  assert.deepEqual(buttons(),{x:0,y:0,jump:false});
  b.emit('pointerdown',4); b.emit('pointerup',4); // a tap between game frames is retained
  assert.equal(buttons().jump,true); assert.equal(buttons().jump,false);
  d.emit('pointerdown',5,62,0); b.emit('pointerdown',6);
  assert.deepEqual(buttons(),{x:0,y:-1,jump:true});
  d.emit('lostpointercapture',5); win.emit('blur');
  assert.deepEqual(buttons(),{x:0,y:0,jump:false});
  state.held.r=1; b.emit('pointerdown',7); b.emit('pointercancel',7);
  assert.deepEqual(buttons(),{x:1,y:0,jump:true}); // independent keyboard and tap
  assert.deepEqual(buttons(),{x:1,y:0,jump:false});
  count++;
}
assert(count>0);
console.log('PASS touch controls in ' + count + ' level copies');
require('./shared.js');
