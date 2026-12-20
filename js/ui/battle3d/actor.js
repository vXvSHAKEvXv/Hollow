// One unit on the 3D board: a model copy and the clip state machine from the production plan.
//
//   Idle  -> Move (while moving), Attack, Special, Victory, Death
//   Every action returns to Idle (or Move, if still moving) when its clip ends.
//   Hit plays on top of whatever is running. Death holds its last frame until a revive.
//
// Durations come from the battle (the simulation is the only source of timing): each clip is stretched
// to the length it is asked to fill, then divided by the battle speed through update(dt, speed).
import * as THREE from '../../../vendor/three-r187.js';
import { CLIP_NAMES, CLIP_DEFAULT_MS } from '../../data/models.js';

const FADE = 0.08;            // seconds of cross-fade between clips (in battle time)
const HIT_WEIGHT = 0.7;
const ONE_SHOT = new Set(['Attack', 'Special', 'Hit', 'Death', 'Victory']);

export class UnitActor {
  constructor({ root, clips }) {
    this.root = root;
    this.mixer = new THREE.AnimationMixer(root);
    this.actions = {};
    for (const clip of clips) if (CLIP_NAMES.includes(clip.name)) this.actions[clip.name] = this.mixer.clipAction(clip);
    this.missing = CLIP_NAMES.filter((n) => !this.actions[n]);
    this.state = null;
    this.moving = false;
    this.dead = false;
    this.slide = null;
    this.listeners = new Set();
    this.mixer.addEventListener('finished', (e) => this._finished(e.action));
    this.play('Idle');
  }

  has(name) { return !!this.actions[name]; }
  clipSeconds(name) { return this.actions[name]?.getClip().duration ?? 0; }
  onEvent(fn) { this.listeners.add(fn); return () => this.listeners.delete(fn); }
  _emit(type, name) { for (const fn of this.listeners) fn({ type, name, actor: this }); }

  // Play a clip. `ms` is how long it should take at 1x speed; omit it to use the clip's natural length
  // (or the production default for that clip).
  play(name, ms) {
    const a = this.actions[name];
    if (!a) return false;
    if (this.dead && name !== 'Death') return false;
    if (name === 'Hit') return this._hit(ms);
    const clipLen = a.getClip().duration;
    const target = (ms ?? CLIP_DEFAULT_MS[name] ?? clipLen * 1000) / 1000;
    a.reset();
    a.enabled = true;
    a.setEffectiveWeight(1);
    a.timeScale = clipLen > 0 && target > 0 ? clipLen / target : 1;
    if (ONE_SHOT.has(name)) { a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; }
    else a.setLoop(THREE.LoopRepeat, Infinity);
    const prev = this.state && this.actions[this.state];
    if (prev && prev !== a) a.crossFadeFrom(prev, FADE, false);
    a.play();
    this.state = name;
    if (name === 'Death') this.dead = true;
    this._emit('start', name);
    return true;
  }

  _hit(ms) {
    const a = this.actions.Hit;
    const target = (ms ?? CLIP_DEFAULT_MS.Hit) / 1000;
    a.reset(); a.enabled = true;
    a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = false;
    a.timeScale = a.getClip().duration / target;
    a.setEffectiveWeight(HIT_WEIGHT);
    a.play();
    this._emit('start', 'Hit');
    return true;
  }

  _finished(action) {
    const name = action.getClip().name;
    this._emit('end', name);
    if (name === 'Hit') { action.stop(); return; }
    if (name === 'Death' || name === 'Victory' || this.dead) return;   // hold the last frame
    if (name === this.state) this.play(this.moving ? 'Move' : 'Idle');
  }

  // Movement: the game moves the model; the Move clip loops while it travels.
  moveTo(position, ms) {
    this.slide = { from: this.root.position.clone(), to: position.clone(), t: 0, dur: Math.max(0.001, ms / 1000) };
    this.moving = true;
    if (!this.dead && this.state !== 'Attack' && this.state !== 'Special') this.play('Move', CLIP_DEFAULT_MS.Move);
    const d = position.clone().sub(this.root.position); d.y = 0;
    if (d.lengthSq() > 1e-6) this.root.rotation.y = Math.atan2(d.x, d.z);
  }

  face(position) {
    const d = position.clone().sub(this.root.position); d.y = 0;
    if (d.lengthSq() > 1e-6) this.root.rotation.y = Math.atan2(d.x, d.z);
  }

  revive() { this.dead = false; this.play('Idle'); }

  // dt in real seconds; speed is the battle speed (1, 2 or 4).
  update(dt, speed = 1) {
    const t = dt * speed;
    if (this.slide) {
      const s = this.slide; s.t = Math.min(s.dur, s.t + t);
      this.root.position.lerpVectors(s.from, s.to, s.t / s.dur);
      if (s.t >= s.dur) {
        this.slide = null; this.moving = false;
        if (this.state === 'Move') this.play('Idle');
      }
    }
    this.mixer.update(t);
  }

  dispose() { this.mixer.stopAllAction(); this.mixer.uncacheRoot(this.root); this.listeners.clear(); }
}
