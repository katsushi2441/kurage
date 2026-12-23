#!/usr/bin/env python3
"""s1.png（「お願いしたい工事」の段）を公開中の vibeblog から撮り直す（2026-12-24・本文の直しに合わせて）。1060x858・見出しの左の線から。"""
import asyncio
from playwright.async_api import async_playwright
U="https://exbridge.jp/vibeblog/2026-12-22-nagoya-reform-island-kitchen-ai-it-komon.html"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":530,"height":1200},device_scale_factor=2)
        await pg.goto(U,wait_until="networkidle")
        h=pg.locator("h2",has_text="お願いしたい工事").first
        bb=await h.bounding_box()
        await pg.screenshot(path="s1.png",full_page=True,clip={"x":0,"y":bb["y"]-6,"width":530,"height":429})
        await b.close()
asyncio.run(main())
