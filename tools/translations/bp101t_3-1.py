"""Lesson 3.1 translations (Hindi, Hinglish, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en31", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_3-1_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "सात readings, एक नाम",
        "md": "एक patient का blood pressure हफ़्ते भर हर सुबह check होता है। अब तक जो आप जानते हैं, उससे सात variables चाहिए होंगे: `bp1`, `bp2`, `bp3` वगैरह। अब सोचिए एक महीने की readings, या चालीस patients वाला ward।\n\nPython के पास बेहतर तरीका है: सारी readings, क्रम से, **एक नाम** के नीचे रखो। यह container है **list**। असली data का काम lists से शुरू होता है: इस unit में मिलने वाला हर dataset, stock register से clinical trial तक, lists से बना है।",
    },
    "learn": [
        "Square brackets से **list** बनाना, और **len()** से गिनना",
        "**Indexing** से position के हिसाब से एक item चुनना, **0** से शुरू करके, और आखिर से **-1** से",
        "किसी item को **बदलना**, क्योंकि lists **mutable** हैं",
        "**Slicing** से list का एक हिस्सा लेना, और list पर loop चलाना",
    ],
    "explanation": [
        {
            "heading": "List बनाना",
            "md": "**List** **square brackets** से लिखी जाती है, items commas से अलग:\n\n" + E.C_MAKE + "\n\nयह print करता है:\n\n" + E.O_MAKE + "\n\nList items को **उसी क्रम में** रखती है जिसमें आपने लिखा। `len()` items गिनता है, जैसे Lesson 1.6 में उसने string के letters गिने थे। List में numbers, strings, या दोनों हो सकते हैं, और `[]` खाली list है।",
            "callout": {"title": "List", "md": "Items का क्रम वाला collection, square brackets में, commas से अलग। एक variable सबको रखता है।"},
        },
        {
            "heading": "Indexing: एक item चुनना",
            "md": "हर item का एक position number होता है जिसे **index** कहते हैं। Python गिनती **0** से शुरू करता है, इसलिए पहला item index 0 पर है:\n\n" + E.C_INDEX + "\n\nयह print करता है:\n\n" + E.O_INDEX + "\n\n**Negative indexes** आखिर से गिनते हैं: `-1` आखिरी item है, `-2` उससे पहले वाला। यह तब काम आता है जब आपको latest reading चाहिए और पता नहीं list कितनी लंबी है।",
            "callout": {"title": "पहला item [0] है, [1] नहीं", "md": "4 items वाली list के indexes 0, 1, 2 और 3 हैं। Index 4 माँगने पर IndexError: list index out of range आता है।"},
        },
        {
            "heading": "Item बदलना",
            "md": "String से अलग, list बनने के बाद बदली जा सकती है। किसी item को बदलने के लिए `=` के बाईं ओर index लगाइए:\n\n" + E.C_CHANGE + "\n\nयह print करता है:\n\n" + E.O_CHANGE + "\n\nदूसरा shelf खाली था (0); restock के बाद उसमें 60 हैं। क्योंकि lists बदली जा सकती हैं, इसलिए उन्हें **mutable** कहते हैं।",
        },
        {
            "heading": "Slicing: list का एक हिस्सा लेना",
            "md": "**Slice** `list[start:stop]` index `start` से index `stop` तक की नई list देता है, पर `stop` **शामिल नहीं** होता:\n\n" + E.C_SLICE + "\n\nयह print करता है:\n\n" + E.O_SLICE + "\n\n- `bp[1:4]` indexes 1, 2 और 3 लेता है।\n- पहले item से शुरू करना हो तो `start` छोड़ दीजिए: `bp[:3]`।\n- आखिर तक जाना हो तो `stop` छोड़ दीजिए: `bp[3:]`।\n- `bp[-2:]` आखिरी दो readings देता है।\n- तीसरा number **step** है: `bp[::2]` हर दूसरी reading लेता है।\n\nSlicing original list को कभी नहीं बदलता; वह नई list बनाता है।",
            "callout": {"title": "Slice में items गिनिए", "md": "stop घटा start: bp[1:4] में 4 - 1 = 3 items हैं। Slices strings पर भी बिल्कुल ऐसे ही काम करते हैं।"},
        },
        {
            "heading": "List के हर item से गुज़रना",
            "md": "`for` loop (Lesson 2.3) list के हर item पर क्रम से जाता है, और `in` check करता है कि कोई value list में है या नहीं:\n\n" + E.C_LOOP + "\n\nयह print करता है:\n\n" + E.O_LOOP + "\n\n`\"Aspirin\" in medicines` `False` है क्योंकि इस prescription में Aspirin नहीं है। अगले lessons में आप data रखने के दो और तरीके सीखेंगे, फिर items जोड़ेंगे, हटाएँगे और sort करेंगे।",
        },
    ],
    "walkthrough": {
        "intro": "यह program पाँच दिन की fasting blood sugar readings एक list में रखता है, फिर position से readings निकालता है।",
        "keyTerms": [
            {"meaning": "पाँच readings की list बनाओ, क्रम से।"},
            {"meaning": "Index 0 वाला item: पहली reading।"},
            {"meaning": "आखिरी item, आखिर से गिनकर।"},
            {"meaning": "एक slice: indexes 1, 2 और 3 (stop शामिल नहीं)।"},
        ],
    },
    "errors": {
        "intro": "ये दो errors ऐसा index use करने से आती हैं जो काम नहीं करता।",
        "examples": [
            {"title": "ऐसा index माँगना जो है ही नहीं", "md": "List में 3 items हैं, इसलिए उसके indexes 0, 1 और 2 हैं। Index 3 नहीं है। आखिरी item के लिए `medicines[2]` लिखिए, या उससे बेहतर, `medicines[-1]`।"},
            {"title": "Index में decimal number use करना", "md": "`/` हमेशा float देता है, इसलिए `middle` 1.5 है, और item 1.5 जैसा कुछ नहीं होता। पूरा number पाने के लिए floor division use कीजिए: `middle = len(doses) // 2`।"},
        ],
    },
    "mistakes": [
        {"mistake": "पहले item के लिए `medicines[1]` लिखना", "see": "कोई error नहीं, पर दूसरा item मिलता है", "fix": "Indexes 0 से शुरू होते हैं: पहला item `medicines[0]` है।"},
        {"mistake": "उम्मीद करना कि `bp[1:3]` में index 3 शामिल होगा", "see": "कोई error नहीं, पर slice में उम्मीद से एक item कम है", "fix": "Stop index शामिल नहीं होता: `bp[1:4]` indexes 1, 2 और 3 देता है।"},
        {"mistake": "गोल brackets use करना: `medicines(0)`", "see": "TypeError: 'list' object is not callable", "fix": "Index square brackets में जाता है: `medicines[0]`।"},
        {"mistake": "Text item के quotes भूल जाना: `[\"Paracetamol\", Ibuprofen]`", "see": "NameError: name 'Ibuprofen' is not defined", "fix": "हर text item को quotes चाहिए: `[\"Paracetamol\", \"Ibuprofen\"]`।"},
    ],
    "tasks": [
        {"title": "List बनाइए", "md": "**drugs** नाम की list बनाइए जिसमें `\"Aspirin\"`, `\"Atorvastatin\"` और `\"Amlodipine\"` इसी क्रम में हों। List print कीजिए, फिर उसकी length। Output बिल्कुल यह होना चाहिए:",
         "hints": ["drugs = [\"Aspirin\", \"Atorvastatin\", \"Amlodipine\"]", "print(drugs) list दिखाता है; print(len(drugs)) बताता है उसमें कितने items हैं।"]},
        {"title": "पहली और आखिरी reading", "md": "एक patient का temperature पाँच बार लिया गया। **Indexing** से **पहली** reading और फिर **आखिरी** reading print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["पहला item index 0 पर है।", "आखिरी item index -1 पर है: print(temps[-1])"]},
        {"title": "हफ़्ते के बीच का slice", "md": "ये 7 दिन की pulse readings हैं। **दिन 3, 4 और 5** (indexes 2, 3 और 4) की readings **एक slice** से print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["Slice pulse[start:stop] है, और stop शामिल नहीं होता।", "print(pulse[2:5])"]},
        {"title": "Bug ढूँढिए", "md": "Amoxicillin, यानी **दूसरा** item, 200 strips तक restock हुआ। पर यह program तीसरा item बदल देता है। इसे ठीक कीजिए ताकि output बिल्कुल यह हो:",
         "hints": ["दूसरे item का index क्या है?", "Indexes 0 से शुरू होते हैं, इसलिए दूसरा item stock[1] है।"],
         "solutionNote": "Indexes 0 से शुरू होते हैं, इसलिए दूसरा item index 1 पर है। stock[2] तीसरा item था, 300।"},
    ],
    "quiz": [
        {"q": "meds = [\"Aspirin\", \"Insulin\", \"Digoxin\"]\nprint(meds[1])\n\nयह क्या print करता है?", "why": "Indexes 0 से शुरू होते हैं, इसलिए meds[1] दूसरा item है, Insulin।"},
        {"q": "List के पहले item का index क्या है?", "why": "Python list positions हमेशा 0 से गिनता है।"},
        {"q": "x = [10, 20, 30, 40, 50]\nprint(x[1:3])\n\nयह क्या print करता है?", "why": "Slice indexes 1 और 2 लेता है; stop index 3 शामिल नहीं।"},
        {"q": "readings[-1] क्या देता है?", "why": "Negative indexes आखिर से गिनते हैं; -1 आखिरी item है।"},
        {"q": "एक list में 4 items हैं। print(items[4]) से क्या होता है?", "why": "Indexes 0 से 3 हैं, इसलिए index 4 है ही नहीं।"},
        {"q": "Lists के बारे में कौन-सी बात सही है?", "why": "Lists mutable हैं: items बदल, जोड़ और हटा सकते हैं।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 3.1 · Lists",
        "children": [
            {"label": "बनाना", "children": [{"label": "[a, b, c]"}, {"label": "len() गिनता है"}, {"label": "[] खाली है"}]},
            {"label": "Index", "children": [{"label": "0 से शुरू"}, {"label": "-1 आखिरी"}, {"label": "list[i]"}]},
            {"label": "बदलना", "children": [{"label": "list[i] = new"}, {"label": "Mutable"}, {"label": "Strings नहीं"}]},
            {"label": "Slice", "children": [{"label": "[start:stop]"}, {"label": "Stop शामिल नहीं"}, {"label": "[::2] step"}]},
            {"label": "गुज़रना", "children": [{"label": "for item in list"}, {"label": "x in list"}, {"label": "क्रम बना रहता है"}]},
            {"label": "Errors", "children": [{"label": "IndexError: out of range"}, {"label": "TypeError: float index"}]},
        ],
    },
    "summary": [
        "**List** कई items को, क्रम से, एक variable में रखती है: `drugs = [\"Aspirin\", \"Insulin\"]`। `len()` उन्हें गिनता है।",
        "**Indexing** एक item चुनता है: पहला `[0]` है, आखिरी `[-1]`। न होने वाला index **IndexError** देता है।",
        "Lists **mutable** हैं: `stock[1] = 60` एक item बदल देता है।",
        "**Slice** `list[start:stop]` नई list बनाता है, `stop` तक पर उसे शामिल किए बिना; `[::2]` हर दूसरा item लेता है।",
        "`for item in list:` हर item पर जाता है, और `x in list` check करता है कि value मौजूद है या नहीं।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ಏಳು readings, ಒಂದೇ ಹೆಸರು",
        "md": "ಒಬ್ಬ patient ನ blood pressure ಒಂದು ವಾರ ಪ್ರತಿ ಬೆಳಿಗ್ಗೆ check ಆಗುತ್ತೆ. ಇಲ್ಲಿವರೆಗೆ ಕಲಿತಿರೋದರಿಂದ ಏಳು variables ಬೇಕು: `bp1`, `bp2`, `bp3` ಹೀಗೆ. ಈಗ ಒಂದು ತಿಂಗಳ readings, ಅಥವಾ ನಲವತ್ತು patients ಇರುವ ward ಯೋಚಿಸಿ.\n\nPython ನಲ್ಲಿ ಇದಕ್ಕಿಂತ ಒಳ್ಳೆಯ ದಾರಿ ಇದೆ: ಎಲ್ಲಾ readings ಅನ್ನು, ಕ್ರಮವಾಗಿ, **ಒಂದೇ ಹೆಸರಿನ** ಕೆಳಗೆ ಇಡಿ. ಆ container **list**. ನಿಜವಾದ data ಕೆಲಸ lists ಇಂದ ಶುರು: ಈ unit ನಲ್ಲಿ ಸಿಗುವ ಪ್ರತಿ dataset, stock register ಇಂದ clinical trial ವರೆಗೆ, lists ಇಂದಲೇ ಮಾಡಿದ್ದು.",
    },
    "learn": [
        "Square brackets ಇಂದ **list** ಮಾಡುವುದು, **len()** ಇಂದ ಎಣಿಸುವುದು",
        "**Indexing** ಇಂದ position ಪ್ರಕಾರ ಒಂದು item ಆರಿಸುವುದು, **0** ಇಂದ ಶುರು ಮಾಡಿ, ಕೊನೆಯಿಂದ **-1** ಇಂದ",
        "ಒಂದು item ಅನ್ನು **ಬದಲಾಯಿಸುವುದು**, ಯಾಕಂದ್ರೆ lists **mutable**",
        "**Slicing** ಇಂದ list ನ ಒಂದು ಭಾಗ ತೆಗೆಯುವುದು, ಮತ್ತು list ಮೇಲೆ loop ಓಡಿಸುವುದು",
    ],
    "explanation": [
        {
            "heading": "List ಮಾಡುವುದು",
            "md": "**List** ಅನ್ನು **square brackets** ಇಂದ ಬರೆಯುತ್ತಾರೆ, items commas ಇಂದ ಬೇರೆ:\n\n" + E.C_MAKE + "\n\nಇದು print ಮಾಡುತ್ತೆ:\n\n" + E.O_MAKE + "\n\nList items ಅನ್ನು **ನೀವು ಬರೆದ ಕ್ರಮದಲ್ಲೇ** ಇಡುತ್ತೆ. `len()` items ಎಣಿಸುತ್ತೆ, Lesson 1.6 ನಲ್ಲಿ string ನ letters ಎಣಿಸಿದ ಹಾಗೆ. List ನಲ್ಲಿ numbers, strings, ಅಥವಾ ಎರಡೂ ಇರಬಹುದು, ಮತ್ತು `[]` ಖಾಲಿ list.",
            "callout": {"title": "List", "md": "Items ನ ಕ್ರಮದ collection, square brackets ಒಳಗೆ, commas ಇಂದ ಬೇರೆ. ಒಂದೇ variable ಎಲ್ಲವನ್ನೂ ಇಡುತ್ತೆ."},
        },
        {
            "heading": "Indexing: ಒಂದು item ಆರಿಸುವುದು",
            "md": "ಪ್ರತಿ item ಗೆ ಒಂದು position number ಇರುತ್ತೆ, ಅದನ್ನು **index** ಅಂತಾರೆ. Python ಎಣಿಕೆ **0** ಇಂದ ಶುರು ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ ಮೊದಲ item index 0 ನಲ್ಲಿ ಇರುತ್ತೆ:\n\n" + E.C_INDEX + "\n\nಇದು print ಮಾಡುತ್ತೆ:\n\n" + E.O_INDEX + "\n\n**Negative indexes** ಕೊನೆಯಿಂದ ಎಣಿಸುತ್ತವೆ: `-1` ಕೊನೆಯ item, `-2` ಅದರ ಹಿಂದಿನದು. Latest reading ಬೇಕು ಆದರೆ list ಎಷ್ಟು ಉದ್ದ ಅಂತ ಗೊತ್ತಿಲ್ಲದಿದ್ದಾಗ ಇದು ಉಪಯೋಗ.",
            "callout": {"title": "ಮೊದಲ item [0], [1] ಅಲ್ಲ", "md": "4 items ಇರುವ list ನ indexes 0, 1, 2 ಮತ್ತು 3. Index 4 ಕೇಳಿದರೆ IndexError: list index out of range ಬರುತ್ತೆ."},
        },
        {
            "heading": "Item ಬದಲಾಯಿಸುವುದು",
            "md": "String ಹಾಗಲ್ಲ, list ಮಾಡಿದ ಮೇಲೂ ಬದಲಾಯಿಸಬಹುದು. ಒಂದು item ಬದಲಾಯಿಸಲು `=` ನ ಎಡಕ್ಕೆ index ಹಾಕಿ:\n\n" + E.C_CHANGE + "\n\nಇದು print ಮಾಡುತ್ತೆ:\n\n" + E.O_CHANGE + "\n\nಎರಡನೇ shelf ಖಾಲಿ ಇತ್ತು (0); restock ಆದ ಮೇಲೆ ಅದರಲ್ಲಿ 60. Lists ಬದಲಾಯಿಸಬಹುದಾದ್ದರಿಂದ, ಅವನ್ನು **mutable** ಅಂತಾರೆ.",
        },
        {
            "heading": "Slicing: list ನ ಒಂದು ಭಾಗ ತೆಗೆಯುವುದು",
            "md": "**Slice** `list[start:stop]` index `start` ಇಂದ index `stop` ವರೆಗಿನ ಹೊಸ list ಕೊಡುತ್ತೆ, ಆದರೆ `stop` **ಸೇರಲ್ಲ**:\n\n" + E.C_SLICE + "\n\nಇದು print ಮಾಡುತ್ತೆ:\n\n" + E.O_SLICE + "\n\n- `bp[1:4]` indexes 1, 2 ಮತ್ತು 3 ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ.\n- ಮೊದಲ item ಇಂದ ಶುರು ಮಾಡಬೇಕಾದರೆ `start` ಬಿಡಿ: `bp[:3]`.\n- ಕೊನೆಯವರೆಗೆ ಹೋಗಬೇಕಾದರೆ `stop` ಬಿಡಿ: `bp[3:]`.\n- `bp[-2:]` ಕೊನೆಯ ಎರಡು readings ಕೊಡುತ್ತೆ.\n- ಮೂರನೇ number **step**: `bp[::2]` ಪ್ರತಿ ಎರಡನೇ reading ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ.\n\nSlicing original list ಅನ್ನು ಯಾವತ್ತೂ ಬದಲಾಯಿಸಲ್ಲ; ಅದು ಹೊಸ list ಮಾಡುತ್ತೆ.",
            "callout": {"title": "Slice ನಲ್ಲಿ items ಎಣಿಸಿ", "md": "stop ಕಳೆ start: bp[1:4] ನಲ್ಲಿ 4 - 1 = 3 items. Slices strings ಮೇಲೂ ಇದೇ ತರಹ ಕೆಲಸ ಮಾಡುತ್ತವೆ."},
        },
        {
            "heading": "List ನ ಪ್ರತಿ item ಮೂಲಕ ಹೋಗುವುದು",
            "md": "`for` loop (Lesson 2.3) list ನ ಪ್ರತಿ item ಗೆ ಕ್ರಮವಾಗಿ ಹೋಗುತ್ತೆ, ಮತ್ತು `in` ಒಂದು value list ನಲ್ಲಿ ಇದೆಯಾ ಅಂತ check ಮಾಡುತ್ತೆ:\n\n" + E.C_LOOP + "\n\nಇದು print ಮಾಡುತ್ತೆ:\n\n" + E.O_LOOP + "\n\n`\"Aspirin\" in medicines` `False`, ಯಾಕಂದ್ರೆ ಈ prescription ನಲ್ಲಿ Aspirin ಇಲ್ಲ. ಮುಂದಿನ lessons ನಲ್ಲಿ data ಇಡುವ ಇನ್ನೂ ಎರಡು ದಾರಿಗಳನ್ನು ಕಲಿಯುತ್ತೀರಿ, ನಂತರ items ಸೇರಿಸುತ್ತೀರಿ, ತೆಗೆಯುತ್ತೀರಿ, sort ಮಾಡುತ್ತೀರಿ.",
        },
    ],
    "walkthrough": {
        "intro": "ಈ program ಐದು ದಿನದ fasting blood sugar readings ಅನ್ನು ಒಂದು list ನಲ್ಲಿ ಇಡುತ್ತೆ, ನಂತರ position ಪ್ರಕಾರ readings ತೆಗೆಯುತ್ತೆ.",
        "keyTerms": [
            {"meaning": "ಐದು readings ನ list ಮಾಡು, ಕ್ರಮವಾಗಿ."},
            {"meaning": "Index 0 ನ item: ಮೊದಲ reading."},
            {"meaning": "ಕೊನೆಯ item, ಕೊನೆಯಿಂದ ಎಣಿಸಿ."},
            {"meaning": "ಒಂದು slice: indexes 1, 2 ಮತ್ತು 3 (stop ಸೇರಲ್ಲ)."},
        ],
    },
    "errors": {
        "intro": "ಈ ಎರಡು errors ಕೆಲಸ ಮಾಡದ index ಬಳಸಿದಾಗ ಬರುತ್ತವೆ.",
        "examples": [
            {"title": "ಇಲ್ಲದ index ಕೇಳುವುದು", "md": "List ನಲ್ಲಿ 3 items ಇವೆ, ಹಾಗಾಗಿ indexes 0, 1 ಮತ್ತು 2. Index 3 ಇಲ್ಲ. ಕೊನೆಯ item ಗೆ `medicines[2]` ಬರೆಯಿರಿ, ಅಥವಾ ಇನ್ನೂ ಚೆನ್ನಾಗಿ, `medicines[-1]`."},
            {"title": "Index ಆಗಿ decimal number ಬಳಸುವುದು", "md": "`/` ಯಾವಾಗಲೂ float ಕೊಡುತ್ತೆ, ಹಾಗಾಗಿ `middle` 1.5, ಮತ್ತು item 1.5 ಅಂತ ಏನೂ ಇಲ್ಲ. ಪೂರ್ಣ number ಗೆ floor division ಬಳಸಿ: `middle = len(doses) // 2`."},
        ],
    },
    "mistakes": [
        {"mistake": "ಮೊದಲ item ಗೆ `medicines[1]` ಬರೆಯುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಎರಡನೇ item ಸಿಗುತ್ತೆ", "fix": "Indexes 0 ಇಂದ ಶುರು: ಮೊದಲ item `medicines[0]`."},
        {"mistake": "`bp[1:3]` ನಲ್ಲಿ index 3 ಸೇರುತ್ತೆ ಅಂದುಕೊಳ್ಳುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ slice ನಲ್ಲಿ ಅಂದುಕೊಂಡಿದ್ದಕ್ಕಿಂತ ಒಂದು item ಕಡಿಮೆ", "fix": "Stop index ಸೇರಲ್ಲ: `bp[1:4]` indexes 1, 2 ಮತ್ತು 3 ಕೊಡುತ್ತೆ."},
        {"mistake": "ದುಂಡು brackets ಬಳಸುವುದು: `medicines(0)`", "see": "TypeError: 'list' object is not callable", "fix": "Index square brackets ಒಳಗೆ ಹೋಗುತ್ತೆ: `medicines[0]`."},
        {"mistake": "Text item ನ quotes ಮರೆಯುವುದು: `[\"Paracetamol\", Ibuprofen]`", "see": "NameError: name 'Ibuprofen' is not defined", "fix": "ಪ್ರತಿ text item ಗೆ quotes ಬೇಕು: `[\"Paracetamol\", \"Ibuprofen\"]`."},
    ],
    "tasks": [
        {"title": "List ಮಾಡಿ", "md": "`\"Aspirin\"`, `\"Atorvastatin\"` ಮತ್ತು `\"Amlodipine\"` ಇದೇ ಕ್ರಮದಲ್ಲಿ ಇರುವ **drugs** ಎಂಬ list ಮಾಡಿ. List print ಮಾಡಿ, ನಂತರ ಅದರ length. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["drugs = [\"Aspirin\", \"Atorvastatin\", \"Amlodipine\"]", "print(drugs) list ತೋರಿಸುತ್ತೆ; print(len(drugs)) ಎಷ್ಟು items ಅಂತ ಹೇಳುತ್ತೆ."]},
        {"title": "ಮೊದಲ ಮತ್ತು ಕೊನೆಯ reading", "md": "ಒಬ್ಬ patient ನ temperature ಐದು ಸಲ ತೆಗೆದಿದ್ದಾರೆ. **Indexing** ಇಂದ **ಮೊದಲ** reading, ನಂತರ **ಕೊನೆಯ** reading print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["ಮೊದಲ item index 0 ನಲ್ಲಿ.", "ಕೊನೆಯ item index -1 ನಲ್ಲಿ: print(temps[-1])"]},
        {"title": "ವಾರದ ಮಧ್ಯದ slice", "md": "ಇವು 7 ದಿನದ pulse readings. **ದಿನ 3, 4 ಮತ್ತು 5** (indexes 2, 3 ಮತ್ತು 4) ರ readings ಅನ್ನು **ಒಂದೇ slice** ಇಂದ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["Slice ಅಂದ್ರೆ pulse[start:stop], ಮತ್ತು stop ಸೇರಲ್ಲ.", "print(pulse[2:5])"]},
        {"title": "Bug ಹುಡುಕಿ", "md": "Amoxicillin, ಅಂದ್ರೆ **ಎರಡನೇ** item, 200 strips ಗೆ restock ಆಯಿತು. ಆದರೆ ಈ program ಮೂರನೇ item ಬದಲಾಯಿಸುತ್ತೆ. Output ನಿಖರವಾಗಿ ಹೀಗಿರುವಂತೆ ಸರಿ ಮಾಡಿ:",
         "hints": ["ಎರಡನೇ item ನ index ಯಾವುದು?", "Indexes 0 ಇಂದ ಶುರು, ಹಾಗಾಗಿ ಎರಡನೇ item stock[1]."],
         "solutionNote": "Indexes 0 ಇಂದ ಶುರು, ಹಾಗಾಗಿ ಎರಡನೇ item index 1 ನಲ್ಲಿ. stock[2] ಮೂರನೇ item ಆಗಿತ್ತು, 300."},
    ],
    "quiz": [
        {"q": "meds = [\"Aspirin\", \"Insulin\", \"Digoxin\"]\nprint(meds[1])\n\nಇದು ಏನು print ಮಾಡುತ್ತೆ?", "why": "Indexes 0 ಇಂದ ಶುರು, ಹಾಗಾಗಿ meds[1] ಎರಡನೇ item, Insulin."},
        {"q": "List ನ ಮೊದಲ item ನ index ಯಾವುದು?", "why": "Python list positions ಅನ್ನು ಯಾವಾಗಲೂ 0 ಇಂದ ಎಣಿಸುತ್ತೆ."},
        {"q": "x = [10, 20, 30, 40, 50]\nprint(x[1:3])\n\nಇದು ಏನು print ಮಾಡುತ್ತೆ?", "why": "Slice indexes 1 ಮತ್ತು 2 ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ; stop index 3 ಸೇರಲ್ಲ."},
        {"q": "readings[-1] ಏನು ಕೊಡುತ್ತೆ?", "why": "Negative indexes ಕೊನೆಯಿಂದ ಎಣಿಸುತ್ತವೆ; -1 ಕೊನೆಯ item."},
        {"q": "ಒಂದು list ನಲ್ಲಿ 4 items ಇವೆ. print(items[4]) ಇಂದ ಏನಾಗುತ್ತೆ?", "why": "Indexes 0 ಇಂದ 3, ಹಾಗಾಗಿ index 4 ಇಲ್ಲವೇ ಇಲ್ಲ."},
        {"q": "Lists ಬಗ್ಗೆ ಯಾವ ಮಾತು ಸರಿ?", "why": "Lists mutable: items ಬದಲಾಯಿಸಬಹುದು, ಸೇರಿಸಬಹುದು, ತೆಗೆಯಬಹುದು."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ನ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 3.1 · Lists",
        "children": [
            {"label": "ಮಾಡುವುದು", "children": [{"label": "[a, b, c]"}, {"label": "len() ಎಣಿಸುತ್ತೆ"}, {"label": "[] ಖಾಲಿ"}]},
            {"label": "Index", "children": [{"label": "0 ಇಂದ ಶುರು"}, {"label": "-1 ಕೊನೆಯದು"}, {"label": "list[i]"}]},
            {"label": "ಬದಲಾವಣೆ", "children": [{"label": "list[i] = new"}, {"label": "Mutable"}, {"label": "Strings ಅಲ್ಲ"}]},
            {"label": "Slice", "children": [{"label": "[start:stop]"}, {"label": "Stop ಸೇರಲ್ಲ"}, {"label": "[::2] step"}]},
            {"label": "ಮೂಲಕ ಹೋಗುವುದು", "children": [{"label": "for item in list"}, {"label": "x in list"}, {"label": "ಕ್ರಮ ಉಳಿಯುತ್ತೆ"}]},
            {"label": "Errors", "children": [{"label": "IndexError: out of range"}, {"label": "TypeError: float index"}]},
        ],
    },
    "summary": [
        "**List** ಹಲವು items ಅನ್ನು, ಕ್ರಮವಾಗಿ, ಒಂದೇ variable ನಲ್ಲಿ ಇಡುತ್ತೆ: `drugs = [\"Aspirin\", \"Insulin\"]`. `len()` ಅವನ್ನು ಎಣಿಸುತ್ತೆ.",
        "**Indexing** ಒಂದು item ಆರಿಸುತ್ತೆ: ಮೊದಲದು `[0]`, ಕೊನೆಯದು `[-1]`. ಇಲ್ಲದ index **IndexError** ಕೊಡುತ್ತೆ.",
        "Lists **mutable**: `stock[1] = 60` ಒಂದು item ಬದಲಾಯಿಸುತ್ತೆ.",
        "**Slice** `list[start:stop]` ಹೊಸ list ಮಾಡುತ್ತೆ, `stop` ವರೆಗೆ ಆದರೆ ಅದನ್ನು ಸೇರಿಸದೆ; `[::2]` ಪ್ರತಿ ಎರಡನೇ item.",
        "`for item in list:` ಪ್ರತಿ item ಗೆ ಹೋಗುತ್ತೆ, ಮತ್ತು `x in list` value ಇದೆಯಾ ಅಂತ check ಮಾಡುತ್ತೆ.",
    ],
}

NARR = {
    "hi": [
        "यह program पाँच दिन की blood sugar readings एक list में रखता है, फिर उनकी position से readings निकालता है।",
        "Comment बताता है ये numbers क्या हैं: fasting blood sugar, milligrams per decilitre में।",
        "Square brackets list बनाते हैं। sugar में अब पाँच numbers हैं, उसी क्रम में जिसमें लिखे गए।",
        "sugar of zero पहली reading है। Python positions zero से गिनता है, इसलिए यह एक सौ दस है।",
        "Minus one आखिर से गिनता है, इसलिए sugar of minus one आखिरी reading है: एक सौ पाँच।",
        "Slice one to four, position एक से शुरू होकर position चार से ठीक पहले रुकता है। इससे तीन readings मिलती हैं।",
        "len list के items गिनता है: पाँच readings।",
    ],
    "kn": [
        "ಈ program ಐದು ದಿನದ blood sugar readings ಅನ್ನು ಒಂದು list ನಲ್ಲಿ ಇಡುತ್ತೆ, ನಂತರ ಅವುಗಳ position ಪ್ರಕಾರ readings ತೆಗೆಯುತ್ತೆ.",
        "Comment ಈ numbers ಏನು ಅಂತ ಹೇಳುತ್ತೆ: fasting blood sugar, milligrams per decilitre ನಲ್ಲಿ.",
        "Square brackets list ಮಾಡುತ್ತವೆ. sugar ನಲ್ಲಿ ಈಗ ಐದು numbers, ಬರೆದ ಕ್ರಮದಲ್ಲೇ.",
        "sugar of zero ಮೊದಲ reading. Python positions ಅನ್ನು zero ಇಂದ ಎಣಿಸುತ್ತೆ, ಹಾಗಾಗಿ ಇದು ನೂರ ಹತ್ತು.",
        "Minus one ಕೊನೆಯಿಂದ ಎಣಿಸುತ್ತೆ, ಹಾಗಾಗಿ sugar of minus one ಕೊನೆಯ reading: ನೂರ ಐದು.",
        "Slice one to four, position ಒಂದರಿಂದ ಶುರುವಾಗಿ position ನಾಲ್ಕಕ್ಕೆ ಸ್ವಲ್ಪ ಮುಂಚೆ ನಿಲ್ಲುತ್ತೆ. ಇದರಿಂದ ಮೂರು readings ಸಿಗುತ್ತವೆ.",
        "len list ನ items ಎಣಿಸುತ್ತೆ: ಐದು readings.",
    ],
}

ANIM = {
    "hi": [
        "List sugar में पाँच readings हैं। हर reading अपनी numbered जगह पर है, और numbering zero से शुरू होती है।",
        "sugar of zero पहली जगह है: एक सौ दस।",
        "Minus one आखिर से गिनता है, इसलिए sugar of minus one आखिरी जगह है: एक सौ पाँच।",
        "Slice one to four जगह एक, दो और तीन लेता है। यह जगह चार से पहले रुक जाता है।",
    ],
    "kn": [
        "List sugar ನಲ್ಲಿ ಐದು readings ಇವೆ. ಪ್ರತಿ reading ತನ್ನದೇ numbered ಜಾಗದಲ್ಲಿ ಇದೆ, numbering zero ಇಂದ ಶುರು.",
        "sugar of zero ಮೊದಲ ಜಾಗ: ನೂರ ಹತ್ತು.",
        "Minus one ಕೊನೆಯಿಂದ ಎಣಿಸುತ್ತೆ, ಹಾಗಾಗಿ sugar of minus one ಕೊನೆಯ ಜಾಗ: ನೂರ ಐದು.",
        "Slice one to four ಜಾಗ ಒಂದು, ಎರಡು ಮತ್ತು ಮೂರು ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ. ಜಾಗ ನಾಲ್ಕರ ಮುಂಚೆ ನಿಲ್ಲುತ್ತೆ.",
    ],
}

if __name__ == "__main__":
    build("3-1", "anim-index", T, NARR, ANIM)
