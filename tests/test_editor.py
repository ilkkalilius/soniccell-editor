"""Runs the editor against a simulated SonicCell. See tests/README.md."""
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
FAKE = (ROOT / "tests/fake-soniccell.js").read_text()
PRESETS = {f.name: f.read_text() for f in sorted((ROOT / "presets").glob("*.json"))}
BEATS = {f.name: f.read_text() for f in sorted((ROOT / "presets/beats").glob("*.json"))}

FOLDER = """
window.FS=%s;window.BS=%s;
const mk=(F,n)=>({kind:'file',name:n,getFile:async()=>new File([F[n]],n),
  createWritable:async()=>({write:async b=>{F[n]=await b.text()},close:async()=>{}})});
window.showDirectoryPicker=async()=>({name:'presets',kind:'directory',
  values:async function*(){for(const n in FS)yield mk(FS,n);
    yield{kind:'directory',name:'beats',values:async function*(){for(const n in BS)yield mk(BS,n)}}},
  getFileHandle:async n=>mk(FS,n)});
"""

failures = 0


def check(label, ok, detail=""):
    global failures
    failures += not ok
    print(("ok    " if ok else "FAIL  ") + label + ("" if ok else f"  {detail}"))


def main():
    names = {}
    for text in PRESETS.values():
        for q in json.loads(text)["parts"]:
            names[f"87/{64 + ord(q['bank'][-1]) - 65}/{q['number'] - 1}"] = q["sound"]
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": 1360, "height": 1010})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        names["86/64/4"] = "StandardKit1"
        page.add_init_script(FAKE + ";Object.assign(NM,%s);" % json.dumps(names) + FOLDER % (json.dumps(PRESETS), json.dumps(BEATS)))
        page.goto((ROOT / "index.html").as_uri())

        def mem(part, offset):
            return page.evaluate(f"mem[((16*128)*128+{31 + part})*128+{offset}]")

        def ready():
            page.wait_for_timeout(150)
            page.wait_for_selector("#starter:not([disabled])", timeout=20000)

        def load(name):
            page.select_option("#starter", label=name)
            ready()

        page.click("#usb")
        page.wait_for_selector("#status.ok", timeout=20000)
        ready()
        check("connect and read", page.input_value("#pname") == "Seq:Template", page.input_value("#pname"))

        page.locator("#rows tr").nth(1).locator("input").first.fill("77")
        page.wait_for_timeout(150)
        check("slider writes level", mem(2, 7) == 77, mem(2, 7))
        page.click("#undo")
        ready()
        check("undo", mem(2, 7) == 100, mem(2, 7))

        page.click("[data-t=combine]")
        for v in (0, 1, 2):
            page.check(f'#picks input[value="{v}"]')
        page.fill("#points", "C3, C5")
        page.click("#split")
        page.wait_for_timeout(200)
        got = [(mem(n, 0), mem(n, 23), mem(n, 24)) for n in (1, 2, 3)]
        check("split", got == [(0, 0, 47), (0, 48, 71), (0, 72, 127)], got)
        page.click("[data-t=sounds]")

        page.click("#folder")
        page.wait_for_function(f"files.length==={len(PRESETS)}&&beats.length==={len(BEATS)}")
        check("folder lists presets and beats", True)
        bad = page.evaluate("beats.filter(b=>b.error).map(b=>b.title+': '+b.error)")
        check("all beats are valid", not bad, bad)

        for name in PRESETS:
            load(name[:-5])
            cls, text = page.get_attribute("#status", "class"), page.inner_text("#status")
            check("preset " + name[:-5], cls == "ok", text)
            want = json.loads(PRESETS[name]).get("beat")
            if want:
                check("  its beat is selected", page.evaluate("beat&&beat.title") == want, want)
            same = page.evaluate("Object.keys(BLOCKS).every(k=>S[k].every((v,i)=>{const a=plus(BLOCKS[k][0],i);return (mem[((a[0]*128+a[1])*128+a[2])*128+a[3]]||0)===v}))")
            check("  synth memory matches", same)

        load("Rocket ballad")
        page.click(".num >> nth=0")
        page.keyboard.press("3")
        page.wait_for_timeout(150)
        check("number key unmutes", mem(3, 27) == 0, mem(3, 27))
        page.evaluate("notes.length=0")
        page.keyboard.press("b")
        page.wait_for_timeout(2500)
        if "--screenshot" in sys.argv:
            page.screenshot(path=str(ROOT / "docs/screenshot.png"))
        page.keyboard.press("b")
        page.wait_for_timeout(200)
        notes = page.evaluate("notes")
        on = [n for n in notes if n[0] & 0xF0 == 0x90]
        check("beat plays on channel 10", len(on) > 5 and all(n[0] & 15 == 9 for n in on), len(on))
        check("every note is released", len(on) == sum(n[0] & 0xF0 == 0x80 for n in notes))

        page.click("#save")
        page.wait_for_timeout(400)
        saved = page.evaluate("FS['RocketBallad.json']")
        check("save setup", bool(saved) and json.loads(saved)["format"] == "soniccell-setup")
        page.locator("#rows tr").nth(0).locator("input").first.fill("3")
        page.wait_for_timeout(150)
        load("RocketBallad")
        check("load setup restores level", mem(1, 7) == 112, mem(1, 7))

        page.click("[data-t=sounds]")
        page.uncheck("#srx")
        page.click("#scan")
        page.wait_for_function("/: (8|16|24|32) sounds/.test(document.getElementById('progtext').textContent)", timeout=20000)
        page.click("#cancel")
        ready()
        before = page.evaluate("JSON.stringify(catalog)")
        count = len(json.loads(before))
        check("names are read and kept in the browser", count >= 8 and page.evaluate("localStorage.getItem('soniccell-sounds')") == before, count)
        page.click("#savenames")
        page.wait_for_function("!!FS['SonicCell sounds.json']")
        text = page.evaluate("FS['SonicCell sounds.json']")
        check("save names", json.loads(text)["format"] == "soniccell-sounds" and len(json.loads(text)["sounds"]) == count)
        page.evaluate("setCatalog([])")
        page.evaluate("refresh()")
        check("names load from the folder", page.evaluate("JSON.stringify(catalog)") == before)
        page.evaluate("setCatalog([])")
        page.set_input_files("#namesfile", {"name": "n.json", "mimeType": "application/json", "buffer": text.encode()})
        page.wait_for_function(f"catalog.length==={count}")
        check("names load from a file", page.evaluate("JSON.stringify(catalog)") == before)
        page.set_input_files("#namesfile", {"name": "bad.json", "mimeType": "application/json", "buffer": b'{"format":"soniccell-beat"}'})
        page.wait_for_selector("#status.bad")
        check("a wrong names file changes nothing", page.evaluate("JSON.stringify(catalog)") == before)
        every = """[[87,0],[87,1],[87,64],[87,70],[121,0],[86,0],[86,64],[120,0],[93,11],[92,3]]
            .every(([m,l])=>{const b=bankOf(bankName(m,l));return b[0]===m&&b[1]===l})"""
        check("every bank name can be read back", page.evaluate(every))
        check("no page errors", not errors, errors)
        browser.close()
    print(f"\n{failures} failed" if failures else "\nAll tests passed")
    return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
