// Combat effects on the 3D board. Reads the same effect list the 2D view draws (built from simulator
// events in battle.js) and gives each one a short-lived mesh. Damage numbers and banners stay in the
// HTML overlay; everything that sits on the board or flies across it is drawn here.
import * as THREE from '../../../vendor/three-r187.js';
import { cellWorld } from './camera.js';

export const FX_3D_KINDS = new Set(['cells', 'ring', 'beam', 'proj', 'puff', 'shards', 'slash']);

const G = {
  tile: new THREE.PlaneGeometry(0.94, 0.94).rotateX(-Math.PI / 2),
  ring: new THREE.RingGeometry(0.86, 1, 48).rotateX(-Math.PI / 2),
  ball: new THREE.SphereGeometry(1, 12, 8),
  rod: new THREE.CylinderGeometry(1, 1, 1, 6, 1, true).translate(0, 0.5, 0).rotateX(Math.PI / 2),   // runs along +Z
  chip: new THREE.BoxGeometry(0.07, 0.07, 0.07),
  arc: new THREE.TorusGeometry(0.34, 0.035, 6, 20, Math.PI * 0.85),
};

const v3 = (p, y = 0) => { const w = cellWorld(p.r, p.c); return new THREE.Vector3(w.x, y, w.z); };
const ease = (p) => 1 - (1 - p) * (1 - p);

function glow(color, additive = true) {
  return new THREE.MeshBasicMaterial({ color: color || '#ffffff', transparent: true, depthWrite: false, blending: additive ? THREE.AdditiveBlending : THREE.NormalBlending });
}

// Zig-zag points for lightning, the same pattern as the 2D beams.
function beamPath(points, zigzag, seed) {
  const out = [];
  points.forEach((p, i) => {
    if (zigzag && i > 0) {
      const q = points[i - 1];
      for (let k = 1; k < 4; k++) {
        const t = k / 4, off = (((seed / 100 + i * 7 + k * 13) % 5) - 2) * 0.09;
        out.push({ r: q.r + (p.r - q.r) * t - off, c: q.c + (p.c - q.c) * t + off });
      }
    }
    out.push(p);
  });
  return out.map((p) => v3(p, 0.45));
}

export class Fx3D {
  constructor(scene) {
    this.group = new THREE.Group();
    scene.add(this.group);
    this.live = new Map();   // fx id -> { obj, mats, parts }
  }

  _make(f) {
    const obj = new THREE.Group();
    const mats = [];
    const add = (geo, color, additive = true) => { const m = glow(color, additive); mats.push(m); const mesh = new THREE.Mesh(geo, m); obj.add(mesh); return mesh; };
    switch (f.kind) {
      case 'cells':
        for (const c of f.cells) { const m = add(G.tile, f.color); m.position.copy(v3(c, 0.075 + (f.variant === 'telegraph' ? 0.002 : 0))); }
        break;
      case 'ring': { const m = add(G.ring, f.color); obj.position.copy(v3(f, 0.09)); m.userData.r = (f.big || 1) / 2; break; }
      case 'beam': {
        const pts = beamPath(f.points, f.zigzag, f.born);
        for (let i = 1; i < pts.length; i++) {
          const m = add(G.rod, f.color);
          m.position.copy(pts[i - 1]); m.lookAt(pts[i]);
          m.scale.set(0.035, 0.035, pts[i - 1].distanceTo(pts[i]));
        }
        break;
      }
      case 'proj': {
        const a = add(G.ball, f.color); a.scale.setScalar(f.style === 'arrow' ? 0.06 : 0.1);
        const tail = add(G.ball, f.color); tail.scale.setScalar(f.style === 'arrow' ? 0.035 : 0.065);
        obj.userData = { from: v3(f.from, 0.5), to: v3(f.to, 0.5), arc: f.style === 'arrow' ? 0.25 : 0.45 };
        break;
      }
      case 'puff': { add(G.ball, f.color); obj.position.copy(v3(f, 0.3)); break; }
      case 'shards':
        for (let i = 0; i < 8; i++) { const m = add(G.chip, f.color); m.userData.a = (i / 8) * Math.PI * 2; }
        obj.position.copy(v3(f, 0.4));
        break;
      case 'slash': {
        add(G.arc, f.color);
        obj.position.copy(v3(f, 0.5));
        obj.rotation.set(-Math.PI / 2, 0, 0);
        obj.rotateZ(-(f.angle || 0) - Math.PI * 0.425 + Math.PI / 2);
        break;
      }
      default: return null;
    }
    this.group.add(obj);
    return { obj, mats };
  }

  _update(e, f, p) {
    const { obj, mats } = e;
    const fade = (o) => { for (const m of mats) m.opacity = o; };
    switch (f.kind) {
      case 'cells': {
        const base = { telegraph: 0.22 + 0.14 * Math.sin(p * Math.PI * 8), blast: 0.75 * (1 - p), path: 0.5 * (1 - p), vines: 0.65 * (1 - p) }[f.variant];
        fade(base ?? 0.4 * (1 - p * 0.6));
        break;
      }
      case 'ring': { const r = obj.children[0].userData.r * (0.3 + 0.7 * ease(p)); obj.scale.setScalar(Math.max(0.01, r)); fade(0.9 * (1 - p)); break; }
      case 'beam': fade(1 - p); break;
      case 'proj': {
        const { from, to, arc } = obj.userData;
        const at = (q) => from.clone().lerp(to, q).setY(from.y + Math.sin(Math.PI * q) * arc);
        obj.children[0].position.copy(at(p));
        obj.children[1].position.copy(at(Math.max(0, p - 0.08)));
        fade(1);
        break;
      }
      case 'puff': obj.scale.setScalar(0.15 + 0.4 * ease(p)); fade(0.6 * (1 - p)); break;
      case 'shards':
        for (const m of obj.children) {
          const d = 0.6 * ease(p);
          m.position.set(Math.cos(m.userData.a) * d, Math.sin(Math.PI * p) * 0.3, Math.sin(m.userData.a) * d);
          m.rotation.set(p * 9, p * 7, 0);
        }
        fade(1 - p);
        break;
      case 'slash': obj.scale.setScalar(0.8 + 0.4 * p); fade(1 - p); break;
      default: break;
    }
  }

  // Called every frame with the battle's current effect list and time.
  sync(list, time) {
    const seen = new Set();
    for (const f of list) {
      if (!FX_3D_KINDS.has(f.kind)) continue;
      let e = this.live.get(f.id);
      if (!e) { e = this._make(f); if (!e) continue; this.live.set(f.id, e); }
      seen.add(f.id);
      this._update(e, f, Math.min(1, Math.max(0, (time - f.born) / f.life)));
    }
    for (const [id, e] of this.live) if (!seen.has(id)) this._drop(id, e);
  }

  _drop(id, e) { this.group.remove(e.obj); for (const m of e.mats) m.dispose(); this.live.delete(id); }
  clear() { for (const [id, e] of this.live) this._drop(id, e); }
}
