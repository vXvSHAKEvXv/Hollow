// Loads unit models once, gives them the toon look, and hands out independent copies.
// Pure view code: it reads models.js and never touches game state.
import * as THREE from '../../../vendor/three-r187.js';
import { MODELS, FOOT_HEIGHT } from '../../data/models.js';
import { MODEL_ASSETS } from '../../data/model_assets.js';

const templates = new Map();   // model key -> Promise<{ scene, clips }>
const GAME_ROOT = new URL('../../../', import.meta.url);   // file paths in models.js are relative to the game root

// Three light bands, as in ART_DIRECTION.md: cool shadow, base colour, warm highlight.
const BANDS = (() => {
  const t = new THREE.DataTexture(new Uint8Array([95, 95, 105, 255, 190, 190, 190, 255, 255, 255, 255, 255]), 3, 1);
  t.minFilter = t.magFilter = THREE.NearestFilter; t.needsUpdate = true;
  return t;
})();

function inkMaterial(width) {
  const m = new THREE.MeshBasicMaterial({ color: '#1c0f14', side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    sh.vertexShader = sh.vertexShader.replace('#include <begin_vertex>', `#include <begin_vertex>\ntransformed += normalize(normal) * ${width.toFixed(4)};`);
  };
  m.customProgramCacheKey = () => 'ink' + width.toFixed(4);
  return m;
}

// Swap exported flat materials for toon ones and add an ink shell behind every part big enough to need one.
export function applyToonLook(root) {
  root.updateMatrixWorld(true);
  const meshes = [];
  root.traverse((o) => { if (o.isMesh && !o.userData.isInk) meshes.push(o); });
  // Parts merged into 'Detail_<bone>' meshes in Blender (eyes, emblems, buckles) never get an outline.
  const isDetail = (o) => { for (let p = o; p; p = p.parent) { if (/^Detail_/.test(p.name)) return true; if (p.isBone) break; } return false; };
  const toonFor = new Map();
  for (const mesh of meshes) {
    const src = mesh.material;
    if (!toonFor.has(src)) {
      toonFor.set(src, new THREE.MeshToonMaterial({
        color: src.color ? src.color.clone() : new THREE.Color('#ffffff'),
        emissive: src.emissive ? src.emissive.clone() : new THREE.Color(0),
        emissiveIntensity: src.emissiveIntensity ?? 1,
        gradientMap: BANDS,
        name: src.name,
      }));
    }
    mesh.material = toonFor.get(src);
    mesh.castShadow = true; mesh.receiveShadow = true;
    mesh.geometry.computeBoundingSphere();
    const r = mesh.geometry.boundingSphere.radius * Math.max(...mesh.getWorldScale(new THREE.Vector3()).toArray());
    if (r < 0.018 || isDetail(mesh)) continue;   // tiny details stay crisp, as in the Blender renders
    const ws = mesh.getWorldScale(new THREE.Vector3());
    const world = Math.min(0.007, Math.max(0.0025, r * 0.035));
    const width = Math.max(0.0005, Math.round(world / ((ws.x + ws.y + ws.z) / 3) / 0.0005) * 0.0005);   // few shader variants
    const hull = new THREE.Mesh(mesh.geometry, inkMaterial(width));
    hull.userData.isInk = true; hull.castShadow = false;
    mesh.add(hull);
  }
  return root;
}

function loadGlb(url) {
  return new Promise((resolve, reject) => new THREE.GLTFLoader().load(url, resolve, undefined, reject));
}

// The model's template: loaded once per run, then copied for every unit that uses it.
export function loadTemplate(key) {
  if (!templates.has(key)) {
    const m = MODELS[key];
    if (!m) return Promise.reject(new Error(`No model called ${key}`));
    const urls = [MODEL_ASSETS[m.file], new URL(m.file, GAME_ROOT).href].filter(Boolean);
    const attempt = async () => {
      let last;
      for (const url of urls) {
        try {
          const gltf = await loadGlb(url);
          for (const c of gltf.scene.children) c.position.y -= m.footHeight ?? FOOT_HEIGHT;   // feet to y = 0
          gltf.scene.scale.setScalar(m.scale || 1);
          applyToonLook(gltf.scene);
          return { scene: gltf.scene, clips: gltf.animations, url };
        } catch (e) { last = e; }
      }
      throw last || new Error(`Could not load ${key}`);
    };
    const p = attempt();
    p.catch(() => templates.delete(key));         // a failed load can be retried later
    templates.set(key, p);
  }
  return templates.get(key);
}

// An independent copy (own skeleton, own pose) of a loaded model.
export async function createInstance(key) {
  const t = await loadTemplate(key);
  const root = THREE.SkeletonUtils.clone(t.scene);
  return { root, clips: t.clips };
}

export function preload(keys) {
  return Promise.allSettled([...new Set(keys)].map(loadTemplate));
}
