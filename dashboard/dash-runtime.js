// Small stand-in for the dashboard host, so index.html runs on its own (GitHub Pages or double-click).
// The page's own code calls four things: dash.colors, dash.data(id), dash.calc(id, spec), dash.draw(name, fn).
// This file provides exactly those, using the data in data/bundle.js. It adds no numbers of its own.
(function () {
  const sources = {};   // id -> { status, data }
  const calcs = [];     // { id, inputs, fn } in the order the page declares them
  const draws = {};     // drawing name -> function(element)

  const dash = {
    colors: ['#1B7F79', '#D9A54C', '#5B6770'],
    data: (id) => sources[id] || { status: 'loading', data: null },
    calc: (id, spec) => { calcs.push({ id, inputs: spec.inputs, fn: spec.fn }); runCalcs(); },
    draw: (name, fn) => {
      if (fn) draws[name] = fn;
      document.querySelectorAll(`[data-draw="${name}"]`).forEach((el) => {
        try { draws[name] && draws[name](el); } catch (e) { console.error('Drawing ' + name + ' failed', e); }
      });
    },
  };

  function runCalcs() {
    calcs.forEach((c) => {
      const ins = c.inputs.map((i) => sources[i]);
      if (ins.every((s) => s && s.status === 'ok')) sources[c.id] = { status: 'ok', data: c.fn(...ins.map((s) => s.data)) };
    });
  }
  const redrawAll = () => Object.keys(draws).forEach((n) => dash.draw(n));

  function load() {
    const D = window.DASH_DATA;
    if (!D) { Object.keys(sources).length || ['quarters', 'label_share', 'concept', 'options'].forEach((id) => { sources[id] = { status: 'error', data: null }; }); redrawAll(); return; }
    Object.entries(D).forEach(([id, rows]) => { sources[id] = { status: 'ok', data: rows }; });
    runCalcs();
    redrawAll();
  }

  window.dash = dash;
  document.addEventListener('DOMContentLoaded', load);
  let t; window.addEventListener('resize', () => { clearTimeout(t); t = setTimeout(redrawAll, 150); });
})();
