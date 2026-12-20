// Boot: restore a saved run (or start a new one) and mount the React app.
import { h } from './ui/h.js';
import { App, loadRun } from './ui/app.js';
import { selectState, SAVE_VERSION } from './logic/run.js';

let current = null;
const hot = window.claude?.hot;
hot?.snapshot(() => ({ run: current }));

function start(data) {
  let initial = (data && data.run && data.run.version === SAVE_VERSION && data.run) || loadRun() || selectState();
  // A battle in progress restarts from its deterministic beginning on reload.
  current = initial;
  const root = ReactDOM.createRoot(document.getElementById('root'));
  root.render(h(App, { initial, onState: (s) => { current = s; } }));
  document.getElementById('boot')?.remove();
}

if (hot?.ready) hot.ready(start); else start(hot?.data ?? {});
