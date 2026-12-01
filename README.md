# Acervo de Memes — Reis das Joias (`@reisdasjoiasoficial`)

Acervo de **100 memes estáticos originais** desenvolvidos especialmente para o universo de joalheria, ourivesaria artesanal, atendimento em loja e relojoaria da **Reis das Joias** (desde 1986 — [reisdasjoias.com.br](https://www.reisdasjoias.com.br)), todos já com a **marca d'água oficial da loja** (`00_Marca_Dagua/`).

> **REGRA PERMANENTE DO PROJETO:** Todos os 100 memes utilizam **templates reais, originais e distintos da internet**, preservando integralmente personagens, fotos, expressões e estética reconhecível. **Nenhuma imagem foi gerada ou recriada com IA.**

---

## Como Usar a Galeria Interativa (Passo Rápido)

1. Dê duplo clique em **`galeria.html`** nesta pasta (abre diretamente no Chrome, Edge ou Firefox, **100% offline**, sem precisar de servidor ou login).
2. Filtre por categoria, busque por palavra-chave ou template, clique em qualquer meme para ampliar e alternar entre **Original Editado**, **Feed Quadrado (1080×1080)**, **Feed Vertical (1080×1350)** e **Stories (1080×1920)**.
3. Marque seus **Favoritos**, **Aprovados**, **Rejeitados** e **Publicados** (tudo fica salvo localmente no seu navegador), copie legendas com 1 clique e baixe a imagem no formato desejado.

---

## Distribuição do Acervo (100 Memes)

| Categoria | Quantidade |
|---|---:|
| Rotina e dificuldades dos ourives | 30 |
| Relacionamentos, namoro e casamento | 20 |
| Atendimento e situações de balcão | 16 |
| Ouro, prata e valorização dos metais | 10 |
| Fabricação, ferramentas e oficina | 10 |
| Humor educativo sobre cuidados com joias | 8 |
| Relojoaria e consertos | 6 |
| **Total** | **100** |

---

## Estrutura de Pastas

```text
ReisDasJoias-Memes/
├── 00_Marca_Dagua/              # Kit oficial de marca d'água transparente (branca, escura, dourada e selos)
├── 01_Templates_Originais/      # 100 templates originais intactos + templates_manifest.json
├── 02_Memes_Editados/           # 100 memes finalizados em proporção nativa, por categoria
│   ├── Ourivesaria/             # 30 memes
│   ├── Relacionamentos/         # 20 memes
│   ├── Atendimento/             # 16 memes
│   ├── Ouro_e_Prata/            # 10 memes
│   ├── Oficina/                 # 10 memes
│   ├── Educativos/              # 8 memes
│   └── Relojoaria/              # 6 memes
├── 03_Feed_Quadrado/            # 100 versões 1080×1080 sem recorte e sem distorção
├── 04_Feed_Vertical/            # 100 versões 1080×1350 (4:5)
├── 05_Stories/                  # 100 versões 1080×1920 (9:16 com área segura)
├── 06_Legendas/                 # 100 arquivos .txt individuais + todas_legendas.md/.csv
├── 07_Pendentes_de_Direitos/    # Fila de revisão de direitos + RELATORIO_PENDENTES.md
├── 08_Arquivos_Editaveis/       # 100 arquivos SVG editáveis em camadas + memes_spec.json
├── 09_Scripts/                  # Pipeline Python reutilizável (download, marca d'água, edição, docs)
├── 10_Documentacao/             # Ideias, avaliação, fontes/direitos, Top 10, calendário e doc técnica
├── galeria.html                 # Galeria interativa local (100% offline)
├── memes.json                   # Base completa de metadados dos 100 memes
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
