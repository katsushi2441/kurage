#!/usr/bin/env python3
"""s1.png（「お願いしたい工事」の段）を公開中の vibeblog から撮り直す。見出しの左の線から、次の見出しの手前まで
（2026-12-24 本文の直しに合わせて作成。2026-12-25 次の段の古い AI-IT顧問の文が写り込んでいたので、次の見出しの手前で切るように）。"""
import asyncio
from playwright.async_api import async_playwright
U="https://exbridge.jp/vibeblog/2026-12-22-nagoya-reform-island-kitchen-ai-it-komon.html"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":530,"height":1200},device_scale_factor=2)
        await pg.goto(U,wait_until="networkidle")
        bb=await pg.locator("h2",has_text="お願いしたい工事").first.bounding_box()
        nx=await pg.locator("h2",has_text="優先してお願いしたい").first.bounding_box()
        await pg.screenshot(path="s1.png",full_page=True,clip={"x":0,"y":bb["y"]-6,"width":530,"height":nx["y"]-bb["y"]-4})
        await b.close()
asyncio.run(main())
