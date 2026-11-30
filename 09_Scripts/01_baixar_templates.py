"""
01_baixar_templates.py
Baixa e cataloga os 50 templates originais reais de memes da internet
para o projeto Reis das Joias, preservando os arquivos intactos em
01_Templates_Originais/ e registrando fonte, autoria e status de direitos.

REGRA PERMANENTE: Nenhuma imagem e gerada por IA.
"""

import json
import os
import io
import urllib.request
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path(__file__).resolve().parent.parent
TPL_DIR = BASE_DIR / "01_Templates_Originais"
TPL_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "ReisDasJoiasMemeProject/1.0 (https://www.reisdasjoias.com.br; contato@reisdasjoias.com.br) Python-urllib"
}

TEMPLATES = [
    # --- OURIVESARIA (001-015) ---
    {
        "id": "001", "key": "ben_affleck", "name": "Ben Affleck Cansado (Sad Affleck)",
        "url": "https://i.imgflip.com/1uri6h.jpg",
        "source_page": "https://imgflip.com/memetemplate/112137929/Ben-Affleck-Sad",
        "origin": "Fotografia de paparazzi / entrevista de imprensa (Ben Affleck, 2016) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia de celebridade sob direitos autorais e direito de imagem. Referência editorial pendente de revisão jurídica para uso comercial."
    },
    {
        "id": "002", "key": "michael_scott", "name": "Michael Scott (No God Please No)",
        "url": "https://api.memegen.link/images/michael-scott.jpg",
        "source_page": "https://knowyourmeme.com/memes/no-god-please-no",
        "origin": "Frame da série The Office (NBC / Universal Television, 2008) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por direitos autorais (NBCUniversal) e imagem de ator (Steve Carell). Pendente de revisão para uso comercial."
    },
    {
        "id": "003", "key": "this_is_fine", "name": "This Is Fine",
        "url": "https://api.memegen.link/images/fine.jpg",
        "source_page": "https://knowyourmeme.com/memes/this-is-fine",
        "origin": "Tirinha 'On Fire' da webcomic Gunshow, de K.C. Green (2013) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração autoral protegida por copyright de K.C. Green. Pendente de licenciamento para uso comercial."
    },
    {
        "id": "004", "key": "leo_pointing", "name": "Leonardo DiCaprio Apontando para a TV",
        "url": "https://i.imgflip.com/4ab5cg.jpg",
        "source_page": "https://imgflip.com/memetemplate/259181008/Leonardo-Dicaprio-Pointing",
        "origin": "Frame do filme Once Upon a Time in Hollywood (Sony Pictures, 2019) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Sony Pictures) e direito de imagem (Leonardo DiCaprio). Pendente de revisão comercial."
    },
    {
        "id": "005", "key": "leo_cheers", "name": "Leonardo DiCaprio Brindando (Great Gatsby)",
        "url": "https://i.imgflip.com/39t1o.jpg",
        "source_page": "https://imgflip.com/memetemplate/5496396/Leonardo-Dicaprio-Cheers",
        "origin": "Frame do filme The Great Gatsby (Warner Bros., 2013) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Warner Bros.) e direito de imagem. Pendente de revisão comercial."
    },
    {
        "id": "006", "key": "panik_kalm_panik", "name": "Panik Kalm Panik (Meme Man)",
        "url": "https://i.imgflip.com/3qqcim.png",
        "source_page": "https://knowyourmeme.com/memes/panik-kalm-panik",
        "origin": "Template comunitário de internet derivado de Meme Man (Special Meme Fresh, 2014/2020) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Arte digital de origem comunitária sem licença comercial explícita formalizada. Pendente de revisão editorial/jurídica."
    },
    {
        "id": "007", "key": "hide_the_pain_harold", "name": "Hide the Pain Harold",
        "url": "https://api.memegen.link/images/harold.jpg",
        "source_page": "https://knowyourmeme.com/memes/hide-the-pain-harold",
        "origin": "Banco de imagens stock (modelo András Arató / DreamsTime) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia stock com direitos autorais e de imagem licenciáveis (modelo András Arató). Necessita aquisição de licença stock para uso comercial."
    },
    {
        "id": "008", "key": "wojak_mask", "name": "Wojak Máscara (Crying Behind Mask)",
        "url": "https://i.imgflip.com/2423p0.jpg",
        "source_page": "https://imgflip.com/memetemplate/127748916/Wojak-mask",
        "origin": "Ilustração comunitária de internet (Wojak / Feels Guy, 2009–2018) — via Imgflip",
        "rights_status": "uso_comunitario_atencao",
        "rights_note": "Personagem comunitário de autoria anônima (Krautchan/4chan), amplamente utilizado sem titular comercial conhecido; recomenda-se revisão básica de marca."
    },
    {
        "id": "009", "key": "monkey_puppet", "name": "Monkey Puppet (Awkward Look)",
        "url": "https://i.imgflip.com/2gnnjh.jpg",
        "source_page": "https://imgflip.com/memetemplate/148909805/Monkey-Puppet",
        "origin": "Frame do programa infantil japonês Ōkiku Naru Ko (NHK, 1959–1988) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Programa televisivo protegido por direitos autorais (NHK). Pendente de revisão para uso comercial."
    },
    {
        "id": "010", "key": "absolute_cinema", "name": "Absolute Cinema (Martin Scorsese)",
        "url": "https://i.imgflip.com/8d317n.png",
        "source_page": "https://imgflip.com/memetemplate/505705955/Absolute-Cinema",
        "origin": "Fotografia editorial do The New York Times (Martin Scorsese, 2020) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia editorial com copyright e direito de imagem de Martin Scorsese. Pendente de revisão comercial."
    },
    {
        "id": "011", "key": "bike_fall", "name": "Bike Fall (Baton Roue)",
        "url": "https://i.imgflip.com/1b42wl.jpg",
        "source_page": "https://imgflip.com/memetemplate/79132341/Bike-Fall",
        "origin": "Tirinha de autoria do ilustrador francês Corentin Penloup (2011) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Tirinha autoral protegida por direitos autorais. Pendente de autorização do autor para uso comercial."
    },
    {
        "id": "012", "key": "clown_makeup", "name": "Clown Applying Makeup",
        "url": "https://i.imgflip.com/38el31.jpg",
        "source_page": "https://imgflip.com/memetemplate/195515965/Clown-Applying-Makeup",
        "origin": "Série de fotografias stock de palhaço se maquiando (2019) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografias de banco de imagens sob direitos autorais. Pendente de licenciamento stock para uso comercial."
    },
    {
        "id": "013", "key": "two_guys_bus", "name": "Two Guys on a Bus",
        "url": "https://i.imgflip.com/5v6gwj.jpg",
        "source_page": "https://imgflip.com/memetemplate/354700819/Two-guys-on-a-bus",
        "origin": "Cartum do ilustrador brasileiro Genildo Ronchi (2013) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra autoral do cartunista brasileiro Genildo Ronchi. Pendente de autorização para uso comercial."
    },
    {
        "id": "014", "key": "seu_madruga", "name": "Seu Madruga (Chaves)",
        "url": "https://i.imgflip.com/3siq49.png",
        "source_page": "https://imgflip.com/memetemplate/229301433/Seu-Madruga",
        "origin": "Frame da série El Chavo del Ocho (Televisa / Grupo Chespirito) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e obra audiovisual protegidos por direitos autorais (Grupo Chespirito / Televisa) e direito de imagem (Ramón Valdés). Pendente de revisão."
    },
    {
        "id": "015", "key": "disaster_girl", "name": "Disaster Girl",
        "url": "https://i.imgflip.com/23ls.jpg",
        "source_page": "https://imgflip.com/memetemplate/97984/Disaster-Girl",
        "origin": "Fotografia de Dave Roth retratando Zoë Roth (2005) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia autoral protegida por copyright (família Roth). Pendente de licenciamento comercial."
    },

    # --- RELACIONAMENTOS (016-025) ---
    {
        "id": "016", "key": "nazare_confusa", "name": "Nazaré Confusa (Math Lady)",
        "url": "https://i.imgflip.com/1c81c1.jpg",
        "source_page": "https://imgflip.com/memetemplate/80996545/Math-ladylConfused-lady",
        "origin": "Frame da telenovela Senhora do Destino (TV Globo, 2004, atriz Renata Sorrah) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra televisiva protegida por direitos autorais (TV Globo) e direito de imagem (Renata Sorrah). Pendente de revisão comercial."
    },
    {
        "id": "017", "key": "anakin_padme", "name": "Anakin e Padmé (4 Painéis)",
        "url": "https://i.imgflip.com/5c7lwq.png",
        "source_page": "https://imgflip.com/memetemplate/322841258/Anakin-Padme-4-Panel",
        "origin": "Frames do filme Star Wars: Episode II (Lucasfilm / Disney, 2002) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Lucasfilm/Disney) e imagem dos atores. Pendente de revisão comercial."
    },
    {
        "id": "018", "key": "thinking_other_women", "name": "I Bet He's Thinking About Other Women",
        "url": "https://i.imgflip.com/1tl71a.jpg",
        "source_page": "https://imgflip.com/memetemplate/110163934/I-Bet-Hes-Thinking-About-Other-Women",
        "origin": "Fotografia stock de casal na cama (2017) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia de banco de imagens com copyright e direitos de modelo. Pendente de licenciamento comercial."
    },
    {
        "id": "019", "key": "uno_draw_25", "name": "UNO Draw 25 Cards",
        "url": "https://i.imgflip.com/3lmzyx.jpg",
        "source_page": "https://imgflip.com/memetemplate/217743513/UNO-Draw-25-Cards",
        "origin": "Fotografia viral de jogo UNO (marca Mattel) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia de terceiros contendo marca/produto registrado (UNO/Mattel). Pendente de revisão comercial."
    },
    {
        "id": "020", "key": "bernie_sanders", "name": "Bernie Sanders Once Again Asking",
        "url": "https://i.imgflip.com/3pdf2w.png",
        "source_page": "https://imgflip.com/memetemplate/224015000/Bernie-Sanders-Once-Again-Asking",
        "origin": "Frame de vídeo de campanha de Bernie Sanders (2019) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Imagem de figura pública política e vídeo de campanha. Pendente de revisão de direito de imagem para uso comercial."
    },
    {
        "id": "021", "key": "left_exit_12", "name": "Left Exit 12 Off Ramp",
        "url": "https://i.imgflip.com/22bdq6.jpg",
        "source_page": "https://imgflip.com/memetemplate/124822590/Left-Exit-12-Off-Ramp",
        "origin": "Frame de vídeo viral de trânsito (YouTube, 2013) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Frame de vídeo de terceiros sem licença comercial explícita. Pendente de revisão."
    },
    {
        "id": "022", "key": "mother_drowning", "name": "Mother Ignoring Kid Drowning in a Pool",
        "url": "https://i.imgflip.com/46hhvr.jpg",
        "source_page": "https://imgflip.com/memetemplate/252758727/Mother-Ignoring-Kid-Drowning-In-A-Pool",
        "origin": "Fotografia viral de piscina + cena submersa (2019) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Composição de fotografias de terceiros sem licença comercial clara. Pendente de revisão."
    },
    {
        "id": "023", "key": "gretchen", "name": "Gretchen (Rainha dos Memes)",
        "url": "https://upload.wikimedia.org/wikipedia/commons/0/02/Gretchen_cantora_1.jpg",
        "source_page": "https://commons.wikimedia.org/wiki/File:Gretchen_cantora_1.jpg",
        "origin": "Fotografia da cantora brasileira Gretchen — via Wikimedia Commons (CC BY 3.0)",
        "rights_status": "cc_pendente_imagem",
        "rights_note": "Foto sob licença Creative Commons CC BY 3.0 (atribuição obrigatória), porém o uso comercial envolve direito de imagem da personalidade (Art. 20 CC). Revisar antes de impulsionar."
    },
    {
        "id": "024", "key": "spiderman_pointing", "name": "Homem-Aranha Apontando",
        "url": "https://i.imgflip.com/1tkjq9.jpg",
        "source_page": "https://imgflip.com/memetemplate/110133729/spiderman-pointing-at-spiderman",
        "origin": "Frame da série animada Spider-Man (1967, episódio 'Double Identity', Marvel/Disney) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e animação protegidos por direitos autorais e marca registrada (Marvel/Disney). Pendente de revisão comercial."
    },
    {
        "id": "025", "key": "casimiro", "name": "Casimiro (Meteu Essa?)",
        "url": "https://upload.wikimedia.org/wikipedia/commons/a/a1/Casimiro.png",
        "source_page": "https://commons.wikimedia.org/wiki/File:Casimiro.png",
        "origin": "Fotografia do streamer brasileiro Casimiro Miguel — via Wikimedia Commons (CC BY 3.0)",
        "rights_status": "cc_pendente_imagem",
        "rights_note": "Foto sob licença CC BY 3.0 (atribuição obrigatória), porém requer atenção ao direito de imagem de personalidade brasileira para fins publicitários."
    },

    # --- ATENDIMENTO (026-033) ---
    {
        "id": "026", "key": "woman_yelling_cat", "name": "Mulher Gritando com Gato na Mesa",
        "url": "https://i.imgflip.com/345v97.jpg",
        "source_page": "https://imgflip.com/memetemplate/188390779/Woman-Yelling-At-Cat",
        "origin": "Frame de The Real Housewives of Beverly Hills (Bravo) + foto do gato Smudge (@smudge_lord) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Composição envolvendo programa de TV (Bravo/NBCUniversal), direito de imagem e foto autoral do gato Smudge. Pendente de revisão comercial."
    },
    {
        "id": "027", "key": "pawn_stars", "name": "Pawn Stars (O Melhor Que Posso Fazer)",
        "url": "https://i.imgflip.com/19vcz0.jpg",
        "source_page": "https://imgflip.com/memetemplate/77045868/Pawn-Stars-Best-I-Can-Do",
        "origin": "Frame do programa Trato Feito / Pawn Stars (History Channel, Rick Harrison) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra televisiva protegida por copyright (A+E Networks/History) e direito de imagem. Pendente de revisão comercial."
    },
    {
        "id": "028", "key": "trade_offer", "name": "Trade Offer (Proposta Comercial)",
        "url": "https://i.imgflip.com/54hjww.jpg",
        "source_page": "https://imgflip.com/memetemplate/309868304/Trade-Offer",
        "origin": "Frame de vídeo viral do TikTok (@bradeazy, 2021) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Conteúdo autoral de criador do TikTok e direito de imagem. Pendente de revisão comercial."
    },
    {
        "id": "029", "key": "american_chopper", "name": "American Chopper Argument",
        "url": "https://api.memegen.link/images/chair.jpg",
        "source_page": "https://knowyourmeme.com/memes/american-chopper-argument",
        "origin": "Frames do programa American Chopper (Discovery Channel, 2009) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra televisiva protegida por direitos autorais (Discovery/Warner Bros.) e direito de imagem. Pendente de revisão comercial."
    },
    {
        "id": "030", "key": "mocking_spongebob", "name": "Bob Esponja Deboche (Mocking SpongeBob)",
        "url": "https://i.imgflip.com/1otk96.jpg",
        "source_page": "https://imgflip.com/memetemplate/102156234/Mocking-Spongebob",
        "origin": "Frame da animação SpongeBob SquarePants (Nickelodeon / Paramount, 2012) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e obra audiovisual protegidos por direitos autorais (Nickelodeon/Paramount). Pendente de revisão comercial."
    },
    {
        "id": "031", "key": "patrick_wallet", "name": "Patrick Estrela e a Carteira",
        "url": "https://api.memegen.link/images/wallet.jpg",
        "source_page": "https://knowyourmeme.com/memes/patrick-stars-wallet",
        "origin": "Frames da animação SpongeBob SquarePants (Nickelodeon / Paramount) — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e animação protegidos por direitos autorais (Nickelodeon/Paramount). Pendente de revisão comercial."
    },
    {
        "id": "032", "key": "galvao_bueno", "name": "Galvão Bueno (Haja Coração)",
        "url": "https://upload.wikimedia.org/wikipedia/commons/d/d4/Galvao_Bueno_2007_Desafio_Internacional_das_Estrelas.jpg",
        "source_page": "https://commons.wikimedia.org/wiki/File:Galvao_Bueno_2007_Desafio_Internacional_das_Estrelas.jpg",
        "origin": "Fotografia do narrador brasileiro Galvão Bueno — via Wikimedia Commons (CC BY-SA 3.0)",
        "rights_status": "cc_pendente_imagem",
        "rights_note": "Foto sob licença CC BY-SA 3.0 (atribuição obrigatória), porém o uso comercial envolve direito de imagem de personalidade brasileira."
    },
    {
        "id": "033", "key": "faustao", "name": "Faustão (Ô Loco, Meu!)",
        "url": "https://upload.wikimedia.org/wikipedia/commons/f/fc/Faustosilva.jpg",
        "source_page": "https://commons.wikimedia.org/wiki/File:Faustosilva.jpg",
        "origin": "Fotografia do apresentador brasileiro Fausto Silva (Faustão) — via Wikimedia Commons (CC BY 2.0)",
        "rights_status": "cc_pendente_imagem",
        "rights_note": "Foto sob licença CC BY 2.0 (atribuição obrigatória), porém o uso comercial envolve direito de imagem de personalidade brasileira."
    },

    # --- OURO E PRATA (034-038) ---
    {
        "id": "034", "key": "drake", "name": "Drake Hotline Bling",
        "url": "https://i.imgflip.com/30b1gx.jpg",
        "source_page": "https://imgflip.com/memetemplate/181913649/Drake-Hotline-Bling",
        "origin": "Frames do videoclipe 'Hotline Bling' (Drake / Republic Records, 2015) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por copyright e direito de imagem do artista Drake. Pendente de revisão comercial."
    },
    {
        "id": "035", "key": "pablo_escobar", "name": "Pablo Escobar Esperando",
        "url": "https://i.imgflip.com/1c1uej.jpg",
        "source_page": "https://imgflip.com/memetemplate/80707627/Sad-Pablo-Escobar",
        "origin": "Frames da série Narcos (Netflix, ator Wagner Moura, 2015) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por direitos autorais (Netflix) e imagem do ator Wagner Moura. Pendente de revisão comercial."
    },
    {
        "id": "036", "key": "gru_plan", "name": "Gru Apresentando um Plano",
        "url": "https://i.imgflip.com/26jxvz.jpg",
        "source_page": "https://imgflip.com/memetemplate/131940431/Grus-Plan",
        "origin": "Frames do filme Meu Malvado Favorito / Despicable Me (Illumination / Universal, 2010) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e filme protegidos por direitos autorais (Universal/Illumination). Pendente de revisão comercial."
    },
    {
        "id": "037", "key": "stonks", "name": "Stonks (Meme Man)",
        "url": "https://api.memegen.link/images/stonks.jpg",
        "source_page": "https://knowyourmeme.com/memes/stonks",
        "origin": "Montagem comunitária de internet (Special Meme Fresh, 2017) sobre foto stock — via Memegen.link",
        "rights_status": "pendente_revisao",
        "rights_note": "Montagem viral comunitária incorporando imagem stock de fundo. Pendente de revisão para uso comercial."
    },
    {
        "id": "038", "key": "buff_doge_cheems", "name": "Buff Doge vs. Cheems",
        "url": "https://i.imgflip.com/43a45p.png",
        "source_page": "https://imgflip.com/memetemplate/247375501/Buff-Doge-vs-Cheems",
        "origin": "Montagem comunitária derivada dos cães Kabosu (Atsuko Sato) e Balltze — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Baseado em fotografias autorais (Kabosu/Balltze) recombinadas pela comunidade. Pendente de revisão para uso comercial."
    },

    # --- OFICINA E FERRAMENTAS (039-043) ---
    {
        "id": "039", "key": "distracted_boyfriend", "name": "Namorado Distraído (Distracted Boyfriend)",
        "url": "https://i.imgflip.com/1ur9b0.jpg",
        "source_page": "https://imgflip.com/memetemplate/112126428/Distracted-Boyfriend",
        "origin": "Fotografia stock do fotógrafo espanhol Antonio Guillem (2015, Shutterstock/iStock) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia comercial de banco de imagens (Antonio Guillem). Possível licenciar oficialmente via Shutterstock/iStock para uso comercial."
    },
    {
        "id": "040", "key": "two_buttons", "name": "Dois Botões (Daily Struggle)",
        "url": "https://i.imgflip.com/1g8my4.jpg",
        "source_page": "https://imgflip.com/memetemplate/87743020/Two-Buttons",
        "origin": "Tirinha de Jake Clark (Tumblr, 2014) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustração autoral protegida por copyright de Jake Clark. Pendente de autorização para uso comercial."
    },
    {
        "id": "041", "key": "pedro_nic_cage", "name": "Pedro Pascal e Nicolas Cage no Carro",
        "url": "https://i.imgflip.com/7cgvkn.png",
        "source_page": "https://imgflip.com/memegenerator/444206039/Pedro-Pascal-and-Nic-Cage-car-scene",
        "origin": "Frames do filme The Unbearable Weight of Massive Talent (Lionsgate, 2022) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por copyright (Lionsgate) e imagem dos atores Nicolas Cage e Pedro Pascal. Pendente de revisão."
    },
    {
        "id": "042", "key": "expanding_brain", "name": "Expanding Brain",
        "url": "https://i.imgflip.com/1jwhww.jpg",
        "source_page": "https://imgflip.com/memetemplate/93895088/Expanding-Brain",
        "origin": "Série de ilustrações científicas/stock recombinadas em meme (2017) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Ilustrações de terceiros/banco de imagens sem licença comercial explícita. Pendente de revisão."
    },
    {
        "id": "043", "key": "gigachad", "name": "Gigachad",
        "url": "https://i.imgflip.com/3f7ex7.jpg",
        "source_page": "https://imgflip.com/memetemplate/206938699/Gigachad",
        "origin": "Projeto fotográfico Sleek'N'Tears (fotógrafa Krista Sudmalis, modelo Ernest Khalimov, 2017) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia artística com copyright (Krista Sudmalis) e direito de imagem. Pendente de revisão comercial."
    },

    # --- EDUCATIVOS (044-047) ---
    {
        "id": "044", "key": "surprised_pikachu", "name": "Pikachu Surpreso",
        "url": "https://i.imgflip.com/2kbn1e.jpg",
        "source_page": "https://imgflip.com/memetemplate/155067746/Surprised-Pikachu",
        "origin": "Frame do anime Pokémon (The Pokémon Company / Nintendo, 1997) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem e anime protegidos por direitos autorais e marca registrada (The Pokémon Company/Nintendo). Pendente de revisão comercial."
    },
    {
        "id": "045", "key": "peter_parker_glasses", "name": "Homem-Aranha com Óculos (Peter Parker)",
        "url": "https://i.imgflip.com/2vdgfs.png",
        "source_page": "https://imgflip.com/memetemplate/173628280/Peter-Parkers-Glasses",
        "origin": "Frames do filme Spider-Man (Sony Pictures / Columbia, 2002, ator Tobey Maguire) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais (Sony Pictures) e imagem do ator. Pendente de revisão comercial."
    },
    {
        "id": "046", "key": "change_my_mind", "name": "Change My Mind",
        "url": "https://i.imgflip.com/24y43o.jpg",
        "source_page": "https://imgflip.com/memetemplate/129242436/Change-My-Mind",
        "origin": "Fotografia viral de Steven Crowder (2018) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Fotografia de terceiros e direito de imagem. Pendente de revisão comercial."
    },
    {
        "id": "047", "key": "is_this_a_pigeon", "name": "Is This a Pigeon?",
        "url": "https://i.imgflip.com/1o00in.jpg",
        "source_page": "https://imgflip.com/memetemplate/100777631/Is-This-A-Pigeon",
        "origin": "Frame do anime The Brave Fighter of Sun Fighbird (Sunrise, 1991) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra audiovisual protegida por direitos autorais (Sunrise/Bandai Namco). Pendente de revisão comercial."
    },

    # --- RELOJOARIA (048-050) ---
    {
        "id": "048", "key": "el_risitas", "name": "El Risitas",
        "url": "https://i.imgflip.com/y0gle.jpg",
        "source_page": "https://imgflip.com/memetemplate/57128450/el-risitas",
        "origin": "Frame da entrevista de Juan Joya Borja no programa Ratones Coloraos (Canal Sur, 2007) — via Imgflip",
        "rights_status": "pendente_revisao",
        "rights_note": "Programa de TV com direitos autorais (Canal Sur) e imagem do comediante Juan Joya Borja. Pendente de revisão comercial."
    },
    {
        "id": "049", "key": "laughing_leo", "name": "Leonardo DiCaprio Rindo (Django)",
        "url": "https://i.imgflip.com/4acd7j.png",
        "source_page": "https://imgflip.com/memetemplate/259237855/Laughing-Leo",
        "origin": "Frame do filme Django Unchained (The Weinstein Company / Sony, 2012) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Obra cinematográfica protegida por direitos autorais e direito de imagem (Leonardo DiCaprio). Pendente de revisão comercial."
    },
    {
        "id": "050", "key": "tuxedo_pooh", "name": "Ursinho Pooh de Smoking (Tuxedo Pooh)",
        "url": "https://i.imgflip.com/2ybua0.png",
        "source_page": "https://imgflip.com/memetemplate/178591752/Tuxedo-Winnie-The-Pooh",
        "origin": "Frames da animação The New Adventures of Winnie the Pooh (Disney) — via Imgflip API",
        "rights_status": "pendente_revisao",
        "rights_note": "Personagem na versão visual da Disney protegido por direitos autorais. Pendente de revisão comercial."
    },
]

def download_all():
    manifest = []
    failed = []
    for item in TEMPLATES:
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
            with open(fpath, "wb") as f:
                f.write(data)
            entry = dict(item)
            entry.update({
                "filename": fname,
                "width": w,
                "height": h,
                "format": fmt,
                "file_size_bytes": len(data),
                "aspect_ratio": round(w / h, 3),
            })
            manifest.append(entry)
            print(f"[OK] {fname:36s} {w:4d}x{h:<4d} ({fmt}, {len(data)//1024} KB)")
        except Exception as e:
            print(f"[FAIL] {fname}: {e}")
            failed.append((item["id"], item["key"], str(e)))

    manifest_path = TPL_DIR / "templates_manifest.json"
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"\nConcluído: {len(manifest)}/50 baixados com sucesso. Falhas: {len(failed)}")
    if failed:
        print("Falhas:", failed)

    # Generate contact sheets (2 sheets of 25 templates each) for visual verification
    make_contact_sheets(manifest)

def make_contact_sheets(manifest):
    scratch_dir = Path(r"C:\Users\yurim\.gemini\antigravity\brain\1e47ee60-6226-4e3e-b197-7dbd7a97e79a\scratch")
    scratch_dir.mkdir(parents=True, exist_ok=True)
    font = ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", 14)

    for sheet_idx, chunk in enumerate([manifest[:25], manifest[25:]], 1):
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
        out_path = scratch_dir / f"templates_sheet_{sheet_idx}.jpg"
        sheet.save(out_path, quality=88)
        print(f"Contact sheet salvo: {out_path}")

if __name__ == "__main__":
    download_all()
