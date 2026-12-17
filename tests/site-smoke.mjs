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
let sharedLink = '';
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
  URL: Object.assign(URL, {
    createObjectURL: blob => { exportedBlob = blob; return 'blob:mock'; },
    revokeObjectURL: () => {},
  }),
  navigator: { clipboard: { writeText: async link => { sharedLink = link; } } },
  setTimeout: () => {},
  window: {
    location: { href: 'https://example.org/NC-games-on-shelves/' },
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
assert.equal(getElement('inline-updated').textContent, catalog.researchedOn);
getElement('route').value = 'faire';
handlers.get('route:input')();
assert.match(result.innerHTML, /data-id="roll-for-it-red"/);
assert.match(result.innerHTML, /data-id="roll-for-it-purple"/);
assert.match(result.innerHTML, /CLP123/);
assert.match(result.innerHTML, /CLP125/);
handlers.get('reset:click')();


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

// Source-verified Bullseye wholesale lookup must survive buyer export with its
// case-level UPC, without borrowing the separate publisher registration program.
handlers.get('results:click')({
  target: { closest: () => ({ dataset: { select: 'bullseye' } }) }
});
handlers.get('export:click')();
assert.equal(exportClicks, 2);
const bullseyeCsv = await exportedBlob.text();
assert.match(bullseyeCsv, /Bullseye/);
assert.match(bullseyeCsv, /TFC50000/);
assert.match(bullseyeCsv, /850037822331/);
assert.match(bullseyeCsv, /Faire \(25th Century Games\)/);

// Draft an inquiry for one supplier, never borrowing listings from another.
// Selected games remain included even when hidden by active filters.
handlers.get('inquiry:click')();
assert.equal(getElement('inquiryResult').hidden, false);
assert.match(getElement('inquirySupplier').innerHTML, /Faire \(25th Century Games\)/);
getElement('inquirySupplier').value = 'Faire (25th Century Games)';
handlers.get('inquirySupplier:change')();
const fairDraft = getElement('inquiryText').value;
assert.match(fairDraft, /Bullseye/);
assert.match(fairDraft, /TFC50000/);
assert.match(fairDraft, /850037822331/);
assert.match(fairDraft, /please verify against your own SKU/);
assert.doesNotMatch(fairDraft, /Tsuro:/, 'Do not send another vendor a game absent from its lead');
assert.match(fairDraft, /NOT a purchase order/);
getElement('inquirySupplier').value = 'Calliope retailer registration';
handlers.get('inquirySupplier:change')();
assert.match(getElement('inquiryText').value, /Tsuro: The Game of the Path/);
assert.match(getElement('inquiryText').value, /program link/);
assert.doesNotMatch(getElement('inquiryText').value, /Bullseye/);
let copiedDraft = '';
context.navigator.clipboard.writeText = async value => { copiedDraft = value; };
await handlers.get('copyInquiry:click')();
assert.equal(copiedDraft, getElement('inquiryText').value);
assert.match(getElement('inquiryStatus').textContent, /Copied/);
context.navigator.clipboard.writeText = async () => { throw Error('denied'); };
await handlers.get('copyInquiry:click')();
assert.match(getElement('inquiryStatus').textContent, /Select and copy/);
assert.match(getElement('inquiryText').value, /Tsuro/);
context.navigator.clipboard = undefined;
await handlers.get('copyInquiry:click')();
assert.match(getElement('inquiryStatus').textContent, /Clipboard unavailable/);
context.navigator.clipboard = { writeText: async link => { sharedLink = link; } };

// Share the exact shortlist with a colleague, then restore only valid, deduplicated IDs.
// Other query parameters and fragments might contain private tokens; never forward them.
context.window.location.href = 'https://example.org/NC-games-on-shelves/?private_token=never-share#old-private-fragment';
handlers.get('share:click')();
await new Promise(resolve => setImmediate(resolve));
assert.equal(getElement('shareResult').hidden, false);
assert.equal(getElement('shareLink').value, sharedLink);
const shared = new URL(sharedLink);
assert.equal(shared.origin, 'https://example.org');
assert.equal(shared.hash, '#catalog');
assert.equal(shared.searchParams.has('private_token'), false, 'Shared links must strip existing query parameters');
assert.doesNotMatch(sharedLink, /never-share|old-private-fragment/);
assert.deepEqual(shared.searchParams.get('shelf').split(','), ['bullseye', 'tsuro']);
assert.match(getElement('shareStatus').textContent, /copied/);
// Clipboard denial is ordinary on older Safari / restricted browser contexts.
context.navigator.clipboard.writeText = async () => { throw new Error('clipboard denied'); };
handlers.get('share:click')();
await new Promise(resolve => setImmediate(resolve));
assert.match(getElement('shareStatus').textContent, /Automatic copying was blocked/);
assert.equal(getElement('shareLink').value, sharedLink, 'Denied clipboard must retain the manual link');
context.navigator.clipboard = undefined;
handlers.get('share:click')();
await new Promise(resolve => setImmediate(resolve));
assert.match(getElement('shareStatus').textContent, /Select and copy this link/);
assert.equal(getElement('shareResult').hidden, false);
context.window.location.href = 'https://example.org/NC-games-on-shelves/?shelf=sky-5,tsuro,unknown-id,tsuro';
vm.runInNewContext('chosen.clear(); restoreSharedShelf()', context);
assert.deepEqual([...vm.runInNewContext('chosen', context)], ['sky-5', 'tsuro']);
assert.match(getElement('shelf-message').textContent, /Restored 2 games/);
context.window.location.href = 'https://example.org/NC-games-on-shelves/?shelf=not-a-real-product';
vm.runInNewContext('chosen.clear(); restoreSharedShelf()', context);
assert.equal([...vm.runInNewContext('chosen', context)].length, 0);
assert.match(getElement('shelf-message').textContent, /No catalog titles matched/);
context.window.location.href = 'https://example.org/NC-games-on-shelves/';
vm.runInNewContext('chosen.add("tsuro")', context);
handlers.get('clear:click')();
assert.equal(getElement('shareResult').hidden, true, 'Old links must be hidden after a change');
assert.equal(getElement('inquiryResult').hidden, true, 'Stale supplier drafts must close after changing the selection');
// A buyer can build a conservative supplier-listed shelf from actual filters.
handlers.get('reset:click')();
handlers.get('starterShelf:click')();
let suggested = [...vm.runInNewContext('chosen', context)];
assert.equal(suggested.length, 6, 'Default starter shelf should contain six titles');
for (const id of suggested) {
  const g = catalog.games.find(x => x.id === id);
  assert.equal(g.status, 'published');
  assert.ok(!g.requiresBaseGame, 'Starter must exclude expansion-only products');
  assert.ok(!['publisher-postal', 'publisher-location-unresolved'].includes(g.connection));
  assert.ok(g.routes.some(r => r.certainty === 'listed' && !r.type.toLowerCase().includes('inquiry') && /wholesale|distributor/i.test(r.type)));
  assert.ok(!(g.stockEvidence || []).some(s => /sold out|backorder/i.test(s.status)));
}
assert.match(getElement('shelf-message').textContent, /Confirm current stock/);
// An authenticated US trade-catalog listing is a buyer lead, not proof of
// purchase-ready inventory. Contradictory consumer status must block the
// one-click assortment even when the Asmodee supplier filter is selected.
getElement('route').value = 'asmodee';
handlers.get('route:input')();
for (const id of ['critter-kitchen', 'sandcastles', 'beasts']) {
  if (id !== 'beasts') assert.match(result.innerHTML, new RegExp('data-id="' + id + '"'));
}
assert.match(result.innerHTML, /CA05-GAMS-EN/);
assert.match(result.innerHTML, /Peter C\. Hayward/);
handlers.get('starterShelf:click')();
const asmodeeSuggestions = [...vm.runInNewContext('chosen', context)];
for (const id of ['critter-kitchen', 'sandcastles', 'beasts']) {
  assert.ok(!asmodeeSuggestions.includes(id), id + ' has consumer-stock warnings or is publisher sold out');
}
handlers.get('reset:click')();
getElement('route').value = 'acd';
handlers.get('route:input')();
handlers.get('starterShelf:click')();
suggested = [...vm.runInNewContext('chosen', context)];
assert.ok(suggested.length > 0 && suggested.length < 6, 'Supplier-specific shelf should be smaller');
assert.ok(suggested.every(id => catalog.games.find(g => g.id === id).routes.some(r => r.name === 'ACD Distribution' && r.certainty === 'listed')));
// Reproduce a cross-supplier trap: an Asmodee-listed title also has a generic
// ACD inquiry. It must not be suggested as ACD-listed.
vm.runInNewContext("games.find(g => g.id === 'chomp').routes.push({name:'ACD Distribution',type:'publisher inquiry',certainty:'inquiry',url:'https://www.acdd.com/'})", context);
handlers.get('starterShelf:click')();
assert.ok(![...vm.runInNewContext('chosen', context)].includes('chomp'), 'A generic ACD inquiry must not inherit an Asmodee title listing');
vm.runInNewContext("games.find(g => g.id === 'chomp').routes.pop()", context);
const before = suggested.join(',');
getElement('route').value = 'none';
handlers.get('route:input')();
handlers.get('starterShelf:click')();
assert.equal([...vm.runInNewContext('chosen', context)].join(','), before, 'Empty supplier choices must preserve the previous selection');
assert.match(getElement('shelf-message').textContent, /No eligible standalone/);
handlers.get('reset:click')();
assert.equal(getElement('shelf-message').textContent, '', 'Reset must clear stale shelf feedback');

// Clear the selected shelf and reset the buyer filters.
handlers.get('clear:click')();
assert.equal(getElement('shortlist').hidden, true);
handlers.get('reset:click')();
assert.equal(getElement('route').value, 'all');
assert.match(result.innerHTML, /data-id="tsuro"/);
console.log('Retailer app smoke test (including supplier inquiry drafts and shared shelf links): render, filter, select, print, export, CSV injection safety, supplier-aware starter shelf, restore and reset passed');
