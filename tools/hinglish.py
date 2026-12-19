"""Turn formal Roman-script Hindi into natural spoken Hinglish.

Applied at build time to every Hinglish ("hi") string of an article. Code spans (`...`)
and fenced blocks (```...```) are left untouched so code and ASCII diagrams keep
their alignment. Only whole words are replaced; the first letter's case is kept.
"""
import re

# longer phrases first; (pattern, replacement) on lowercase whole words
PAIRS = [
    # first-principles headers / stock phrases
    (r"diya / maanga", "given kya hai, kya chahiye"),
    (r"diya hai", "given hai"),
    (r"seedha idea", "simple approach"),
    (r"seedha", "simple"),
    (r"maayne rakhta", "matter karta"), (r"maayne rakhte", "matter karte"), (r"maayne nahi rakhta", "matter nahi karta"),
    # counting
    (r"ek-ek karke gino", "ek-ek karke count karo"),
    (r"gino", "count karo"), (r"ginna", "count karna"), (r"ginte", "count karte"), (r"ginta", "count karta"),
    (r"gine", "count kiye"), (r"ginti", "count"),
    # add / subtract
    (r"jodo", "add karo"), (r"jodna", "add karna"), (r"jodte", "add karte"), (r"jodta", "add karta"),
    (r"jod ke", "add karke"), (r"jodne", "add karne"), (r"judta", "add hota"), (r"judte", "add hote"),
    (r"ghatao", "subtract karo"), (r"ghatana", "subtract karna"), (r"ghatata", "subtract karta"),
    (r"ghatate", "subtract karte"), (r"ghatane", "subtract karne"), (r"ghatta", "kam hota"),
    # find / identify
    (r"dhoondo", "find karo"), (r"dhoondhna", "find karna"), (r"dhoondna", "find karna"),
    (r"dhoondhte", "find karte"), (r"dhoondhta", "find karta"), (r"dhoondne", "find karne"), (r"dhoondhne", "find karne"),
    (r"pehchaano", "identify karo"), (r"pehchaanne", "identify karne"), (r"pehchaanta", "identify karta"),
    # remove / break / cut
    (r"hatao", "remove karo"), (r"hata do", "remove kar do"), (r"hatana", "remove karna"),
    (r"hatane", "remove karne"), (r"hatta hai", "remove hota hai"), (r"hatta", "remove hota"), (r"hatte", "remove hote"),
    (r"kaato", "cut karo"), (r"kaatte", "cut karte"), (r"kaatna", "cut karna"),
    (r"todta", "break karta"), (r"todte", "break karte"), (r"toota", "break hua"), (r"toote", "break ho"),
    # equal / empty / reverse / start / last
    (r"barabar", "equal"),
    (r"khali", "empty"),
    (r"ulte", "reverse"), (r"ulta", "reverse"), (r"ulti", "reverse"),
    (r"shuruaat", "start"), (r"shuru", "start"),
    (r"aakhri", "last"),
    # move / grow / stop
    (r"badhao", "increase karo"), (r"badhata", "increase karta"), (r"badhte", "increase hote"),
    (r"badhta", "increase hota"), (r"badhti", "increase hoti"), (r"badhne", "increase hone"),
    (r"ruko", "stop karo"), (r"ruk jao", "stop karo"), (r"ruk jaata", "stop ho jaata"), (r"rukta", "stop hota"),
    (r"rukte", "stop hote"), (r"rukne", "stop hone"),
    (r"khiskao", "shift karo"), (r"khiskata", "shift karta"), (r"khiskate", "shift karte"), (r"khisakta", "shift hota"),
    # neighbours, edges, sides
    (r"padosiyon", "neighbours"), (r"padosi", "neighbour"),
    (r"kinaron", "borders"), (r"kinare", "borders"), (r"kinara", "border"),
    (r"chadhai", "uphill"), (r"utraai", "downhill"),
    # choose / handle / misc verbs
    (r"chuno", "choose karo"), (r"chunte", "choose karte"), (r"chunti", "choose karti"),
    (r"sambhalta", "handle karta"), (r"sambhalo", "handle karo"),
    (r"mehenga", "costly"), (r"sasta", "cheap"),
    (r"hissa", "part"), (r"hisse", "part"),
    (r"jaanch", "check"),
    # more stock words
    (r"din-ba-din", "day by day"), (r"din", "day"),
    (r"doori", "distance"), (r"dooriyan", "distances"),
    (r"gaayein", "cows"), (r"gaayon", "cows"), (r"gaay", "cow"),
    (r"khile", "bloomed"), (r"khila", "bloomed"), (r"khilega", "bloom hoga"),
    (r"baanto", "divide karo"), (r"baante", "divide kare"), (r"baantna", "divide karna"),
    (r"behtar", "better"), (r"lagbhag", "approx"), (r"lagataar", "consecutive"), (r"samet", "including"),
    (r"intezaar", "wait"), (r"gayab", "missing"), (r"jeetega", "win karega"), (r"jeette", "win karte"),
    (r"jodiyan", "pairs"), (r"jodi", "pair"), (r"virodhi", "opposite"),
    (r"bekaar", "useless"), (r"daalo", "put karo"), (r"bharo", "fill karo"),
    (r"badlo", "change karo"), (r"badalta", "change hota"), (r"badalte", "change hote"),
    (r"khule", "open"), (r"khula", "open"), (r"chalao", "run karo"),
    (r"padho", "read karo"), (r"padhta", "read karta"), (r"padhte", "read karte"), (r"padhne", "read karne"), (r"padhna", "read karna"),
    (r"aadha", "half"), (r"aadhi", "half"), (r"aadhe", "half"),
    (r"moti", "thick"), (r"akela", "alone"), (r"saaf", "clear"),
]
_RX = [(re.compile(r"\b(" + p + r")\b", re.IGNORECASE), r) for p, r in PAIRS]


def _fix(segment: str) -> str:
    for rx, rep in _RX:
        def sub(m, rep=rep):
            w = m.group(1)
            return rep[0].upper() + rep[1:] if w[0].isupper() else rep
        segment = rx.sub(sub, segment)
    return segment


def normalize(text: str) -> str:
    if not isinstance(text, str) or not text:
        return text
    out = []
    # split off fenced blocks, then code spans; only prose parts are changed
    for i, block in enumerate(re.split(r"(```.*?```)", text, flags=re.S)):
        if i % 2:
            out.append(block)
            continue
        parts = re.split(r"(`[^`]*`)", block)
        out.append("".join(p if j % 2 else _fix(p) for j, p in enumerate(parts)))
    return "".join(out)


def walk(x):
    """Normalize every 'hi' value inside a nested article structure (in place)."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k == "hi":
                if isinstance(v, str):
                    x[k] = normalize(v)
                elif isinstance(v, list):
                    x[k] = [normalize(s) if isinstance(s, str) else s for s in v]
            else:
                walk(v)
    elif isinstance(x, list):
        for v in x:
            walk(v)
    return x
