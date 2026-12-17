// A dependency-free execution smoke test for the retailer-facing JavaScript.
// It exercises the real embedded application script against a minimal document
// rather than merely checking that the script parses.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const html = fs.readFileSync('index.html', 'utf8');
const scripts = [...html.matchAll(/<script>([\\s\\S]*?)<\\/script>/g)];
assert.equal(scripts.length, 1, 'Expected exactly one embedded application script');
assert.ok(html.trimEnd().endsWith('</body></html>'), 'No content may trail </html>');
const catalog = JSON.parse(fs.readFileSync('data/catalog.json', 'utf8'));
const handlers = new Map();
const elements = new Map();
for (const id of ['query', 'region', 'age', 'route', 'includeUnavailable']) {
  const defaults = { query: '', region: 'all', age: 'all', route: 'all' };
  elements.set(id, { value: defaults[id] ?? '', checked: false });
}
function getElement(id) {
  if (!elements.has(id)) elements.set(id, {});
  const el = elements.get(id);
  if (!el.addEventListener) el.addEventListener = (event, fn) => handlers.set(id + ':' + event, fn);
  return el;
}
let printed = 0;
const windowEvents = {};
const context = {
  document: { getElementById: getElement },
  window: {
    addEventListener: (event, fn) => { windowEvents[event] = fn; },
    print: () => { printed += 1; },
  },
  fetch: async path => {
    assert.equal(path, './data/catalog.json');
    return { ok: true, json: async () => catalog };
  },
  requestAnimationFrame: callback => callback(),
};
vm.runInNewContext(scripts[0][1], context, { filename: 'index.html' });
// Let the app's asynchronous fetch and JSON parsing complete.
await new Promise(resolve => setImmediate(resolve));
const result = getElement('results');
assert.match(result.innerHTML, /data-id="sky-5"/, 'Initial catalog should render actual games');
assert.match(getElement('count').textContent, /researched editions/);
assert.equal(getElement('updated').textContent, catalog.researchedOn);

handlers.get('results:click')({
  target: { closest: () => ({ dataset: { select: 'tsuro' } }) }
});
assert.equal(getElement('shortlist').hidden, false);
assert.match(getElement('shortlist-info').textContent, /1 game selected/);

// A buyer selects a game, then filters it out; printing must retain the selection.
getElement('route').value = 'acd';
handlers.get('route:input')();
assert.doesNotMatch(result.innerHTML, /data-id="tsuro"/);
assert.match(result.innerHTML, /data-id="sky-5"/);
handlers.get('print:click')();
assert.equal(printed, 1);
assert.match(result.innerHTML, /data-id="tsuro"/, 'Print must include hidden selected games');
windowEvents.afterprint();
assert.doesNotMatch(result.innerHTML, /data-id="tsuro"/, 'Normal filters must return after print');
assert.equal(getElement('shortlist').hidden, false);

// Clear the selected shelf and reset the buyer filters.
handlers.get('clear:click')();
assert.equal(getElement('shortlist').hidden, true);
handlers.get('reset:click')();
assert.equal(getElement('route').value, 'all');
assert.match(result.innerHTML, /data-id="tsuro"/);
console.log('Retailer app smoke test: render, filter, select, print, restore and reset passed');
