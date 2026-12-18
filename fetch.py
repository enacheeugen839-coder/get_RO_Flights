import json
import sys
from camoufox.sync_api import Camoufox

AIRPORTS = ("henri-coanda", "baneasa")
saved = 0

with Camoufox(headless="virtual", os="linux", i_know_what_im_doing=True) as browser:
    page = browser.new_page()

    # Warm up on the homepage so Cloudflare can clear and set cf_clearance
    try:
        page.goto("https://bucharestairports.ro/", wait_until="domcontentloaded", timeout=60000)
        page.wait_for_timeout(10000)
        print(f"Homepage title: {page.title()}")
    except Exception as e:
        print(f"Homepage warm-up error: {e}")

    for airport in AIRPORTS:
        url = f"https://bucharestairports.ro/wp-json/fds/v1/flights?airport={airport}&language=ro"
        raw_text = ""
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(5000)
            raw_text = page.evaluate("() => document.body.innerText")
            data = json.loads(raw_text)
            filename = f"flights_{airport}.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
            print(f"Saved {airport}: {len(data)} flights -> {filename}")
            saved += 1
        except Exception as e:
            print(f"Failed {airport}: {e}")
            print(f"Page snippet: {raw_text[:300]}")

    page.close()

if saved == 0:
    sys.exit(1)
