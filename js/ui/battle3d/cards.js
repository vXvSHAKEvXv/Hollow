// Units that have no 3D model yet stand on the 3D board as a portrait card, straight on the tile.
// CardActor has the same interface as UnitActor (play, moveTo, face, revive, update, dispose), so the board
// treats both the same; its seven "clips" are small procedural moves instead of skeletal animation.
import * as THREE from '../../../vendor/three-r187.js';
import { h } from '../h.js';
import { Portrait, UNIT_ART } from '../art.js';
import { UNIT_BY_ID } from '../../data/units.js';
import { CLIP_DEFAULT_MS } from '../../data/models.js';

const SIZE = 256;
const textures = new Map();   // defId -> Promise<THREE.Texture>

function loadImage(src) {
  return new Promise((resolve, reject) => { const i = new Image(); i.onload = () => resolve(i); i.onerror = reject; i.src = src; });
}

// Draws the same portrait the 2D board uses into a canvas.
async function drawPortrait(defId) {
  const box = document.createElement('div');
  const root = ReactDOM.createRoot(box);
  ReactDOM.flushSync(() => root.render(h(Portrait, { defId, size: SIZE })));
  const svg = box.querySelector('svg');
  const hue = svg.style.filter; svg.style.filter = '';
  const photo = svg.querySelector('image'); photo?.remove();   // painted art is drawn on top separately
  svg.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
  const xml = new XMLSerializer().serializeToString(svg);
  root.unmount();
  const canvas = document.createElement('canvas'); canvas.width = canvas.height = SIZE;
  const ctx = canvas.getContext('2d');
  const img = await loadImage('data:image/svg+xml;charset=utf-8,' + encodeURIComponent(xml));
  if (hue) ctx.filter = hue;
  ctx.drawImage(img, 0, 0, SIZE, SIZE);
  ctx.filter = 'none';
  if (UNIT_ART[defId]) {
    try { ctx.drawImage(await loadImage(UNIT_ART[defId]), 0, 0, SIZE, SIZE); } catch (e) { /* keep the plain card */ }
  }
  return canvas;
}

export function portraitTexture(defId) {
  if (!textures.has(defId)) {
    const p = drawPortrait(defId).then((canvas) => {
      const t = new THREE.CanvasTexture(canvas);
      t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4;
      return t;
    });
    p.catch(() => textures.delete(defId));
    textures.set(defId, p);
  }
  return textures.get(defId);
}

const PLANE = new THREE.PlaneGeometry(1, 1);
const WHITE = new THREE.Color('#ffffff');
const HURT = new THREE.Color('#ff6a5a');

export class CardActor {
  constructor({ defId, rarityColor, scale = 1, cameraQuaternion }) {
    this.root = new THREE.Group();
    this.pivot = new THREE.Group();                 // turned to face the camera, so the card always reads
    this.pivot.position.y = 0.06;
    this.camQ = cameraQuaternion;
    this.tilt = new THREE.Group();                  // falls over on death
    this.body = new THREE.Group();                  // lunges, hops and shakes
    this.pivot.add(this.tilt); this.tilt.add(this.body);
    this.root.add(this.pivot);
    const s = 0.84 * scale;
    this.top = 0.06 + 0.02 + s + 0.045;   // top edge of the frame above the tile, for the overlay
    this.mats = [];
    const layer = (w, color, z, map) => {
      const m = new THREE.MeshBasicMaterial({ color, map: map || null, transparent: true });
      const mesh = new THREE.Mesh(PLANE, m);
      mesh.scale.set(w, w, 1); mesh.position.set(0, s / 2 + 0.02, z);
      this.body.add(mesh); this.mats.push(m);
      return mesh;
    };
    layer(s + 0.09, '#1c0f14', -0.006);              // ink edge
    layer(s + 0.05, rarityColor, -0.003);            // rarity frame
    this.portrait = layer(s, '#ffffff', 0);
    portraitTexture(defId).then((t) => { this.portrait.material.map = t; this.portrait.material.needsUpdate = true; }).catch(() => {});
    this.state = 'Idle'; this.t = 0; this.dur = 1;
    this.dir = new THREE.Vector3(0, 0, -1);
    this.moving = false; this.dead = false; this.slide = null;
    this.clock = Math.random() * 10;
  }

  has() { return true; }

  play(name, ms) {
    if (this.dead && name !== 'Death') return false;
    if (name === 'Hit') { this.hitT = 0; return true; }
    this.state = name; this.t = 0;
    this.dur = Math.max(0.05, (ms ?? CLIP_DEFAULT_MS[name] ?? 600) / 1000);
    if (name === 'Death') this.dead = true;
    return true;
  }

  moveTo(position, ms) {
    this.slide = { from: this.root.position.clone(), to: position.clone(), t: 0, dur: Math.max(0.001, ms / 1000) };
    this.moving = true;
    const d = position.clone().sub(this.root.position); d.y = 0;
    if (d.lengthSq() > 1e-6) this.dir.copy(d.normalize());
  }

  face(position) {
    const d = position.clone().sub(this.root.position); d.y = 0;
    if (d.lengthSq() > 1e-6) this.dir.copy(d.normalize());
  }

  revive() { this.dead = false; this.state = 'Idle'; this.t = 0; this.tilt.rotation.x = 0; this.setOpacity(1); }

  setOpacity(o) { for (const m of this.mats) m.opacity = o; }

  update(dt, speed = 1) {
    const t = dt * speed;
    // keep the card square to the camera whichever way the unit has turned
    this.pivot.quaternion.copy(this.root.quaternion).invert().multiply(this.camQ);
    this.clock += t;
    if (this.slide) {
      const s = this.slide; s.t = Math.min(s.dur, s.t + t);
      this.root.position.lerpVectors(s.from, s.to, s.t / s.dur);
      if (s.t >= s.dur) { this.slide = null; this.moving = false; }
    }
    this.t += t;
    const p = Math.min(1, this.t / this.dur);
    const b = this.body;
    b.position.set(0, 0, 0); b.scale.setScalar(1);
    switch (this.state) {
      case 'Attack': {                                   // lunge toward the target and back
        const k = Math.sin(Math.PI * p) * 0.28;
        // the lunge is in board space; the body sits inside the camera-facing pivot, so convert
        const local = this.dir.clone().multiplyScalar(k).applyQuaternion(this.camQ.clone().invert());
        b.position.copy(local);
        break;
      }
      case 'Special': b.position.y = Math.sin(Math.PI * p) * 0.16; b.scale.setScalar(1 + Math.sin(Math.PI * p) * 0.1); break;
      case 'Death':
        this.tilt.rotation.x = -p * 1.3;
        this.setOpacity(1 - p * 0.6);
        break;
      case 'Victory': b.position.y = Math.abs(Math.sin(this.t * Math.PI / 0.55)) * 0.14; break;
      default: break;
    }
    if (this.state !== 'Death' && this.state !== 'Victory' && p >= 1 && this.state !== 'Idle') { this.state = 'Idle'; this.t = 0; }
    if (this.moving && !this.dead) b.position.y += Math.abs(Math.sin(this.clock * 14)) * 0.05;
    if (this.state === 'Idle' && !this.moving) b.scale.y = 1 + Math.sin(this.clock * 2.4) * 0.012;
    // hit: a short red flash and shake on top of whatever is playing
    if (this.hitT != null) {
      this.hitT += t;
      const q = this.hitT / 0.2;
      if (q >= 1) { this.hitT = null; this.portrait.material.color.copy(WHITE); }
      else { this.portrait.material.color.copy(HURT).lerp(WHITE, q); b.position.x += Math.sin(this.hitT * 90) * 0.03 * (1 - q); }
    }
  }

  dispose() {
    for (const m of this.mats) m.dispose();
  }
}
