# Documentação Técnica — Pipeline Reutilizável de Memes (Reis das Joias)

## 1. Arquitetura do Projeto

O pipeline foi construído inteiramente em **Python 3** com bibliotecas padrão e de código aberto confiáveis:

- **Pillow (PIL 12.x):** Composição tipográfica com anti-aliasing, quebra automática de linhas, cálculo iterativo de ajuste em caixa (`fit_text_in_box`), contorno preto clássico (`stroke_width` / `stroke_fill`), camadas rotacionadas (`BICUBIC`), assinatura discreta `@reisdasjoiasoficial` e exportação sem distorção para os 3 formatos do Instagram.
- **OpenCV (cv2 4.x) + NumPy:** Verificação automatizada de integridade de arquivos baixados, leitura de dimensões reais e cálculo de nitidez por variância do Laplaciano.
- **Tipografia nativa do Windows:** `impact.ttf` (Impact clássico), `arialbd.ttf` (Arial Bold), `segoeuib.ttf` (Segoe UI Bold — estética limpa estilo X/Twitter e Instagram), com suporte completo à acentuação em português brasileiro (`á, à, â, ã, é, ê, í, ó, ô, õ, ú, ç`).

> **Regra Permanente:** Nenhuma imagem é gerada ou alterada por IA generativa. Os templates originais em `01_Templates_Originais/` permanecem intactos e separados dos arquivos finais.

## 2. Scripts Reutilizáveis (`09_Scripts/`)

| Script | Função |
|---|---|
| `00_definir_acervo.py` | Define a especificação declarativa dos 50 memes (textos, coordenadas normalizadas, fontes, rotações, legendas e avaliações) e grava `08_Arquivos_Editaveis/memes_spec.json`. |
| `01_baixar_templates.py` | Baixa todos os 50 templates originais reais de fontes públicas (Imgflip API, Memegen.link, Wikimedia Commons), valida dimensões/formato e grava `01_Templates_Originais/templates_manifest.json`. |
| `02_gerar_memes.py` | Lê o manifesto e a especificação, renderiza os 50 memes em alta resolução (largura base 1080px preservando proporção original), gera `Feed Quadrado (1080×1080)`, `Feed Vertical (1080×1350)`, `Stories (1080×1920)` em zona segura, arquivos `.svg` editáveis em camadas, legendas individuais (`.txt`, `.md`, `.csv`), cópias de revisão de direitos em `07_Pendentes_de_Direitos/` e os arquivos `memes.json` e `memes_data.js`. |
| `03_gerar_documentacao.py` | Regenera automaticamente os relatórios de qualidade, direitos, Top 10, calendário de 30 dias e `README.md` a partir de `memes.json`. |

## 3. Como Editar ou Adicionar Novos Memes

### Opção A — Edição visual direta (Figma, Illustrator, Inkscape ou Photopea)
1. Abra qualquer arquivo `.svg` da pasta `08_Arquivos_Editaveis/`.
2. O SVG contém camadas separadas: `Template_Original`, `Cabecalho_Branco` (quando aplicável) e `Textos_Editaveis`.
3. Edite o texto, tamanho ou posição livremente e exporte em PNG.

### Opção B — Edição reprodutível em lote via Python
1. Edite `08_Arquivos_Editaveis/memes_spec.json` (ou `09_Scripts/00_definir_acervo.py`) para alterar textos, posições `[x0, y0, x1, y1]`, fontes ou legendas.
2. Execute no PowerShell:
   ```powershell
   python "C:\Users\yurim\OneDrive\Desktop\ReisDasJoias-Memes\09_Scripts\02_gerar_memes.py"
   ```
3. Todos os formatos (`02_Memes_Editados/`, `03_Feed_Quadrado/`, `04_Feed_Vertical/`, `05_Stories/`, `06_Legendas/`, `08_Arquivos_Editaveis/`, `memes.json` e `galeria.html`) serão atualizados automaticamente.

## 4. Galeria HTML Local (`galeria.html`)

- Funciona **100% offline**, abrindo diretamente com duplo clique no Windows Explorer (`file://`), sem servidor web, sem login e sem internet.
- Carrega os dados via `memes_data.js` (evitando bloqueios de CORS do protocolo `file://`) e mantém `memes.json` sincronizado para integrações futuras.
- Persiste favoritos, status (`Aprovado`, `Rejeitado`, `Publicado`) e tema no `localStorage` do navegador, com botões de **Exportar / Importar avaliações em JSON** para backup ou envio à equipe.
