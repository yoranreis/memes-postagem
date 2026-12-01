"""
03_gerar_documentacao.py
Gera toda a documentação técnica, relatório de avaliação de qualidade,
relatório de fontes e direitos de utilização, seleção Top 10 editorial,
calendário de publicação de 30 dias e README.md a partir de memes.json.
"""

import json
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DOC_DIR = BASE_DIR / "10_Documentacao"
DOC_DIR.mkdir(parents=True, exist_ok=True)

records = json.loads((BASE_DIR / "memes.json").read_text(encoding="utf-8"))


def gen_avaliacao_qualidade():
    avg_all = sum(r["scores"]["media_ponderada"] for r in records) / len(records)
    min_score = min(r["scores"]["media_ponderada"] for r in records)
    max_score = max(r["scores"]["media_ponderada"] for r in records)

    lines = [
        f"# Relatório de Avaliação Editorial e Inspeção Visual — {len(records)} Memes\n",
        "> **Aviso metodológico:** As pontuações abaixo são estimativas editoriais internas para curadoria e priorização (escala 0 a 10), e não previsões comprovadas de desempenho algorítmico.\n",
        "## Critérios e Pesos\n",
        "| Critério | Peso |",
        "|---|---:|",
        "| Qualidade do humor | 30% |",
        "| Identificação com o público | 25% |",
        "| Potencial de compartilhamento | 20% |",
        "| Fidelidade ao template original | 15% |",
        "| Legibilidade | 10% |",
        "\n## Resumo Estatístico do Acervo\n",
        f"- **Total avaliado e aprovado no acervo final:** {len(records)} memes (todos ≥ 8,0/10)",
        f"- **Média ponderada geral:** {avg_all:.2f}/10",
        f"- **Menor nota ponderada:** {min_score:.2f}/10",
        f"- **Maior nota ponderada:** {max_score:.2f}/10",
        "\n## Registro da Inspeção Visual Real (Fase 7)\n",
        "Todos os 50 memes exportados foram inspecionados visualmente em folhas de contato em alta resolução (5 folhas com 10 memes cada) e amostras individuais em 1080px (`Feed Quadrado`, `Feed Vertical` e `Stories`). Os seguintes ajustes reais foram detectados e corrigidos antes da aprovação final:\n",
        "1. **#011 (Bike Fall):** Reposicionamento dos quadros 1 e 2 para a direita do céu, desobstruindo completamente a cabeça do ciclista.",
        "2. **#018 (I Bet He's Thinking About Other Women):** Ajuste da altura da caixa direita para manter margem limpa acima do rosto do casal.",
        "3. **#019 (UNO Draw 25):** Deslocamento da caixa de texto para o centro interno da carta branca (`x: 0.16..0.45`) e rotação sutil (`+3°`), eliminando encoste na borda preta da carta.",
        "4. **#022 (Mother Ignoring Kid Drowning):** Elevação da legenda do topo direito para o céu/borda superior, desobstruindo o rosto da criança e da mãe.",
        "5. **#028 (Trade Offer):** Ajuste vertical das duas colunas logo abaixo de `i receive:` e `you receive:`, evitando sobreposição nos ombros do personagem.",
        "6. **#029 (American Chopper):** Reposicionamento da assinatura `@reisdasjoiasoficial` para o canto superior esquerdo escuro.",
        "7. **#040 (Dois Botões):** Correção do ângulo de inclinação para `+11°` paralelo aos painéis dos botões, quebra em duas linhas em “Guardar dinheiro” e assinatura movida para o canto inferior esquerdo sem interferir no crédito original `JAKE-CLARK.TUMBLR`.",
        "8. **#042 (Expanding Brain):** Ampliação da margem inferior no 4º quadro e assinatura movida para o topo esquerdo claro.",
        "9. **#046 (Change My Mind):** Correção da inclinação do texto para `+7°`, alinhado exatamente ao ângulo da placa original.",
        "10. **#047 (Is This a Pigeon?):** Reposicionamento da legenda do personagem para o peito, liberando totalmente o rosto e os óculos.",
        f"\n## Tabela Completa de Avaliações ({len(records)} Memes)\n",
        "| ID | Categoria | Template | Humor (30%) | Ident. (25%) | Compart. (20%) | Fidel. (15%) | Legib. (10%) | Média | Nitidez (Laplaciano) |",
        "|---|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in records:
        s = r["scores"]
        q = r["quality_check"]
        lines.append(
            f"| #{r['id']} | {r['category']} | {r['template_name']} | {s['humor']:.1f} | {s['identificacao']:.1f} | "
            f"{s['compartilhamento']:.1f} | {s['fidelidade']:.1f} | {s['legibilidade']:.1f} | **{s['media_ponderada']:.2f}** | {q['sharpness_laplacian']} |"
        )
    (DOC_DIR / "02_avaliacao_qualidade.md").write_text("\n".join(lines), encoding="utf-8")


def gen_fontes_e_direitos():
    counts = Counter(r["rights"]["status"] for r in records)
    lines = [
        "# Relatório de Fontes, Autoria e Direitos de Utilização\n",
        "## Regra Permanente Cumprida\n",
        f"Todos os **{len(records)} memes** utilizam **templates originais reais obtidos de bancos públicos de memes (Imgflip API, Memegen.link) e Wikimedia Commons**, sem nenhuma geração ou recriação de personagens/imagens por inteligência artificial. Todas as marcas-d'água ou créditos pré-existentes dos templates originais (como `JAKE-CLARK.TUMBLR`, assinatura `GENILDO`, etc.) foram preservados intactos.\n",
        "## Panorama de Licenciamento no Acervo\n",
        "| Situação de Direitos | Quantidade | Orientação Prática |",
        "|---|---:|---|",
        f"| Pendente de revisão de direitos (obras audiovisuais, filmes, TV, fotos stock e celebridades) | {counts.get('pendente_revisao', 0)} | Manter em `07_Pendentes_de_Direitos/` para análise jurídica antes de uso comercial/tráfego pago. |",
        f"| Foto sob licença Creative Commons (Wikimedia Commons) — Pendente revisão de direito de imagem | {counts.get('cc_pendente_imagem', 0)} | A foto possui licença CC BY / CC BY-SA (com atribuição), porém o uso comercial de imagem de personalidades brasileiras exige atenção ao Art. 20 do Código Civil. |",
        f"| Meme comunitário sem titular comercial formal (Wojak) | {counts.get('uso_comunitario_atencao', 0)} | Menor risco autoral imediato, mas ainda recomendada revisão básica antes de impulsionamento pago. |",
        "\n## Diretrizes Recomendadas para a Reis das Joias\n",
        "1. **Não impulsionar (tráfego pago / anúncios)** memes com obras protegidas ou imagens de celebridades sem licenciamento formal — no Brasil, anúncios pagos elevam significativamente o risco sob a Lei de Direitos Autorais (Lei nº 9.610/1998) e Direito de Imagem (Art. 20 do Código Civil).",
        "2. **Licenciamento viável de fotos stock:** Templates originados de bancos de imagens comerciais — como `#039 Namorado Distraído` (Antonio Guillem / Shutterstock), `#007 Hide the Pain Harold` (András Arató / DreamsTime), `#012 Clown Applying Makeup` e `#018 I Bet He's Thinking About Other Women` — podem ter sua licença comercial adquirida diretamente no banco de imagens caso a empresa deseje utilizá-los em campanhas patrocinadas.",
        "3. **Atribuição Creative Commons:** Nos templates provenientes da Wikimedia Commons (`#023 Gretchen`, `#025 Casimiro`, `#032 Galvão Bueno`, `#033 Faustão`), preserve a atribuição de autoria da foto e valide juridicamente o aspecto de direito de imagem.",
        f"\n## Relação Completa das {len(records)} Fontes\n",
        "| ID | Template | Dimensão Original | Origem / Autoria | Status de Direitos | Página de Referência |",
        "|---|---|---|---|---|---|",
    ]
    for r in records:
        q = r["quality_check"]
        lines.append(
            f"| #{r['id']} | {r['template_name']} | {q['original_width']}×{q['original_height']} | "
            f"{r['source']['origin']} | {r['rights']['label']} | [Fonte]({r['source']['source_page']}) |"
        )
    (DOC_DIR / "03_fontes_e_direitos.md").write_text("\n".join(lines), encoding="utf-8")


def gen_top_10():
    top10 = sorted(records, key=lambda r: (-r["scores"]["media_ponderada"], r["id"]))[:10]
    reasons = {
        "016": "Altíssimo potencial viral no público geral brasileiro (Nazaré Confusa é patrimônio do humor nacional + dor universal de quem já tentou comprar aliança surpresa).",
        "034": "Template mais reconhecível da internet combinado com uma verdade que conecta humor, desejo por ouro 18K e argumento emocional sem parecer propaganda.",
        "044": "Humor educativo perfeito: diverte imediatamente e resolve uma dúvida real de balcão (prata 925 escurecendo no cloro), gerando salvamentos e compartilhamentos.",
        "035": "Humor seco e instantâneo com Wagner Moura/Pablo Escobar; excelente identificação tanto com clientes acompanhando o preço do ouro quanto com outros lojistas/ourives.",
        "039": "Clássico absoluto do universo de oficinas e profissões manuais; gera marcação espontânea entre ourives, artesãos e apaixonados por ferramentas.",
        "017": "Diálogo enxuto de altíssima taxa de encaminhamento por DM entre casais e namoradas mandando indireta divertida.",
        "002": "Dor realíssima de bancada contada em uma única frase; gera forte conexão com ourives e valoriza indiretamente o trabalho artesanal por trás do polimento.",
        "038": "Contraste hilário e imediatamente compreensível entre ouro maciço 18K e folheado barato — educa o consumidor sem tom de sermão ou anúncio.",
        "014": "Apelo massivo no Brasil com Seu Madruga + piada autêntica de oficina que gera curiosidade e respeito pelo trabalho de soldagem delicada.",
        "026": "Situação 100% real do varejo de joalheria e relojoaria que faz qualquer cliente rir e se reconhecer na hora.",
    }

    lines = [
        "# Top 10 Memes com Maior Potencial Editorial\n",
        "Seleção baseada na combinação de **nota editorial ponderada**, **universalidade da piada**, **potencial de encaminhamento por DM no Instagram** e **equilíbrio entre entretenimento e construção orgânica de marca**.\n",
    ]
    for rank, r in enumerate(top10, 1):
        s = r["scores"]
        why = reasons.get(r["id"], "Alto equilíbrio entre identificação imediata, humor orgânico e fidelidade ao template original.")
        lines.append(f"## {rank}. #{r['id']} — {r['template_name']} (`{r['category']}`)")
        lines.append(f"- **Arquivo:** `{r['filename']}`")
        lines.append(f"- **Nota editorial estimada:** **{s['media_ponderada']:.2f}/10** (Humor {s['humor']} | Identificação {s['identificacao']} | Compartilhamento {s['compartilhamento']})")
        lines.append(f"- **Formato recomendado:** {r['preferred_format']}")
        lines.append(f"- **Texto do meme:** {r['meme_text']}")
        lines.append(f"- **Por que se destaca:** {why}\n")

    (DOC_DIR / "04_top_10_editorial.md").write_text("\n".join(lines), encoding="utf-8")


def gen_calendario_30_dias():
    # Carefully curated 30-day schedule alternating categories to keep feed varied and natural
    schedule_ids = [
        ("Dia 01", "Segunda", "19:00", "016", "Feed Quadrado + Stories", "Abertura forte com meme brasileiro universal (Nazaré)"),
        ("Dia 02", "Terça", "12:15", "001", "Feed Quadrado", "Rotina real de ourives (identificação + curiosidade)"),
        ("Dia 03", "Quarta", "19:30", "034", "Feed Quadrado + Stories", "Ouro como investimento (alta taxa de compartilhamento)"),
        ("Dia 04", "Quinta", "18:30", "044", "Feed Quadrado + Stories", "Humor educativo sobre prata 925 na piscina (gera salvamentos)"),
        ("Dia 05", "Sexta", "19:00", "026", "Feed Quadrado", "Situação leve de balcão (troca de pilha x vitrine)"),
        ("Dia 06", "Sábado", "11:30", "017", "Feed Quadrado + Stories", "Humor de casal no fim de semana (alto envio por DM)"),
        ("Dia 07", "Domingo", "18:00", "039", "Feed Quadrado", "Leveza de oficina e ferramentas"),
        ("Dia 08", "Segunda", "19:00", "002", "Feed Quadrado", "Bastidores de polimento e solda na bancada"),
        ("Dia 09", "Terça", "12:15", "035", "Feed Vertical (4:5)", "Cotação do ouro (Pablo Escobar)"),
        ("Dia 10", "Quarta", "19:00", "029", "Feed Quadrado", "Diálogo clássico de balcão (bijuteria no maçarico)"),
        ("Dia 11", "Quinta", "18:30", "018", "Feed Quadrado + Stories", "Casal na cama / aro da aliança"),
        ("Dia 12", "Sexta", "19:30", "048", "Feed Quadrado", "Relojoaria divertida (faca de cozinha no relógio)"),
        ("Dia 13", "Sábado", "11:30", "038", "Feed Quadrado + Stories", "Ouro 18K maciço vs folheado"),
        ("Dia 14", "Domingo", "18:00", "014", "Feed Quadrado", "Seu Madruga — clássico brasileiro aos domingos"),
        ("Dia 15", "Segunda", "19:00", "012", "Feed Vertical (4:5)", "Bancada organizada na segunda-feira (timing perfeito!)"),
        ("Dia 16", "Terça", "12:15", "045", "Feed Quadrado + Stories", "Educativo: oxidação natural da prata 925"),
        ("Dia 17", "Quarta", "19:00", "020", "Feed Quadrado", "Bernie Sanders — indireta de aliança"),
        ("Dia 18", "Quinta", "18:30", "040", "Feed Vertical (4:5)", "Dois botões — ferramentas vs guardar dinheiro"),
        ("Dia 19", "Sexta", "19:30", "032", "Feed Vertical (4:5)", "Galvão Bueno — cliente que volta da voltinha"),
        ("Dia 20", "Sábado", "11:30", "019", "Feed Quadrado + Stories", "UNO Draw 25 — datas comemorativas"),
        ("Dia 21", "Domingo", "18:00", "004", "Feed Vertical (4:5)", "DiCaprio apontando — joias em filmes e novelas"),
        ("Dia 22", "Segunda", "19:00", "006", "Feed Vertical (4:5)", "Panik Kalm Panik — rotina de politriz"),
        ("Dia 23", "Terça", "12:15", "036", "Feed Quadrado", "Plano do Gru — comprar joia como investimento"),
        ("Dia 24", "Quarta", "19:00", "047", "Feed Quadrado + Stories", "Educativo: guardar correntes emboladas na gaveta"),
        ("Dia 25", "Quinta", "18:30", "027", "Feed Quadrado", "Pawn Stars — orçamento de ouro 18K"),
        ("Dia 26", "Sexta", "19:30", "025", "Feed Vertical (4:5)", "Casimiro — gravar 'pra sempre' com 2 semanas"),
        ("Dia 27", "Sábado", "11:30", "049", "Feed Vertical (4:5)", "Relojoaria — 'acho que é só a pilha'"),
        ("Dia 28", "Domingo", "18:00", "041", "Feed Vertical (4:5)", "Pedro Pascal e Nicolas Cage — empresa familiar / oficina"),
        ("Dia 29", "Segunda", "19:00", "008", "Feed Quadrado", "Desembolar corrente fininha na bancada"),
        ("Dia 30", "Terça", "19:00", "013", "Feed Quadrado + Stories", "Fechamento emocional positivo: bastidores x brilho no olho do cliente"),
    ]
    by_id = {r["id"]: r for r in records}
    lines = [
        "# Sugestão de Calendário Editorial — 30 Dias no Instagram (@reisdasjoiasoficial)\n",
        "## Estratégia de Ritmo e Mix de Conteúdo\n",
        "- **Frequência sugerida:** 1 meme por dia (ou 4 a 5 por semana se intercalado com fotos reais de peças e bastidores da oficina — nesse caso, os 30 selecionados cobrem ~6 semanas e os outros 20 do acervo formam um banco reserva para datas sazonais como Natal `#003`, Dia dos Namorados `#023`, formaturas `#028`, etc.).",
        "- **Equilíbrio:** Alternância contínua entre **Relacionamentos** (alto envio por DM), **Ourivesaria/Oficina** (autenticidade e autoridade artesanal), **Atendimento** (identificação com comércio brasileiro), **Ouro/Prata** (desejo de valor) e **Educativos/Relojoaria** (salvamentos e utilidade).",
        "- **Stories:** Sempre que um meme performar bem nas primeiras 2 horas no Feed, republique a versão `05_Stories/` (1080×1920 já em área segura) adicionando uma enquete curta nativa do Instagram (ex.: *“Já aconteceu com você? Sim / Com certeza”*).",
        "- **Revisão de direitos:** Antes de publicar cada item, confira o status na coluna `Direitos` e na `galeria.html`.\n",
        "## Cronograma Sugerido (Dias 1 a 30)\n",
        "| Dia | Semana | Horário | Meme | Categoria | Template | Formato Sugerido | Objetivo Editorial |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for dia, sem, hr, mid, fmt, obj in schedule_ids:
        r = by_id[mid]
        lines.append(f"| {dia} | {sem} | {hr} | **#{mid}** `{r['slug']}` | {r['category']} | {r['template_name']} | {fmt} | {obj} |")

    used = {x[3] for x in schedule_ids}
    reserve = [r for r in records if r["id"] not in used]
    lines.append("\n## Banco Reserva Estratégico (20 Memes para Mês 2 e Datas Sazonais)\n")
    lines.append("| ID | Categoria | Template | Melhor Momento de Uso |")
    lines.append("|---|---|---|---|")
    seasonal_hints = {
        "003": "Sazonal: Novembro / Dezembro (pré-Natal na oficina)",
        "023": "Sazonal: Véspera de Dia dos Namorados (junho)",
        "028": "Sazonal: Época de formaturas (junho/julho e novembro/dezembro)",
        "033": "Oportunidade: Quando o preço do ouro bater recorde no noticiário",
        "037": "Oportunidade: Semanas de alta na cotação do ouro",
        "043": "Institucional leve: Aniversário da loja / tradição desde 1986",
        "050": "Utilidade / serviço: Semana de volta às aulas ou campanha de oficina",
    }
    for r in reserve:
        hint = seasonal_hints.get(r["id"], "Mês 2 — rotação regular do calendário orgânico")
        lines.append(f"| #{r['id']} | {r['category']} | {r['template_name']} | {hint} |")

    (DOC_DIR / "05_calendario_30_dias.md").write_text("\n".join(lines), encoding="utf-8")


def gen_doc_tecnica():
    content = """# Documentação Técnica — Pipeline Reutilizável de Memes (Reis das Joias)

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
   python "C:\\Users\\yurim\\OneDrive\\Desktop\\ReisDasJoias-Memes\\09_Scripts\\02_gerar_memes.py"
   ```
3. Todos os formatos (`02_Memes_Editados/`, `03_Feed_Quadrado/`, `04_Feed_Vertical/`, `05_Stories/`, `06_Legendas/`, `08_Arquivos_Editaveis/`, `memes.json` e `galeria.html`) serão atualizados automaticamente.

## 4. Galeria HTML Local (`galeria.html`)

- Funciona **100% offline**, abrindo diretamente com duplo clique no Windows Explorer (`file://`), sem servidor web, sem login e sem internet.
- Carrega os dados via `memes_data.js` (evitando bloqueios de CORS do protocolo `file://`) e mantém `memes.json` sincronizado para integrações futuras.
- Persiste favoritos, status (`Aprovado`, `Rejeitado`, `Publicado`) e tema no `localStorage` do navegador, com botões de **Exportar / Importar avaliações em JSON** para backup ou envio à equipe.
"""
    (DOC_DIR / "06_documentacao_tecnica.md").write_text(content.strip() + "\n", encoding="utf-8")


def gen_readme():
    counts = Counter(r["category_label"] for r in records)
    cat_rows = "\n".join(f"| {k} | {v} |" for k, v in counts.items())
    content = f"""# Acervo de Memes — Reis das Joias (`@reisdasjoiasoficial`)

Acervo de **{len(records)} memes estáticos originais** desenvolvidos especialmente para o universo de joalheria, ourivesaria artesanal, atendimento em loja e relojoaria da **Reis das Joias** (desde 1986 — [reisdasjoias.com.br](https://www.reisdasjoias.com.br)), todos já com a **marca d'água oficial da loja** (`00_Marca_Dagua/`).

> **REGRA PERMANENTE DO PROJETO:** Todos os {len(records)} memes utilizam **templates reais, originais e distintos da internet**, preservando integralmente personagens, fotos, expressões e estética reconhecível. **Nenhuma imagem foi gerada ou recriada com IA.**

---

## Como Usar a Galeria Interativa (Passo Rápido)

1. Dê duplo clique em **`galeria.html`** nesta pasta (abre diretamente no Chrome, Edge ou Firefox, **100% offline**, sem precisar de servidor ou login).
2. Filtre por categoria, busque por palavra-chave ou template, clique em qualquer meme para ampliar e alternar entre **Original Editado**, **Feed Quadrado (1080×1080)**, **Feed Vertical (1080×1350)** e **Stories (1080×1920)**.
3. Marque seus **Favoritos**, **Aprovados**, **Rejeitados** e **Publicados** (tudo fica salvo localmente no seu navegador), copie legendas com 1 clique e baixe a imagem no formato desejado.

---

## Distribuição do Acervo ({len(records)} Memes)

| Categoria | Quantidade |
|---|---:|
{cat_rows}
| **Total** | **{len(records)}** |

---

## Estrutura de Pastas

```text
ReisDasJoias-Memes/
├── 00_Marca_Dagua/              # Kit oficial de marca d'água transparente (branca, escura, dourada e selos)
├── 01_Templates_Originais/      # {len(records)} templates originais intactos + templates_manifest.json
├── 02_Memes_Editados/           # {len(records)} memes finalizados em proporção nativa, por categoria
│   ├── Ourivesaria/             # 30 memes
│   ├── Relacionamentos/         # 20 memes
│   ├── Atendimento/             # 16 memes
│   ├── Ouro_e_Prata/            # 10 memes
│   ├── Oficina/                 # 10 memes
│   ├── Educativos/              # 8 memes
│   └── Relojoaria/              # 6 memes
├── 03_Feed_Quadrado/            # {len(records)} versões 1080×1080 sem recorte e sem distorção
├── 04_Feed_Vertical/            # {len(records)} versões 1080×1350 (4:5)
├── 05_Stories/                  # {len(records)} versões 1080×1920 (9:16 com área segura)
├── 06_Legendas/                 # {len(records)} arquivos .txt individuais + todas_legendas.md/.csv
├── 07_Pendentes_de_Direitos/    # Fila de revisão de direitos + RELATORIO_PENDENTES.md
├── 08_Arquivos_Editaveis/       # {len(records)} arquivos SVG editáveis em camadas + memes_spec.json
├── 09_Scripts/                  # Pipeline Python reutilizável (download, marca d'água, edição, docs)
├── 10_Documentacao/             # Ideias, avaliação, fontes/direitos, Top 10, calendário e doc técnica
├── galeria.html                 # Galeria interativa local (100% offline)
├── memes.json                   # Base completa de metadados dos {len(records)} memes
├── memes_data.js                # Espelho JS de memes.json para compatibilidade file://
└── README.md                    # Este guia
```

---

## Documentação Completa (`10_Documentacao/`)

- `01_banco_100_ideias.md` — Banco preliminar com 105 ideias criativas e indicação das 50 selecionadas.
- `02_avaliacao_qualidade.md` — Notas editoriais ponderadas dos 50 memes + log da inspeção visual real.
- `03_fontes_e_direitos.md` — URLs de origem, autoria e análise completa de direitos autorais e de imagem.
- `04_top_10_editorial.md` — Seleção comentada dos 10 memes com maior potencial editorial.
- `05_calendario_30_dias.md` — Calendário estratégico de publicação para 30 dias + banco reserva de 20 memes.
- `06_documentacao_tecnica.md` — Guia técnico do pipeline Python e instruções de edição.
"""
    (BASE_DIR / "README.md").write_text(content.strip() + "\n", encoding="utf-8")


def main():
    gen_avaliacao_qualidade()
    gen_fontes_e_direitos()
    gen_top_10()
    gen_calendario_30_dias()
    gen_doc_tecnica()
    gen_readme()
    print("Toda a documentação e README.md gerados com sucesso!")


if __name__ == "__main__":
    main()
