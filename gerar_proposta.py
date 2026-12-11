import os
from reportlab.lib.colors import HexColor, black
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph, Table, TableStyle

OUT = "Proposta_Comercial_Oficial.pdf"
W, H = A4
NAVY = HexColor("#294A85")
GRID = HexColor("#D5D9E0")

# Fonte Arial do Windows com Fallback para Helvetica
font_dir = r"C:\Windows\Fonts"
fonts = {
    "regular": os.path.join(font_dir, "arial.ttf"),
    "bold": os.path.join(font_dir, "arialbd.ttf"),
    "italic": os.path.join(font_dir, "ariali.ttf"),
    "bolditalic": os.path.join(font_dir, "arialbi.ttf"),
}

if all(os.path.exists(v) for v in fonts.values()):
  pdfmetrics.registerFont(TTFont("ArialCustom", fonts["regular"]))
  pdfmetrics.registerFont(TTFont("ArialBold", fonts["bold"]))
  pdfmetrics.registerFont(TTFont("ArialItalic", fonts["italic"]))
  pdfmetrics.registerFont(TTFont("ArialBoldItalic", fonts["bolditalic"]))
  REG, BOLD, ITALIC, BOLDITALIC = (
      "ArialCustom",
      "ArialBold",
      "ArialItalic",
      "ArialBoldItalic",
  )
else:
  REG, BOLD, ITALIC, BOLDITALIC = (
      "Helvetica",
      "Helvetica-Bold",
      "Helvetica-Oblique",
      "Helvetica-BoldOblique",
  )

# Estilos de Texto
body = ParagraphStyle(
    "body", fontName=REG, fontSize=8.0, leading=9.5, textColor=black
)
section = ParagraphStyle(
    "section",
    fontName=BOLD,
    fontSize=9.2,
    leading=11.0,
    textColor=NAVY,
    spaceAfter=2,
)
small = ParagraphStyle("small", fontName=REG, fontSize=7.5, leading=9.0)
table_header = ParagraphStyle(
    "th", fontName=BOLD, fontSize=8.0, leading=9.5, textColor=NAVY
)


def P(c, text, x, y_top, w, h, style=body):
  p = Paragraph(text, style)
  _, ph = p.wrap(w, h)
  p.drawOn(c, x, y_top - ph)
  return ph


def line(c, x1, y, x2, width=0.7, color=NAVY):
  c.setStrokeColor(color)
  c.setLineWidth(width)
  c.line(x1, y, x2, y)


def header(c, is_page2=False):
  if not is_page2:
    c.setFillColor(NAVY)
    c.setFont(BOLD, 14)
    c.drawString(16 * mm, H - 17 * mm, "PROPOSTA COMERCIAL")
    c.setFont(BOLD, 8.5)
    c.drawString(
        16 * mm,
        H - 23 * mm,
        "DESENVOLVIMENTO WEB & ESTRUTURAÇÃO DE VENDAS DIGITAIS",
    )

    c.setFillColor(HexColor("#444444"))
    c.setFont(BOLD, 7.5)
    c.drawRightString(W - 16 * mm, H - 10 * mm, "Data: _____ / _____ / 2026")
    c.drawRightString(W - 16 * mm, H - 15 * mm, "Validade: 15 dias")
    c.drawRightString(W - 16 * mm, H - 20 * mm, "Ref: PROP-WEB-2026")
    line(c, 16 * mm, H - 26 * mm, W - 16 * mm, 1.2)
  else:
    # Apenas a linha demarcadora na página 2, sem qualquer texto
    line(c, 16 * mm, H - 15 * mm, W - 16 * mm, 0.8)


def client_box(c, y_top):
  x, w = 16 * mm, W - 32 * mm
  h = 20 * mm
  c.setStrokeColor(GRID)
  c.setLineWidth(0.7)
  c.rect(x, y_top - h, w, h, stroke=1, fill=0)
  c.line(x + w / 2, y_top, x + w / 2, y_top - h)
  c.setFillColor(NAVY)
  c.setFont(BOLD, 8)
  c.drawString(x + 2 * mm, y_top - 4.5 * mm, "PRESTADOR DE SERVIÇO")
  c.drawString(x + w / 2 + 2 * mm, y_top - 4.5 * mm, "CLIENTE / EMPRESA CONTRATANTE")

  P(
      c,
      "<b>Norman Soares</b><br/>Desenvolvedor Web &amp; Consultor"
      " Digital<br/>Luanda, Angola",
      x + 2 * mm,
      y_top - 6.5 * mm,
      w / 2 - 4 * mm,
      13 * mm,
      small,
  )
  P(
      c,
      "<b>EMPRESA:</b> ________________________<br/><b>A/C"
      " (Responsável):</b> ___________________<br/>Luanda, Angola",
      x + w / 2 + 2 * mm,
      y_top - 6.5 * mm,
      w / 2 - 4 * mm,
      13 * mm,
      small,
  )


def footer(c, page):
  c.setFillColor(HexColor("#555555"))
  c.setFont(REG, 7.0)
  c.drawCentredString(
      W / 2,
      8 * mm,
      "Norman Soares | Desenvolvimento Web & Soluções Digitais    Página"
      f" {page} de 2",
  )


c = canvas.Canvas(OUT, pagesize=A4)

# ================= PÁGINA 1 =================
header(c, is_page2=False)
client_box(c, H - 30 * mm)
y = H - 54 * mm


def sec(title):
  global y
  ph = P(c, title, 16 * mm, y, W - 32 * mm, 20 * mm, section)
  y -= ph + 1.2 * mm


def para(text):
  global y
  ph = P(c, text, 16 * mm, y, W - 32 * mm, 40 * mm, body)
  y -= ph + 1.8 * mm


def bullet(text):
  global y
  ph = P(c, "• " + text, 18 * mm, y, W - 34 * mm, 50 * mm, body)
  y -= ph + 1.0 * mm


sec(
    "1. DIAGNÓSTICO ESTRATÉGICO: RISCOS OCULTOS NO FUNIL DIGITAL DO"
    " ESTABELECIMENTO"
)
para(
    "Mesmo estabelecimentos com boa reputação comercial enfrentam gargalos"
    " invisíveis no canal digital que provocam a perda diária de clientes e"
    " reservas diretas para a concorrência:"
)
bullet(
    "<b>Ruptura Técnica no Ponto de Conversão (GPS):</b> A presença de"
    " hiperligações defeituosas ou mal configuradas no Google Maps impede o"
    " início automático de conversa via WhatsApp, frustrando o cliente no"
    " telemóvel e interrompendo o processo no momento de maior intenção de"
    " compra."
)
bullet(
    "<b>Conhecimento Tácito vs. Ativo Explícito do Negócio:</b> Como teorizou"
    " Michael Polanyi, <i>“sabemos mais do que conseguimos dizer”.</i> Sem um"
    " site oficial focado na conversão, as informações sobre tarifários, fotos"
    " das instalações e serviços ficam retidas na cabeça da equipa ou dispersas"
    " no atendimento manual, em vez de serem um ativo explícito e permanente"
    " da empresa."
)
bullet(
    "<b>Automação com Método vs. Ineficiência Operacional:</b> Como alertou"
    " Bill Gates: <i>“A automação aplicada a uma operação ineficiente só"
    " aumentará a ineficiência.”</i> Automatizar o atendimento via WhatsApp"
    " sem antes estruturar uma Landing Page responsiva e corrigir a ficha de"
    " localização no GPS apenas sobrecarrega a receção e diminui a conversão de"
    " vendas."
)

sec("2. OBJECTIVO DO PROJECTO")
para(
    "Desenvolvimento e publicação de uma Landing Page Comercial Exclusiva"
    " (Mobile-First), acompanhada da correção técnica e otimização SEO do"
    " perfil no Google Maps / GPS. O objetivo central é transformar a presença"
    " digital num <b>funil comercial conectado</b>, conduzindo o potencial"
    " cliente desde a descoberta até ao contacto, reserva ou venda."
)
bullet(
    "<b>Otimização de Presença Digital & Conversão (Redes Sociais & Media):</b>"
    " Transição da dependência de flyers e cartazes estáticos para conteúdos"
    " dinâmicos, sobretudo Reels/TikTok, com cortes rápidos, áudios em"
    " tendência e foco na experiência real do cliente, gastronomia, ambiente,"
    " atrações e diferenciais."
)
bullet(
    "<b>Conteúdo com função comercial:</b> Cada conteúdo deve cumprir uma"
    " etapa do funil — captar atenção, apresentar valor, gerar confiança e"
    " terminar com uma chamada para ação clara — em vez de servir apenas como"
    " divulgação."
)
bullet(
    "<b>Funil conectado à conversão imediata:</b> O tráfego das redes sociais"
    " e campanhas será encaminhado para a Landing Page e, de forma direta, para"
    " o WhatsApp de reservas/vendas. O percurso passa a ser <b>conteúdo →"
    " Landing Page → WhatsApp → atendimento → reserva/venda</b>, reduzindo a"
    " fricção na intenção de compra."
)
bullet(
    "<b>Distribuição geográfica local (Meta Ads):</b> Impulsionamento"
    " estratégico dos conteúdos de maior impacto para um raio geográfico"
    " específico, priorizando pessoas próximas do estabelecimento e com maior"
    " possibilidade de deslocação."
)
bullet(
    "<b>Informação no momento da decisão:</b> Fotos, serviços, preços/tarifários"
    " quando aplicável, localização, diferenciais e contactos são organizados"
    " numa sequência simples para que o cliente não precise procurar a"
    " informação em vários canais."
)
bullet(
    "<b>Activo digital para o negócio:</b> A empresa passa a ter uma estrutura"
    " própria que concentra a oferta e recebe tráfego das redes sociais, Google"
    " Maps e campanhas, reduzindo a dependência de publicações isoladas e do"
    " atendimento manual para explicar informações básicas."
)

sec("3. ÂMBITO DO DESENVOLVIMENTO (TAXA ÚNICA)")
bullet(
    "<b>Design Personalizado & Mobile-First:</b> Estruturação visual rápida e"
    " moderna destacando acomodações, serviços, produtos e diferenciais do"
    " estabelecimento."
)
bullet(
    "<b>Automação de Contactos via WhatsApp:</b> Integração de botões de ação"
    " rápida configurados diretamente para o contacto oficial, enviando"
    " mensagens já formatadas."
)
bullet(
    "<b>Correção e Configuração no Google Maps:</b> Eliminação de links"
    " inoperantes, ajuste de horários de funcionamento, localização exata no GPS"
    " e otimização comercial."
)
bullet(
    "<b>Galeria de Fotos & Tabela de Serviços:</b> Organização profissional do"
    " catálogo visual e tarifário para facilidade de decisão do cliente."
)

sec("4. ACOMPANHAMENTO & MANUTENÇÃO MENSAL")
bullet(
    "<b>Hospedagem & Servidor Dedicado:</b> Garantia de site online 24/7 com"
    " máxima estabilidade, segurança e carregamento rápido."
)
bullet(
    "<b>Gestão da Ficha de Localização (GPS):</b> Monitorização contínua do"
    " perfil no Google Maps para evitar edições incorretas por terceiros."
)
bullet(
    "<b>Suporte Continuado:</b> Atualização de preços, fotografias, promoções"
    " ou novos contactos sempre que solicitado pela gerência."
)

footer(c, 1)
c.showPage()

# ================= PÁGINA 2 =================
header(c, is_page2=True)
y = H - 20 * mm  # Começo do conteúdo ajustado logo abaixo da linha limpa
sec("5. INVESTIMENTO & CONDIÇÕES FINANCEIRAS")

# Tabela
data = [
    [
        Paragraph("DESCRIÇÃO DO SERVIÇO", table_header),
        Paragraph("MODALIDADE", table_header),
        Paragraph("VALOR (KZ)", table_header),
    ],
    [
        Paragraph(
            "<b>Criação da Landing Page + Otimização Técnica de"
            " GPS/Google Maps</b><br/>Desenvolvimento web, integração do"
            " WhatsApp e estruturação comercial da ficha de localização e do"
            " funil digital.",
            small,
        ),
        Paragraph("Taxa Única", small),
        Paragraph("<b>60.000 Kz</b>", small),
    ],
    [
        Paragraph(
            "<b>Hospedagem, Manutenção & Suporte Técnico</b><br/>Garantia de"
            " funcionamento 24/7, gestão do perfil no Google Maps e"
            " atualizações sob procura.",
            small,
        ),
        Paragraph("Mensal", small),
        Paragraph("<b>10.000 Kz/mês</b>", small),
    ],
]

col_widths = [103 * mm, 34 * mm, 41 * mm]
t = Table(data, colWidths=col_widths)
t.setStyle(
    TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.7, GRID),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ])
)

tw, th = t.wrap(W - 32 * mm, 50 * mm)
t.drawOn(c, 16 * mm, y - th)
y -= th + 6 * mm

para(
    "<b>Condição de Pagamento (Desenvolvimento):</b> 50% de sinal no acto da"
    " adjudicação (30.000 Kz) e 50% na publicação final do projecto com o"
    " domínio configurado (30.000 Kz)."
)

sec("6. PRAZO DE ENTREGA")
para(
    "Após o envio das fotos/informações definitivas do estabelecimento e"
    " confirmação do sinal, a versão final estará activa e online no prazo de"
    " <b>24 a 48 horas</b>."
)

# Bloco de Assinaturas
y -= 20 * mm
c.setStrokeColor(HexColor("#777777"))
c.setLineWidth(0.5)
c.line(24 * mm, y, 87 * mm, y)
c.line(123 * mm, y, 186 * mm, y)

P(
    c,
    "<b>Norman Soares</b><br/>Prestador de Serviços Web",
    24 * mm,
    y - 1.5 * mm,
    63 * mm,
    14 * mm,
    small,
)
P(
    c,
    "<b>Cliente / Empresa Contratante</b><br/>A Gerência / Direção Geral",
    123 * mm,
    y - 1.5 * mm,
    63 * mm,
    14 * mm,
    small,
)

footer(c, 2)
c.save()

print("PDF gerado com sucesso!")