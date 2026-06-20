#!/usr/bin/env python3
import os, json, time, subprocess

# Use curl for all network I/O: macOS system Python lacks a usable CA bundle,
# but curl uses the system keychain with full TLS verification (verified working).
def curl_json(url, body):
    p = subprocess.run(
        ["curl","-sS","--fail-with-body","-X","POST",url,
         "-H",f"Authorization: Bearer {KEY}",
         "-H","Content-Type: application/json","-d",body],
        capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        raise RuntimeError(f"curl rc={p.returncode}: {(p.stdout or p.stderr)[:200]}")
    return json.loads(p.stdout)

def curl_download(url, outpath):
    p = subprocess.run(["curl","-sS","--fail","-o",outpath,url],
                       capture_output=True, text=True, timeout=180)
    if p.returncode != 0:
        raise RuntimeError(f"download rc={p.returncode}: {p.stderr[:200]}")

API = "https://api.x.ai/v1/images/generations"
MODEL = "grok-imagine-image"
KEY = os.environ["XAI_API_KEY"]
ROOT = "/Users/davemarkovich/Desktop/3S Projects"

def masked():
    return f"{KEY[:6]}...{KEY[-4:]} (len {len(KEY)})"

# (product_label, folder_rel, slug, prompt)
JOBS = [
 # ---- Milo (kids emotional companion) ----
 ("Milo","Milo/Brand/logos","milo-a",
  "A premium mascot logo for a children's emotional-support companion app. A soft, round, "
  "gender-neutral plush-like creature with big calm gentle eyes, lovable and dog-hearted but NOT a "
  "literal dog, a cuddly blank-slate friend. A small subtle heart marking on its belly. Soothing "
  "trauma-informed palette: soft sage green and calm sky blue with warm amber accents, absolutely no "
  "alarming reds. Rounded friendly forms, gentle soft gradients, modern clean vector mascot. The mark "
  "is LARGE and centered with generous negative space on a clean off-white background. Premium, warm, "
  "huggable. No text. NOT enclosed in any circle, ring or badge frame."),
 ("Milo","Milo/Brand/logos","milo-b",
  "A minimal premium logo mark: a small round sleepy companion creature with big calm closed eyes, "
  "gently cradled in a softly curving sprout and vine, symbolising growing together. Soft sage-green "
  "to sky-blue gradient with a single warm amber heart accent. Calm, trauma-informed, soothing, no "
  "harsh reds. Modern clean vector, LARGE and centered, lots of whitespace, clean off-white "
  "background. Premium and gentle. No text. NOT inside a circle or badge."),

 # ---- Ezra (Hebrew elderly assistant) ----
 ("Ezra","Senior-Helper/Brand/logos","ezra-a",
  "A warm, dignified logo mark for a gentle digital helper for older people. A pair of warm, gentle "
  "cupped hands tenderly holding a soft glowing light, symbolising patient, respectful guidance and "
  "help. Reassuring and human, never childish or condescending. Warm dignified palette: warm olive "
  "green and soft teal with warm gold light. Smooth modern vector with gentle gradients, high warmth. "
  "LARGE and centered, generous negative space, clean warm-cream background. Premium and trustworthy. "
  "No text. NOT enclosed in a circle or badge frame."),
 ("Ezra","Senior-Helper/Brand/logos","ezra-b",
  "A warm dignified emblem for a senior-helper guide app: a gentle guiding compass-star fused with a "
  "soft protective hand motif, symbolising a patient guide that shows the way. Calm, respectful, "
  "grown-up, never cartoonish. Warm sand and olive-green with warm gold accent. Clean modern vector, "
  "soft highlights, LARGE and centered, lots of whitespace, clean warm-cream background. Premium, "
  "reassuring. No text. NOT inside a circle, ring or badge."),

 # ---- Chore Wars (family/roommate chore game) ----
 ("Chore Wars","Chore-Wars/Brand/logos","chore-a",
  "A playful heroic quest emblem for a family chore game app. A friendly bold shield with a bright "
  "star, and a broom crossed with a feather-duster like heroic adventuring tools. Fun, warm, "
  "family-friendly quest energy, cartoon-vector style with crisp clean outlines and bold flat color. "
  "Bright distinct palette: vivid teal and royal blue with sunny yellow and a pop of coral. LARGE and "
  "centered, generous whitespace, clean light background. Premium, joyful, game-y. No text. NOT "
  "enclosed in a circle frame."),
 ("Chore Wars","Chore-Wars/Brand/logos","chore-b",
  "A bold playful adventure crest for a family chore quest game: a heraldic banner with a shining "
  "star and crossed cleaning-tools-as-heroic-weapons (mop and brush), with a little victory sparkle. "
  "Energetic, friendly, festive quest-map vibe, clean cartoon vector, bold flat colors with crisp "
  "outlines. Bright distinct palette: emerald green and bright blue with golden yellow and coral "
  "accents. LARGE and centered, lots of whitespace, clean light background. Premium and fun. No "
  "text. NOT inside a circle or ring."),

 # ---- Rent-Fairness / Hogen (anti-rent-gouging) ----
 ("Hogen","Rent-Fairness/Brand/logos","hogen-a",
  "A trustworthy mission-driven emblem for an anti-rent-gouging, fair-housing service. Balanced "
  "scales in perfect equilibrium where one pan gently cradles a small simple house, symbolising fair "
  "rent. Clean, confident, civic-trust feeling. Deep trustworthy teal-blue and fair green with a warm "
  "gold accent. Strong modern geometric vector, crisp, premium. LARGE and centered, generous "
  "negative space, clean light background. Reassuring and credible. No text. NOT enclosed in a circle "
  "or badge frame."),
 ("Hogen","Rent-Fairness/Brand/logos","hogen-b",
  "A strong protective emblem for a fair-rent guardian service: a confident shield shape gently "
  "sheltering a small simple home, with a subtle balance / equals motif suggesting fairness and "
  "protection. Mission-driven, dependable, premium. Deep blue-green with warm gold accent, clean "
  "modern geometric vector. LARGE and centered, lots of whitespace, clean light background. "
  "Trustworthy and reassuring. No text. NOT inside a circle or ring."),

 # ---- Mascots (locked palettes from brand kits) ----
 ("Scout","Media-Network/01-Scout/Brand/logos","scout-a",
  "A premium editorial mascot logo: a dapper bloodhound detective with long soulful ears, wearing a "
  "smart bowtie and holding a magnifying glass, calm confident expression, the look of a meticulous "
  "deal-finder who already found it. Architectural-editorial premium style. Palette: deep navy "
  "background #0d1d31 with brass gold #d9a441 as the single spotlight accent and bone #f4ecdd. Clean "
  "refined vector with subtle depth. LARGE and centered, generous negative space. No text. NOT "
  "enclosed in a circle or badge frame."),
 ("Fetch","Media-Network/02-Fetch/Brand/logos","fetch-a",
  "A premium mascot logo: a friendly loyal golden retriever joyfully delivering a small tag or "
  "envelope in its mouth (a captured lead), bright eager eyes, tireless good-dog energy. Clean modern "
  "vector with warm depth. Palette: deep teal background #06231f to #136b63, with safety orange "
  "#ff7a2f as the single spotlight accent and golden #f6c069 coat, bone #fdf3e3. LARGE and centered, "
  "generous whitespace. Premium and warm. No text. NOT enclosed in a circle or badge frame."),
 ("Inq","Media-Network/03-Inq/Brand/logos","inq-a",
  "A gallery-premium mascot logo: a clever, elegant octopus art-director holding fine drawing pens in "
  "several of its arms, calm and intelligent expression, the senior creative who makes things look "
  "expensive. Refined editorial vector with smooth gradients. Palette: near-black indigo background "
  "#0b0913 up to #2a2340, with ink-violet #8a78f2 as the single spotlight accent and cream #f3ecdf. "
  "LARGE and centered, generous negative space, gallery restraint. No text. NOT enclosed in a circle "
  "or badge frame."),
 ("Echo","Media-Network/04-Echo/Brand/logos","echo-a",
  "A stage-premium mascot logo: a theatrical, charismatic parrot performer mid-flourish, expressive "
  "and showman-like, nature's perfect mimic, under a warm spotlight. Rich cinematic vector with "
  "velvet depth. Palette: deep plum velvet background #160610 up to #5a2350, with warm gold #ffc24a "
  "as the single spotlight accent and cream #fbeede, dusty-rose details. LARGE and centered, generous "
  "negative space. Premium and theatrical. No text. NOT enclosed in a circle or badge frame."),

 # ---- Refine-only ----
 ("J8NIX","J8NIX/Brand/logos","j8nix-refine-a",
  "A refined, confident premium abstract logo mark for a smart operations operating-system. A sleek "
  "geometric glyph suggesting smooth continuous flow and automation, an elegant interlocking "
  "infinity/figure-eight motion built from clean precise strokes, bolder and more confident than a "
  "hairline. Warm peach-cream #f5d0a8 mark on a deep charcoal #1c1c1e background, subtle premium "
  "sheen. Sleek, modern, high-end tech. LARGE and centered, generous negative space. No text. NOT "
  "enclosed in a circle or badge frame."),
 ("Shomer","Shomer/Core/Brand/logos","shomer-refine-a",
  "A refined modern guardian crest for a Jewish community safety app. A strong, confident protective "
  "emblem combining a clean Star of David with a subtle shield silhouette, conveying watchful "
  "guardianship and strength. Premium brushed-silver and warm gold, dignified and powerful, modern "
  "and clean (not a literal old sheriff badge, not cluttered). LARGE and centered on a deep charcoal "
  "background, generous negative space. Confident and premium. No text. NOT enclosed in a heavy "
  "circular badge frame."),
]

print("Grok image generation starting. Key:", masked(), "| model:", MODEL, "| jobs:", len(JOBS))
manifest = []
for i,(label,folder,slug,prompt) in enumerate(JOBS,1):
    outdir = os.path.join(ROOT, folder)
    os.makedirs(outdir, exist_ok=True)
    outpath = os.path.join(outdir, slug + ".jpg")
    body = json.dumps({"model":MODEL,"prompt":prompt,"n":1})
    ok=False; err=None; url=None
    for attempt in (1,2):
        try:
            d=curl_json(API,body)
            url=d["data"][0]["url"]
            curl_download(url,outpath)
            ok=True; break
        except Exception as e:
            err=str(e)[:200]; time.sleep(2)
    status = "OK" if ok else "FAIL"
    print(f"[{i}/{len(JOBS)}] {label:10s} {slug:18s} {status}" + ("" if ok else f"  -> {err}"))
    manifest.append({"label":label,"slug":slug,"folder":folder,
                     "path":outpath if ok else None,"rel":f"{folder}/{slug}.jpg" if ok else None,
                     "ok":ok,"err":err})

with open(os.path.join(ROOT,"3s-logos-review","manifest.json"),"w") as f:
    json.dump(manifest,f,indent=2)
okc=sum(1 for m in manifest if m["ok"])
print(f"\nDONE: {okc}/{len(JOBS)} generated. Manifest written.")
