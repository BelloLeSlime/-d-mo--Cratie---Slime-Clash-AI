import os
import re
from huggingface_hub import *
from deep_translator import GoogleTranslator
from dotenv import load_dotenv
import pygame
from threading import Thread
import time
import sys
import random
import json
import numpy as np
from huggingface_hub.errors import HfHubHTTPError
from sounddevice import play

base = os.path.join(os.getenv("APPDATA"), "SlimeClash")
os.makedirs(base, exist_ok=True)
file_path = os.path.join(base, "save.json")
try:
    with open(file_path, "x", encoding="utf-8") as f:
        json.dump({"charism": 50, "progression": 0}, f, indent=4)
except:
    pass

def ressource_path(relative_path):
    try:
        base_path = sys._MEIPASS  # PyInstaller
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

#------------------------------INIT PYGAME AND LOAD TOKEN-------------------------

pygame.init()
pygame.font.init()
pygame.mixer.init()
font_small = pygame.font.Font(ressource_path("assets/fonts/pix32.ttf"), 28)
font_normal = pygame.font.Font(ressource_path("assets/fonts/pix32.ttf"), 36)
font_big = pygame.font.Font(ressource_path("assets/fonts/pix32.ttf"), 64)
font_huge = pygame.font.Font(ressource_path("assets/fonts/pix32.ttf"), 128)

info = pygame.display.Info()
WIDTH, HEIGHT = info.current_w, info.current_h

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Démo de Cratie: Slime Clash IA")

clock = pygame.time.Clock()

load_dotenv()

#-----------------------------------IMAGES--------------------------------------------

def get_slime_images(slime_name, size = (24*5, 21*5)):
    emotions  = ["normal","angry","fear","happy","nerd","nerve","stoic","sure","win","loose"]
    slime = []
    for emotion in emotions:
        path = ressource_path("assets/textures/"+slime_name+"_"+emotion+".png")
        image = pygame.image.load(path).convert_alpha()
        image, _useless = scale(image, size)
        slime.append(image)
    return slime

def scale(image, size = None, take_all_screen = False):
    img_w, img_h = image.get_size()
    if take_all_screen:
        scale = min(WIDTH / img_w, HEIGHT / img_h)
        w = int(img_w * scale)
        h = int(img_h * scale)
        offset_x = int((WIDTH-w)/2) if WIDTH!=w else 0
        offset_y = int((HEIGHT-h)/2) if HEIGHT!=h else 0
    else:
        w, h = size
        offset_x = 0
        offset_y = 0
    image_scaled = pygame.transform.scale(image, (w, h))
    return image_scaled, (offset_x, offset_y)

background = pygame.image.load(ressource_path("assets/textures/background.png")).convert_alpha()
background, background_offset = scale(background, take_all_screen=True)

foreground = pygame.image.load(ressource_path("assets/textures/foreground.png")).convert_alpha()
foreground, foreground_offset = scale(foreground, take_all_screen=True)

title = pygame.image.load(ressource_path("assets/textures/title.png")).convert_alpha()
title, title_offset = scale(title, take_all_screen=True)

button_play = pygame.image.load(ressource_path("assets/textures/button_play.png")).convert_alpha()
button_play, _useless = scale(button_play, (170, 70))

button_extra = pygame.image.load(ressource_path("assets/textures/button_extra.png")).convert_alpha()
button_extra, _useless = scale(button_extra, (170, 70))

button_quit = pygame.image.load(ressource_path("assets/textures/button_quit.png")).convert_alpha()
button_quit, _useless = scale(button_quit, (170, 70))

button_back = pygame.image.load(ressource_path("assets/textures/button_back.png")).convert_alpha()
button_back, _useless = scale(button_back, (170, 70))

charism_star = pygame.image.load(ressource_path("assets/textures/charism.png")).convert_alpha()
charism_star, _useless = scale(charism_star, (85, 75))

button = pygame.image.load(ressource_path("assets/textures/button.png")).convert_alpha()
button, _useless = scale(button, (128, 128))

button_boing = pygame.image.load(ressource_path("assets/textures/button_boing.png")).convert_alpha()
button_boing, _useless = scale(button_boing, (128, 128))

button_ceraris = pygame.image.load(ressource_path("assets/textures/button_ceraris.png")).convert_alpha()
button_ceraris, _useless = scale(button_ceraris, (128, 128))

button_lambda = pygame.image.load(ressource_path("assets/textures/button_lambda.png")).convert_alpha()
button_lambda, _useless = scale(button_lambda, (128, 128))

button_censure_boy = pygame.image.load(ressource_path("assets/textures/button_censure_boy.png")).convert_alpha()
button_censure_boy, _useless = scale(button_censure_boy, (128, 128))

button_bobby = pygame.image.load(ressource_path("assets/textures/button_bobby.png")).convert_alpha()
button_bobby, _useless = scale(button_bobby, (128, 128))

button_sandra = pygame.image.load(ressource_path("assets/textures/button_sandra.png")).convert_alpha()
button_sandra, _useless = scale(button_sandra, (128, 128))

button_louiseria = pygame.image.load(ressource_path("assets/textures/button_louiseria.png")).convert_alpha()
button_louiseria, _useless = scale(button_louiseria, (128, 128))

button_dylan = pygame.image.load(ressource_path("assets/textures/button_dylan.png")).convert_alpha()
button_dylan, _useless = scale(button_dylan, (128, 128))

button_flambo = pygame.image.load(ressource_path("assets/textures/button_flambo.png")).convert_alpha()
button_flambo, _useless = scale(button_flambo, (128, 128))

button_drieux = pygame.image.load(ressource_path("assets/textures/button_drieux.png")).convert_alpha()
button_drieux, _useless = scale(button_drieux, (128, 128))

button_bootleg = pygame.image.load(ressource_path("assets/textures/button_bootleg.png")).convert_alpha()
button_bootleg, _useless = scale(button_bootleg, (128, 128))

button_for = pygame.image.load(ressource_path("assets/textures/button_for.png")).convert_alpha()
button_for, _useless = scale(button_for, (170, 70))

button_against = pygame.image.load(ressource_path("assets/textures/button_against.png")).convert_alpha()
button_against, _useless = scale(button_against, (170, 70))

button_submit = pygame.image.load(ressource_path("assets/textures/button_submit.png")).convert_alpha()
button_submit, _useless = scale(button_submit, (170, 70))

bello = pygame.image.load(ressource_path("assets/textures/bello.png")).convert_alpha()
bello, _useless = scale(bello, (24*5, 21*5))

gluey = pygame.image.load(ressource_path("assets/textures/gluey.png")).convert_alpha()
gluey, _useless = scale(gluey, (24*5, 21*5))

boing = get_slime_images("boing")
ceraris = get_slime_images("ceraris")
lambda_ = get_slime_images("lambda")
censure_boy = get_slime_images("censure_boy")
bobby = get_slime_images("bobby")
sandra = get_slime_images("sandra")
louiseria = get_slime_images("louiseria", (26*5, 23*5))
dylan = get_slime_images("dylan")
flambo = get_slime_images("flambo")
drieux = get_slime_images("drieux", (48*5, 26*5))
bootleg = get_slime_images("bootleg", (779/4, 799/4))

slimes_textures = [boing, ceraris, lambda_, censure_boy, bobby, sandra, louiseria, dylan, flambo, drieux, bootleg]

#----------------------------------VERY USEFUL FUNCTIONS------------------------------

def read_file(path):
    with open(os.path.join(os.getenv("APPDATA"), path), "r", encoding="utf-8") as f:
        data = json.load(f)
        return data

def write_file(path, data):
    with open(os.path.join(os.getenv("APPDATA"), path),"w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

def get_exemples(ai_id):
    ai_exemples = []
    with open(ressource_path("examples/"+ai_id+".txt"), "r", encoding="utf-8") as f:
        for line in f:
            ai_exemples.append(line)
    return ai_exemples

def translate(text, lang):
    return GoogleTranslator(source='auto', target=lang).translate(text)

def ask_ai(messages):
    try:
        client = InferenceClient(token=os.getenv("TOKEN"))
        response = client.chat_completion(
            model="meta-llama/Meta-Llama-3-8B-Instruct",
            messages=messages
        )
    except HfHubHTTPError:
        client = InferenceClient(token=os.getenv("ALT_TOKEN"))
        response = client.chat_completion(
            model="meta-llama/Meta-Llama-3-8B-Instruct",
            messages=messages
        )

    return response.choices[0].message.content

#----------------------------------------AI SLIMES--------------------------------

ai_slimes = {
    "ai" : ["boing","ceraris","lambda","censure_boy","bobby","sandra","louiseria","dylan","flambo","drieux","bootleg"],
    "names" : ["Boing","Ceraris","Lambda", "Censure Boy", "Bobby", "Sandra", "Louiseria", "Dylan", "Flambo","Drieux", "Bootleg Catnap"],
    "personalities" : ["Naïf, enfant, dupe, ignorant","Ado, influançable", "Aigri, têtu, aggressif", "Extrémiste, extrême, aggressif, dark, discriminatoire", "Naïf, chill, mais charismatique","Enjoueuse, mais seulement pour la caméra, connaissante et journaliste", "Connaissante, scientifique, connait à peu près toutes les sciences, mais surtout celle des pensées et du mentalisme, veux flaire au public, très charimatique", "Nerd incroyablement intelligent, scientifique du roi", "Roi de Slime City, con comme une pierre", "Un dieu vivant, se met en colre facilement", "Parle comme un troll des réseaux sociaux : mélange argot de banlieue, abréviations SMS, insultes rigolotes, n'utilise surtout pas de majuscule, de ponctuations comme ',', '.', '?', utilise des répliques TikTok/Twitter, et style meme cringe. N’hésite pas à faire des fautes volontaires, à abréger, à être sec, familier et à balancer des références comme 'sigma', 'ohio', 'skibidi', 'rizz', etc"],
    "sujets" : ["Enfantin, naïf. ex : Le père Noël existe-t-il ?", "Très cringe. ex : Tralalero tralala est-il meilleur que tung tung tung tung tung sahur ?", "Sérieux, politique. ex : Trump va-t-il anexer le Groenland ?", "Très polémique. ex : Les LGBT devraient-ils avoir le droit de se marier ?", "Assez chill, petit débat sur les goûts. ex : Préfère-tu Digimon à Pokémon ?", "Sur des guerres et/ou la famine et la pauvreté. ex : Comptez-vous intervenir contre la pauvreté et la famine en Afrique ?", "Sur la science, les théories scientifiques. ex : Le Big Bang a-t-il existé ?", "Sur l'IA et les nouvelles technologies. ex : L'IA finira-t-il par savoir créer des jeux entier de qualité AAA ?", "WTF, sans aucun sens, con. ex : Si dans Minecraft, un oeuf a une chance sur 8 d'avoir un poussin à l'intérieur, en va-t-il de même pour les gâteaux et les trates à la citrouilles ?", "Très philosophique, qui porte sur la vie et son sens, ainsi que sur la morale. ex : La vie est-elle une création d'un dieu pour le divertir ?", "wtf et completemnt con, sans aucun sens. ex : Les chats sot-ils liquides ?"],
    "charisme" : [10, 20, 40, 40, 50, 70, 60, 70, 90, 100, 125],
    "apparence" : ["Slime d'eau, enfant de 10 ans", "Slime de vitesse orange", "Slime d'habitude, blanc, avec des rides et toujours avec une valise de travail", "Slime de censure, violet, avec une cravate, des yeux brillant qui font peur et un grooooooos marteau de censure, il y a écrit censure dessus", "Slime d'explosion, rouge avec des fissures oranges", "Slime journaliste, rose avec un micro", "Slime scientifique, verte avec des lunettes, des cheveux bruns, et une blouse blanche", "Slime de connaissance/nerd, cyan avec des lunnetes de nerd", "Slime d'omnipotence, jaune-orange avec un masque de cookie et une couronne qui flotte sur la tête", "Slime de Dieu, très grand, blanc avec des ailes et une auréole dorée", "Chat en peluche violet, avec un badge en forme de lune autour du cou"],
    "textures" : slimes_textures,
    "color" : ["blue", "orange", "white", "purple", "red", "pink", "green", (0, 188, 255), "yellow", "white", "purple"]
}

#------------------------------------GAME VARIABLES----------------------------------------------

name: str = ""
personality: str = ""
sujet_template: str = ""
charisme_ai: int = 0
apparence: str = ""
ai_texture: list[pygame.Surface]  = [pygame.Surface((0,0))]
color_ai: tuple[int, int, int] = (0, 0, 0)
exemples: str = ""

charisme_slime: int = 0
name_slime: str = ""
apparence_slime: str = ""
slime_texture: pygame.Surface = pygame.Surface((0,0))
color_slime: tuple[int, int, int] = (0, 0, 0)

language: str = ""

sujet: str = ""
opinion: str = ""

dialog_ai: list[str] = []
dialog_slime: list[str] = []
last_dialog_ai: str = ""
last_dialog_slime: str = ""

score: int = 0

answer: str = ""
emotion: str = ""
win: str = ""
story: str = ""

charism: int = read_file("SlimeClash/save.json")["charism"]
progression: int = read_file("SlimeClash/save.json")["progression"]

hit: int = 0

ai: int = 0

#----------------------------------------GAME FUNCTIONS----------------------------------------

def set_up():
    global name
    global personality
    global sujet_template
    global charisme_ai
    global apparence
    global ai_texture
    global slime_texture
    global color_ai
    global color_slime

    global charism

    global charisme_slime
    global name_slime
    global apparence_slime

    global language

    global dialog_ai
    global dialog_slime
    global last_dialog_slime
    global last_dialog_ai

    global score
    global win

    global sujet
    global opinion

    global hit
    global story

    global exemples

    name = ai_slimes["names"][ai]
    personality = ai_slimes["personalities"][ai]
    sujet_template = ai_slimes["sujets"][ai]
    charisme_ai = ai_slimes["charisme"][ai]
    apparence = ai_slimes["apparence"][ai]
    ai_texture = ai_slimes["textures"][ai]
    color_ai = ai_slimes["color"][ai]

    exemples = get_exemples(ai_slimes["ai"][ai])

    charisme_slime = charism
    name_slime = "Bello"
    apparence_slime = "Slime de glace, tout cyan, simple, basique"
    slime_texture = bello
    color_slime = "cyan"

    language = "fr"

    dialog_ai = []
    dialog_slime = []
    last_dialog_slime = "(Il n'a encore rien dit, tu commences à parler.)"
    last_dialog_ai = ""

    hit = None

    score = 0
    win = None

    story = None

    sujet = None
    opinion = None

def create_sujet():
    global sujet_template
    global sujet
    try:
        sujet = ask_ai([
            {"role":"system","content":"Sois clair, dois sec et mets la verbosité au minimum, ne parle pas autour."},
            {"role":"user","content":"Choisi un sujet / question / loi sur lequel débattre, où on peut être pour ou contre. Dis-en un seul et ne dit que ça, pas de phrase autour. Ca doit être comme ça : 'Est-ce que (sujet) ?' Le sujet doit être " + sujet_template}
        ])
    except Exception as e:
        print("IA pas disponible car dans le lycée de con :(")
        print(e)
        sys.exit()

    sujet = translate(sujet, language)

def ai_turn():
    global answer
    global dialog_ai
    global last_dialog_ai

    answer = ask_ai([
        {"role":"system", "content":"Tu t'appelles " + name + ", et tu es un" + apparence + ". Ton adversaire s'appelle " + name_slime + " et c'est un " + apparence_slime + ". Voici le sujet : " + sujet + " . Voici ton rôle, ton personnage : " + personality + " Tu dois répliquer sachant que ton adversaire est " + opinion + " donc toi tu es l'inverse. Parle comme s'il était en face de toi, en une petite ligne. Pour le contexte, voici ce que tu as dis jusqu'à présent : " + str(
            dialog_ai) + " , et ce que ton adversaire a dit : " + str(
            dialog_slime) + " . Si les listes sont vides, c'est normal, car vous n'avez pas commencé à parler. Ne dépasse pas les 700 charactères. Pares comme si tu étais en face du joueur et ne dit rien de ce qui n'est pas une paroles (par exemple, pas de *le regard froid, je me tourne vers Bello*). Tu trouveras dans mon deuxième message une liste d'exemples pour que tu comprennes mieux la personnalité de ton rôle. ATTENTION, la plupart de ces exemples sont prises hors contexte, donc utilise seulement les tics de languages, l'ortographe, les abréviations, mais pas le sujet. Tu a le droit de tirer des informations de contexte dans ces exemples. Ne réponds pas sous forme de liste, mais de texte normal, sans parenthères, sans guillemets, que du texte. Ne te répète pas selon ce que tu as déjà dit."},
        {"role":"system","content":str(exemples)},
        {"role":"user","content":last_dialog_slime}
    ])
    dialog_ai.append(answer)
    last_dialog_ai = answer

def get_emotion():
    global last_dialog_ai
    global score

    global face

    while True:
        dict_ai_textures = {
            "normal":0,
            "angry":1,
            "fear":2,
            "happy":3,
            "nerd":4,
            "nerve":5,
            "stoic":6,
            "sure":7,
            "win":8,
            "loose":9
        }
        face_str = ask_ai([
            {"role":"system","content":"Réponds avec angry, fear, happy, nerd, nerve, stoic ou sure uniqement. Le personnage en question a cette personnalité : "+personality},
            {"role":"user","content":"Voici ce que quelqu'un vient de dire : " + last_dialog_ai + " Quelle émotion pourrait-on voir sur son visage ? Choisi entre angry (en colère), fear(est en train de perdre), happy(dis quelque chose qui le rend sur), nerd(prouve quelque chose par un exemple ou une démonstartion), nerve(super énervé), stoic(pas trop d'émotion), et sure(très sur de lui). Met la verbosité au minimum et ne dis que ça dans toute ta réponse, pas de point ou de majuscule, pas de truc autour."}
        ])
        emotions = ["angry", "fear", "happy", "nerd", "nerve", "stoic", "sure"]
        pattern = r"\b(" + "|".join(emotions) + r")\b"
        match = re.search(pattern, face_str, re.IGNORECASE)
        if match:
            face_str = match.group(0).lower()
            face = dict_ai_textures[face_str]
            break

def rate(who=None):
    global last_dialog_ai
    global last_dialog_slime
    global sujet
    global score
    global charisme_ai
    global charisme_slime

    global hit

    if who == "ai":
        while True:
            hit = ask_ai([
                {"role":"system","content":"Réponds avec un nombre unquement."},
                {"role":"user","content":"Voici le dialogue de deux personnes qui débattent sur ce sujet : " + sujet + "Voici la dernière chose qu'a dit la dernière personne à parler : " +
                last_dialog_ai + " Sur une échelle de 0 (nul à chier) à 100 (banger), comment trouves-tu cette réplique, en prenant en compte surtout la rhétorique et le charisme ? Je veux que ta réponse soit juste le nombre, que je puisse le convertir en int. Valorise la note si il parle comme ça : "+str(personality)}
            ])
            hit = "".join(c for c in hit if c.isdigit())
            if not hit == "":
                hit = int(hit)
                break
        hit = int((hit + charisme_ai) / 2)
        score -= hit

    elif who == "slime":
        while True:
            hit = ask_ai([
                {"role":"user","content":"Réponds avec un nombre unquement."},
                {"role":"user","content":"Voici le dialogue de deux personnes qui débattent sur ce sujet : " + sujet + "Voici la dernière chose qu'a dit la dernière personne à parler : " +
                last_dialog_slime + " Sur une échelle de 0 (nul à chier) à 100 (banger), comment trouves-tu cette réplique, en prenant en compte surtout la rhétorique et le charisme ? Je veux que ta réponse soit juste le nombre, que je puisse le convertir en int. Valorise la note si il parle comme ça : "+str(personality)}
            ])
            hit = "".join(c for c in hit if c.isdigit())
            if hit != "":
                hit = int(hit)
                break
        hit = int((hit + charisme_slime) / 2)
        score += hit

def verif_win():
    global score
    global win
    if score <= -100:
        win = "ai"
    elif score >= 100:
        win = "slime"

def slime_turn():
    global dialog_slime
    global last_dialog_slime

    message = input()
    dialog_slime.append(translate(message, "fr"))
    last_dialog_slime = translate(message, "fr")

def write_story():
    global win
    global dialog_ai
    global dialog_slime
    global name
    global name_slime
    global apparence
    global apparence_slime
    global sujet
    global charisme_slime
    global charisme_ai
    global charism
    global opinion

    global story

    if win == "ai":
        story = ask_ai([
            {"role":"system","content":"Réponds avec seulement l'histoire."},
            {"role":"user","content":"Deux personnes on débatu sur ce sujet : "+sujet+" Celui qui a gagné est "+name+", un "+apparence+". Celui qui a perdu, et qui était "+opinion+" est "+name_slime+", et c'est un "+apparence_slime+". Voici ce que "+name+" a dit : "+str(dialog_ai)+", et voici ce que "+name_slime+" a dit : "+str(dialog_slime)+". Écris une histoire de fin très courte qui dit ce qu'il s'est passé à la fin du débat, les conséquences sur la loi, la société et/ou la démocratie."}
        ])
    else:
        story = ask_ai([
            {"role":"system","content":"Réponds avec seulement l'histoire. Ne dépasse pas les 1500 charactères."},
            {"role":"user","content":"Deux personnes on débatu sur ce sujet : "+sujet+" Celui qui a perdu est "+name+", un "+apparence+". Celui qui a gagné, et qui était "+opinion+" est "+name_slime+", et c'est un "+apparence_slime+". Voici ce que "+name+" a dit : "+str(dialog_ai)+", et voici ce que "+name_slime+" a dit : "+str(dialog_slime)+". Écris une histoire de fin très courte qui dit ce qu'il s'est passé à la fin du débat, les conséquences sur la loi, la société et/ou la démocratie."}
        ])

    change_charism()

def play_button():
    global state
    global next
    global state_counter
    state=ST_CHOOSING
    state_counter = 0
    next = True

def extra_button():
    global state
    global state_counter
    global next
    state=ST_EXTRA
    state_counter = 0
    next = True

def quit_button():
    global state
    global state_counter
    global next
    state=ST_QUIT
    state_counter = 0
    next = True

def back_button():
    global state
    global state_counter
    global next
    if state in [ST_EXTRA, ST_CHOOSING]:
        state = ST_MENU
        state_counter = 0
        next = True

def draw_string(screen_to_display, font, text, x, y, color = (255, 255, 255), cpl=80, line_spacing=20, scroll_allowed=False, centered=False):
    if text != "":
        words = text.split(" ")
        lines = []
        current_line = ""
        for word in words:
            test_line = current_line + (" " if current_line else "") + word
            if len(test_line) <= cpl:
                current_line = test_line
            else:
                lines.append(current_line)
                current_line = word
        if current_line:
            lines.append(current_line)
        y_offset = 0
        for line in lines:
            surface = font.render(line, True, color)
            if centered:
                draw_x = x - surface.get_width() // 2
            else:
                draw_x = x
            screen_to_display.blit(surface, (draw_x, y + y_offset - line_index * line_spacing if scroll_allowed else y + y_offset))
            y_offset += surface.get_height() + line_spacing

def chosen(index):
    global state
    global state_counter
    global next
    global ai
    state = ST_SUJET
    state_counter = 0
    next = True
    ai = index[0]
    set_up()

def im_for():
    global opinion
    opinion = "pour"

def im_against():
    global opinion
    opinion = "against"

def save():
    base = os.path.join(os.getenv("APPDATA"), "SlimeClash")
    os.makedirs(base, exist_ok=True)
    file_path = os.path.join(base, "save.json")
    save = None
    with open(file_path, "r+", encoding="utf-8") as f:
        save = json.load(f)
    save["charism"] = charism
    save["progression"] = progression
    with open(file_path, "w+", encoding="utf-8") as f:
        json.dump(save, f, indent=4)

def submit():
    global dialog_slime
    global last_dialog_slime
    global text_spell
    last_dialog_slime = text_spell
    dialog_slime.append(last_dialog_slime)
    text_spell = ""

def change_charism():
    global charism

    delta = charisme_ai - charisme_slime
    abs_delta = abs(delta)

    BASE = 3
    MULT = 0.3
    LESS_MULT = 0.5
    MAX_CHANGE = 30

    if win == "slime":
        if delta > 0:
            change: float = BASE + abs_delta * MULT
        else:
            change: float = BASE + abs_delta * MULT * LESS_MULT
    else:
        if delta > 0:
            change: float = -(BASE + abs_delta * MULT * LESS_MULT)
        else:
            change: float = -(BASE + abs_delta * MULT)

    change = max(-MAX_CHANGE, min(MAX_CHANGE, change))
    charism += int(change)

def grayscale(image):
    arr = pygame.surfarray.array3d(image)  # shape = (width, height, 3)
    gray = np.dot(arr[..., :3], [0.299, 0.587, 0.114])
    gray_arr = np.stack((gray,) * 3, axis=-1).astype(np.uint8)

    bw_image = pygame.Surface(image.get_size(), flags=pygame.SRCALPHA, depth=32)

    pygame.surfarray.blit_array(bw_image, gray_arr)

    if image.get_flags() & pygame.SRCALPHA:
        alpha = pygame.surfarray.array_alpha(image)
        pygame.surfarray.pixels_alpha(bw_image)[:] = alpha

    return bw_image

#-------------------------------------BUTTONS--------------------------------------------

class Button:
    def __init__(self, x, y, texture, function, args = (), does_tremble = False, intensity=3, enabled = True, visible = True, subtitle = None):
        self.og_texture = texture
        self.texture = texture
        self.rect = self.texture.get_rect(center=(x,y))
        self.center = self.rect.center
        self.function = function
        self.enabled = enabled
        self.bounce_speed = 0
        self.scale = 1
        self.does_tremble = does_tremble
        self.og_pos = (x, y)
        self.shake_intensity = intensity
        self.visible = visible
        self.args = args
        self.subtitle = subtitle

    def process(self, events):
        if self.enabled:
            mouse_position = pygame.mouse.get_pos()
            is_touching = self.rect.collidepoint(mouse_position)
            if is_touching:
                self.bounce(1.2, 0.002)
                if self.does_tremble:
                    offset_x = random.randint(-self.shake_intensity, self.shake_intensity)
                    offset_y = random.randint(-self.shake_intensity, self.shake_intensity)
                    self.rect.center = (
                        self.og_pos[0] + offset_x,
                        self.og_pos[1] + offset_y
                    )
                for event in events:
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if event.button == 1:
                            if self.args:
                                self.function(self.args)
                            else:
                                self.function()
            else:
                self.bounce(1, -0.002)
                self.rect.center = (self.og_pos[0], self.og_pos[1])
        else:
            self.bounce(1, -0.002)
        self.update_scale()

    def enable(self):
        self.enabled = True

    def disable(self):
        self.enabled = False

    def update_scale(self):
        new_width = int(self.og_texture.get_width() * self.scale)
        new_height = int(self.og_texture.get_height() * self.scale)

        self.texture = pygame.transform.smoothscale(
            self.og_texture,
            (new_width, new_height)
        )
        center = self.rect.center
        self.rect = self.texture.get_rect(center=self.rect.center)

    def bounce(self, target_size, force):
        self.bounce_speed = self.bounce_speed * 0.9 + force
        self.scale += self.bounce_speed
        if (self.scale > target_size) == (force >0):
            self.scale = target_size
            self.bounce_speed = -0.8 * self.bounce_speed
            if abs(self.bounce_speed) < 4:
                self.bounce_speed = 0

play = Button(775,400, button_play, play_button)
extra = Button(775, 500, button_extra, extra_button)
button_quit = Button(775, 600, button_quit, quit_button, does_tremble=True)
back = Button(450, 100, button_back, back_button, enabled=False, visible=False)

for_button = Button(700, 600, button_for, im_for, enabled=False, visible = False)
against_button = Button(900, 600, button_against, im_against, enabled=False, visible = False)
submit_button = Button(1100, 50, button_submit, submit, enabled = False, visible = False)

boing_button = Button(400, 400, button_boing, chosen, (0,), enabled=False, visible=False, subtitle="Boing")
ceraris_button = Button(550, 400, button_ceraris, chosen, (1,), enabled=False, visible=False, subtitle="Ceraris")
lambda_button = Button(700, 400, button_lambda, chosen, (2,), enabled=False, visible=False, subtitle="Lambda")
censure_boy_button = Button(850, 400, button_censure_boy, chosen, (3,), enabled=False, visible=False, subtitle="Censure Boy")
bobby_button = Button(1000, 400, button_bobby, chosen, (4,), enabled=False, visible=False, subtitle="Bobby")
sandra_button = Button(400, 550, button_sandra, chosen, (5,), enabled=False, visible=False, subtitle="Sandra")
louiseria_button = Button(550, 550, button_louiseria, chosen, (6,), enabled=False, visible = False, subtitle="Louiseria")
dylan_button = Button(700, 550, button_dylan, chosen, (7,), enabled=False, visible=False, subtitle="Dylan")
flambo_button = Button(850, 550, button_flambo, chosen, (8,), enabled=False, visible=False, subtitle="Flambo")
drieux_button = Button(1000, 550, button_drieux, chosen, (9,), enabled=False, visible=False, subtitle="Drieux")

bootleg_button = Button(400, 400, button_bootleg, chosen, (10,), enabled=False, visible=False, does_tremble=True, intensity=5, subtitle="bootleg catnap")

buttons: list[Button] = [play, extra, button_quit, back, for_button, against_button, submit_button, boing_button, ceraris_button, lambda_button, censure_boy_button, bobby_button, sandra_button, louiseria_button, dylan_button, flambo_button, drieux_button, bootleg_button]

state: str = ""
state_counter: float = 0.0
next: bool = True

text_spell: str = ""
line_index: int = 0

#--------------------------------------STATES-----------------------------------------
ST_MENU = "menu"
ST_CHOOSING = "choosing"
ST_EXTRA = "extra"
ST_SUJET = "sujet"
ST_SHOW_SUJET = "shaw sujet"
ST_OPINION = "opinion"
ST_AI = "ai"
ST_EMOTION = "emotion"
ST_SHOW_AI_RESPONSE = "shaw ai response"
ST_RATE_AI = "rate ai"
ST_SHOW_SCORE_AI = "shaw score ai"
ST_INPUT = "input"
ST_RATE_SLIME = "rate slime"
ST_SHOW_SCORE_SLIME = "shaw score slime"
ST_STORY = "story"
ST_SHOW_STORY = "shaw story"
ST_QUIT = "quit"
ST_END = "end"

def game():
    global screen
    global answer
    global opinion
    global story
    global dialog_ai
    global dialog_slime
    global last_dialog_slime
    global last_dialog_ai
    global face
    global win
    global state
    global state_counter
    global next
    global ai
    global charism
    global hit
    global text_spell
    global line_index
    global progression

    state = ST_MENU
    running = True
    next = True
    text_i = 0
    line_index = 0

    while running:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                running = False

        if state == ST_QUIT:
            running = False

        #---------------------------------------LOGICAL--------------------------------------

        delta = time.monotonic()

        if state == ST_MENU:
            if next:
                next = False
                back.disable()
                back.visible = False
                play.enable()
                play.visible = True
                extra.enable()
                extra.visible = True
                button_quit.enable()
                button_quit.visible = True

                boing_button.visible = False
                boing_button.disable()
                ceraris_button.visible = False
                ceraris_button.disable()
                lambda_button.visible = False
                lambda_button.disable()
                censure_boy_button.visible = False
                censure_boy_button.disable()
                bobby_button.visible = False
                bobby_button.disable()
                sandra_button.visible = False
                sandra_button.disable()
                louiseria_button.visible = False
                louiseria_button.disable()
                dylan_button.visible = False
                dylan_button.disable()
                flambo_button.visible = False
                flambo_button.disable()
                drieux_button.visible = False
                drieux_button.disable()

                bootleg_button.visible = False
                bootleg_button.disable()

                pygame.mixer.music.load(ressource_path("assets/musics/AI Butcher.wav"))
                pygame.mixer.music.play(-1)

            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        state = ST_CHOOSING
                        state_counter = 0
                        next = True
                    if event.key == pygame.K_RSHIFT:
                        state = ST_EXTRA
                        state_counter = 0
                        next = True
                    if event.key == pygame.K_DELETE:
                        running = False

        if state == ST_CHOOSING:
            if next:
                next = False
                back.enable()
                back.visible = True
                play.disable()
                play.visible = False
                extra.disable()
                extra.visible = False
                button_quit.disable()
                button_quit.visible = False

                for i in range(progression+1):
                    if i <= 9:
                        buttons[i+7].enable()
                boing_button.visible = True
                ceraris_button.visible = True
                lambda_button.visible = True
                censure_boy_button.visible = True
                bobby_button.visible = True
                sandra_button.visible = True
                louiseria_button.visible = True
                dylan_button.visible = True
                flambo_button.visible = True
                drieux_button.visible = True

            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        state = ST_MENU
                        state_counter = 0
                        next = True

        if state == ST_EXTRA:
            if next:
                next = False
                back.enable()
                back.visible = True
                play.disable()
                play.visible = False
                extra.disable()
                extra.visible = False
                button_quit.disable()
                button_quit.visible = False

                bootleg_button.visible = True
                if progression >= 10:
                    bootleg_button.enable()

            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        state = ST_MENU
                        state_counter = 0
                        next = True

        if state == ST_SUJET:
            if next:
                t = Thread(target=create_sujet)
                t.start()
                next = False
                back.disable()
                back.visible = False

                boing_button.visible = False
                boing_button.disable()
                ceraris_button.visible = False
                ceraris_button.disable()
                lambda_button.visible = False
                lambda_button.disable()
                censure_boy_button.visible = False
                censure_boy_button.disable()
                bobby_button.visible = False
                bobby_button.disable()
                sandra_button.visible = False
                sandra_button.disable()
                louiseria_button.visible = False
                louiseria_button.disable()
                dylan_button.visible = False
                dylan_button.disable()
                flambo_button.visible = False
                flambo_button.disable()
                drieux_button.visible = False
                drieux_button.disable()

                bootleg_button.visible = False
                bootleg_button.disable()

            if sujet != None:
                state = ST_SHOW_SUJET
                state_counter = 0.0
                next = True

        if state == ST_SHOW_SUJET:
            if next:
                next = False
                if ai == 10:
                    pygame.mixer.music.load(ressource_path("assets/musics/bootleg ai slop.wav"))
                    pygame.mixer.music.play()
            if state_counter >= 5:
                state = ST_OPINION
                state_counter = 0.0
                next = True

        if state == ST_OPINION:
            if next:
                next = False
                for_button.enable()
                for_button.visible = True
                against_button.enable()
                against_button.visible = True
            if opinion != None:
                state = ST_AI
                state_counter = 0
                next = True

        if state == ST_AI:
            if next:
                answer = None
                t = Thread(target=ai_turn)
                t.start()
                next = False
                for_button.disable()
                for_button.visible = False
                against_button.disable()
                against_button.visible = False
            if answer != None:
                state = ST_EMOTION
                state_counter = 0
                next = True

        if state == ST_EMOTION:
            if next:
                face = None
                t= Thread(target=get_emotion)
                t.start()
                next = False
            if face != None:
                next = True
                state = ST_SHOW_AI_RESPONSE
                state_counter = 0

        if state == ST_SHOW_AI_RESPONSE:
            if next:
                next = False
                text_i = 0
                text_spell = ""
                line_index = 0
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_SPACE, pygame.K_KP_ENTER]:
                        next = True
                        state = ST_RATE_AI
                        state_counter = 0
                if event.type == pygame.MOUSEWHEEL:
                    if event.y > 0:
                        if line_index > 0:
                            line_index -= 1
                    else:
                        line_index += 1

        if state == ST_RATE_AI:
            if next:
                hit = None
                t = Thread(target=rate, args=("ai",))
                t.start()
                next = False
            if hit != None:
                state = ST_SHOW_SCORE_AI
                state_counter = 0
                next = True

        if state == ST_SHOW_SCORE_AI:
            if next:
                next = False
            if state_counter >= 3:
                state = ST_INPUT
                state_counter = 0
                next = True
                verif_win()
                if win != None:
                    state = ST_STORY

        if state == ST_INPUT:
            if next:
                last_dialog_slime = None
                next = False
                text_spell = ""
                submit_button.visible = True
                submit_button.enable()
                line_index = 0
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_BACKSPACE:
                        if len(text_spell) >= 1:
                            text_spell = text_spell[:-1]
                    elif event.key == pygame.K_KP_ENTER:
                        submit()
                    else:
                        char = event.unicode
                        text_spell += char
                if event.type == pygame.MOUSEWHEEL:
                    if event.y > 0:
                        if line_index > 0:
                            line_index -= 1
                    else:
                        line_index += 1

            if last_dialog_slime != None:
                next = True
                state = ST_RATE_SLIME
                state_counter = 0

        if state == ST_RATE_SLIME:
            if next:
                hit = None
                t = Thread(target=rate,args=("slime",))
                t.start()
                next = False
                submit_button.visible = False
                submit_button.disable()
            if hit != None:
                state = ST_SHOW_SCORE_SLIME
                state_counter = 0
                next = True

        if state == ST_SHOW_SCORE_SLIME:
            if next:
                next = False
            if state_counter >= 3:
                state_counter = 0
                state = ST_AI
                next = True
                verif_win()
                if win != None:
                    state = ST_STORY

        if state == ST_STORY:
            if next:
                story = None
                t = Thread(target=write_story)
                t.start()
                next = False
                pygame.mixer.music.stop()
            if story != None:
                state = ST_SHOW_STORY
                state_counter = 0
                next = True

        if state == ST_SHOW_STORY:
            if next:
                next = False
                text_i = 0
                text_spell = ""
                line_index = 0
            for event in events:
                if event.type == pygame.KEYDOWN:
                    if event.key in [pygame.K_SPACE, pygame.K_KP_ENTER, pygame.K_ESCAPE]:
                        state = ST_END
                        state_counter = 0
                        next = True
                if event.type == pygame.MOUSEWHEEL:
                    if event.y > 0:
                        if line_index > 0:
                            line_index -= 1
                    else:
                        line_index += 1

        if state == ST_END:
            if next:
                next = False
                if ai == progression and win == "slime":
                    progression += 1

            else:
                for event in events:
                    if event.type == pygame.KEYDOWN:
                        if event.key in [pygame.K_SPACE, pygame.K_KP_ENTER, pygame.K_ESCAPE]:
                            state = ST_MENU
                            state_counter = 0
                            next = True

        for button in buttons:
            button.process(events)

        #------------------------------------DRAWING-----------------------------------------

        pygame.draw.rect(screen,(20, 20, 20), pygame.Rect(0,0,WIDTH,HEIGHT))

        if state == ST_MENU:
            screen.blit(background,background_offset)
            screen.blit(title, title_offset)

        if state == ST_CHOOSING:
            screen.blit(background, background_offset)
            screen.blit(charism_star, (1100, 50))
            draw_string(screen, font_normal, str(charism), 1185, 50)

        if state == ST_EXTRA:
            screen.blit(background, background_offset)
            screen.blit(charism_star, (1100, 50))
            draw_string(screen, font_normal, str(charism), 1185, 50)

        if state == ST_SUJET:
            draw_string(screen, font_big, "LOADING...", 650, 450)

        if state == ST_SHOW_SUJET:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))
            draw_string(screen, font_normal, sujet, 320, 300, cpl=45)

        if state == ST_OPINION:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))
            draw_string(screen, font_normal, sujet, 320, 300, cpl=45)

        if state == ST_AI:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))

        if state == ST_EMOTION:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))

        if state == ST_SHOW_AI_RESPONSE:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[face], (550, 450))
            screen.blit(slime_texture, (850, 450))
            if text_i < len(answer):
                char = answer[text_i]
                text_spell += char
                text_i += 1
            draw_string(screen, font_small, text_spell, 320, 0, cpl=65, scroll_allowed=True)

        if state == ST_RATE_AI:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))

        if state == ST_SHOW_SCORE_AI:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))
            pygame.draw.rect(screen, "black", pygame.Rect(590, 790, 420, 40))
            bar_slime_w = (score+100)*2
            bar_ai_w = 400 - bar_slime_w
            pygame.draw.rect(screen, color_ai, pygame.Rect(600, 800,bar_ai_w ,20))
            bar_slime_x = bar_ai_w + 600
            pygame.draw.rect(screen, color_slime, pygame.Rect(bar_slime_x, 800, bar_slime_w, 20))
            draw_string(screen, font_big, "-"+str(hit), 750, 700, "red")

        if state == ST_INPUT:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))
            if text_spell != "":
                draw_string(screen, font_small, text_spell, 320, 0, cpl=50, scroll_allowed = True)
            else:
                draw_string(screen, font_small, "Type here", 320, 0, cpl=50, color=(150, 150, 150))

        if state == ST_RATE_SLIME:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))

        if state == ST_SHOW_SCORE_SLIME:
            screen.blit(background, background_offset)
            screen.blit(foreground, foreground_offset)
            screen.blit(ai_texture[0], (550, 450))
            screen.blit(slime_texture, (850, 450))
            pygame.draw.rect(screen, "black", pygame.Rect(590, 790, 420, 40))
            bar_slime_w = (score + 100) * 2
            bar_ai_w = 400 - bar_slime_w
            pygame.draw.rect(screen, color_ai, pygame.Rect(600, 800, bar_ai_w, 20))
            bar_slime_x = bar_ai_w + 600
            pygame.draw.rect(screen, color_slime, pygame.Rect(bar_slime_x, 800, bar_slime_w, 20))
            draw_string(screen, font_big, "+" + str(hit), 750, 700, "green")

        if state == ST_STORY:
            pass

        if state == ST_SHOW_STORY:
            if text_i < len(story):
                char = story[text_i]
                text_spell += char
                text_i += 1
            draw_string(screen, font_small, text_spell, 320, 0, cpl=70, scroll_allowed=True)

        if state == ST_END:
            if win == "ai":
                i = 8
            else:
                i = 9
            screen.blit(ai_texture[i], (650, 300))
            screen.blit(charism_star, (650, 500))
            draw_string(screen, font_normal, str(charism), 750, 550)

        for button in buttons:
            if button.visible:
                if button.subtitle:
                    draw_string(screen, font_small, button.subtitle, button.rect.centerx, button.rect.top-30, centered=True)
                if button.enabled:
                    screen.blit(button.texture, button.rect.topleft)
                else:
                    screen.blit(grayscale(button.texture), button.rect.topleft)

        clock.tick(60)
        pygame.display.flip()

        delta = time.monotonic() - delta
        state_counter += delta

    save()
    pygame.quit()

if __name__ == "__main__":
    game()