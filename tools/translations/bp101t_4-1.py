"""Lesson 4.1 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en41", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_4-1_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "वह register जो अपनी medicines को पहचानता है",
        "md": "Pharmacy के stock register में हर medicine की एक row होती है, और stock, price और expiry के columns। Unit III में आप इसे Python में रख सकते थे: हर column के लिए एक list, या rows के लिए list of dictionaries। काम चलता था, पर हर सवाल के लिए अलग loop लिखना पड़ता था।\n\nयह unit container बदल देती है। **pandas** पूरे register को **एक object** की तरह रखता है, जहाँ हर value जानती है कि वह किस medicine की है। Total stock एक line। Out of stock medicines एक line। Loops गायब नहीं होते; pandas ने उन्हें आपके लिए पहले से लिख दिया है।\n\nशुरुआत दो शब्दों से होती है जो आप पूरे career में use करेंगे: **Series** और **DataFrame**।",
    },
    "learn": [
        "**Series** क्या है: values का एक column जिसमें हर value के साथ एक **label** होता है",
        "**Index** से position की जगह नाम से कैसे पूछें, जैसे `stock[\"Metformin\"]`",
        "**DataFrame** क्या है: एक index share करने वाले कई columns, यानी एक **table**",
        "Table को कैसे देखें: उसका **shape**, उसके **columns**, और अकेला एक column",
    ],
    "explanation": [
        {
            "heading": "Series: एक column, हर value के लिए एक label",
            "md": "List values को **क्रम में** रखती है, और आप उन तक position से पहुँचते हैं: `stock[0]`, `stock[1]`। List में कहीं नहीं लिखा कि हर number किस चीज़ को गिनता है।\n\npandas की **Series** वही values रखती है, और हर value के साथ एक **label** लगाती है।\n\n" + E.C_SERIES + "\n" + E.O_SERIES + "\n\nदो बातें देखिए। पहली, labels बाईं तरफ़ print होते हैं: medicines के नाम। दूसरी, आखिरी line `dtype: int64` में pandas बता रहा है कि column में किस तरह की value है: पूर्ण संख्याएँ। एक column का **एक** ही type होता है, बिल्कुल असली register के column की तरह।",
            "callout": {"title": "Series", "md": "**Series** data का एक column है जिसमें हर value का एक label होता है। सारे labels मिलकर **index** कहलाते हैं। Pharmacy के stock register का एक column सोचिए: बाईं तरफ़ medicine का नाम, दाईं तरफ़ उसकी संख्या।"},
        },
        {
            "heading": "Index: position से नहीं, नाम से पूछिए",
            "md": "Labels सजावट नहीं हैं। इन्हीं से आप value तक पहुँचते हैं।\n\n" + E.C_INDEX + "\n" + E.O_INDEX + "\n\n`stock[\"Metformin\"]` का जवाब `0` है: shelf खाली है, value गायब नहीं। और labels **बिल्कुल** match होने चाहिए — छोटे m वाला `\"metformin\"`, या file से आया एक extra space, अलग label है और pandas उसे मना कर देगा।\n\nचार medicines में positions आप खुद गिन सकते थे। असली pharmacy की दो सौ medicines में, नाम से पूछना ही सारा फ़र्क है।",
            "callout": {"title": "Labels क्यों जीतते हैं", "md": "List में आपको याद रखना पड़ता है कि Metformin तीसरी medicine थी, और नई medicine जुड़ने पर सब दोबारा गिनना पड़ता है। Series में आप `\"Metformin\"` माँगते हैं और pandas उसे ढूँढ लेता है, वह जहाँ भी हो।"},
        },
        {
            "heading": "DataFrame: कई columns, एक table",
            "md": "Register एक column नहीं है। वह stock **और** price **और** expiry है, ऐसे क्रम में कि हर row एक medicine हो। pandas में यह **DataFrame** है: कई columns जो एक index share करते हैं।\n\n" + E.C_FRAME + "\n" + E.O_FRAME + "\n\nआपने इसे dictionary से बनाया: हर **key** column का नाम बनी, हर **value** वह column। Medicines के नाम दोबारा नहीं लिखे गए — `stock` उन्हें पहले से लेकर चल रहा था, इसलिए DataFrame ने index वहीं से लिया।\n\nआगे सब कुछ DataFrame की शक्ल में है। अगले lesson की CSV file, 4.4 का साफ़ किया dataset, 4.6 का grouped summary: सब DataFrames हैं।",
            "callout": {"title": "DataFrame", "md": "**DataFrame** एक table है: rows पर index के labels, columns पर नाम। हर column एक Series है, और सब एक ही index share करते हैं, इसी से एक row साथ बनी रहती है।"},
        },
        {
            "heading": "Table को देखना: shape, columns, एक column",
            "md": "Table का analysis करने से पहले उसे देखिए। तीन आदतें, जो हर data scientist हर बार use करता है।\n\n" + E.C_LOOK + "\n" + E.O_LOOK + "\n\n`shape` देता है **(rows, columns)** — चार medicines, दो columns। `columns` column के नाम देता है। और `register[\"price\"]` एक column बाहर निकालता है, जो **Series** के रूप में आता है, medicines के नाम अब भी साथ में। इसीलिए Series पहले सीखना ज़रूरी था: table से निकाला गया हर column एक Series है।",
            "callout": {"title": "एक bracket या दो", "md": "`register[\"stock\"]` आपको एक column **Series** के रूप में देता है। `register[[\"stock\"]]`, दो brackets के साथ, एक column वाला **DataFrame** देता है। वही numbers, अलग shape — और 4.5 में यही error आएगी जब आप एक bracket से कई columns माँगेंगे।"},
        },
        {
            "heading": "तो क्या Unit III बेकार गई?",
            "md": "नहीं। pandas उन्हीं loops और dictionaries **से** बना है जो आप सीखते आए हैं, और यह एक ही सवाल के दो versions में दिखता है — pharmacy का total stock।\n\n" + E.C_OLD + "\n" + E.O_OLD + "\n\nवही सवाल, एक column से पूछा गया:\n\n" + E.C_NEW + "\n" + E.O_NEW + "\n\nदूसरा ज़्यादा चालाक नहीं है। यह वही loop है, पहले से लिखा हुआ, पहले से test किया हुआ, और सवाल की तरह पढ़ा जाता है। इस unit का पूरा सौदा यही है: आप loop लिखना छोड़ते हैं, और बदले में आपको ठीक-ठीक पता होना चाहिए कि आपका data किस shape में है।\n\nकुछ ही values के लिए lists और dictionaries अब भी सही tool हैं। कुछ दर्जन rows से ऊपर, असली types वाले असली columns के साथ, DataFrame ही सही जवाब है।",
        },
    ],
    "walkthrough": {
        "intro": "यह program pharmacy register के stock column को Series के रूप में बनाता है, फिर उसके बगल में price column रखकर DataFrame बनाता है, और बनी हुई table को देखता है।",
        "keyTerms": [
            {"meaning": "pandas library load करता है और उसे छोटा नाम pd देता है। हर जगह यही चलन है।"},
            {"meaning": "Values की list और labels की list से एक labelled column बनाता है।"},
            {"meaning": "Series के, या DataFrame की rows के labels।"},
            {"meaning": "Dictionary से table बनाता है: हर key column का नाम, हर value वह column।"},
            {"meaning": "(rows की संख्या, columns की संख्या)।"},
            {"meaning": "Table से एक column निकालता है, Series के रूप में।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors उन दो चीज़ों से आती हैं जिन पर pandas सख़्त है: labels, और lengths।",
        "examples": [
            {"title": "ऐसा label जो index में नहीं है", "md": "`Paracetmol` में एक a छूट गया है। pandas अंदाज़ा नहीं लगाता: label या तो बिल्कुल match करता है या `KeyError` है। `list(stock.index)` print करके देखिए आपके पास असल में कौन-से labels हैं। जब labels file से आए हों, तो आमतौर पर दोषी एक अदृश्य space होता है, जैसे `\"Paracetamol \"`।"},
            {"title": "अलग-अलग length के columns", "md": "तीन medicines, दो stock counts। Table में ऐसी row नहीं हो सकती जिसमें नाम हो और stock न हो, इसलिए pandas उसे बनाने से मना करता है। अपनी lists गिनिए, या जो number सच में पता नहीं उसके लिए `None` रखिए।"},
        ],
    },
    "mistakes": [
        {"mistake": "Column को अलग क्रम वाली साधारण list के साथ जोड़ना", "see": "कोई error नहीं, पर हर price गलत medicine से जुड़ जाता है", "fix": "साधारण list **position से** match होती है; Series **label से**। या तो list को index के क्रम में ही रखिए, या दूसरा column भी अपने labels वाली Series बनाइए।"},
        {"mistake": "`len(register)` को columns की संख्या समझना", "see": "कोई error नहीं, पर जो भी report इसे use करे उसमें गिनती गलत", "fix": "DataFrame पर `len()` **rows** गिनता है। दोनों संख्याओं के लिए `register.shape` use कीजिए।"},
        {"mistake": "छोटा होने के कारण column को `register.stock` से लेना", "see": "अभी कोई error नहीं; जिस दिन column का नाम `unit price` या `class` होगा, टूट जाएगा", "fix": "`register[\"stock\"]` लिखिए। Brackets हर column नाम के साथ चलते हैं, space वाले नामों के साथ भी।"},
        {"mistake": "Stock column के `0` को missing data समझना", "see": "कोई error नहीं, पर 'out of stock' को 'दर्ज नहीं' गिन लिया जाता है", "fix": "`0` एक माप है: shelf पर शून्य strips। अनजानी value `NaN` है, जिस पर lesson 4.4 है। Register में दोनों कभी मिलने नहीं चाहिए।"},
    ],
    "tasks": [
        {"title": "Assay values की Series", "md": "चार batches का assay हुआ। Values `99.2`, `94.1`, `101.5`, `100.3` से `assay` नाम की **Series** बनाइए, labels `\"B101\"`, `\"B102\"`, `\"B103\"`, `\"B104\"`, इसी क्रम में। उसे print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["pd.Series(values, index=labels) — दोनों lists हैं।", "assay = pd.Series([99.2, 94.1, 101.5, 100.3], index=[\"B101\", \"B102\", \"B103\", \"B104\"])"]},
        {"title": "एक batch को नाम से पूछिए", "md": "Series आपके लिए बनी हुई है। Batch **B103** का assay उसके label से print कीजिए, फिर print कीजिए कि कितने batches हैं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["Label को square brackets के अंदर string की तरह लिखिए।", "print(assay[\"B103\"]) और print(len(assay))"]},
        {"title": "Register बनाइए", "md": "`register` नाम का **DataFrame** बनाइए, जिसमें `stock` column `60`, `0`, `150` और `price` column `12.0`, `45.5`, `8.0` हो, और rows के labels `\"Ibuprofen\"`, `\"Azithromycin\"`, `\"ORS\"` हों। Table print कीजिए, फिर उसका shape। Output बिल्कुल यह होना चाहिए:",
         "hints": ["pd.DataFrame({\"stock\": [...], \"price\": [...]}, index=[...])", "एक line में print(register), अगली में print(register.shape)।"]},
        {"title": "एक column से दो सवाल", "md": "Register आपके लिए बना हुआ है। `stock` column लीजिए और strips की **कुल** संख्या print कीजिए, फिर कितनी medicines **out of stock** हैं (stock बराबर `0`)। Output बिल्कुल यह होना चाहिए:",
         "hints": ["register[\"stock\"] एक Series है, और Series के पास .sum() है।", "(register[\"stock\"] == 0) हर row के लिए True/False देता है, और .sum() Trues गिनता है।"],
         "solutionNote": "`(register[\"stock\"] == 0)` एक साथ हर row से सवाल पूछता है और True और False का column देता है। उसका sum Trues गिनता है, क्योंकि True को 1 गिना जाता है — वही trick जो आपने 3.6 में NumPy के साथ use की थी।"},
    ],
    "quiz": [
        {"q": "Series के पास ऐसा क्या है जो साधारण Python list के पास नहीं?", "why": "Series values का column है और साथ में index: हर value का label। List के पास सिर्फ़ positions हैं।"},
        {"q": "DataFrame क्या है?", "why": "DataFrame का हर column एक Series है, और सब एक index share करते हैं, इसी से row साथ बनी रहती है।"},
        {"q": "`stock = pd.Series([120, 45, 0], index=[\"A\", \"B\", \"C\"])`। `stock[\"B\"]` क्या देता है?", "why": "Label \"B\" दूसरी value, 45, पर है। Index से value तक नाम से पहुँचते हैं।"},
        {"q": "एक register में 50 medicines और 4 columns हैं। `register.shape` क्या देता है?", "why": "shape हमेशा (rows, columns) है: medicines की 50 rows, 4 columns।"},
        {"q": "`register[\"price\"]` क्या लौटाता है?", "why": "Table से निकाला एक column Series है, row labels साथ में। दो brackets, register[[\"price\"]], DataFrame देते।"},
        {"q": "`import pandas as pd` ऐसे क्यों लिखा जाता है?", "why": "`as pd` सिर्फ़ एक छोटा नाम है। हर किताब और हर repository में यही चलन है, इसलिए pandas code तुरंत पढ़ा जा सकता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 4.1 · Series और DataFrames",
        "children": [
            {"label": "pandas", "children": [{"label": "import pandas as pd"}, {"label": "Tables की library"}, {"label": "NumPy पर बनी"}]},
            {"label": "Series", "children": [{"label": "एक labelled column"}, {"label": "pd.Series(values, index=)"}, {"label": "एक type, dtype में दिखता"}]},
            {"label": "Index", "children": [{"label": "Labels"}, {"label": "stock[\"Metformin\"]"}, {"label": "बिल्कुल match होना चाहिए"}]},
            {"label": "DataFrame", "children": [{"label": "कई columns, एक index"}, {"label": "pd.DataFrame({...})"}, {"label": "Row साथ रहती है"}]},
            {"label": "देखना", "children": [{"label": "shape = (rows, cols)"}, {"label": "columns = नाम"}, {"label": "df[\"col\"] एक Series"}]},
        ],
    },
    "summary": [
        "**Series** values का एक column है जिसमें हर value का एक **label** होता है; सारे labels मिलकर **index** हैं।",
        "Index से नाम से पूछ सकते हैं — `stock[\"Metformin\"]` — और label बिल्कुल match होना चाहिए, वरना `KeyError`।",
        "**DataFrame** एक table है: एक index share करने वाले कई columns, ताकि हर row साथ रहे। उसका हर column एक Series है।",
        "Table use करने से पहले उसे देखिए: (rows, columns) के लिए `shape`, नामों के लिए `columns`, एक column के लिए `df[\"name\"]`।",
        "pandas ने Unit III की जगह नहीं ली; उसने loops पहले से लिख दिए हैं। `register[\"stock\"].sum()` वही `for` loop है जो आपने 3.1 में लिखा था, आपके लिए किया हुआ।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ತನ್ನ medicines ಅನ್ನು ತಿಳಿದಿರುವ register",
        "md": "Pharmacy ಯ stock register ನಲ್ಲಿ ಪ್ರತಿ medicine ಗೆ ಒಂದು row, ಮತ್ತು stock, price, expiry ಗೆ columns ಇರುತ್ತವೆ. Unit III ನಲ್ಲಿ ಇದನ್ನು ನೀವು Python ನಲ್ಲಿ ಇಡಬಹುದಿತ್ತು: ಪ್ರತಿ column ಗೆ ಒಂದು list, ಅಥವಾ rows ಗೆ list of dictionaries. ಕೆಲಸ ಆಗುತ್ತಿತ್ತು, ಆದರೆ ಪ್ರತಿ ಪ್ರಶ್ನೆಗೂ ಬೇರೆ loop ಬರೆಯಬೇಕಿತ್ತು.\n\nಈ unit container ಅನ್ನೇ ಬದಲಾಯಿಸುತ್ತೆ. **pandas** ಇಡೀ register ಅನ್ನು **ಒಂದು object** ಆಗಿ ಇಡುತ್ತೆ, ಅಲ್ಲಿ ಪ್ರತಿ value ಗೂ ತಾನು ಯಾವ medicine ದು ಅಂತ ಗೊತ್ತು. Total stock ಒಂದು line. Out of stock medicines ಒಂದು line. Loops ಮಾಯವಾಗಲ್ಲ; pandas ಅವನ್ನು ನಿಮಗಾಗಿ ಮೊದಲೇ ಬರೆದಿದೆ.\n\nಶುರು ಎರಡು ಪದಗಳಿಂದ, ನಿಮ್ಮ ಇಡೀ career ನಲ್ಲಿ ಬಳಸುವ ಪದಗಳು: **Series** ಮತ್ತು **DataFrame**.",
    },
    "learn": [
        "**Series** ಅಂದರೆ ಏನು: values ನ ಒಂದು column, ಪ್ರತಿ value ಜೊತೆ ಒಂದು **label**",
        "**Index** ಬಳಸಿ position ಬದಲು ಹೆಸರಿನಿಂದ ಕೇಳುವುದು, `stock[\"Metformin\"]` ತರಹ",
        "**DataFrame** ಅಂದರೆ ಏನು: ಒಂದೇ index ಹಂಚಿಕೊಳ್ಳುವ ಹಲವು columns, ಅಂದರೆ ಒಂದು **table**",
        "Table ಅನ್ನು ನೋಡುವುದು: ಅದರ **shape**, ಅದರ **columns**, ಮತ್ತು ಒಂದು column ಮಾತ್ರ",
    ],
    "explanation": [
        {
            "heading": "Series: ಒಂದು column, ಪ್ರತಿ value ಗೆ ಒಂದು label",
            "md": "List values ಅನ್ನು **ಕ್ರಮವಾಗಿ** ಇಡುತ್ತೆ, ನೀವು position ಇಂದ ತಲುಪುತ್ತೀರಿ: `stock[0]`, `stock[1]`. ಪ್ರತಿ number ಏನನ್ನು ಎಣಿಸುತ್ತೆ ಅಂತ list ನಲ್ಲಿ ಎಲ್ಲೂ ಇಲ್ಲ.\n\npandas ನ **Series** ಅದೇ values ಇಡುತ್ತೆ, ಮತ್ತು ಪ್ರತಿಯೊಂದರ ಪಕ್ಕ ಒಂದು **label** ಹಾಕುತ್ತೆ.\n\n" + E.C_SERIES + "\n" + E.O_SERIES + "\n\nಎರಡು ವಿಷಯ ಗಮನಿಸಿ. ಮೊದಲು, labels ಎಡಕ್ಕೆ print ಆಗುತ್ತವೆ: medicines ಹೆಸರುಗಳು. ಎರಡನೆಯದು, ಕೊನೆಯ line `dtype: int64` ನಲ್ಲಿ pandas column ನಲ್ಲಿ ಯಾವ ತರಹದ value ಇದೆ ಅಂತ ಹೇಳುತ್ತೆ: ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳು. ಒಂದು column ಗೆ **ಒಂದೇ** type, ನಿಜವಾದ register column ತರಹವೇ.",
            "callout": {"title": "Series", "md": "**Series** ಅಂದರೆ data ದ ಒಂದು column, ಅದರಲ್ಲಿ ಪ್ರತಿ value ಗೂ ಒಂದು label. ಎಲ್ಲಾ labels ಸೇರಿ **index**. Pharmacy stock register ನ ಒಂದು column ಊಹಿಸಿ: ಎಡಕ್ಕೆ medicine ಹೆಸರು, ಬಲಕ್ಕೆ ಅದರ ಸಂಖ್ಯೆ."},
        },
        {
            "heading": "Index: position ಅಲ್ಲ, ಹೆಸರಿನಿಂದ ಕೇಳಿ",
            "md": "Labels ಅಲಂಕಾರ ಅಲ್ಲ. ಅವುಗಳಿಂದಲೇ ನೀವು value ತಲುಪುತ್ತೀರಿ.\n\n" + E.C_INDEX + "\n" + E.O_INDEX + "\n\n`stock[\"Metformin\"]` ಉತ್ತರ `0`: shelf ಖಾಲಿ, value ಕಾಣೆಯಾಗಿಲ್ಲ. ಮತ್ತು labels **ನಿಖರವಾಗಿ** match ಆಗಬೇಕು — ಸಣ್ಣ m ಇರುವ `\"metformin\"`, ಅಥವಾ file ಇಂದ ಬಂದ ಒಂದು extra space, ಬೇರೆ label, pandas ಅದನ್ನು ಒಪ್ಪಲ್ಲ.\n\nನಾಲ್ಕು medicines ಗೆ positions ನೀವೇ ಎಣಿಸಬಹುದಿತ್ತು. ನಿಜವಾದ pharmacy ಯ ಇನ್ನೂರು medicines ನಲ್ಲಿ, ಹೆಸರಿನಿಂದ ಕೇಳುವುದೇ ಇಡೀ ವ್ಯತ್ಯಾಸ.",
            "callout": {"title": "Labels ಯಾಕೆ ಗೆಲ್ಲುತ್ತವೆ", "md": "List ನಲ್ಲಿ Metformin ಮೂರನೇ medicine ಅಂತ ನೆನಪಿಟ್ಟುಕೊಳ್ಳಬೇಕು, ಹೊಸ medicine ಸೇರಿದ ದಿನ ಎಲ್ಲವನ್ನೂ ಮತ್ತೆ ಎಣಿಸಬೇಕು. Series ನಲ್ಲಿ `\"Metformin\"` ಕೇಳಿದರೆ ಸಾಕು, ಅದು ಎಲ್ಲೇ ಇರಲಿ pandas ಹುಡುಕುತ್ತೆ."},
        },
        {
            "heading": "DataFrame: ಹಲವು columns, ಒಂದು table",
            "md": "Register ಒಂದು column ಅಲ್ಲ. ಅದು stock **ಮತ್ತು** price **ಮತ್ತು** expiry, ಪ್ರತಿ row ಒಂದು medicine ಆಗುವ ಹಾಗೆ ಜೋಡಿಸಿದ್ದು. pandas ನಲ್ಲಿ ಇದು **DataFrame**: ಒಂದೇ index ಹಂಚಿಕೊಳ್ಳುವ ಹಲವು columns.\n\n" + E.C_FRAME + "\n" + E.O_FRAME + "\n\nನೀವು ಇದನ್ನು dictionary ಇಂದ ಕಟ್ಟಿದಿರಿ: ಪ್ರತಿ **key** column ಹೆಸರಾಯಿತು, ಪ್ರತಿ **value** ಆ column ಆಯಿತು. Medicines ಹೆಸರುಗಳನ್ನು ಮತ್ತೆ ಬರೆಯಲಿಲ್ಲ — `stock` ಅವನ್ನು ಮೊದಲೇ ಹೊತ್ತಿತ್ತು, ಹಾಗಾಗಿ DataFrame index ಅನ್ನು ಅಲ್ಲಿಂದಲೇ ತೆಗೆದುಕೊಂಡಿತು.\n\nಮುಂದೆ ಬರುವ ಎಲ್ಲದರ ಆಕಾರ DataFrame. ಮುಂದಿನ lesson ನ CSV file, 4.4 ರ ಸ್ವಚ್ಛ ಮಾಡಿದ dataset, 4.6 ರ grouped summary: ಎಲ್ಲವೂ DataFrames.",
            "callout": {"title": "DataFrame", "md": "**DataFrame** ಒಂದು table: rows ಗೆ index ನ labels, columns ಗೆ ಹೆಸರು. ಪ್ರತಿ column ಒಂದು Series, ಎಲ್ಲವೂ ಒಂದೇ index ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ, ಅದೇ ಒಂದು row ಅನ್ನು ಒಟ್ಟಿಗೆ ಇಡುತ್ತೆ."},
        },
        {
            "heading": "Table ನೋಡುವುದು: shape, columns, ಒಂದು column",
            "md": "Table ವಿಶ್ಲೇಷಿಸುವ ಮುಂಚೆ ಅದನ್ನು ನೋಡಿ. ಮೂರು ಅಭ್ಯಾಸಗಳು, ಪ್ರತಿ data scientist ಪ್ರತಿ ಸಲ ಬಳಸುವಂಥವು.\n\n" + E.C_LOOK + "\n" + E.O_LOOK + "\n\n`shape` ಕೊಡುತ್ತೆ **(rows, columns)** — ನಾಲ್ಕು medicines, ಎರಡು columns. `columns` column ಹೆಸರುಗಳನ್ನು ಕೊಡುತ್ತೆ. ಮತ್ತು `register[\"price\"]` ಒಂದು column ಹೊರತೆಗೆಯುತ್ತೆ, ಅದು **Series** ಆಗಿ ಬರುತ್ತೆ, medicines ಹೆಸರುಗಳು ಇನ್ನೂ ಜೊತೆಯಲ್ಲಿ. ಅದಕ್ಕೇ Series ಮೊದಲು ಕಲಿಯುವುದು ಸರಿ: table ಇಂದ ತೆಗೆದ ಪ್ರತಿ column ಒಂದು Series.",
            "callout": {"title": "ಒಂದು bracket ಅಥವಾ ಎರಡು", "md": "`register[\"stock\"]` ಒಂದು column ಅನ್ನು **Series** ಆಗಿ ಕೊಡುತ್ತೆ. `register[[\"stock\"]]`, ಎರಡು brackets ಜೊತೆ, ಒಂದು column ಇರುವ **DataFrame** ಕೊಡುತ್ತೆ. ಅದೇ numbers, ಬೇರೆ shape — 4.5 ರಲ್ಲಿ ಒಂದೇ bracket ಇಂದ ಹಲವು columns ಕೇಳಿದಾಗ ಬರುವ error ಇದೇ."},
        },
        {
            "heading": "ಹಾಗಾದರೆ Unit III ವ್ಯರ್ಥವಾಯಿತಾ?",
            "md": "ಇಲ್ಲ. pandas ನೀವು ಕಲಿಯುತ್ತಿರುವ ಅದೇ loops ಮತ್ತು dictionaries **ಇಂದ** ಬರೆದಿದ್ದು, ಒಂದೇ ಪ್ರಶ್ನೆಯ ಎರಡು versions ನಲ್ಲಿ ಇದು ಕಾಣುತ್ತೆ — pharmacy ಯ total stock.\n\n" + E.C_OLD + "\n" + E.O_OLD + "\n\nಅದೇ ಪ್ರಶ್ನೆ, ಒಂದು column ಗೆ ಕೇಳಿದ್ದು:\n\n" + E.C_NEW + "\n" + E.O_NEW + "\n\nಎರಡನೆಯದು ಹೆಚ್ಚು ಜಾಣ ಅಲ್ಲ. ಅದು ಅದೇ loop, ಮೊದಲೇ ಬರೆದದ್ದು, ಮೊದಲೇ test ಆದದ್ದು, ಮತ್ತು ಪ್ರಶ್ನೆಯ ಹಾಗೇ ಓದುತ್ತೆ. ಈ unit ನ ಇಡೀ ಒಪ್ಪಂದ ಇದೇ: ನೀವು loop ಬರೆಯುವುದನ್ನು ಬಿಡುತ್ತೀರಿ, ಬದಲಿಗೆ ನಿಮ್ಮ data ಯಾವ shape ನಲ್ಲಿದೆ ಅಂತ ನಿಖರವಾಗಿ ಗೊತ್ತಿರಬೇಕು.\n\nಕೆಲವೇ values ಗೆ lists ಮತ್ತು dictionaries ಇನ್ನೂ ಸರಿಯಾದ tool. ಕೆಲವು ಡಜನ್ rows ಮೇಲೆ, ನಿಜವಾದ types ಇರುವ ನಿಜವಾದ columns ಜೊತೆ, DataFrame ಸರಿಯಾದ ಉತ್ತರ.",
        },
    ],
    "walkthrough": {
        "intro": "ಈ program pharmacy register ನ stock column ಅನ್ನು Series ಆಗಿ ಕಟ್ಟುತ್ತೆ, ನಂತರ ಅದರ ಪಕ್ಕ price column ಇಟ್ಟು DataFrame ಮಾಡುತ್ತೆ, ಮತ್ತು ಮಾಡಿದ table ಅನ್ನು ನೋಡುತ್ತೆ.",
        "keyTerms": [
            {"meaning": "pandas library load ಮಾಡಿ ಅದಕ್ಕೆ pd ಅನ್ನುವ ಸಣ್ಣ ಹೆಸರು ಕೊಡುತ್ತೆ. ಎಲ್ಲಾ ಕಡೆ ಇದೇ ರೂಢಿ."},
            {"meaning": "Values list ಮತ್ತು labels list ಇಂದ ಒಂದು labelled column ಮಾಡುತ್ತೆ."},
            {"meaning": "Series ನ, ಅಥವಾ DataFrame ನ rows ನ labels."},
            {"meaning": "Dictionary ಇಂದ table ಮಾಡುತ್ತೆ: ಪ್ರತಿ key column ಹೆಸರು, ಪ್ರತಿ value ಆ column."},
            {"meaning": "(rows ಸಂಖ್ಯೆ, columns ಸಂಖ್ಯೆ)."},
            {"meaning": "Table ಇಂದ ಒಂದು column ತೆಗೆಯುತ್ತೆ, Series ಆಗಿ."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors pandas ಕಟ್ಟುನಿಟ್ಟಾಗಿರುವ ಎರಡು ವಿಷಯಗಳಿಂದ ಬರುತ್ತವೆ: labels, ಮತ್ತು lengths.",
        "examples": [
            {"title": "Index ನಲ್ಲಿ ಇಲ್ಲದ label", "md": "`Paracetmol` ನಲ್ಲಿ ಒಂದು a ಬಿಟ್ಟುಹೋಗಿದೆ. pandas ಊಹಿಸಲ್ಲ: label ನಿಖರವಾಗಿ match ಆಗಬೇಕು, ಇಲ್ಲದಿದ್ದರೆ `KeyError`. ನಿಜವಾಗಿ ಯಾವ labels ಇವೆ ಅಂತ ನೋಡಲು `list(stock.index)` print ಮಾಡಿ. Labels file ಇಂದ ಬಂದಿದ್ದರೆ, ಸಾಮಾನ್ಯವಾಗಿ ಕಾರಣ ಕಣ್ಣಿಗೆ ಕಾಣದ ಒಂದು space, `\"Paracetamol \"` ತರಹ."},
            {"title": "ಬೇರೆ ಬೇರೆ length ನ columns", "md": "ಮೂರು medicines, ಎರಡು stock counts. ಹೆಸರಿದ್ದು stock ಇಲ್ಲದ row table ನಲ್ಲಿ ಇರಲಾರದು, ಹಾಗಾಗಿ pandas ಅದನ್ನು ಕಟ್ಟಲು ನಿರಾಕರಿಸುತ್ತೆ. ನಿಮ್ಮ lists ಎಣಿಸಿ, ಅಥವಾ ನಿಜವಾಗಿ ಗೊತ್ತಿಲ್ಲದ number ಗೆ `None` ಇಡಿ."},
        ],
    },
    "mistakes": [
        {"mistake": "Column ಅನ್ನು ಬೇರೆ ಕ್ರಮದ ಸಾಮಾನ್ಯ list ಜೊತೆ ಜೋಡಿಸುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಪ್ರತಿ price ತಪ್ಪು medicine ಗೆ ಸೇರುತ್ತೆ", "fix": "ಸಾಮಾನ್ಯ list **position ಇಂದ** match ಆಗುತ್ತೆ; Series **label ಇಂದ**. List ಅನ್ನು index ಕ್ರಮದಲ್ಲೇ ಇಡಿ, ಅಥವಾ ಎರಡನೇ column ಅನ್ನೂ ತನ್ನ labels ಇರುವ Series ಆಗಿ ಕಟ್ಟಿ."},
        {"mistake": "`len(register)` ಅನ್ನು columns ಸಂಖ್ಯೆ ಅಂತ ಓದುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಅದನ್ನು ಬಳಸುವ ಪ್ರತಿ report ನಲ್ಲಿ ಎಣಿಕೆ ತಪ್ಪು", "fix": "DataFrame ಮೇಲೆ `len()` **rows** ಎಣಿಸುತ್ತೆ. ಎರಡೂ ಸಂಖ್ಯೆಗಳಿಗೆ `register.shape` ಬಳಸಿ."},
        {"mistake": "ಚಿಕ್ಕದು ಅಂತ column ಅನ್ನು `register.stock` ಆಗಿ ತೆಗೆಯುವುದು", "see": "ಈಗ error ಇಲ್ಲ; column ಹೆಸರು `unit price` ಅಥವಾ `class` ಆದ ದಿನ ಮುರಿಯುತ್ತೆ", "fix": "`register[\"stock\"]` ಬರೆಯಿರಿ. Brackets ಪ್ರತಿ column ಹೆಸರಿಗೂ ನಡೆಯುತ್ತವೆ, space ಇರುವ ಹೆಸರುಗಳಿಗೂ."},
        {"mistake": "Stock column ನ `0` ಅನ್ನು missing data ಅಂತ ಓದುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ 'out of stock' ಅನ್ನು 'ದಾಖಲಾಗಿಲ್ಲ' ಅಂತ ಎಣಿಸಲಾಗುತ್ತೆ", "fix": "`0` ಒಂದು ಅಳತೆ: shelf ಮೇಲೆ ಸೊನ್ನೆ strips. ಗೊತ್ತಿಲ್ಲದ value `NaN`, ಅದರ ಬಗ್ಗೆ lesson 4.4. Register ನಲ್ಲಿ ಎರಡನ್ನೂ ಎಂದೂ ಬೆರೆಸಬಾರದು."},
    ],
    "tasks": [
        {"title": "Assay values ನ Series", "md": "ನಾಲ್ಕು batches ನ assay ಆಯಿತು. `99.2`, `94.1`, `101.5`, `100.3` values ಇಂದ `assay` ಅನ್ನುವ **Series** ಮಾಡಿ, labels `\"B101\"`, `\"B102\"`, `\"B103\"`, `\"B104\"`, ಇದೇ ಕ್ರಮದಲ್ಲಿ. ಅದನ್ನು print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["pd.Series(values, index=labels) — ಎರಡೂ lists.", "assay = pd.Series([99.2, 94.1, 101.5, 100.3], index=[\"B101\", \"B102\", \"B103\", \"B104\"])"]},
        {"title": "ಒಂದು batch ಅನ್ನು ಹೆಸರಿನಿಂದ ಕೇಳಿ", "md": "Series ನಿಮಗಾಗಿ ಮಾಡಿದೆ. Batch **B103** ನ assay ಅನ್ನು ಅದರ label ಇಂದ print ಮಾಡಿ, ನಂತರ ಎಷ್ಟು batches ಇವೆ ಅಂತ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["Label ಅನ್ನು square brackets ಒಳಗೆ string ಆಗಿ ಬರೆಯಿರಿ.", "print(assay[\"B103\"]) ಮತ್ತು print(len(assay))"]},
        {"title": "Register ಕಟ್ಟಿ", "md": "`register` ಅನ್ನುವ **DataFrame** ಮಾಡಿ: `stock` column `60`, `0`, `150` ಮತ್ತು `price` column `12.0`, `45.5`, `8.0`, rows ಗೆ labels `\"Ibuprofen\"`, `\"Azithromycin\"`, `\"ORS\"`. Table print ಮಾಡಿ, ನಂತರ ಅದರ shape. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["pd.DataFrame({\"stock\": [...], \"price\": [...]}, index=[...])", "ಒಂದು line ನಲ್ಲಿ print(register), ಮುಂದಿನದರಲ್ಲಿ print(register.shape)."]},
        {"title": "ಒಂದು column ಗೆ ಎರಡು ಪ್ರಶ್ನೆ", "md": "Register ನಿಮಗಾಗಿ ಮಾಡಿದೆ. `stock` column ತೆಗೆದುಕೊಂಡು ಒಟ್ಟು strips **ಮೊತ್ತ** print ಮಾಡಿ, ನಂತರ ಎಷ್ಟು medicines **out of stock** (stock `0` ಗೆ ಸಮ) ಅಂತ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["register[\"stock\"] ಒಂದು Series, Series ಗೆ .sum() ಇದೆ.", "(register[\"stock\"] == 0) ಪ್ರತಿ row ಗೆ True/False ಕೊಡುತ್ತೆ, .sum() Trues ಎಣಿಸುತ್ತೆ."],
         "solutionNote": "`(register[\"stock\"] == 0)` ಪ್ರತಿ row ಗೂ ಒಮ್ಮೆಲೇ ಪ್ರಶ್ನೆ ಕೇಳಿ True ಮತ್ತು False ನ column ಕೊಡುತ್ತೆ. ಅದರ sum Trues ಎಣಿಸುತ್ತೆ, ಯಾಕೆಂದರೆ True ಅನ್ನು 1 ಅಂತ ಎಣಿಸಲಾಗುತ್ತೆ — 3.6 ರಲ್ಲಿ NumPy ಜೊತೆ ಬಳಸಿದ ಅದೇ trick."},
    ],
    "quiz": [
        {"q": "ಸಾಮಾನ್ಯ Python list ಗೆ ಇಲ್ಲದ ಏನು Series ಗೆ ಇದೆ?", "why": "Series ಅಂದರೆ values ನ column ಜೊತೆ index: ಪ್ರತಿ value ಗೆ ಒಂದು label. List ಗೆ positions ಮಾತ್ರ."},
        {"q": "DataFrame ಅಂದರೆ ಏನು?", "why": "DataFrame ನ ಪ್ರತಿ column ಒಂದು Series, ಎಲ್ಲವೂ ಒಂದೇ index ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ, ಅದೇ row ಅನ್ನು ಒಟ್ಟಿಗೆ ಇಡುತ್ತೆ."},
        {"q": "`stock = pd.Series([120, 45, 0], index=[\"A\", \"B\", \"C\"])`. `stock[\"B\"]` ಏನು ಕೊಡುತ್ತೆ?", "why": "Label \"B\" ಎರಡನೇ value, 45, ಮೇಲಿದೆ. Index ಇಂದ value ಅನ್ನು ಹೆಸರಿನಿಂದ ತಲುಪುತ್ತೀರಿ."},
        {"q": "ಒಂದು register ನಲ್ಲಿ 50 medicines ಮತ್ತು 4 columns ಇವೆ. `register.shape` ಏನು ಕೊಡುತ್ತೆ?", "why": "shape ಯಾವಾಗಲೂ (rows, columns): medicines ನ 50 rows, 4 columns."},
        {"q": "`register[\"price\"]` ಏನನ್ನು ವಾಪಸ್ ಕೊಡುತ್ತೆ?", "why": "Table ಇಂದ ತೆಗೆದ ಒಂದು column Series, row labels ಜೊತೆಯಲ್ಲಿ. ಎರಡು brackets, register[[\"price\"]], DataFrame ಕೊಡುತ್ತಿತ್ತು."},
        {"q": "`import pandas as pd` ಯಾಕೆ ಹಾಗೆ ಬರೆಯುತ್ತಾರೆ?", "why": "`as pd` ಕೇವಲ ಒಂದು ಸಣ್ಣ ಹೆಸರು. ಪ್ರತಿ ಪುಸ್ತಕ ಮತ್ತು ಪ್ರತಿ repository ನಲ್ಲಿ ಇದೇ ರೂಢಿ, ಹಾಗಾಗಿ pandas code ತಕ್ಷಣ ಓದಬಹುದು."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 4.1 · Series ಮತ್ತು DataFrames",
        "children": [
            {"label": "pandas", "children": [{"label": "import pandas as pd"}, {"label": "Tables ಗಾಗಿ library"}, {"label": "NumPy ಮೇಲೆ ಕಟ್ಟಿದ್ದು"}]},
            {"label": "Series", "children": [{"label": "ಒಂದು labelled column"}, {"label": "pd.Series(values, index=)"}, {"label": "ಒಂದೇ type, dtype ನಲ್ಲಿ"}]},
            {"label": "Index", "children": [{"label": "Labels"}, {"label": "stock[\"Metformin\"]"}, {"label": "ನಿಖರವಾಗಿ match ಆಗಬೇಕು"}]},
            {"label": "DataFrame", "children": [{"label": "ಹಲವು columns, ಒಂದು index"}, {"label": "pd.DataFrame({...})"}, {"label": "Row ಒಟ್ಟಿಗೆ ಇರುತ್ತೆ"}]},
            {"label": "ನೋಡುವುದು", "children": [{"label": "shape = (rows, cols)"}, {"label": "columns = ಹೆಸರುಗಳು"}, {"label": "df[\"col\"] ಒಂದು Series"}]},
        ],
    },
    "summary": [
        "**Series** ಅಂದರೆ values ನ ಒಂದು column, ಪ್ರತಿ value ಗೂ ಒಂದು **label**; ಎಲ್ಲಾ labels ಸೇರಿ **index**.",
        "Index ಇಂದ ಹೆಸರಿನಿಂದ ಕೇಳಬಹುದು — `stock[\"Metformin\"]` — label ನಿಖರವಾಗಿ match ಆಗಬೇಕು, ಇಲ್ಲದಿದ್ದರೆ `KeyError`.",
        "**DataFrame** ಒಂದು table: ಒಂದೇ index ಹಂಚಿಕೊಳ್ಳುವ ಹಲವು columns, ಹಾಗಾಗಿ ಪ್ರತಿ row ಒಟ್ಟಿಗೆ ಇರುತ್ತೆ. ಅದರ ಪ್ರತಿ column ಒಂದು Series.",
        "Table ಬಳಸುವ ಮುಂಚೆ ನೋಡಿ: (rows, columns) ಗೆ `shape`, ಹೆಸರುಗಳಿಗೆ `columns`, ಒಂದು column ಗೆ `df[\"name\"]`.",
        "pandas Unit III ಅನ್ನು ಬದಲಿಸಿಲ್ಲ; loops ಅನ್ನು ಮೊದಲೇ ಬರೆದಿದೆ. `register[\"stock\"].sum()` 3.1 ರಲ್ಲಿ ನೀವು ಬರೆದ ಅದೇ `for` loop, ನಿಮಗಾಗಿ ಮಾಡಿದ್ದು.",
    ],
}

NARR = {
    "hi": [
        "यह program एक pharmacy का stock register बनाता है: पहले एक column Series के रूप में, फिर पूरी table DataFrame के रूप में।",
        "pandas tables की library है। सब इसे pd के नाम से import करते हैं, इसलिए आप जो भी pandas program पढ़ेंगे, लगभग हर एक इसी line से शुरू होता है।",
        "pd dot Series values लेता है, और index हर value के लिए एक label। चार stock counts, चार medicines के नाम।",
        "Series print करने पर labels बाईं तरफ़ और values दाईं तरफ़ दिखते हैं। आखिरी line बताती है कि column में पूर्ण संख्याएँ हैं।",
        "अब नाम से पूछिए। Metformin का stock शून्य है, यानी वह shelf खाली है।",
        "pd dot DataFrame एक dictionary लेता है: हर key column का नाम बनती है। Stock column पहले से medicines के नाम लेकर चल रहा है, इसलिए table index वहीं से लेती है।",
        "Print करने पर यही register है: हर medicine की एक row, उसके बारे में हर जानकारी का एक column।",
        "shape में पहले rows, फिर columns: चार medicines, दो columns।",
        "और columns उनके नाम देता है। कुछ ही lines, और पूरा register एक object है जिससे आप सवाल पूछ सकते हैं।",
    ],
    "kn": [
        "ಈ program ಒಂದು pharmacy ಯ stock register ಕಟ್ಟುತ್ತೆ: ಮೊದಲು ಒಂದು column ಅನ್ನು Series ಆಗಿ, ನಂತರ ಇಡೀ table ಅನ್ನು DataFrame ಆಗಿ.",
        "pandas tables ಗಾಗಿ library. ಎಲ್ಲರೂ ಅದನ್ನು pd ಅನ್ನುವ ಹೆಸರಿನಲ್ಲಿ import ಮಾಡುತ್ತಾರೆ, ಹಾಗಾಗಿ ನೀವು ಓದುವ ಬಹುತೇಕ ಪ್ರತಿ pandas program ಈ line ಇಂದಲೇ ಶುರು.",
        "pd dot Series values ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ, index ಪ್ರತಿ value ಗೆ ಒಂದು label. ನಾಲ್ಕು stock counts, ನಾಲ್ಕು medicines ಹೆಸರುಗಳು.",
        "Series print ಮಾಡಿದಾಗ labels ಎಡಕ್ಕೆ, values ಬಲಕ್ಕೆ ಕಾಣುತ್ತವೆ. ಕೊನೆಯ line column ನಲ್ಲಿ ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳಿವೆ ಅಂತ ಹೇಳುತ್ತೆ.",
        "ಈಗ ಹೆಸರಿನಿಂದ ಕೇಳಿ. Metformin ನ stock ಸೊನ್ನೆ, ಅಂದರೆ ಆ shelf ಖಾಲಿ.",
        "pd dot DataFrame ಒಂದು dictionary ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ: ಪ್ರತಿ key column ಹೆಸರಾಗುತ್ತೆ. Stock column ಮೊದಲೇ medicines ಹೆಸರುಗಳನ್ನು ಹೊತ್ತಿದೆ, ಹಾಗಾಗಿ table index ಅನ್ನು ಅಲ್ಲಿಂದಲೇ ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ.",
        "Print ಮಾಡಿದರೆ ಇದೇ register: ಪ್ರತಿ medicine ಗೆ ಒಂದು row, ಅದರ ಬಗ್ಗೆ ಗೊತ್ತಿರುವ ಪ್ರತಿ ವಿಷಯಕ್ಕೆ ಒಂದು column.",
        "shape ನಲ್ಲಿ ಮೊದಲು rows, ನಂತರ columns: ನಾಲ್ಕು medicines, ಎರಡು columns.",
        "ಮತ್ತು columns ಅವುಗಳ ಹೆಸರು ಕೊಡುತ್ತೆ. ಕೆಲವೇ lines, ಇಡೀ register ನೀವು ಪ್ರಶ್ನೆ ಕೇಳಬಹುದಾದ ಒಂದು object.",
    ],
}

ANIM = {
    "hi": [
        "Unit तीन में चार stock counts एक list में रहते थे। Numbers तो हैं, पर list में कहीं नहीं लिखा कि हर number किस medicine का है।",
        "pandas हर value के साथ एक label जोड़ता है। सारे labels मिलकर index कहलाते हैं।",
        "अब यह Series है: एक column, और हर number अपनी medicine का नाम लेकर चलता है। Metformin शून्य है, यानी वह shelf खाली है।",
        "Price एक दूसरी Series है, उन्हीं चार labels के साथ।",
        "दोनों Series को label से label मिलाकर साथ रखिए, और आपके पास DataFrame है: पूरा register एक table के रूप में।",
        "चार rows, दो columns। अब एक object पूरा register रखता है, और इस unit का हर सवाल उसी से पूछा जाएगा।",
    ],
    "kn": [
        "Unit ಮೂರರಲ್ಲಿ ನಾಲ್ಕು stock counts ಒಂದು list ನಲ್ಲಿ ಇದ್ದವು. Numbers ಇವೆ, ಆದರೆ ಪ್ರತಿ number ಯಾವ medicine ದು ಅಂತ list ನಲ್ಲಿ ಎಲ್ಲೂ ಇಲ್ಲ.",
        "pandas ಪ್ರತಿ value ಗೂ ಒಂದು label ಸೇರಿಸುತ್ತೆ. ಎಲ್ಲಾ labels ಸೇರಿ index.",
        "ಈಗ ಇದು Series: ಒಂದು column, ಪ್ರತಿ number ತನ್ನ medicine ಹೆಸರನ್ನು ಹೊತ್ತಿದೆ. Metformin ಸೊನ್ನೆ, ಅಂದರೆ ಆ shelf ಖಾಲಿ.",
        "Price ಎರಡನೇ Series, ಅದೇ ನಾಲ್ಕು labels ಜೊತೆ.",
        "ಎರಡು Series ಅನ್ನು label ಗೆ label ಹೊಂದಿಸಿ ಪಕ್ಕ ಪಕ್ಕ ಇಡಿ, ನಿಮ್ಮ ಬಳಿ DataFrame: ಇಡೀ register ಒಂದು table ಆಗಿ.",
        "ನಾಲ್ಕು rows, ಎರಡು columns. ಈಗ ಒಂದು object ಇಡೀ register ಹಿಡಿದಿದೆ, ಈ unit ನ ಪ್ರತಿ ಪ್ರಶ್ನೆಯನ್ನೂ ಅದಕ್ಕೇ ಕೇಳಲಾಗುತ್ತೆ.",
    ],
}

if __name__ == "__main__":
    build("4-1", "anim-table", T, NARR, ANIM)
