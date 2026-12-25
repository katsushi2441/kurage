#!/usr/bin/env python3
"""s2b.png（「AIを導入したいリフォーム会社に、優先してお願いしたい」の段）を公開中の vibeblog から撮り直す
（2026-12-25・AI-IT顧問の案内を「2日でつくる」と「AI導入のお試し」に直したのに合わせて）。見出しの左の線から。"""
import asyncio
from playwright.async_api import async_playwright
U="https://exbridge.jp/vibeblog/2026-12-22-nagoya-reform-island-kitchen-ai-it-komon.html"
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={"width":530,"height":1400},device_scale_factor=2)
        await pg.goto(U,wait_until="networkidle")
        h=pg.locator("h2",has_text="優先してお願いしたい").first
        bb=await h.bounding_box()
        await pg.screenshot(path="s2b.png",full_page=True,clip={"x":0,"y":bb["y"]-6,"width":530,"height":560})
        from PIL import Image; Image.open("s2b.png").crop((0,0,1060,1045)).save("s2b.png")  # 最後の切れた行を落とす
        await b.close()
asyncio.run(main())
