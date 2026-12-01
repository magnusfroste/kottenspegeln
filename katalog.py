#!/usr/bin/env python3
"""Lägger Kotten och spegeln i katalogen (pending), sätter bild och Lgr22-punkter.
Kör mot den driftsatta admin-ytan via mcp.py (stödjer curriculum_ids)."""
import json
import sys

sys.path.insert(0, "/opt/data/projects/skolappar-next")
import mcp

LONG = (
    "Kotten och spegeln är ett symmetrispel i matematik för åk 1–4. Den vänstra halvan "
    "av en bild är fylld med färgade nötter i ett rutnät; den högra halvan är tomma "
    "platser. Under bilden ligger tre stora brickor, och barnet pekar på den bricka som "
    "gör hela bilden spegelvänd runt den streckade mittlinjen. Nötter, brickor och figur "
    "ritas i koden – inga bildfiler, inga anrop till andra webbplatser.\n\n"
    "Appen tränar spegelsymmetri, det momentet i det centrala innehållet för matematik "
    "åk 1–3: ”Symmetri i vardagen och hur symmetri kan konstrueras.” (Skolverket, Lgr22.) "
    "Felvalen är inte slumpade: en är samma halva förskjuten (inte speglad), en är en "
    "lodrät vändning eller en 180°-vridning, och en är en spegelbild med två nötter i "
    "andra färger. Barnet måste alltså skilja en riktig spegling från något som bara "
    "liknar den. Efter två fel pulserar rätt bricka.\n\n"
    "Svårighetsgraden stiger i små steg: först ett 3×3-rutnät med få nötter och tydliga "
    "felval, sedan fler nötter, och på sista nivån ett 4×3-rutnät med felval som ligger "
    "mycket nära spegelbilden. En runda är åtta uppgifter och tar ungefär 3–5 minuter. "
    "Fel svar kostar ingenting: brickan skakar mjukt, Kotten funderar och barnet får en "
    "ny chans – och när svaret är rätt blir bilden symmetrisk.\n\n"
    "Allt som sägs spelas upp på svenska (webbläsarens talsyntes), så barnet behöver inte "
    "kunna läsa. Gratis, ingen inloggning, inga annonser, inga länkar ut."
)

KAT = [
    "bae12b83-f7a5-4aec-b9a6-23e3b6936414",  # Matte (subject)
    "e8c8feb2-2704-4f70-a268-7122d226cd83",  # FK–2 (age)
    "0d9fb3f2-c3de-4685-938b-210d0c85ab08",  # Spel (app_type)
    "39d19ce9-f042-49e5-bbb0-b32a742e715c",  # Alla enheter (device)
]

args = {
    "title": "Kotten och spegeln",
    "description": "Vilken halva är spegelvänd?",
    "url": "https://kottenspegeln.shipholm.dev",
    "long_description": LONG,
    "image_url": "https://kottenspegeln.shipholm.dev/kort.png",
    "status": "pending",
    "category_ids": KAT,
    "creator_name": "Magnus Froste",
}

res = mcp.call("create_app", args, admin=True)
print("CREATE:", json.dumps(res, ensure_ascii=False)[:800])

# hitta id:t
app = res.get("app") or res
aid = app.get("id") if isinstance(app, dict) else None
if not aid:
    # sök upp den
    lst = mcp.call("list_apps", {"limit": 200}, admin=True)
    for a in lst if isinstance(lst, list) else lst.get("apps", []):
        if a.get("title") == "Kotten och spegeln":
            aid = a["id"]
print("ID:", aid)

if aid:
    u = mcp.call("update_app", {"id": aid, "curriculum_ids": ["MA.1-3.3.5", "MA.1-3.3.1"],
                                "status": "pending"}, admin=True)
    print("UPDATE:", json.dumps(u, ensure_ascii=False)[:600])
    s = mcp.call("set_app_image", {"id": aid,
                                   "image_url": "https://kottenspegeln.shipholm.dev/kort.png"}, admin=True)
    print("IMAGE:", json.dumps(s, ensure_ascii=False)[:400])
