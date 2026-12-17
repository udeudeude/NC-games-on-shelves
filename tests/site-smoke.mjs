// A dependency-free execution smoke test for the retailer-facing JavaScript.
// It exercises the real embedded application script against a minimal document
// rather than merely checking that the script parses.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const html = fs.readFileSync('index.html', 'utf8');
const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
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
let exportedBlob = null;
let exportClicks = 0;
let exportedName = '';
const windowEvents = {};
const fakeAnchor = {
  click: () => { exportClicks += 1; exportedName = fakeAnchor.download; },
  remove: () => {},
};
const fakeBody = { appendChild: el => assert.equal(el, fakeAnchor) };
const context = {
  document: {
    getElementById: getElement,
    createElement: tag => { assert.equal(tag, 'a'); return fakeAnchor; },
    body: fakeBody,
  },
  Blob,
  URL: {
    createObjectURL: blob => { exportedBlob = blob; return 'blob:mock'; },
    revokeObjectURL: () => {},
  },
  setTimeout: () => {},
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
assert.match(result.innerHTML, /Asheville chapter affiliate/, 'Chapter affiliation cannot imply city residence');
assert.match(result.innerHTML, /Asheville designer/, 'Verified local designer should be distinguished');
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

// The buyer export must include selected titles hidden by the supplier filter,
// preserve individual supplier leads, and resist spreadsheet formula injection.
handlers.get('export:click')();
assert.equal(exportClicks, 1);
assert.equal(exportedName, 'nc-games-buyer-research.csv');
const csv = await exportedBlob.text();
assert.deepEqual([...new Uint8Array(await exportedBlob.arrayBuffer()).slice(0, 3)], [0xEF, 0xBB, 0xBF], 'CSV bytes should carry a UTF-8 BOM');
assert.match(csv, /Tsuro: The Game of the Path/);
assert.match(csv, /Calliope retailer registration/);
assert.doesNotMatch(csv, /Sky 5/, 'Unselected games must not leak into export');
assert.match(csv, /Not guaranteed|stock|unresolved/i, 'Supplier uncertainty must survive export');
const lines = csv.trimEnd().split('\r\n');
assert.equal(lines.length, 1 + catalog.games.find(g => g.id === 'tsuro').routes.length);
assert.equal(vm.runInNewContext('csvCell("=HYPERLINK(1)")', context), '"\'=HYPERLINK(1)"');
assert.equal(vm.runInNewContext('csvCell("+2")', context), '"\'+2"');
assert.equal(vm.runInNewContext('csvCell("quoted \\"cell\\"")', context), '"quoted ""cell"""');

// Clear the selected shelf and reset the buyer filters.
handlers.get('clear:click')();
assert.equal(getElement('shortlist').hidden, true);
handlers.get('reset:click')();
assert.equal(getElement('route').value, 'all');
assert.match(result.innerHTML, /data-id="tsuro"/);
console.log('Retailer app smoke test: render, filter, select, print, export, CSV injection safety, restore and reset passed');
