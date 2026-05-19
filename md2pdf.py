import sys
import os
import asyncio
from markdown_it import MarkdownIt
from playwright.async_api import async_playwright

async def generate_pdf(md_file):
    if not os.path.exists(md_file):
        print(f"Hata: {md_file} bulunamadı amk.")
        return

    pdf_file = os.path.splitext(md_file)[0] + '.pdf'
    
    # Markdown dosyasını oku
    with open(md_file, 'r', encoding='utf-8') as f:
        md_text = f.read()

    # HTML'e çevir
    md = MarkdownIt()
    html_content = md.render(md_text)

    # CSS dosyası yoksa varsayılanı oluştur
    css_path = 'style.css'
    if not os.path.exists(css_path):
        default_css = """
body { font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif; color: #333; line-height: 1.6; margin: 0; padding: 0; }
h1, h2, h3 { color: #1a365d; font-weight: 600; }
h1 { font-size: 24pt; border-bottom: 2px solid #e2e8f0; padding-bottom: 10px; margin-bottom: 20px; text-align: center; }
h2 { font-size: 18pt; margin-top: 30px; border-bottom: 1px solid #edf2f7; padding-bottom: 5px; }
p { font-size: 11pt; text-align: justify; }
img { max-width: 100%; height: auto; border-radius: 8px; box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1); margin: 20px auto; display: block; }
a { color: #3182ce; text-decoration: none; }
li { font-size: 11pt; margin-bottom: 5px; }
.markdown-body { padding: 40px; }
"""
        with open(css_path, 'w', encoding='utf-8') as f:
            f.write(default_css)
            
    with open(css_path, 'r', encoding='utf-8') as f:
        css = f.read()

    # Full HTML dokümanını oluştur
    full_html = f'''
    <!DOCTYPE html>
    <html lang="tr">
    <head>
        <meta charset="UTF-8">
        <style>
        {css}
        </style>
    </head>
    <body>
        <div class="markdown-body">
            {html_content}
        </div>
    </body>
    </html>
    '''
    
    temp_html = 'temp_pdf_render.html'
    with open(temp_html, 'w', encoding='utf-8') as f:
        f.write(full_html)

    print(f"Playwright ile {pdf_file} basılıyor, bekle biraz...")
    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            html_path = 'file:///' + os.path.abspath(temp_html).replace('\\', '/')
            
            await page.goto(html_path, wait_until='networkidle')
            await page.pdf(
                path=pdf_file, 
                format='A4',
                print_background=True,
                margin={'top': '20px', 'right': '20px', 'bottom': '20px', 'left': '20px'}
            )
            await browser.close()
            print(f"Al amk, hazır: {pdf_file}")
        except Exception as e:
            print(f"Bir bokluk çıktı: {e}")
            
    # Temizlik
    if os.path.exists(temp_html):
        os.remove(temp_html)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Kullanım: python md2pdf.py <dosyaadi.md>")
    else:
        asyncio.run(generate_pdf(sys.argv[1]))
