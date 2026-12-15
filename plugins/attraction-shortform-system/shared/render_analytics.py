#!/usr/bin/env python3
"""
render_analytics.py — the member's Analytics Page: one self-contained HTML page, in one calm neutral look
that suits every member (no member's or Mike's branding: many members have no brand yet), that shows a deep dive's numbers as pictures, with the verdict, the one move, coaching points, ideas, what Mike teaches
about it, and the next seven days.

It draws ONLY what the skill hands it in a JSON file (the skill already read the numbers, from
Metricool, the live data connection, or what the member added). It never fetches, never estimates,
never edits the Brain. Stdlib only. No scripts in the page: it opens in any browser, offline, and in a
cloud-drive preview.

The same file ships in the Short-Form and YouTube plugins (identical copies; change one, copy to both).

Usage:
  python3 render_analytics.py <page.json> --out "<folder>/📊 Name's Instagram Analytics — YYYY-MM-DD.html"

page.json (every key optional except name, platform, date; a section with nothing in it is left out):
{
  "name": "Taylor", "platform": "instagram" | "youtube", "date": "2026-12-14",
  "window": "November 14 to December 13, 2026",
  "source": "Metricool for your post numbers; your live data connection for watch time and audience",
  "demo": false,
  "verdict": "two or three plain sentences",
  "one_move": "exactly one thing to do",
  "kpis":   [{"label": "Agent conversations", "value": "9", "change": "+4 on last month", "trend": "up|down|flat",
              "means": "one line: what this number means for attracting agents"}],
  "trend":  {"title": "Agent conversations by week", "points": [["Nov 17", 1], ["Nov 24", 3]]},
  "bars":   {"title": "Reach by Reel, your top six", "items": [["Why I left my brokerage", 4120]]},
  "conversations": [{"what": "Comment GUIDE on the split video", "result": "6 DMs, 2 calls booked"}],
  "top":    [{"title": "Why I left my brokerage", "stat": "4,120 reached · 31 saves", "why": "why it worked"}],
  "coaching": [{"point": "what to do", "because": "the number that says so"}],
  "ideas":  [{"idea": "a post or video to make", "why": "where it came from"}],
  "mike":   [{"lesson": "the lesson, in plain words, from Mike's own playbook", "for_you": "what it means for this member"}],
  "next":   ["Monday: ...", "Wednesday: ..."],
  "doc":    {"name": "2026-12-14 · Short-Form Deep Dive", "where": "Content → Short-Form → Performance", "link": "https://..."}
}
Exit 2 on a missing or unreadable JSON. Prints the output path on success.
"""
import argparse, datetime as dt, html, json, math, os, sys

E = lambda s: html.escape(str(s if s is not None else ''), quote=True)


def num(v):
    try:
        return float(str(v).replace(',', '').replace('%', '').strip())
    except Exception:
        return None


def fmt(v):
    if v is None:
        return ''
    return ('{:,.0f}' if abs(v) >= 100 or float(v).is_integer() else '{:,.1f}').format(v)


def long_date(s):
    try:
        d = dt.date.fromisoformat(str(s)[:10])
        return d.strftime('%B ') + str(d.day) + d.strftime(', %Y')
    except Exception:
        return str(s or '')


def line_chart(trend):
    pts = [(str(p[0]), num(p[1])) for p in (trend.get('points') or []) if isinstance(p, (list, tuple)) and len(p) >= 2]
    pts = [(l, v) for l, v in pts if v is not None][:12]
    if len(pts) < 2:
        return ''
    W, H, L, R, T, B = 560, 260, 18, 18, 40, 46
    hi = max(v for _, v in pts); lo = min(0, min(v for _, v in pts))
    span = (hi - lo) or 1
    x = lambda i: L + i * (W - L - R) / (len(pts) - 1)
    y = lambda v: T + (H - T - B) * (1 - (v - lo) / span)
    path = ' '.join(('M' if i == 0 else 'L') + '%.1f %.1f' % (x(i), y(v)) for i, (_, v) in enumerate(pts))
    area = path + ' L%.1f %.1f L%.1f %.1f Z' % (x(len(pts) - 1), y(lo), x(0), y(lo))
    base = '<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" class="g"/>' % (L, W - R, y(lo), y(lo))
    last = len(pts) - 1
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="%d" class="%s"/><text x="%.1f" y="%.1f" class="v">%s</text>'
                   % (x(i), y(v), 7 if i == last else 5, 'dot end' if i == last else 'dot', x(i), y(v) - 15, E(fmt(v))) for i, (_, v) in enumerate(pts))
    every = max(1, math.ceil(len(pts) / 6))
    labels = ''.join('<text x="%.1f" y="%d" class="xl" text-anchor="%s">%s</text>' % (x(i), H - 12, 'start' if i == 0 else ('end' if i == last else 'middle'), E(l[:10]))
                     for i, (l, _) in enumerate(pts) if i % every == 0 or i == last)
    return ('<section class="card"><div class="ch">%s</div><svg class="chart" viewBox="0 0 %d %d" role="img" aria-label="%s">'
            '<defs><linearGradient id="ga" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6366F1" stop-opacity=".28"/>'
            '<stop offset="1" stop-color="#6366F1" stop-opacity="0"/></linearGradient></defs>%s'
            '<path d="%s" fill="url(#ga)"/><path d="%s" class="ln"/>%s%s</svg></section>'
            % (E(trend.get('title') or 'Over time'), W, H, E(trend.get('title') or 'trend'), base, area, path, dots, labels))


def bar_chart(bars):
    items = [(str(i[0]), num(i[1])) for i in (bars.get('items') or []) if isinstance(i, (list, tuple)) and len(i) >= 2]
    items = [(l, v) for l, v in items if v is not None][:6]
    if not items:
        return ''
    hi = max(v for _, v in items) or 1
    rows = ''.join('<div class="bar%s"><div class="bh"><span class="bl">%s</span><span class="bv">%s</span></div><div class="bt"><div class="bf" style="width:%.1f%%"></div></div></div>'
                   % (' first' if n == 0 else '', E(l), E(fmt(v)), max(3, 100 * v / hi)) for n, (l, v) in enumerate(items))
    return '<section class="card"><div class="ch">%s</div><div class="bars">%s</div></section>' % (E(bars.get('title') or 'Side by side'), rows)


def kpis(items):
    out = []
    for k in (items or [])[:4]:
        tr = (k.get('trend') or '').lower()
        arrow = {'up': '↑', 'down': '↓'}.get(tr, '→')
        out.append('<div class="kpi"><div class="kl">%s</div><div class="kv">%s</div>%s%s</div>' % (
            E(k.get('label')), E(k.get('value')),
            ('<span class="pill %s">%s %s</span>' % (E(tr or 'flat'), arrow, E(k.get('change')))) if k.get('change') else '',
            ('<div class="km">%s</div>' % E(k.get('means'))) if k.get('means') else ''))
    return ('<section class="kpis">%s</section>' % ''.join(out)) if out else ''


def listcard(title, items, a, b, limit=3):
    rows = ''.join('<li><strong>%s</strong>%s</li>' % (E(i.get(a)), ('<span>%s</span>' % E(i.get(b))) if i.get(b) else '') for i in (items or [])[:limit] if i.get(a))
    return ('<section class="card"><div class="ch">%s</div><ul class="ls">%s</ul></section>' % (E(title), rows)) if rows else ''


def top(items, noun):
    rows = ''.join('<li><span class="rk">%d</span><div><div class="tt">%s</div>%s%s</div></li>' % (n + 1, E(i.get('title')),
                   ('<div class="ts">%s</div>' % E(i.get('stat'))) if i.get('stat') else '',
                   ('<div class="tw">%s</div>' % E(i.get('why'))) if i.get('why') else '') for n, i in enumerate([i for i in (items or []) if i.get('title')][:3]))
    return ('<section class="card"><div class="ch">Your best %s</div><ol class="top">%s</ol></section>' % (E(noun), rows)) if rows else ''


def tiles(title, kicker, items, a, b, cls):
    rows = ''.join('<div class="tile"><div class="tn">%s</div><div class="tx">%s</div>%s</div>' % (('%02d' % (n + 1)) if kicker == 'num' else kicker, E(i.get(a)),
                   ('<div class="tb">%s</div>' % E(i.get(b))) if i.get(b) else '') for n, i in enumerate([i for i in (items or []) if i.get(a)][:3]))
    return ('<section class="block %s"><h2>%s</h2><div class="tiles">%s</div></section>' % (cls, E(title), rows)) if rows else ''


def mike(items):
    rows = ''.join('<li><div class="ml">%s</div>%s</li>' % (E(i.get('lesson')), ('<div class="mf"><b>For you</b>%s</div>' % E(i.get('for_you'))) if i.get('for_you') else '')
                   for i in [i for i in (items or []) if i.get('lesson')][:3])
    return ('<section class="mike"><div class="mh"><span class="mm">★</span><div><h2>What Mike would tell you</h2>'
            '<p>From Mike’s own playbook, applied to your numbers.</p></div></div><ul>%s</ul></section>' % rows) if rows else ''


CSS = """
:root{--ink:#0F172A;--ink2:#1E293B;--paper:#F5F7FA;--card:#FFFFFF;--line:#E2E8F0;--text:#0F172A;--soft:#475569;
--gold:#6366F1;--gold2:#EEF2FF;--purple:#4F46E5;--warm:#FFF7E8;--warmline:#F1D9A8;--warmink:#8A5300;--up:#17663F;--upbg:#E3F2E9;--down:#A3221A;--downbg:#FBE6E3;--flatbg:#EEF2F6;
--h:'Inter',system-ui,-apple-system,'Segoe UI',sans-serif;--b:'Inter',system-ui,-apple-system,'Segoe UI',sans-serif;color-scheme:light}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--text);font:500 18px/1.55 var(--b);
padding:24px max(16px,env(safe-area-inset-right)) 56px max(16px,env(safe-area-inset-left))}
main{max-width:1040px;margin:0 auto;display:grid;gap:20px}
h1,h2{font-family:var(--h);font-weight:800;letter-spacing:-.02em;margin:0;line-height:1.15;text-wrap:balance}
.hero{background:var(--ink);color:#fff;border-radius:28px;padding:clamp(24px,4vw,44px);display:grid;gap:22px;position:relative;overflow:hidden}
.hero:after{content:"";position:absolute;right:-120px;top:-120px;width:340px;height:340px;border-radius:50%;background:radial-gradient(circle,rgba(99,102,241,.35),transparent 70%)}
.top-row{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;position:relative}
.badge{display:inline-flex;align-items:center;gap:8px;border:1px solid rgba(165,180,252,.55);color:#C7D2FE;border-radius:99px;padding:6px 14px;font:700 13px/1 var(--b);letter-spacing:.14em;text-transform:uppercase}
.badge i{width:8px;height:8px;border-radius:50%;background:#34D399;display:inline-block}
.date{color:#CBD5E1;font-weight:600}
.hero h1{font-size:clamp(32px,5.4vw,54px);position:relative}
.meta{color:#CBD5E1;font-size:16px;position:relative}.meta b{color:#fff}
.verdict{font-size:clamp(19px,2.2vw,22px);line-height:1.5;max-width:62ch;color:#fff;position:relative;margin:0}
.move{background:#fff;color:var(--ink);border-radius:20px;padding:20px 24px;display:grid;gap:6px;position:relative}
.move .k{font:800 12px/1 var(--b);letter-spacing:.16em;text-transform:uppercase;display:flex;align-items:center;gap:8px}
.move .k{color:var(--purple)}.move .k:before{content:"";width:10px;height:10px;border-radius:3px;background:var(--purple)}
.move .t{font-family:var(--h);font-weight:800;font-size:clamp(20px,2.6vw,26px);line-height:1.25}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px}
.kpi{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:20px 22px;display:grid;gap:6px;align-content:start;box-shadow:0 1px 0 rgba(24,24,25,.03),0 10px 30px -18px rgba(24,24,25,.25)}
.kl{font-weight:700;font-size:15px;color:var(--soft);text-transform:uppercase;letter-spacing:.06em}
.kv{font-family:var(--h);font-weight:800;letter-spacing:-.03em;font-size:44px;line-height:1}
.pill{justify-self:start;border-radius:99px;padding:4px 12px;font-weight:700;font-size:15px}
.pill.up{background:var(--upbg);color:var(--up)}.pill.down{background:var(--downbg);color:var(--down)}.pill.flat{background:#F1F5F9;color:var(--ink2)}
.km{color:var(--soft);font-size:16px;line-height:1.45}
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:22px 24px;min-width:0;box-shadow:0 10px 30px -22px rgba(24,24,25,.3)}
.ch{font:800 13px/1 var(--b);letter-spacing:.14em;text-transform:uppercase;color:var(--ink);margin-bottom:16px;display:flex;align-items:center;gap:8px}
.ch:before{content:"";width:18px;height:3px;border-radius:2px;background:var(--gold)}
.chart{width:100%;height:auto;display:block}
.g{stroke:var(--line);stroke-width:2}.ln{fill:none;stroke:var(--purple);stroke-width:3.5;stroke-linejoin:round;stroke-linecap:round}
.dot{fill:#fff;stroke:var(--purple);stroke-width:3}.dot.end{fill:var(--purple);stroke:#fff;stroke-width:3}
.v{fill:var(--ink);font:700 15px var(--b);text-anchor:middle}.xl{fill:var(--soft);font:600 14px var(--b)}
.bars{display:grid;gap:14px}.bh{display:flex;justify-content:space-between;gap:12px;font-weight:600;margin-bottom:6px}
.bl{overflow-wrap:anywhere}.bv{font-weight:800;white-space:nowrap}
.bt{background:var(--flatbg);border-radius:99px;height:10px;overflow:hidden}.bf{height:100%;border-radius:99px;background:#A5B4FC}
.bar.first .bf{background:var(--purple)}
ul.ls,ol.top,.mike ul{margin:0;padding:0;list-style:none;display:grid;gap:12px}
ul.ls li{border-left:3px solid var(--gold);padding:2px 0 2px 14px}ul.ls strong{display:block;font-size:18px}ul.ls span{display:block;color:var(--soft);font-size:16px;margin-top:2px}
ol.top li{display:grid;grid-template-columns:40px 1fr;gap:12px;align-items:start}
.rk{width:40px;height:40px;border-radius:12px;background:var(--gold2);color:var(--purple);font-weight:800;display:grid;place-items:center;font-family:var(--h);font-size:18px}
.tt{font-weight:800;font-size:18px;line-height:1.3}.ts{font-weight:700;color:var(--ink2);font-size:15px;margin-top:2px}.tw{color:var(--soft);font-size:16px;margin-top:2px}
.block h2{font-size:26px;margin:6px 0 14px}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:22px;display:grid;gap:8px;align-content:start}
.tn{font-family:var(--h);font-weight:800;font-size:15px;color:var(--purple);letter-spacing:.06em}
.ideas .tn{color:#047857;background:#ECFDF5;justify-self:start;border-radius:99px;padding:4px 12px;font:800 12px/1.2 var(--b);letter-spacing:.12em;text-transform:uppercase}
.tx{font-weight:800;font-size:19px;line-height:1.35}.tb{color:var(--soft);font-size:16px}
.mike{background:linear-gradient(180deg,#FFFDF8,var(--warm));border:1px solid var(--warmline);border-radius:28px;padding:clamp(22px,3.5vw,34px)}
.mh{display:flex;gap:16px;align-items:center;margin-bottom:20px}
.mm{flex:none;width:52px;height:52px;border-radius:16px;background:var(--warmink);color:#fff;display:grid;place-items:center;font-size:24px}
.mh h2{font-size:clamp(22px,3vw,28px)}.mh p{margin:4px 0 0;color:var(--soft);font-size:16px}
.mike li{background:rgba(255,255,255,.8);border-radius:18px;padding:18px 20px;border:1px solid var(--warmline)}
.ml{font-weight:800;font-size:19px;line-height:1.4}.mf{margin-top:8px;color:var(--ink2);font-size:16px}.mf b{display:inline-block;margin-right:8px;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--warmink)}
.next{display:grid;gap:0;margin:0;padding:0;list-style:none}
.next li{display:grid;grid-template-columns:28px 1fr;gap:12px;padding:0 0 16px;position:relative}
.next li:before{content:"";width:14px;height:14px;border-radius:50%;border:3px solid var(--ink);background:#fff;margin-top:5px;z-index:1}
.next li:not(:last-child):after{content:"";position:absolute;left:6px;top:22px;bottom:0;width:2px;background:var(--line)}
.next li:first-child:before{background:var(--purple);border-color:var(--purple)}
.foot{text-align:center;color:var(--soft);font-size:15px;padding-top:6px}.foot a{color:var(--ink);font-weight:700}
.demo{background:var(--warm);border:1px dashed var(--warmline);color:var(--ink);font-weight:700;border-radius:14px;padding:10px 14px;text-align:center;font-size:15px}
@media (max-width:760px){.grid2{grid-template-columns:1fr}.kv{font-size:38px}}
"""


def render(d):
    plat = (d.get('platform') or '').lower()
    pname = 'YouTube' if plat.startswith('y') else 'Instagram'
    noun = 'videos' if pname == 'YouTube' else 'posts'
    title = ('%s’s %s Analytics' % (d['name'], pname)) if d.get('name') else '%s Analytics' % pname
    P = []
    if d.get('demo'):
        P.append('<div class="demo">Sample page with illustrative numbers, for the demo.</div>')
    meta = ' · '.join(x for x in [('<b>%s</b>' % E(d['window'])) if d.get('window') else '', ('Numbers from %s' % E(d['source'])) if d.get('source') else ''] if x)
    P.append('<header class="hero"><div class="top-row"><span class="badge"><i></i>%s analytics</span><span class="date">%s</span></div>'
             '<h1>%s</h1>%s%s%s</header>' % (
                 E(pname), E(long_date(d.get('date'))), E(title),
                 ('<div class="meta">%s</div>' % meta) if meta else '',
                 ('<p class="verdict">%s</p>' % E(d['verdict'])) if d.get('verdict') else '',
                 ('<div class="move"><div class="k">The one move</div><div class="t">%s</div></div>' % E(d['one_move'])) if d.get('one_move') else ''))
    P.append(kpis(d.get('kpis')))
    row = [line_chart(d['trend']) if isinstance(d.get('trend'), dict) else '', bar_chart(d['bars']) if isinstance(d.get('bars'), dict) else '']
    row = [r for r in row if r]
    if row: P.append(('<div class="grid2">%s</div>' if len(row) == 2 else '%s') % ''.join(row))
    row = [r for r in [listcard('What started agent conversations', d.get('conversations'), 'what', 'result'), top(d.get('top'), noun)] if r]
    if row: P.append(('<div class="grid2">%s</div>' if len(row) == 2 else '%s') % ''.join(row))
    P.append(tiles('Coaching points', 'num', d.get('coaching'), 'point', 'because', 'coach'))
    P.append(tiles('Ideas to try next', 'Idea', d.get('ideas'), 'idea', 'why', 'ideas'))
    P.append(mike(d.get('mike')))
    nxt = [n for n in d.get('next') or [] if n][:5]
    if nxt:
        P.append('<section class="card"><div class="ch">Your next seven days</div><ol class="next">%s</ol></section>' % ''.join('<li><span>%s</span></li>' % E(n) for n in nxt))
    doc = d.get('doc') or {}
    foot = []
    if doc.get('name'):
        nm = ('<a href="%s">%s</a>' % (E(doc['link']), E(doc['name']))) if str(doc.get('link', '')).startswith('https://') else '<b>%s</b>' % E(doc['name'])
        foot.append('The full report: %s%s.' % (nm, (' in ' + E(doc['where'])) if doc.get('where') else ''))
    foot.append('Your Brain Board shows this read too.')
    P.append('<footer class="foot">%s</footer>' % ' '.join(foot))
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            '<title>%s</title><link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@500;600;700;800&display=swap">'
            '<style>%s</style></head><body><main>%s</main></body></html>') % (E(title), CSS, ''.join(p for p in P if p))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('json_path'); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    try:
        d = json.load(open(a.json_path, encoding='utf-8'))
        assert isinstance(d, dict)
    except Exception as e:
        print('render_analytics: cannot read %s (%s)' % (a.json_path, e), file=sys.stderr); sys.exit(2)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)) or '.', exist_ok=True)
    with open(a.out, 'w', encoding='utf-8') as f:
        f.write(render(d))
    print(a.out)


if __name__ == '__main__':
    main()
