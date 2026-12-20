// The 3D battle view (Phase 4). It draws the battle the simulator is already running; it never changes it.
//
//   battle.js steps the simulation and builds its effect list exactly as for the 2D board, then calls
//   onEvents(events) with each tick's events and frame(...) once per animation frame.
//   Units with a model in models.js appear as that model (UnitActor); the rest as portrait cards (CardActor).
//   Health bars, damage numbers and banners stay in the HTML overlay, placed with camera.js.
import * as THREE from '../../../vendor/three-r187.js';
import { createInstance } from './loader.js';
import { UnitActor } from './actor.js';
import { CardActor } from './cards.js';
import { Fx3D } from './fx3d.js';
import { ELEVATION, HALF_W, HALF_H, TARGET, cellWorld, cameraPose } from './camera.js';
import { modelFor } from '../../data/models.js';
import { UNIT_BY_ID, RARITY } from '../../data/units.js';
import { MOVE_MS, GRID_ROWS, GRID_COLS } from '../../logic/combat.js';

const MOVE_DUR = { walk: MOVE_MS, kite: 300, dash: 140, leap: 220, charge: 200, blink: 0, pulled: 220, pushed: 200, flee: 380 };
const KEEP_DEAD_MS = 1400;        // a fallen unit stays down this long (battle time), then leaves the board
const MODEL_SCALE = 1.3;

export function webglAvailable() {
  try { const c = document.createElement('canvas'); return !!(c.getContext('webgl2') || c.getContext('webgl')); } catch (e) { return false; }
}

const BANDS = (() => {
  const t = new THREE.DataTexture(new Uint8Array([110, 110, 120, 255, 200, 200, 200, 255, 255, 255, 255, 255]), 3, 1);
  t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true;
  return t;
})();
const toon = (color, extra = {}) => new THREE.MeshToonMaterial({ color, gradientMap: BANDS, ...extra });

const wpos = (r, c) => { const w = cellWorld(r, c); return new THREE.Vector3(w.x, 0, w.z); };

export class Board3D {
  constructor(canvas) {
    this.canvas = canvas;
    this.renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
    this.renderer.setPixelRatio(Math.min(2, window.devicePixelRatio || 1));
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFShadowMap;
    this.renderer.setClearColor(0x000000, 0);

    this.scene = new THREE.Scene();
    this.camera = new THREE.OrthographicCamera(-HALF_W, HALF_W, HALF_H, -HALF_H, 1, 80);
    const cp = cameraPose(30);
    this.camera.position.set(cp.x, cp.y, cp.z);
    this.camera.lookAt(TARGET.x, TARGET.y, TARGET.z);
    this.camera.updateMatrixWorld();

    this.scene.add(new THREE.HemisphereLight('#fff4e0', '#3a3550', 1.15));
    const key = new THREE.DirectionalLight('#ffe2b0', 2.6);
    key.position.set(-4, 9, 5); key.castShadow = true;
    key.shadow.mapSize.set(1024, 1024);
    Object.assign(key.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 30 });
    key.shadow.bias = -0.0008;
    this.scene.add(key);
    const rim = new THREE.DirectionalLight('#9fb8ff', 0.6); rim.position.set(3, 4, -6); this.scene.add(rim);

    this._buildBoard();
    this.fx = new Fx3D(this.scene);
    this.actors = new Map();
    this.gen = 0;
    this.b = null;
    this._resize = new ResizeObserver(() => this.resize());
    this._resize.observe(canvas);
    this.resize();
  }

  _buildBoard() {
    const g = new THREE.Group();
    // a stone slab under the whole field
    const slab = new THREE.Mesh(new THREE.BoxGeometry(GRID_COLS + 0.4, 0.3, GRID_ROWS + 0.4), toon('#2a2027'));
    slab.position.y = -0.15; slab.receiveShadow = true; g.add(slab);
    // tiles: warm stone on your side, cooler plum stone on the enemy's
    const tileGeo = new THREE.BoxGeometry(0.95, 0.06, 0.95);
    const tiles = new THREE.InstancedMesh(tileGeo, toon('#ffffff'), GRID_ROWS * GRID_COLS);
    const m = new THREE.Matrix4(), col = new THREE.Color();
    let i = 0;
    for (let r = 0; r < GRID_ROWS; r++) for (let c = 0; c < GRID_COLS; c++) {
      const w = cellWorld(r, c);
      m.makeTranslation(w.x, 0.03, w.z);
      tiles.setMatrixAt(i, m);
      const mine = r >= GRID_ROWS / 2, alt = (r + c) % 2;
      col.set(mine ? (alt ? '#7a6550' : '#86705a') : (alt ? '#5f4a58' : '#6a5362'));
      tiles.setColorAt(i++, col);
    }
    tiles.receiveShadow = true; g.add(tiles);
    // the gold midline between the halves
    const mid = new THREE.Mesh(new THREE.BoxGeometry(GRID_COLS, 0.02, 0.05), new THREE.MeshBasicMaterial({ color: '#f3c35a' }));
    mid.position.set(0, 0.07, 0); g.add(mid);
    this.scene.add(g);
  }

  resize() {
    const w = this.canvas.clientWidth, h = this.canvas.clientHeight;
    if (w && h) this.renderer.setSize(w, h, false);
  }

  _base(side, boss) {
    const g = new THREE.Group();
    const r = boss ? 0.47 : 0.4;
    const disc = new THREE.Mesh(new THREE.CylinderGeometry(r, r + 0.02, 0.05, 28), toon('#4a4048'));
    disc.position.y = 0.085; disc.receiveShadow = true; g.add(disc);
    const rim = new THREE.Mesh(new THREE.TorusGeometry(r, 0.022, 6, 32), new THREE.MeshBasicMaterial({ color: side === 0 ? '#59c46a' : '#e0443c' }));
    rim.rotation.x = Math.PI / 2; rim.position.y = 0.11; g.add(rim);
    return g;
  }

  _place(actor, u) {
    actor.root.position.copy(wpos(u.r, u.c));
    actor.root.rotation.y = u.side === 0 ? Math.PI : 0;     // models face +Z; yours look up the board
    actor.cellKey = u.r * 100 + u.c;
  }

  _ensure(u) {
    if (this.actors.has(u.id)) return this.actors.get(u.id);
    const def = UNIT_BY_ID[u.defId];
    const card = new CardActor({
      defId: u.defId, rarityColor: RARITY[def.cost]?.color || '#c8b08a',
      scale: u.boss ? 1.25 : u.summon ? 0.8 : 1, cameraQuaternion: this.camera.quaternion,
    });
    card.root.add(this._base(u.side, u.boss));
    this._place(card, u);
    this.scene.add(card.root);
    const entry = { actor: card, unit: u, deadAt: null };
    this.actors.set(u.id, entry);
    const m = modelFor(u.defId);
    if (m) {
      const gen = this.gen;
      createInstance(m.key).then(({ root, clips }) => {
        if (gen !== this.gen || this.actors.get(u.id) !== entry) return;
        const group = new THREE.Group();
        root.scale.multiplyScalar(MODEL_SCALE * (u.boss ? 1.25 : 1));
        group.add(root);
        group.add(this._base(u.side, u.boss));
        const actor = new UnitActor({ root: group, clips });
        if (actor.missing.length) console.warn(`[3D] ${m.key} is missing clips: ${actor.missing.join(', ')}`);
        group.position.copy(entry.actor.root.position);
        group.rotation.y = entry.actor.root.rotation.y;
        actor.cellKey = entry.actor.cellKey;
        group.traverse((o) => { if (o.isMesh && !o.userData.isInk) { o.castShadow = true; } });
        if (!u.alive) actor.play('Death', 1);
        this.scene.remove(entry.actor.root); entry.actor.dispose();
        this.scene.add(group);
        entry.actor = actor;
      }).catch((e) => console.warn(`[3D] ${m.key} did not load; showing its card`, e));
    }
    return entry;
  }

  // Start (or restart, for Replay) with a fresh battle.
  reset(b) {
    this.gen++;
    for (const e of this.actors.values()) { this.scene.remove(e.actor.root); e.actor.dispose(); }
    this.actors.clear();
    this.fx.clear();
    this.b = b;
    this.finished = false;
    for (const u of b.units) this._ensure(u);
  }

  onEvents(events) {
    const b = this.b;
    if (!b) return;
    const A = (id) => (b.units[id] ? this._ensure(b.units[id]) : null);
    for (const e of events) {
      switch (e.type) {
        case 'attack': {
          const s = A(e.src), g = b.units[e.tgt];
          if (s && g) { s.actor.face(wpos(g.r, g.c)); s.actor.play('Attack', 400); }
          break;
        }
        case 'castStart': {
          const s = A(e.src);
          const g = e.tgt != null ? b.units[e.tgt] : null;
          if (s) { if (g) s.actor.face(wpos(g.r, g.c)); s.actor.play('Special', (e.ms || 0) + 350); }
          break;
        }
        case 'damage': if (!e.dot && e.amount > 0) A(e.id)?.actor.play('Hit'); break;
        case 'death': { const d = A(e.id); if (d) { d.actor.play('Death', 650); d.deadAt = b.time; } break; }
        case 'revive': { const d = A(e.id); if (d) { d.actor.revive(); d.deadAt = null; d.actor.root.visible = true; } break; }
        case 'summon': A(e.id); break;
        default: break;
      }
    }
  }

  // Height (board units) at which the overlay puts a unit's health bars: just above its card or model.
  // A card faces the camera, so its height on screen is its full height, not its height times cos(elevation).
  overlayHeight(id) {
    const e = this.actors.get(id);
    if (!e) return null;
    if (e.actor instanceof CardActor) return (e.actor.top + 0.06) / Math.cos(ELEVATION);
    return 1.45 * (e.unit.boss ? 1.25 : 1);
  }

  // Board-space position of a unit's model (for the overlay), or null.
  unitWorld(id) {
    const e = this.actors.get(id);
    return e ? e.actor.root.position : null;
  }

  // One animation frame. dt: real seconds since the last frame (0 while paused); fxList: battle.js effects.
  frame(dt, speed, vis, fxList) {
    const b = this.b;
    if (!b) return;
    for (const u of b.units) {
      const e = this._ensure(u);
      const a = e.actor;
      const key = u.r * 100 + u.c;
      if (a.cellKey !== key) {
        const kind = vis[u.id]?.moveKind;
        const to = wpos(u.r, u.c);
        if (kind === 'blink' || !(MOVE_DUR[kind] ?? MOVE_MS)) a.root.position.copy(to);
        else {
          const keepFacing = kind === 'pushed' || kind === 'pulled';
          const rot = a.root.rotation.y;
          a.moveTo(to, MOVE_DUR[kind] ?? MOVE_MS);
          if (keepFacing) a.root.rotation.y = rot;
        }
        a.cellKey = key;
      }
      if (!u.alive && e.deadAt == null) { e.deadAt = b.time; if (!a.dead) a.play('Death', 650); }
      a.root.visible = u.alive || b.time - (e.deadAt ?? b.time) < KEEP_DEAD_MS;
    }
    if (b.over && !this.finished) {
      this.finished = true;
      const alive = [0, 1].map((s) => b.units.filter((u) => u.alive && u.side === s));
      const win = alive[0].length && !alive[1].length ? 0 : alive[1].length && !alive[0].length ? 1 : -1;
      if (win >= 0) for (const u of alive[win]) this.actors.get(u.id)?.actor.play('Victory');
    }
    for (const e of this.actors.values()) e.actor.update(dt, speed);
    this.fx.sync(fxList, b.time);
    this.renderer.render(this.scene, this.camera);
  }

  dispose() {
    this.gen++;
    this._resize.disconnect();
    for (const e of this.actors.values()) e.actor.dispose();
    this.actors.clear();
    this.fx.clear();
    this.renderer.dispose();
  }
}

export { ELEVATION };
