# 사용법: python3 make_index.py https://photos.instarhotel.com
# photos/ 폴더와 captions.json, _작업용/recs.json 을 읽어 photos.json + index.html 생성
import json, os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = (sys.argv[1] if len(sys.argv) > 1 else "").rstrip("/")
CATS = {
 "original":"사진촬영 원본(사진작가 아카이브 1~5)",
 "exterior":"건물 외관","lobby":"로비·복도·공용부","amenity":"어메니티·비품",
 "room-economy":"이코노미룸","room-standard":"스탠다드룸","room-deluxe":"디럭스룸",
 "room-twin":"트윈룸","room-special":"스페셜룸(3인 이상·가족)","room-ruby-pet":"루비룸(애견동반)",
 "photozone-mirror":"인스타 거울 포토존","room":"객실(공통)","staff":"직원 촬영 실사"}
recs = json.load(open(os.path.join(HERE, "_작업용", "recs.json"), encoding="utf-8"))
caps = json.load(open(os.path.join(HERE, "captions.json"), encoding="utf-8"))
items = []
for r in recs:
    cap, tags = caps.get(r["id"], ["", ""])
    cat = r["cats"][0]
    url = (BASE + "/photos/" + r["file"]) if BASE else ("photos/" + r["file"])
    it = {"id": r["id"], "category": CATS.get(cat, cat), "description": cap,
          "tags": [t for t in tags.split(",") if t],
          "orientation": "가로" if r["width"] >= r["height"] else "세로",
          "size": f'{r["width"]}x{r["height"]}', "url": url}
    if r.get("date"): it["shot_date"] = r["date"]
    items.append(it)
meta = {"title": "호텔인스타 본점(INSTA HOTEL, 수원) 블로그용 사진 목록",
        "hotel": "호텔인스타 본점 · 수원 영통 삼성디지털시티 인근 · instarhotel.com",
        "how_to_use": "블로그 글 내용에 맞는 사진을 description/tags로 골라 id와 url을 함께 적어주세요. 사진을 지어내지 말고 이 목록에 있는 url만 사용하세요.",
        "count": len(items), "photos": items}
json.dump(meta, open(os.path.join(HERE, "photos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
e = html.escape
order = list(CATS.values())
rows = []
for c in order:
    group = [i for i in items if i["category"] == c]
    if not group: continue
    rows.append(f'<h2>{e(c)} <small>({len(group)}장)</small></h2><table><tr><th>사진</th><th>ID</th><th>설명</th><th>태그</th><th>방향</th><th>URL</th></tr>')
    for i in group:
        rows.append(f'<tr><td><img src="{e(i["url"])}" loading="lazy" alt="{e(i["description"])}"></td>'
                    f'<td>{e(i["id"])}</td><td>{e(i["description"])}</td><td>{e(", ".join(i["tags"]))}</td>'
                    f'<td>{i["orientation"]}</td><td><a href="{e(i["url"])}">{e(i["url"])}</a></td></tr>')
    rows.append("</table>")
page = f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>{e(meta["title"])}</title><style>
body{{font-family:system-ui,sans-serif;max-width:1200px;margin:24px auto;padding:0 16px;color:#222}}
table{{border-collapse:collapse;width:100%;margin-bottom:32px}}td,th{{border:1px solid #ddd;padding:6px;font-size:14px;vertical-align:top;text-align:left}}
img{{width:160px;height:auto;display:block}}h2 small{{color:#888;font-weight:400}}.note{{background:#f6f6f6;padding:12px 16px;border-radius:8px}}
</style></head><body><h1>{e(meta["title"])}</h1>
<div class="note"><p><b>{e(meta["hotel"])}</b></p><p>AI 안내: {e(meta["how_to_use"])}</p>
<p>전체 {len(items)}장 · 기계가 읽는 목록: <a href="photos.json">photos.json</a></p></div>
{"".join(rows)}</body></html>'''
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
print("ok", len(items), "BASE=", BASE or "(상대경로)")
