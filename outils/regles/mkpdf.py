import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page()
        await pg.goto('file://'+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/rules.html'); await pg.wait_for_timeout(800)
        await pg.pdf(path=__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../../regles/Birds_Rules_EN.pdf',format='A4',print_background=True,display_header_footer=True,
          header_template='<span></span>',footer_template='<div style="font:8px DejaVu Sans,sans-serif;color:#8a7856;width:100%;text-align:center"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
          margin={'top':'16mm','bottom':'18mm','left':'15mm','right':'15mm'})
        await b.close()
asyncio.run(main())
