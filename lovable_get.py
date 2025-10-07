from playwright.sync_api import sync_playwright
from fpdf import FPDF
import time
import os

BASE_URL = "https://docs.lovable.dev/introduction/welcome"

def get_all_links(page):
    """Extrai todos os links da barra lateral ou, como fallback, todos <a> da página"""
    page.goto(BASE_URL, wait_until="domcontentloaded")
    time.sleep(3)  # espera extra para React/Mintlify hidratar

    links = []
    try:
        links = page.eval_on_selector_all("nav a", "els => els.map(e => e.href)")
    except:
        pass

    if not links:
        print("⚠️ Nav não encontrado, pegando todos os links da página...")
        links = page.eval_on_selector_all(
            "a[href]",
            "els => els.map(e => e.href).filter(h => h.includes('docs.lovable.dev'))"
        )

    return list(dict.fromkeys(links))

def get_page_content(page, url):
    """Extrai todo o texto visível da página"""
    page.goto(url, wait_until="domcontentloaded")
    time.sleep(2)

    try:
        text = page.inner_text("body")
    except:
        text = ""

    return text.strip()

def save_to_pdf(contents, filename="documentacao_lovable.pdf"):
    """Gera PDF com títulos destacados (maiores e sublinhados)"""
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Fonte do sistema
    font_used = "Helvetica"  # fallback
    try:
        windows_font = "C:/Windows/Fonts/arial.ttf"
        if os.path.exists(windows_font):
            pdf.add_font("ArialUnicode", "", windows_font, uni=True)
            font_used = "ArialUnicode"
        elif os.path.exists("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
            pdf.add_font("DejaVuSans", "", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", uni=True)
            font_used = "DejaVuSans"
        elif os.path.exists("/System/Library/Fonts/Supplemental/Arial Unicode.ttf"):
            pdf.add_font("ArialUnicode", "", "/System/Library/Fonts/Supplemental/Arial Unicode.ttf", uni=True)
            font_used = "ArialUnicode"
    except Exception as e:
        print(f"⚠️ Não consegui carregar fonte extra, usando {font_used}: {e}")

    for title, text in contents:
        # Título destacado (maior e sublinhado)
        pdf.set_font(font_used, "U", 16)   # sublinhado e maior
        pdf.multi_cell(0, 10, title)
        pdf.ln(5)

        # Texto normal
        pdf.set_font(font_used, "", 11)
        pdf.multi_cell(0, 8, text)
        pdf.ln(10)

    pdf.output(filename)

def save_to_markdown(contents, filename="documentacao_lovable.md"):
    """Salva também uma versão em Markdown"""
    with open(filename, "w", encoding="utf-8") as f:
        for title, text in contents:
            f.write(f"# {title}\n\n{text}\n\n")

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # visível p/ debug
        page = browser.new_page()

        links = get_all_links(page)
        print(f"🔗 {len(links)} links encontrados.")

        contents = []
        for link in links:
            print(f"Extraindo: {link}")
            try:
                text = get_page_content(page, link)
                if text:
                    title = link.replace("https://docs.lovable.dev", "")
                    contents.append((title, text))
            except Exception as e:
                print(f"⚠️ Erro em {link}: {e}")

        save_to_pdf(contents)
        save_to_markdown(contents)

        browser.close()

    print("✅ Arquivos gerados: documentacao_lovable.pdf e documentacao_lovable.md")
