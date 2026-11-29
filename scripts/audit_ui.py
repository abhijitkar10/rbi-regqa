"""Local audit page for the two Y/N sheets: one question per screen, every answer saved straight to the CSV.
Usage: .venv/bin/python scripts/audit_ui.py   then open http://localhost:8765 (local only; the sheets hold RBI text).
Keys: Y / N fill the next empty verdict and move on when the row is done; Backspace clears the row;
left / right arrows step through rows. Click a Y or N button to set one verdict directly."""
import csv, json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHEETS = {"questions": str(ROOT / "audit/questions_100.csv"), "unanswerable": str(ROOT / "audit/unanswerable_30.csv")}


def load(name):
    with open(SHEETS[name], encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save(name, rows):  # write a temp file then rename, so a crash never leaves a half-written sheet
    tmp = Path(SHEETS[name] + ".tmp")
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    tmp.replace(SHEETS[name])


def set_cell(name, qid, col, value):
    rows = load(name)
    row = next(r for r in rows if r["qid"] == qid)
    assert col in row and (col == "notes" or value in ("Y", "N", "")), (col, value)
    row[col] = value
    save(name, rows)


PAGE = r"""<!doctype html><meta charset="utf-8"><title>Audit</title>
<style>
body{font:15px/1.5 system-ui,sans-serif;max-width:860px;margin:0 auto;padding:16px;color:#1d1d1f;background:#fafafa}
nav{display:flex;gap:12px;align-items:center;margin-bottom:12px}
.card{background:#fff;border:1px solid #ddd;border-radius:6px;padding:10px 14px;margin:8px 0;white-space:pre-wrap}
.k{font-size:12px;color:#666;text-transform:uppercase;letter-spacing:.04em}
mark{background:#ffe58a}
.v{display:flex;gap:16px;align-items:center;margin:6px 0}
.v button{min-width:44px;padding:4px 10px;border:1px solid #999;border-radius:4px;background:#fff;cursor:pointer}
.v button.on{background:#1d1d1f;color:#fff}
textarea{width:100%;min-height:48px;font:inherit}
.passages .card{font-size:14px}
</style>
<nav><select id=sheet><option>questions<option>unanswerable</select>
<button id=prev>&larr;</button><span id=pos></span><button id=next>&rarr;</button>
<span id=done></span><span style="color:#666">Y / N to answer, Backspace to clear, arrows to move</span></nav>
<div id=verdicts></div><textarea id=notes placeholder="notes (optional)"></textarea><div id=body></div>
<script>
let sheet='questions', rows=[], i=0;
const VCOL = r => Object.keys(r).filter(k => k.endsWith('_Y_N'));
const esc = s => s.replace(/[&<>]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
function hl(text, quote){ text = esc(text||''); if(!quote) return text;
  const q = esc(quote.trim()), j = text.indexOf(q); return j < 0 ? text : text.slice(0,j)+'<mark>'+q+'</mark>'+text.slice(j+q.length); }
async function load(){ rows = await (await fetch('/rows?sheet='+sheet)).json();
  i = Math.max(0, rows.findIndex(r => VCOL(r).some(c => !r[c]))); show(); }
async function put(col, value){ rows[i][col] = value;
  await fetch('/set', {method:'POST', body: JSON.stringify({sheet, qid: rows[i].qid, col, value})}); }
function show(){ const r = rows[i], skip = new Set(['qid','notes',...VCOL(r)]);
  document.getElementById('pos').textContent = (i+1)+' / '+rows.length+'  '+r.qid;
  document.getElementById('done').textContent = rows.filter(x => VCOL(x).every(c => x[c])).length+' done';
  document.getElementById('verdicts').innerHTML = VCOL(r).map(c => `<div class=v><b>${c.replace('_Y_N','')}</b>`+
    ['Y','N'].map(v => `<button class="${r[c]===v?'on':''}" onclick="put('${c}','${v}').then(show)">${v}</button>`).join('')+'</div>').join('');
  document.getElementById('notes').value = r.notes||'';
  let html = '';
  const first = ['question','reference_answer','why_unanswerable','evidence_quote'];
  const keys = [...first.filter(k => k in r), ...Object.keys(r).filter(k => !first.includes(k))];
  for (const [k,v] of keys.map(k => [k, r[k]])) { if (skip.has(k) || !v) continue;
    const text = (k==='paragraph_text') ? hl(v, r.evidence_quote) : esc(v);
    html += `<div class="${k.startsWith('passage_')?'passages':''}"><div class=card><div class=k>${k.replace(/_/g,' ')}</div>${text}</div></div>`; }
  document.getElementById('body').innerHTML = html; }
document.getElementById('notes').onchange = e => put('notes', e.target.value);
document.getElementById('sheet').onchange = e => { sheet = e.target.value; load(); };
document.getElementById('prev').onclick = () => { if (i>0) { i--; show(); } };
document.getElementById('next').onclick = () => { if (i<rows.length-1) { i++; show(); } };
document.onkeydown = async e => { if (e.target.tagName==='TEXTAREA') return;
  const r = rows[i], k = e.key.toUpperCase();
  if (k==='Y' || k==='N') { const c = VCOL(r).find(c => !r[c]); if (!c) return; const at = i;
    const p = put(c, k); if (VCOL(r).every(c => r[c]) && i===at && i<rows.length-1) i++; show(); await p; }
  else if (e.key==='Backspace') { for (const c of VCOL(r)) await put(c, ''); show(); }
  else if (e.key==='ArrowRight' && i<rows.length-1) { i++; show(); }
  else if (e.key==='ArrowLeft' && i>0) { i--; show(); } };
load();
</script>"""


class H(BaseHTTPRequestHandler):
    def reply(self, body, ctype="application/json"):
        b = body.encode(); self.send_response(200); self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        if self.path.startswith("/rows?sheet="):
            self.reply(json.dumps(load(self.path.split("=", 1)[1])))
        else:
            self.reply(PAGE, "text/html")

    def do_POST(self):
        d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        set_cell(d["sheet"], d["qid"], d["col"], d["value"]); self.reply("{}")

    def log_message(self, *a): pass


if __name__ == "__main__":
    if "--selftest" in sys.argv:  # round-trip one cell on a copy of a sheet
        import shutil, tempfile
        tmp = Path(tempfile.mkdtemp()) / "q.csv"; shutil.copy(SHEETS["questions"], tmp); SHEETS["questions"] = str(tmp)
        q = load("questions")[3]["qid"]
        set_cell("questions", q, "FAIR_Y_N", "Y"); set_cell("questions", q, "notes", 'a "quoted", note')
        r = next(r for r in load("questions") if r["qid"] == q)
        assert r["FAIR_Y_N"] == "Y" and r["notes"] == 'a "quoted", note' and len(load("questions")) == 100
        print("selftest ok"); sys.exit()
    print("Audit page: http://localhost:8765  (Ctrl+C to stop; answers are saved as you go)")
    HTTPServer(("127.0.0.1", 8765), H).serve_forever()
