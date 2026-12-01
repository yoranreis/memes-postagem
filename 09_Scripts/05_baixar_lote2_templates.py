"""
05_baixar_lote2_templates.py
Baixa os 50 novos templates originais reais (#051 a #100), preserva todos em
01_Templates_Originais/, atualiza templates_manifest.json (total 100 templates)
e gera folhas de contato para inspeção visual prévia.

REGRA PERMANENTE: Nenhuma imagem é gerada por IA.
"""

import io
import json
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent
TPL_DIR = BASE_DIR / "01_Templates_Originais"
TPL_DIR.mkdir(parents=True, exist_ok=True)
MANIFEST_PATH = TPL_DIR / "templates_manifest.json"
SCRATCH_DIR = Path(r"C:\Users\yurim\.gemini\antigravity\brain\1e47ee60-6226-4e3e-b197-7dbd7a97e79a\scratch")

HEADERS = {
    "User-Agent": "ReisDasJoiasMemeProject/1.0 (https://www.reisdasjoias.com.br) Python-urllib"
}

TEMPLATES_BATCH2 = [
    # --- OURIVESARIA (#051 - #065) ---
    {
        "id": "051", "key": "zero_days_simpsons", "name": "0 Dias Sem... (Lenny, Os Simpsons)",
        "url": "https://i.imgflip.com/72epa9.png",
        "source_page": "https://imgflip.com/memetemplate/427308417/0-days-without-Lenny-Simpsons",
        "origin": "Frame da animação The Simpsons (20th Television / Disney) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por direitos autorais (Disney/20th Television). Pendente de revisão comercial."
    },
    {
        "id": "052", "key": "futurama_fry", "name": "Futurama Fry (Não Sei Se...)",
        "url": "https://i.imgflip.com/1bgw.jpg",
        "source_page": "https://imgflip.com/memetemplate/61520/Futurama-Fry",
        "origin": "Frame da animação Futurama (20th Television / Disney, 2000) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e animação protegidos por direitos autorais (20th Television/Disney). Pendente de revisão comercial."
    },
    {
        "id": "053", "key": "honest_work", "name": "It Ain't Much, But It's Honest Work",
        "url": "https://api.memegen.link/images/bihw.jpg",
        "source_page": "https://knowyourmeme.com/memes/but-its-honest-work",
        "origin": "Fotografia institucional do agricultor David Brandt (USDA / NRCS, 2014) — via Memegen.link",
        "rights_status": "uso_comunitario_atencao",
        "rights_note": "Foto originalmente produzida por agência federal dos EUA (USDA), porém envolve imagem de pessoa física (David Brandt). Revisão recomendada antes de tráfego pago."
    },
    {
        "id": "054", "key": "salt_bae", "name": "Salt Bae",
        "url": "https://api.memegen.link/images/saltbae.jpg",
        "source_page": "https://knowyourmeme.com/memes/salt-bae",
        "origin": "Frame de vídeo viral do chef Nusret Gökçe (2017) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Imagem de personalidade e vídeo autoral (Nusret Gökçe). Pendente de revisão para uso comercial."
    },
    {
        "id": "055", "key": "squidward_window", "name": "Lula Molusco na Janela (Squidward Window)",
        "url": "https://i.imgflip.com/145qvv.jpg",
        "source_page": "https://imgflip.com/memetemplate/67452763/Squidward-window",
        "origin": "Frame da animação SpongeBob SquarePants (Nickelodeon / Paramount) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e obra audiovisual protegidos por direitos autorais (Nickelodeon/Paramount). Pendente de revisão comercial."
    },
    {
        "id": "056", "key": "evil_kermit", "name": "Evil Kermit",
        "url": "https://i.imgflip.com/1e7ql7.jpg",
        "source_page": "https://imgflip.com/memetemplate/84341851/Evil-Kermit",
        "origin": "Frame do filme Muppets Most Wanted (Disney, 2014) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e filme protegidos por direitos autorais (Disney/The Muppets Studio). Pendente de revisão comercial."
    },
    {
        "id": "057", "key": "aj_undertaker", "name": "AJ Styles & Undertaker",
        "url": "https://i.imgflip.com/3vfrmx.jpg",
        "source_page": "https://imgflip.com/memetemplate/234202281/AJ-Styles-Undertaker",
        "origin": "Frame do evento WrestleMania 36 (WWE, 2020) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por direitos autorais (WWE) e direito de imagem dos atletas. Pendente de revisão comercial."
    },
    {
        "id": "058", "key": "charlie_conspiracy", "name": "Charlie Conspiracy (Pepe Silvia)",
        "url": "https://i.imgflip.com/1itoun.jpg",
        "source_page": "https://imgflip.com/memetemplate/92084495/Charlie-Conspiracy-Always-Sunny-in-Philidelphia",
        "origin": "Frame da série It's Always Sunny in Philadelphia (FX / Disney, 2008) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por direitos autorais (FX/Disney) e imagem do ator Charlie Day. Pendente de revisão comercial."
    },
    {
        "id": "059", "key": "types_headaches", "name": "Tipos de Dor de Cabeça (Types of Headaches)",
        "url": "https://i.imgflip.com/1yz6z4.jpg",
        "source_page": "https://imgflip.com/memetemplate/119215120/Types-of-Headaches-meme",
        "origin": "Ilustração infográfica médica adaptada em meme comunitário — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração de terceiros sem licença comercial explícita confirmada. Pendente de revisão."
    },
    {
        "id": "060", "key": "train_bus", "name": "Trem Atingindo Ônibus Escolar",
        "url": "https://i.imgflip.com/434i5j.png",
        "source_page": "https://imgflip.com/memetemplate/247113703/A-train-hitting-a-school-bus",
        "origin": "Fotografia viral de trânsito (2015) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia de terceiros sem licença comercial clara. Pendente de revisão."
    },
    {
        "id": "061", "key": "success_kid", "name": "Success Kid",
        "url": "https://api.memegen.link/images/success.jpg",
        "source_page": "https://knowyourmeme.com/memes/success-kid-i-hate-sandcastles",
        "origin": "Fotografia de Laney Griner retratando Sammy Griner (2007) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia protegida por copyright (família Griner, licenciada comercialmente pela autora). Pendente de licenciamento."
    },
    {
        "id": "062", "key": "bad_luck_brian", "name": "Bad Luck Brian",
        "url": "https://i.imgflip.com/1bip.jpg",
        "source_page": "https://imgflip.com/memetemplate/61585/Bad-Luck-Brian",
        "origin": "Fotografia escolar de Kyle Craven (2012) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia com direitos de imagem de Kyle Craven. Pendente de revisão comercial."
    },
    {
        "id": "063", "key": "where_monkey", "name": "Where Banana (Macacos no Sofá)",
        "url": "https://i.imgflip.com/58eyvu.png",
        "source_page": "https://imgflip.com/memetemplate/316466202/where-monkey",
        "origin": "Frame de programa de TV britânico com orangotangos — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Frame de obra televisiva de terceiros sem autorização comercial formal. Pendente de revisão."
    },
    {
        "id": "064", "key": "running_away_balloon", "name": "Running Away Balloon",
        "url": "https://i.imgflip.com/261o3j.jpg",
        "source_page": "https://imgflip.com/memetemplate/131087935/Running-Away-Balloon",
        "origin": "Tirinha do ilustrador Owlturd Comix / Shen (2017) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração autoral protegida por copyright (Shen Comix). Pendente de autorização comercial."
    },
    {
        "id": "065", "key": "scientist_myself", "name": "You Know, I'm Something of a Scientist Myself",
        "url": "https://i.imgflip.com/27qxmb.jpg",
        "source_page": "https://imgflip.com/memetemplate/133946291/You-know-Im-something-of-a-scientist-myself",
        "origin": "Frame do filme Spider-Man (Sony Pictures, 2002, ator Willem Dafoe) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por copyright (Sony Pictures) e imagem do ator Willem Dafoe. Pendente de revisão."
    },

    # --- RELACIONAMENTOS (#066 - #075) ---
    {
        "id": "066", "key": "they_dont_know", "name": "They Don't Know (Wojak na Festa)",
        "url": "https://i.imgflip.com/4pn1an.png",
        "source_page": "https://imgflip.com/memetemplate/284929871/They-dont-know",
        "origin": "Ilustração comunitária de internet (Wojak / I Wish I Was at Home, 2009–2020) — via Imgflip API",
        "rights_status": "uso_comunitario_atencao",
        "rights_note": "Desenho comunitário de origem anônima amplamente compartilhado; recomenda-se revisão básica antes de uso em anúncios."
    },
    {
        "id": "067", "key": "whisper_goosebumps", "name": "Whisper and Goosebumps (Sussurro no Ouvido)",
        "url": "https://i.imgflip.com/1op9wy.jpg",
        "source_page": "https://imgflip.com/memetemplate/101956210/Whisper-and-Goosebumps",
        "origin": "Fotografias stock combinadas em meme (2017) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografias de banco de imagens com direitos autorais e de modelo. Pendente de licenciamento comercial."
    },
    {
        "id": "068", "key": "overly_attached_gf", "name": "Overly Attached Girlfriend",
        "url": "https://api.memegen.link/images/oag.jpg",
        "source_page": "https://knowyourmeme.com/memes/overly-attached-girlfriend",
        "origin": "Frame de vídeo viral do YouTube (Laina Morris, 2012) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Imagem de criadora de conteúdo (Laina Morris) e vídeo autoral. Pendente de revisão comercial."
    },
    {
        "id": "069", "key": "rock_driving", "name": "The Rock Driving",
        "url": "https://i.imgflip.com/grr.jpg",
        "source_page": "https://imgflip.com/memetemplate/21735/The-Rock-Driving",
        "origin": "Frames do filme Race to Witch Mountain (Disney, 2009, Dwayne Johnson) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por copyright (Disney) e imagem dos atores. Pendente de revisão comercial."
    },
    {
        "id": "070", "key": "two_paths", "name": "Dois Caminhos (Dramatic Crossroads)",
        "url": "https://i.imgflip.com/54d9lj.png",
        "source_page": "https://imgflip.com/memetemplate/309668311/Two-Paths",
        "origin": "Arte da carta 'Dramatic Crossroads' (Yu-Gi-Oh! / Konami) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração protegida por direitos autorais (Konami/Kazuki Takahashi). Pendente de revisão comercial."
    },
    {
        "id": "071", "key": "soldier_child", "name": "Soldado Protegendo Criança (Silent Protector)",
        "url": "https://i.imgflip.com/2tzo2k.jpg",
        "source_page": "https://imgflip.com/memetemplate/171305372/Soldier-protecting-sleeping-child",
        "origin": "Arte digital comunitária de internet — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração digital de terceiros sem licença comercial clara. Pendente de revisão."
    },
    {
        "id": "072", "key": "boat_cat", "name": "I Should Buy a Boat Cat (Gato no Jornal)",
        "url": "https://api.memegen.link/images/boat.jpg",
        "source_page": "https://knowyourmeme.com/memes/i-should-buy-a-boat-cat",
        "origin": "Frame do videoclipe 'Fell in Love With a Girl' / comercial de TV (2012) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual de terceiros sem autorização comercial formal. Pendente de revisão."
    },
    {
        "id": "073", "key": "domino_effect", "name": "Efeito Dominó (Domino Effect)",
        "url": "https://i.imgflip.com/2oo7h0.jpg",
        "source_page": "https://imgflip.com/memetemplate/162372564/Domino-Effect",
        "origin": "Fotografia de demonstração física de efeito dominó (Stephen Morris, Universidade de Toronto, 2010) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia de terceiros sem licença comercial formal confirmada. Pendente de revisão."
    },
    {
        "id": "074", "key": "sleeping_shaq", "name": "Sleeping Shaq (Real Shit)",
        "url": "https://i.imgflip.com/1nck6k.jpg",
        "source_page": "https://imgflip.com/memetemplate/99683372/Sleeping-Shaq",
        "origin": "Fotografia viral de Shaquille O'Neal — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Direito de imagem de celebridade (Shaquille O'Neal). Pendente de revisão comercial."
    },
    {
        "id": "075", "key": "marked_safe", "name": "Marked Safe From",
        "url": "https://i.imgflip.com/2odckz.jpg",
        "source_page": "https://imgflip.com/memetemplate/161865971/Marked-Safe-From",
        "origin": "Interface parodiada do recurso Safety Check (Meta/Facebook) — via Imgflip API",
        "rights_status": "uso_comunitario_atencao",
        "rights_note": "Template gráfico parodiando interface de rede social sem pessoa física retratada; recomenda-se revisão básica de marca."
    },

    # --- ATENDIMENTO (#076 - #083) ---
    {
        "id": "076", "key": "grandma_internet", "name": "Vovó na Internet (Grandma Finds The Internet)",
        "url": "https://i.imgflip.com/1bhw.jpg",
        "source_page": "https://imgflip.com/memetemplate/61556/Grandma-Finds-The-Internet",
        "origin": "Fotografia stock de senhora olhando monitor — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia de banco de imagens com copyright e direito de modelo. Pendente de licenciamento."
    },
    {
        "id": "077", "key": "same_picture", "name": "They're The Same Picture (Pam, The Office)",
        "url": "https://i.imgflip.com/2za3u1.jpg",
        "source_page": "https://imgflip.com/memetemplate/180190441/Theyre-The-Same-Picture",
        "origin": "Frames da série The Office (NBC / Universal Television, 2011, Jenna Fischer) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por copyright (NBCUniversal) e imagem de atriz. Pendente de revisão comercial."
    },
    {
        "id": "078", "key": "wonka", "name": "Willy Wonka Irônico (Condescending Wonka)",
        "url": "https://api.memegen.link/images/wonka.jpg",
        "source_page": "https://knowyourmeme.com/memes/condescending-wonka-creepy-wonka",
        "origin": "Frame do filme Willy Wonka & the Chocolate Factory (Warner Bros., 1971, Gene Wilder) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Warner Bros.) e imagem do ator. Pendente de revisão comercial."
    },
    {
        "id": "079", "key": "getting_paid", "name": "You Guys Are Getting Paid?",
        "url": "https://i.imgflip.com/2xscjb.png",
        "source_page": "https://imgflip.com/memetemplate/177682295/You-Guys-are-Getting-Paid",
        "origin": "Frame do filme We're the Millers (Warner Bros., 2013, Will Poulter) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Warner Bros.) e imagem dos atores. Pendente de revisão comercial."
    },
    {
        "id": "080", "key": "office_space", "name": "Bill Lumbergh (Seria Ótimo)",
        "url": "https://api.memegen.link/images/officespace.jpg",
        "source_page": "https://knowyourmeme.com/memes/that-would-be-great",
        "origin": "Frame do filme Office Space (20th Century Fox, 1999, Gary Cole) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (20th Century Studios) e imagem do ator. Pendente de revisão comercial."
    },
    {
        "id": "081", "key": "boardroom_meeting", "name": "Reunião de Diretoria (Boardroom Meeting Suggestion)",
        "url": "https://i.imgflip.com/m78d.jpg",
        "source_page": "https://imgflip.com/memetemplate/1035805/Boardroom-Meeting-Suggestion",
        "origin": "Tirinha da webcomic Hejibits (John Kleckner, 2012) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Tirinha autoral protegida por copyright (Hejibits). Pendente de autorização para uso comercial."
    },
    {
        "id": "082", "key": "oprah", "name": "Oprah (You Get a Car)",
        "url": "https://i.imgflip.com/gtj5t.jpg",
        "source_page": "https://imgflip.com/memetemplate/28251713/Oprah-You-Get-A",
        "origin": "Frame do programa The Oprah Winfrey Show (Harpo Productions, 2004) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra televisiva protegida por copyright e direito de imagem (Oprah Winfrey). Pendente de revisão comercial."
    },
    {
        "id": "083", "key": "grumpy_cat", "name": "Grumpy Cat",
        "url": "https://api.memegen.link/images/grumpycat.jpg",
        "source_page": "https://knowyourmeme.com/memes/grumpy-cat",
        "origin": "Fotografia da gata Tardar Sauce (Tabatha Bundesen, 2012) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Marca registrada e direitos autorais administrados por Grumpy Cat Limited. Pendente de licenciamento comercial."
    },

    # --- OURO E PRATA (#084 - #088) ---
    {
        "id": "084", "key": "always_has_been", "name": "Always Has Been (Astronautas)",
        "url": "https://i.imgflip.com/46e43q.png",
        "source_page": "https://imgflip.com/memetemplate/252600902/Always-Has-Been",
        "origin": "Montagem comunitária de internet (2020) — via Imgflip API",
        "rights_status": "uso_comunitario_atencao",
        "rights_note": "Montagem comunitária de internet sem celebridades identificáveis; recomenda-se revisão básica antes de anúncios."
    },
    {
        "id": "085", "key": "gus_fring", "name": "Gus Fring (Nós Não Somos Iguais)",
        "url": "https://i.imgflip.com/5o32tt.png",
        "source_page": "https://imgflip.com/memetemplate/342785297/Gus-Fring-we-are-not-the-same",
        "origin": "Fotografia promocional do ator Giancarlo Esposito (Breaking Bad / Far Cry 6) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia promocional sob copyright e direito de imagem do ator Giancarlo Esposito. Pendente de revisão."
    },
    {
        "id": "086", "key": "scroll_of_truth", "name": "O Pergaminho da Verdade (The Scroll of Truth)",
        "url": "https://i.imgflip.com/21tqf4.jpg",
        "source_page": "https://imgflip.com/memetemplate/123999232/The-Scroll-Of-Truth",
        "origin": "Tirinha do ilustrador Tate Parker (Robotatertot, 2017) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Tirinha autoral protegida por copyright de Tate Parker. Pendente de autorização para uso comercial."
    },
    {
        "id": "087", "key": "scooby_mask", "name": "Scooby-Doo Tirando a Máscara",
        "url": "https://i.imgflip.com/2eeunw.jpg",
        "source_page": "https://imgflip.com/memetemplate/145139900/Scooby-doo-mask-reveal",
        "origin": "Frames da animação Scooby-Doo, Where Are You! (Hanna-Barbera / Warner Bros.) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagens e animação protegidos por direitos autorais (Warner Bros.). Pendente de revisão comercial."
    },
    {
        "id": "088", "key": "three_headed_dragon", "name": "Dragão de Três Cabeças (King Ghidorah)",
        "url": "https://i.imgflip.com/33e92f.jpg",
        "source_page": "https://imgflip.com/memetemplate/187102311/Three-headed-Dragon",
        "origin": "Fanart do ilustrador Michael J. Larson (2019) baseada em King Ghidorah — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração autoral e personagem derivado de propriedade intelectual (Toho). Pendente de revisão comercial."
    },

    # --- OFICINA E FERRAMENTAS (#089 - #093) ---
    {
        "id": "089", "key": "epic_handshake", "name": "Aperto de Mão Épico (Epic Handshake)",
        "url": "https://i.imgflip.com/28j0te.jpg",
        "source_page": "https://imgflip.com/memetemplate/135256802/Epic-Handshake",
        "origin": "Ilustração inspirada no filme Predador (1987), arte de Milos — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração autoral derivada de cena de filme (20th Century Studios). Pendente de revisão comercial."
    },
    {
        "id": "090", "key": "buzz_everywhere", "name": "Buzz e Woody (X Por Toda Parte)",
        "url": "https://i.imgflip.com/1ihzfe.jpg",
        "source_page": "https://imgflip.com/memetemplate/91538330/X-X-Everywhere",
        "origin": "Frame do filme Toy Story 2 (Pixar / Disney, 1999) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagens e filme protegidos por direitos autorais (Disney/Pixar). Pendente de revisão comercial."
    },
    {
        "id": "091", "key": "yall_got_more", "name": "Y'all Got Any More Of That",
        "url": "https://i.imgflip.com/21uy0f.jpg",
        "source_page": "https://imgflip.com/memetemplate/124055727/Yall-Got-Any-More-Of-That",
        "origin": "Frame do programa Chappelle's Show (Comedy Central, ator Dave Chappelle, 2003) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra televisiva protegida por copyright (Paramount/Comedy Central) e imagem do ator. Pendente de revisão comercial."
    },
    {
        "id": "092", "key": "roll_safe", "name": "Roll Safe (Pensa Comigo)",
        "url": "https://i.imgflip.com/1h7in3.jpg",
        "source_page": "https://imgflip.com/memetemplate/89370399/Roll-Safe-Think-About-It",
        "origin": "Frame do mockumentary Hood Documentary (BBC Three, ator Kayode Ewumi, 2016) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por copyright (BBC) e imagem do ator Kayode Ewumi. Pendente de revisão comercial."
    },
    {
        "id": "093", "key": "imagination_spongebob", "name": "Bob Esponja Imaginação",
        "url": "https://i.imgflip.com/3i7p.jpg",
        "source_page": "https://imgflip.com/memetemplate/163573/Imagination-Spongebob",
        "origin": "Frame da animação SpongeBob SquarePants (Nickelodeon / Paramount) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e animação protegidos por direitos autorais (Nickelodeon/Paramount). Pendente de revisão comercial."
    },

    # --- EDUCATIVOS (#094 - #097) ---
    {
        "id": "094", "key": "khaby_lame", "name": "Khaby Lame (É Simples Assim)",
        "url": "https://api.memegen.link/images/khaby-lame.jpg",
        "source_page": "https://knowyourmeme.com/memes/people/khaby-lame",
        "origin": "Frame de vídeo viral do criador Khaby Lame (2021) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Imagem de personalidade digital (Khaby Lame) e vídeo autoral. Pendente de revisão comercial."
    },
    {
        "id": "095", "key": "phoebe_joey", "name": "Phoebe Ensinando o Joey (Friends)",
        "url": "https://api.memegen.link/images/ptj.jpg",
        "source_page": "https://knowyourmeme.com/memes/phoebe-teaching-joey",
        "origin": "Frames da série Friends (Warner Bros., Lisa Kudrow e Matt LeBlanc, 2004) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra televisiva protegida por direitos autorais (Warner Bros.) e imagem dos atores. Pendente de revisão comercial."
    },
    {
        "id": "096", "key": "one_does_not_simply", "name": "Boromir (Não Se Faz Simplesmente)",
        "url": "https://i.imgflip.com/1bij.jpg",
        "source_page": "https://imgflip.com/memetemplate/61579/One-Does-Not-Simply",
        "origin": "Frame do filme O Senhor dos Anéis: A Sociedade do Anel (New Line Cinema, 2001, Sean Bean) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Warner/New Line) e imagem do ator. Pendente de revisão comercial."
    },
    {
        "id": "097", "key": "morpheus", "name": "Morpheus (E Se Eu Te Disser)",
        "url": "https://api.memegen.link/images/morpheus.jpg",
        "source_page": "https://knowyourmeme.com/memes/matrix-morpheus",
        "origin": "Frame do filme The Matrix (Warner Bros., 1999, Laurence Fishburne) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Warner Bros.) e imagem do ator. Pendente de revisão comercial."
    },

    # --- RELOJOARIA (#098 - #100) ---
    {
        "id": "098", "key": "flex_tape", "name": "Flex Tape (Resolvendo o Vazamento)",
        "url": "https://i.imgflip.com/2reqtg.png",
        "source_page": "https://imgflip.com/memetemplate/166969924/Flex-Tape",
        "origin": "Frame do comercial da marca Flex Tape (Phil Swift, 2017) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Comercial protegido por direitos autorais e imagem de Phil Swift. Pendente de revisão comercial."
    },
    {
        "id": "099", "key": "worst_day_simpsons", "name": "Homer e Bart (O Pior Dia... Até Agora)",
        "url": "https://api.memegen.link/images/worst.jpg",
        "source_page": "https://knowyourmeme.com/memes/the-worst-day-of-your-life-so-far",
        "origin": "Frame de The Simpsons Movie (20th Century Fox / Disney, 2007) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por direitos autorais (Disney/20th Century). Pendente de revisão comercial."
    },
    {
        "id": "100", "key": "jim_whiteboard", "name": "Jim Halpert no Quadro Branco (The Office)",
        "url": "https://api.memegen.link/images/jim.jpg",
        "source_page": "https://knowyourmeme.com/memes/jim-halpert-pointing-to-whiteboard",
        "origin": "Frames da série The Office (NBC / Universal Television, John Krasinski) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra televisiva protegida por direitos autorais (NBCUniversal) e imagem do ator John Krasinski. Pendente de revisão comercial."
    },
]


def make_contact_sheets(items):
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 14)
    for sheet_idx, chunk in enumerate([items[:25], items[25:]], 3):
        cols, rows = 5, 5
        cell_w, cell_h = 320, 300
        sheet = Image.new("RGB", (cols * cell_w, rows * cell_h), (24, 24, 28))
        draw = ImageDraw.Draw(sheet)
        for idx, item in enumerate(chunk):
            r, c = divmod(idx, cols)
            x0, y0 = c * cell_w, r * cell_h
            im = Image.open(TPL_DIR / item["filename"]).convert("RGB")
            im.thumbnail((cell_w - 16, cell_h - 46), Image.Resampling.LANCZOS)
            ix = x0 + (cell_w - im.width) // 2
            iy = y0 + 36 + ((cell_h - 44) - im.height) // 2
            sheet.paste(im, (ix, iy))
            label = f"#{item['id']} {item['key']} ({item['width']}x{item['height']})"
            draw.rectangle([x0 + 2, y0 + 2, x0 + cell_w - 3, y0 + 30], fill=(40, 40, 48))
            draw.text((x0 + 8, y0 + 8), label[:38], fill=(255, 255, 255), font=font)
            draw.rectangle([x0 + 1, y0 + 1, x0 + cell_w - 2, y0 + cell_h - 2], outline=(70, 70, 80))
        out_path = SCRATCH_DIR / f"templates_sheet_{sheet_idx}.jpg"
        sheet.save(out_path, quality=88)
        print(f"Contact sheet salvo: {out_path}")


def main():
    existing = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_id = {m["id"]: m for m in existing}

    downloaded = []
    failed = []
    for item in TEMPLATES_BATCH2:
        ext = ".png" if item["url"].lower().endswith(".png") else ".jpg"
        fname = f"tpl_{item['id']}_{item['key']}{ext}"
        fpath = TPL_DIR / fname
        try:
            req = urllib.request.Request(item["url"], headers=HEADERS)
            data = urllib.request.urlopen(req, timeout=20).read()
            im = Image.open(io.BytesIO(data))
            im.verify()
            im = Image.open(io.BytesIO(data))
            w, h = im.size
            fmt = im.format
            fpath.write_bytes(data)
            entry = dict(item)
            entry.update({
                "filename": fname,
                "width": w,
                "height": h,
                "format": fmt,
                "file_size_bytes": len(data),
                "aspect_ratio": round(w / h, 3),
            })
            by_id[item["id"]] = entry
            downloaded.append(entry)
            print(f"[OK] {fname:38s} {w:4d}x{h:<4d} ({fmt}, {len(data)//1024} KB)")
        except Exception as e:
            print(f"[FAIL] {fname}: {e}")
            failed.append((item["id"], item["key"], str(e)))

    merged = [by_id[k] for k in sorted(by_id.keys())]
    MANIFEST_PATH.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\nConcluído Lote 2: {len(downloaded)}/50 baixados. Total no manifesto: {len(merged)}. Falhas: {len(failed)}")
    if failed:
        print("Falhas:", failed)
    make_contact_sheets(downloaded)


if __name__ == "__main__":
    main()
