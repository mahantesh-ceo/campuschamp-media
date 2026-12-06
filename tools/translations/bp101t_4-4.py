"""Lesson 4.4 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en44", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_4-4_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "असली files गंदी आती हैं",
        "md": "4.3 में आपने QC lab की file inspect की और पता लगाया कि उसमें क्या गलत था। आज एक नई file आई है, और उसमें वे सारी problems हैं जो असली file में होती हैं। एक batch दो बार type हुआ है। एक drug का नाम छोटे अक्षरों में है और दूसरे के बाद एक space है, इसलिए pandas को तीन drugs की जगह पाँच दिखते हैं। Dissolution column में `pending` शब्द है, इसलिए pandas ने पूरा column text पढ़ा। और दो cells बस खाली हैं।\n\nइनमें से कोई भी error नहीं देता। हर एक चुपचाप जवाब बदल देता है: duplicate एक batch को दो बार गिनता है, spellings एक drug को दो में बाँट देती हैं, text आपको average निकालने ही नहीं देता।\n\n**Cleaning** का मतलब है इन्हें code में ठीक करना, हर problem के लिए एक line, ताकि fix record रहे और अगले महीने की file पर फिर चल सके।",
    },
    "learn": [
        "**duplicated()** और **drop_duplicates()** से दोहराई गई rows कैसे ढूँढें और हटाएँ",
        "**.str.strip()** और **.str.title()** से text कैसे साफ़ करें ताकि हर drug की एक ही spelling हो",
        "**pd.to_numeric()** शब्दों वाले column को numbers में कैसे बदलता है, और उन शब्दों का क्या होता है",
        "**dropna()** और **fillna()** से **missing values** कैसे संभालें, और कब value भरना मना है",
    ],
    "explanation": [
        {
            "heading": "एक file में चार problems",
            "md": "यह रही file, जैसी आई। यह इतनी छोटी है कि पूरी print हो सके, और दूसरा print उसमें हर अलग drug का नाम दिखाता है।\n\n" + E.C_LOOK + "\n" + E.O_LOOK + "\n\nProblems गिनिए:\n\n1. **एक duplicate।** Rows 3 और 4 एक ही batch हैं, B104, दो बार type हुआ।\n2. **बिखरा text।** `paracetamol` में छोटा p है, और `Metformin ` के बाद एक space है — वह सिर्फ़ list के quotes के अंदर दिखता है। pandas के लिए ये अलग drugs हैं, इसलिए तीन drugs के लिए पाँच नाम हैं।\n3. **Number column में एक शब्द।** B105 का dissolution `pending` है: test अभी हुआ नहीं। उस एक शब्द की वजह से पूरा column text है, और उसके numbers उस `.0` के बिना print होते हैं जो 4.3 के float columns में था।\n4. **Missing values।** B106 का dissolution result नहीं है और B107 का hardness नहीं: `NaN`।\n\nबाकी lesson इन्हें इसी क्रम में ठीक करता है।",
            "callout": {"title": "Data cleaning", "md": "**Data cleaning** का मतलब है dataset की problems — duplicates, बेमेल text, गलत types और missing values — को analyse करने से पहले ठीक करना। इसे हाथ से file edit करके नहीं, code में करने से हर बदलाव का record रहता है, और वही program अगले महीने की file भी साफ़ करता है।"},
        },
        {
            "heading": "Duplicates: duplicated() और drop_duplicates()",
            "md": "`duplicated()` हर उस row को True mark करता है जो किसी पिछली row की हूबहू copy है, इसलिए `.sum()` copies गिनता है। `drop_duplicates()` उनके बिना table लौटाता है, पहली वाली रखकर।\n\n" + E.C_DUP + "\n" + E.O_DUP + "\n\nनौ rows आठ हो गईं। आखिरी print में index देखिए: 6, 7, 8 — और पूरी table print करें तो दिखेगा कि label 4 गायब है। pandas हर row का original label रखता है, इसलिए numbers अब 0 से 7 तक बिना gap के नहीं चलते। यह ठीक है; labels नाम हैं, positions नहीं।\n\nज़्यादातर pandas methods की तरह, `drop_duplicates()` `qc` को **नहीं** बदलता। यह आपको नई table देता है, और `qc = ...` उसे रखता है।",
            "callout": {"title": "सिर्फ़ हूबहू copies", "md": "`drop_duplicates()` row तभी हटाता है जब **हर** column match करे। अगर B104 दूसरी बार `metformin` लिखा होता, तो वह copy नहीं गिनी जाती। इसलिए पहले text साफ़ कीजिए, जैसा नीचे walkthrough करता है। एक ही batch number के हर दोहराव को duplicate मानने के लिए, बाकी कुछ भी अलग हो, `qc.drop_duplicates(subset=[\"batch\"])` use कीजिए।"},
        },
        {
            "heading": "Text साफ़ कीजिए: .str.strip() और .str.title()",
            "md": "Python strings में `strip()` और `title()` हैं, Unit I से। Column string नहीं है, पर उसका `.str` हिस्सा कोई string method उसकी **हर value** पर एक साथ लगाता है।\n\n" + E.C_TEXT + "\n" + E.O_TEXT + "\n\n`.str.strip()` हर नाम के शुरू और अंत के spaces हटाता है, इसलिए `Metformin ` बन जाता है `Metformin`। `.str.title()` हर शब्द का पहला अक्षर capital करता है, इसलिए `paracetamol` बन जाता है `Paracetamol`। पाँच नाम तीन असली drugs बन जाते हैं, और duplicate हटने के बाद `value_counts()` अब वही गिनता है जो सच में है: चार Paracetamol batches, तीन Metformin, एक Amoxicillin।\n\nनतीजा `qc[\"drug\"] = ...` से उसी column में वापस रखा जाता है; उसके बिना साफ़ नाम एक बार print होकर खो जाते।",
            "callout": {"title": ".str accessor", "md": "`column.str.method()` text column की हर value पर string method चलाता है और नया column लौटाता है। `.str.strip()`, `.str.lower()`, `.str.upper()`, `.str.title()` और `.str.replace(\"old\", \"new\")` सबसे ज़्यादा काम आएँगे।"},
        },
        {
            "heading": "Number column में शब्द: pd.to_numeric()",
            "md": "`dissolution` एक शब्द की वजह से text है। `pd.to_numeric()` column को numbers में बदलता है, और `errors=\"coerce\"` बताता है कि जो number नहीं उसका क्या करना है: उसे `NaN` बना दो।\n\n" + E.C_NUM + "\n" + E.O_NUM + "\n\nColumn अब `float64` है, इसलिए उसका average निकाल सकते हैं। Label 5 पर `pending` अब `NaN` है, और इसलिए column में **दो** missing values हैं: B105 की, जिसका test अभी नहीं हुआ, और B106 की, जो file में खाली थी।\n\n`errors=\"coerce\"` के बिना `pd.to_numeric()` `pending` पर error देकर रुक जाता है, और `astype(float)` भी। वह error काम का है: वह बताता है कि ठीक कौन-सा शब्द रास्ते में था।",
            "callout": {"title": "Coerce करने से पहले देखिए", "md": "`errors=\"coerce\"` **हर** non-number को `NaN` बना देता है, उन्हें भी जिनका कोई मतलब था। `pending` का मतलब है \"test नहीं हुआ\"; `<LOQ` का मतलब है \"limit of quantitation से नीचे\", जो एक असली result है। पहले column की `unique()` values print कीजिए, और हर शब्द के बारे में फ़ैसला कीजिए, उससे पहले कि सब खाली बन जाएँ।"},
        },
        {
            "heading": "Missing values, पहला रास्ता: dropna()",
            "md": "Dissolution column बदलने और duplicate हटने के बाद तीन gaps बचे हैं। `dropna()` उन rows को हटाता है जिनमें gaps हैं।\n\n" + E.C_DROP + "\n" + E.O_DROP + "\n\n`qc.dropna()` हर उस row को हटाता है जिसके **किसी भी** column में gap हो, और 8 में से सिर्फ़ 5 batches बचते हैं। B107 भी चला गया, जबकि उसका dissolution result, 83, बिल्कुल ठीक था; सिर्फ़ उसका hardness missing था। `dropna(subset=[\"dissolution\"])` सिर्फ़ उस column को देखता है और test हुए सभी 6 batches रखता है।\n\nआखिरी दो lines एक ही mean देती हैं। pandas का `mean()` `NaN` को पहले ही छोड़ देता है, इसलिए column का average निकालने के लिए कुछ drop करने की ज़रूरत नहीं। `dropna()` तब चाहिए जब **गिनती** मायने रखे — \"6 batches tested\" — या जब रखी गई हर row पूरी होनी चाहिए।",
            "callout": {"title": "जितना कम हो सके उतना drop कीजिए", "md": "हमेशा पूछिए कि आपको कौन-सा column चाहिए। `dropna(subset=[\"column\"])` सिर्फ़ वे rows हटाता है जिनमें **वह** value नहीं; खाली `dropna()` row में कहीं और gap होने की वजह से अच्छे results फेंक देता है।"},
        },
        {
            "heading": "Missing values, दूसरा रास्ता: fillna()",
            "md": "Row हटाने की जगह `fillna()` उसके gaps में कोई value भर देता है। आम पसंद column का median है, बीच वाली value, जिसे कोई अलग-सा batch उस तरह नहीं खींच सकता जैसे mean को खींचता है।\n\n" + E.C_FILL + "\n" + E.O_FILL + "\n\nबाकी सात batches का median hardness 6.3 kp है, और B107 के gap में अब 6.3 है। Hardness में कोई gap नहीं, इसलिए हर row ऐसी calculation में जा सकती है जिसे value चाहिए। ऊपर B106 देखिए: उसका dissolution अब भी `NaN` है, क्योंकि सिर्फ़ hardness column भरा गया।\n\nआप कोई भी value भर सकते हैं: stock count के लिए `fillna(0)` जहाँ खाली का सच में मतलब शून्य हो, text column के लिए `fillna(\"not recorded\")`, या mean।",
            "callout": {"title": "QC record में result कभी मत भरिए", "md": "6.3 एक अनुमान है। B107 का hardness किसी ने नहीं मापा। Batch record या regulator के पढ़ने वाली report में भरा हुआ number गढ़ा हुआ data है और data-integrity failure है: ईमानदार entry missing है, और batch दोबारा test होता है। `fillna()` सिर्फ़ analysis के लिए बनी copy पर use कीजिए, जैसे chart या trend, और report में लिखिए कि आपने values भरीं और कैसे।"},
        },
    ],
    "walkthrough": {
        "intro": "यह program QC lab की file को शुरू से अंत तक साफ़ करता है — नाम, numbers, duplicate — फिर बताता है कि क्या अब भी missing है और एक साफ़ copy save करता है।",
        "keyTerms": [
            {"meaning": "ऐसी rows के बिना table जो किसी पिछली row की हूबहू copy हैं।"},
            {"meaning": "Text column की हर value के सिरों से spaces हटाना / हर शब्द capital करना।"},
            {"meaning": "Column को numbers में बदलना; जो number नहीं वह NaN बनता है।"},
            {"meaning": "List वाले columns में value न होने वाली rows के बिना table।"},
            {"meaning": "हर NaN को उस value से बदला हुआ column।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors पूरे column को एक value की तरह treat करने से आती हैं।",
        "examples": [
            {"title": "शब्द वाले column को बदलना", "md": "`astype(float)` को हर value बदलनी होती है, और `pending` number नहीं है। Message उस शब्द का नाम बताता है जिसने रोका, जो सबसे पहले जानने की बात है। तय कीजिए कि उस शब्द का मतलब क्या है; अगर उसे खाली बनना चाहिए, तो `pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")` use कीजिए।"},
            {"title": ".str के बिना string method", "md": "`strip()` एक अकेली string का है, और `qc[\"drug\"]` पूरा column है, एक Series। बीच में `.str` लगाइए ताकि method हर value पर चले: `qc[\"drug\"].str.strip()`।"},
        ],
    },
    "mistakes": [
        {"mistake": "`qc.dropna()` या `qc.drop_duplicates()` अकेली line में लिखना", "see": "कोई error नहीं, पर `isna().sum()` और `shape` दिखाते हैं कि कुछ नहीं बदला", "fix": "ये methods **नई** table लौटाते हैं। उसे रखिए: `qc = qc.dropna(subset=[\"dissolution\"])`।"},
        {"mistake": "सिर्फ़ एक column मायने रखने पर भी खाली `dropna()` use करना", "see": "कोई error नहीं, पर अच्छे results वाले batches गायब: 8 से 5", "fix": "Column का नाम दीजिए: `dropna(subset=[\"dissolution\"])` सिर्फ़ उस value के बिना वाली rows हटाता है।"},
        {"mistake": "`.str.title()` से साफ़ करना पर `.str.strip()` नहीं", "see": "कोई error नहीं, पर `value_counts()` में `Metformin` अब भी दो बार", "fix": "पीछे का space table में दिखता नहीं। पहले strip, फिर case ठीक: `.str.strip().str.title()`, और `list(column.unique())` से check कीजिए।"},
        {"mistake": "Record में missing QC results को mean या median से भरना", "see": "कोई error नहीं, और report पूरी दिखती है — ऐसे numbers के साथ जो किसी ने मापे नहीं", "fix": "Missing result को missing रहने दीजिए, और retest कीजिए। सिर्फ़ analysis की copy में भरिए, और बताइए।"},
    ],
    "tasks": [
        {"title": "Duplicate हटाइए", "md": "**कितनी** rows duplicate हैं यह print कीजिए, फिर उन्हें हटाइए, नतीजा `qc` में रखते हुए, और नया **shape** print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["duplicated() हर copy के लिए True देता है; .sum() Trues गिनता है।", "print(qc.duplicated().sum()), फिर qc = qc.drop_duplicates(), फिर print(qc.shape)"]},
        {"title": "हर drug की एक spelling", "md": "Starter नाम वैसे ही print करता है जैसे आए। **drug** column साफ़ कीजिए ताकि सिरों के spaces चले जाएँ और हर नाम capital अक्षर से शुरू हो। फिर अलग नामों की list दोबारा print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["qc[\"drug\"] पर .str.strip() और .str.title() use कीजिए, और नतीजा वापस qc[\"drug\"] में रखिए।", "qc[\"drug\"] = qc[\"drug\"].str.strip().str.title(), फिर print(list(qc[\"drug\"].unique()))"]},
        {"title": "Dissolution को number बनाइए", "md": "**dissolution** column को numbers में बदलिए, जो number नहीं उसे `NaN` बनाते हुए। फिर column का **type** और उसमें कितनी values **missing** हैं, print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\"), वापस qc[\"dissolution\"] में रखिए।", "फिर print(qc[\"dissolution\"].dtype) और print(qc[\"dissolution\"].isna().sum())"],
         "solutionNote": "दो missing हैं, एक नहीं: खाली cell, और `pending`, जिसे coerce ने NaN बना दिया। कौन-सा कौन है यह जानना ज़रूरी है — B105 का test अभी होना है।"},
        {"title": "Chart के लिए hardness का gap भरिए", "md": "आप hardness chart बना रहे हैं, और उस पर हर batch की value चाहिए। Duplicate पहले ही हटा दिया गया है। **median** hardness निकालिए, print कीजिए, gap उससे भरिए, और print कीजिए कि कितनी hardness values अब भी missing हैं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["middle = qc[\"hardness\"].median()", "qc[\"hardness\"] = qc[\"hardness\"].fillna(middle), फिर print(qc[\"hardness\"].isna().sum())"],
         "solutionNote": "पहले duplicate हटाइए तो median 6.3 है; B104 को दो बार रहने दें तो 6.45 हो जाता है। Cleaning का क्रम numbers बदल देता है। और chart के caption में लिखा होना चाहिए कि एक point अनुमान है।"},
    ],
    "quiz": [
        {"q": "`qc.drop_duplicates()` कौन-सी rows हटाता है?", "why": "यह हूबहू copies हटाता है और पहली रखता है। सिर्फ़ एक column मिलाने के लिए subset=[\"batch\"] use कीजिए।"},
        {"q": "Drug column में value `\" paracetamol \"` है। `.str.strip().str.title()` उसे क्या बना देता है?", "why": "strip दोनों सिरों के spaces हटाता है; title हर शब्द का पहला अक्षर capital करता है।"},
        {"q": "`pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")` को शब्द `pending` मिलता है। क्या होता है?", "why": "coerce हर non-number को NaN बना देता है, इसलिए coerce करने से पहले शब्द देखिए।"},
        {"q": "8 batches: दो में dissolution नहीं है और एक अलग batch में hardness नहीं। `qc.dropna()` कितनी rows रखता है?", "why": "खाली dropna() किसी भी column में gap वाली row हटाता है: तीन rows जाती हैं, पाँच बचती हैं।"},
        {"q": "कौन-सी line हर उस batch को रखती है जिसका dissolution result है, चाहे उसका hardness missing हो?", "why": "subset से dropna सिर्फ़ आपके बताए columns देखता है।"},
        {"q": "B107 का hardness कभी मापा नहीं गया। Batch record में आपको क्या करना चाहिए?", "why": "भरी हुई value अनुमान है। Record में वह गढ़ा हुआ data है; सिर्फ़ analysis copy में भरिए, और बताइए।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 4.4 · Data cleaning",
        "children": [
            {"label": "Duplicates", "children": [{"label": "duplicated().sum()"}, {"label": "drop_duplicates()"}, {"label": "subset=[\"batch\"]"}]},
            {"label": "Text", "children": [{"label": ".str.strip()"}, {"label": ".str.title()"}, {"label": "unique() से check"}]},
            {"label": "Numbers", "children": [{"label": "शब्द पर astype fail"}, {"label": "to_numeric(errors=\"coerce\")"}, {"label": "शब्द → NaN"}]},
            {"label": "dropna()", "children": [{"label": "कोई भी gap → row गई"}, {"label": "subset=[\"col\"]"}, {"label": "mean() NaN छोड़ता है"}]},
            {"label": "fillna()", "children": [{"label": "Value, mean, median"}, {"label": "सिर्फ़ analysis copy"}, {"label": "Record में कभी नहीं"}]},
        ],
    },
    "summary": [
        "**Cleaning** table की problems को code में ठीक करता है, ताकि हर बदलाव record रहे और अगली file पर दोहराया जा सके।",
        "`duplicated().sum()` दोहराई rows गिनता है और `drop_duplicates()` उन्हें हटाता है; पहले text साफ़ कीजिए ताकि copies match करें।",
        "`.str.strip().str.title()` text column की हर value को एक spelling देता है; `list(column.unique())` से check कीजिए।",
        "`pd.to_numeric(column, errors=\"coerce\")` text column को numbers में बदलता है, और हर शब्द को `NaN` में — इसलिए पहले शब्द देखिए।",
        "`dropna(subset=[...])` ज़रूरी values के बिना वाली rows हटाता है; `fillna()` अनुमान भरता है, जो analysis copy में ठीक है और QC record में कभी नहीं।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ನಿಜವಾದ files ಕೊಳಕಾಗಿ ಬರುತ್ತವೆ",
        "md": "4.3 ನಲ್ಲಿ QC lab ನ file inspect ಮಾಡಿ ಅದರಲ್ಲಿ ಏನು ತಪ್ಪಿದೆ ಅಂತ ಕಂಡುಹಿಡಿದಿರಿ. ಇವತ್ತು ಹೊಸ file ಬಂದಿದೆ, ನಿಜವಾದ file ನಲ್ಲಿ ಇರುವ ಎಲ್ಲಾ problems ಅದರಲ್ಲಿವೆ. ಒಂದು batch ಎರಡು ಸಲ type ಆಗಿದೆ. ಒಂದು drug ಹೆಸರು ಸಣ್ಣ ಅಕ್ಷರಗಳಲ್ಲಿದೆ, ಇನ್ನೊಂದರ ನಂತರ space ಇದೆ, ಹಾಗಾಗಿ pandas ಗೆ ಮೂರು drugs ಬದಲು ಐದು ಕಾಣುತ್ತವೆ. Dissolution column ನಲ್ಲಿ `pending` ಅನ್ನುವ ಪದ ಇದೆ, ಹಾಗಾಗಿ pandas ಇಡೀ column ಅನ್ನು text ಆಗಿ ಓದಿತು. ಮತ್ತು ಎರಡು cells ಖಾಲಿ.\n\nಇವುಗಳಲ್ಲಿ ಯಾವುದೂ error ಕೊಡಲ್ಲ. ಪ್ರತಿಯೊಂದೂ ಸದ್ದಿಲ್ಲದೆ ಉತ್ತರ ಬದಲಿಸುತ್ತೆ: duplicate ಒಂದು batch ಅನ್ನು ಎರಡು ಸಲ ಎಣಿಸುತ್ತೆ, spellings ಒಂದು drug ಅನ್ನು ಎರಡಾಗಿ ಒಡೆಯುತ್ತವೆ, text ನಿಮಗೆ average ತೆಗೆಯಲೇ ಬಿಡಲ್ಲ.\n\n**Cleaning** ಅಂದರೆ ಇವನ್ನು code ನಲ್ಲಿ ಸರಿಪಡಿಸುವುದು, ಪ್ರತಿ problem ಗೆ ಒಂದು line, fix record ಆಗಿ ಉಳಿಯಲಿ ಮತ್ತು ಮುಂದಿನ ತಿಂಗಳ file ಮೇಲೆ ಮತ್ತೆ ನಡೆಸಬಹುದು ಅಂತ.",
    },
    "learn": [
        "**duplicated()** ಮತ್ತು **drop_duplicates()** ಇಂದ ಪುನರಾವರ್ತಿತ rows ಹುಡುಕಿ ತೆಗೆಯುವುದು ಹೇಗೆ",
        "**.str.strip()** ಮತ್ತು **.str.title()** ಇಂದ text ಸ್ವಚ್ಛ ಮಾಡಿ ಪ್ರತಿ drug ಗೆ ಒಂದೇ spelling ಕೊಡುವುದು ಹೇಗೆ",
        "**pd.to_numeric()** ಪದಗಳಿರುವ column ಅನ್ನು numbers ಆಗಿ ಹೇಗೆ ಬದಲಿಸುತ್ತೆ, ಮತ್ತು ಆ ಪದಗಳಿಗೆ ಏನಾಗುತ್ತೆ",
        "**dropna()** ಮತ್ತು **fillna()** ಇಂದ **missing values** ನಿಭಾಯಿಸುವುದು ಹೇಗೆ, ಮತ್ತು value ತುಂಬುವುದು ಯಾವಾಗ ನಿಷಿದ್ಧ",
    ],
    "explanation": [
        {
            "heading": "ಒಂದು file ನಲ್ಲಿ ನಾಲ್ಕು problems",
            "md": "ಬಂದ ಹಾಗೇ ಇರುವ file ಇದು. ಇಡೀ print ಮಾಡುವಷ್ಟು ಚಿಕ್ಕದು, ಮತ್ತು ಎರಡನೇ print ಅದರಲ್ಲಿರುವ ಪ್ರತಿ ಬೇರೆ drug ಹೆಸರನ್ನು ತೋರಿಸುತ್ತೆ.\n\n" + E.C_LOOK + "\n" + E.O_LOOK + "\n\nProblems ಎಣಿಸಿ:\n\n1. **ಒಂದು duplicate.** Rows 3 ಮತ್ತು 4 ಒಂದೇ batch, B104, ಎರಡು ಸಲ type ಆಗಿದೆ.\n2. **ಅಸ್ತವ್ಯಸ್ತ text.** `paracetamol` ನಲ್ಲಿ ಸಣ್ಣ p ಇದೆ, `Metformin ` ನಂತರ space ಇದೆ — ಅದು list ನ quotes ಒಳಗೆ ಮಾತ್ರ ಕಾಣುತ್ತೆ. pandas ಗೆ ಇವು ಬೇರೆ drugs, ಹಾಗಾಗಿ ಮೂರು drugs ಗೆ ಐದು ಹೆಸರುಗಳು.\n3. **Number column ನಲ್ಲಿ ಒಂದು ಪದ.** B105 ನ dissolution `pending`: test ಇನ್ನೂ ಆಗಿಲ್ಲ. ಆ ಒಂದು ಪದದಿಂದ ಇಡೀ column text, ಮತ್ತು ಅದರ numbers 4.3 ರ float columns ನಲ್ಲಿದ್ದ `.0` ಇಲ್ಲದೆ print ಆಗುತ್ತವೆ.\n4. **Missing values.** B106 ಗೆ dissolution result ಇಲ್ಲ, B107 ಗೆ hardness ಇಲ್ಲ: `NaN`.\n\nಉಳಿದ lesson ಇವನ್ನು ಇದೇ ಕ್ರಮದಲ್ಲಿ ಸರಿಪಡಿಸುತ್ತೆ.",
            "callout": {"title": "Data cleaning", "md": "**Data cleaning** ಅಂದರೆ dataset ನ problems — duplicates, ಹೊಂದಾಣಿಕೆಯಿಲ್ಲದ text, ತಪ್ಪು types ಮತ್ತು missing values — analyse ಮಾಡುವ ಮೊದಲು ಸರಿಪಡಿಸುವುದು. ಕೈಯಿಂದ file edit ಮಾಡದೆ code ನಲ್ಲಿ ಮಾಡಿದರೆ ಪ್ರತಿ ಬದಲಾವಣೆಯ record ಉಳಿಯುತ್ತೆ, ಮತ್ತು ಅದೇ program ಮುಂದಿನ ತಿಂಗಳ file ಅನ್ನೂ ಸ್ವಚ್ಛ ಮಾಡುತ್ತೆ."},
        },
        {
            "heading": "Duplicates: duplicated() ಮತ್ತು drop_duplicates()",
            "md": "`duplicated()` ಹಿಂದಿನ row ನ ನಿಖರ copy ಆಗಿರುವ ಪ್ರತಿ row ಅನ್ನು True ಅಂತ ಗುರುತಿಸುತ್ತೆ, ಹಾಗಾಗಿ `.sum()` copies ಎಣಿಸುತ್ತೆ. `drop_duplicates()` ಅವು ಇಲ್ಲದ table ಕೊಡುತ್ತೆ, ಮೊದಲನೆಯದನ್ನು ಉಳಿಸಿಕೊಂಡು.\n\n" + E.C_DUP + "\n" + E.O_DUP + "\n\nಒಂಬತ್ತು rows ಎಂಟು ಆದವು. ಕೊನೆಯ print ನ index ನೋಡಿ: 6, 7, 8 — ಇಡೀ table print ಮಾಡಿದರೆ label 4 ಇಲ್ಲ ಅಂತ ಕಾಣುತ್ತೆ. pandas ಪ್ರತಿ row ನ ಮೂಲ label ಉಳಿಸುತ್ತೆ, ಹಾಗಾಗಿ numbers ಈಗ 0 ಇಂದ 7 ರವರೆಗೆ gap ಇಲ್ಲದೆ ಸಾಗಲ್ಲ. ಪರವಾಗಿಲ್ಲ; labels ಹೆಸರುಗಳು, positions ಅಲ್ಲ.\n\nಹೆಚ್ಚಿನ pandas methods ತರಹ, `drop_duplicates()` `qc` ಅನ್ನು ಬದಲಿಸಲ್ಲ. ಅದು ನಿಮಗೆ ಹೊಸ table ಕೊಡುತ್ತೆ, ಮತ್ತು `qc = ...` ಅದನ್ನು ಉಳಿಸುತ್ತೆ.",
            "callout": {"title": "ನಿಖರ copies ಮಾತ್ರ", "md": "`drop_duplicates()` **ಪ್ರತಿ** column match ಆದರೆ ಮಾತ್ರ row ತೆಗೆಯುತ್ತೆ. B104 ಎರಡನೇ ಸಲ `metformin` ಅಂತ type ಆಗಿದ್ದರೆ, ಅದು copy ಅಂತ ಎಣಿಕೆಯಾಗುತ್ತಿರಲಿಲ್ಲ. ಹಾಗಾಗಿ ಮೊದಲು text ಸ್ವಚ್ಛ ಮಾಡಿ, ಕೆಳಗಿನ walkthrough ಮಾಡುವ ಹಾಗೆ. ಉಳಿದದ್ದು ಏನೇ ಬೇರೆ ಇರಲಿ, ಒಂದೇ batch number ನ ಪ್ರತಿ ಪುನರಾವರ್ತನೆಯನ್ನು duplicate ಅಂತ ಪರಿಗಣಿಸಲು `qc.drop_duplicates(subset=[\"batch\"])` ಬಳಸಿ."},
        },
        {
            "heading": "Text ಸ್ವಚ್ಛ ಮಾಡಿ: .str.strip() ಮತ್ತು .str.title()",
            "md": "Python strings ಗೆ `strip()` ಮತ್ತು `title()` ಇವೆ, Unit I ಇಂದ. Column string ಅಲ್ಲ, ಆದರೆ ಅದರ `.str` ಭಾಗ ಒಂದು string method ಅನ್ನು ಅದರ **ಪ್ರತಿ value** ಮೇಲೆ ಒಟ್ಟಿಗೆ ನಡೆಸುತ್ತೆ.\n\n" + E.C_TEXT + "\n" + E.O_TEXT + "\n\n`.str.strip()` ಪ್ರತಿ ಹೆಸರಿನ ಆರಂಭ ಮತ್ತು ಕೊನೆಯ spaces ತೆಗೆಯುತ್ತೆ, ಹಾಗಾಗಿ `Metformin ` `Metformin` ಆಗುತ್ತೆ. `.str.title()` ಪ್ರತಿ ಪದದ ಮೊದಲ ಅಕ್ಷರವನ್ನು capital ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ `paracetamol` `Paracetamol` ಆಗುತ್ತೆ. ಐದು ಹೆಸರುಗಳು ಮೂರು ನಿಜವಾದ drugs ಆಗುತ್ತವೆ, ಮತ್ತು duplicate ತೆಗೆದ ಮೇಲೆ `value_counts()` ನಿಜವಾಗಿ ಇರುವುದನ್ನೇ ಎಣಿಸುತ್ತೆ: ನಾಲ್ಕು Paracetamol batches, ಮೂರು Metformin, ಒಂದು Amoxicillin.\n\nಫಲಿತಾಂಶವನ್ನು `qc[\"drug\"] = ...` ಇಂದ ಅದೇ column ಗೆ ಹಿಂದಿರುಗಿಸಲಾಗುತ್ತೆ; ಅದಿಲ್ಲದೆ ಸ್ವಚ್ಛ ಹೆಸರುಗಳು ಒಮ್ಮೆ print ಆಗಿ ಕಳೆದುಹೋಗುತ್ತಿದ್ದವು.",
            "callout": {"title": ".str accessor", "md": "`column.str.method()` text column ನ ಪ್ರತಿ value ಮೇಲೆ string method ನಡೆಸಿ ಹೊಸ column ಕೊಡುತ್ತೆ. `.str.strip()`, `.str.lower()`, `.str.upper()`, `.str.title()` ಮತ್ತು `.str.replace(\"old\", \"new\")` ಹೆಚ್ಚಾಗಿ ಬಳಸುವಂಥವು."},
        },
        {
            "heading": "Number column ನಲ್ಲಿ ಪದಗಳು: pd.to_numeric()",
            "md": "`dissolution` ಒಂದು ಪದದಿಂದಾಗಿ text. `pd.to_numeric()` column ಅನ್ನು numbers ಆಗಿ ಬದಲಿಸುತ್ತೆ, ಮತ್ತು `errors=\"coerce\"` number ಅಲ್ಲದ್ದನ್ನು ಏನು ಮಾಡಬೇಕು ಅಂತ ಹೇಳುತ್ತೆ: ಅದನ್ನು `NaN` ಮಾಡು.\n\n" + E.C_NUM + "\n" + E.O_NUM + "\n\nColumn ಈಗ `float64`, ಹಾಗಾಗಿ ಅದರ average ತೆಗೆಯಬಹುದು. Label 5 ನಲ್ಲಿದ್ದ `pending` ಈಗ `NaN`, ಹಾಗಾಗಿ column ನಲ್ಲಿ **ಎರಡು** missing values: B105 ದು, ಇನ್ನೂ test ಆಗಿಲ್ಲ, ಮತ್ತು B106 ದು, file ನಲ್ಲಿ ಖಾಲಿ ಇತ್ತು.\n\n`errors=\"coerce\"` ಇಲ್ಲದೆ `pd.to_numeric()` `pending` ನಲ್ಲಿ error ಕೊಟ್ಟು ನಿಲ್ಲುತ್ತೆ, `astype(float)` ಕೂಡ. ಆ error ಉಪಯುಕ್ತ: ದಾರಿಗೆ ಅಡ್ಡ ಬಂದ ಪದ ಯಾವುದು ಅಂತ ನಿಖರವಾಗಿ ಹೇಳುತ್ತೆ.",
            "callout": {"title": "Coerce ಮಾಡುವ ಮೊದಲು ನೋಡಿ", "md": "`errors=\"coerce\"` **ಪ್ರತಿ** non-number ಅನ್ನು `NaN` ಮಾಡುತ್ತೆ, ಅರ್ಥ ಇದ್ದವನ್ನೂ ಸೇರಿ. `pending` ಅಂದರೆ \"test ಆಗಿಲ್ಲ\"; `<LOQ` ಅಂದರೆ \"limit of quantitation ಗಿಂತ ಕಡಿಮೆ\", ಅದು ನಿಜವಾದ result. ಮೊದಲು column ನ `unique()` values print ಮಾಡಿ, ಎಲ್ಲವೂ ಖಾಲಿ ಆಗುವ ಮೊದಲು ಪ್ರತಿ ಪದದ ಬಗ್ಗೆ ತೀರ್ಮಾನಿಸಿ."},
        },
        {
            "heading": "Missing values, ಮೊದಲ ಆಯ್ಕೆ: dropna()",
            "md": "Dissolution column ಬದಲಿಸಿ duplicate ತೆಗೆದ ಮೇಲೆ ಮೂರು gaps ಉಳಿದಿವೆ. `dropna()` gaps ಇರುವ rows ತೆಗೆಯುತ್ತೆ.\n\n" + E.C_DROP + "\n" + E.O_DROP + "\n\n`qc.dropna()` **ಯಾವುದೇ** column ನಲ್ಲಿ gap ಇರುವ ಪ್ರತಿ row ತೆಗೆಯುತ್ತೆ, 8 ರಲ್ಲಿ 5 batches ಮಾತ್ರ ಉಳಿಯುತ್ತವೆ. B107 ಕೂಡ ಹೋಯಿತು, ಅದರ dissolution result, 83, ಸಂಪೂರ್ಣ ಸರಿ ಇದ್ದರೂ; ಅದರ hardness ಮಾತ್ರ missing ಇತ್ತು. `dropna(subset=[\"dissolution\"])` ಆ column ಅನ್ನು ಮಾತ್ರ ನೋಡಿ test ಆದ ಎಲ್ಲಾ 6 batches ಉಳಿಸುತ್ತೆ.\n\nಕೊನೆಯ ಎರಡು lines ಒಂದೇ mean ಕೊಡುತ್ತವೆ. pandas ನ `mean()` `NaN` ಅನ್ನು ಮೊದಲೇ ಬಿಡುತ್ತೆ, ಹಾಗಾಗಿ column ನ average ಗೆ ಏನನ್ನೂ drop ಮಾಡುವ ಅಗತ್ಯ ಇಲ್ಲ. **ಎಣಿಕೆ** ಮುಖ್ಯವಾದಾಗ — \"6 batches tested\" — ಅಥವಾ ಉಳಿಸುವ ಪ್ರತಿ row ಪೂರ್ಣವಾಗಿರಬೇಕಾದಾಗ `dropna()` ಬೇಕು.",
            "callout": {"title": "ಆದಷ್ಟು ಕಡಿಮೆ drop ಮಾಡಿ", "md": "ನಿಮಗೆ ಯಾವ column ಬೇಕು ಅಂತ ಯಾವಾಗಲೂ ಕೇಳಿ. `dropna(subset=[\"column\"])` **ಆ** value ಇಲ್ಲದ rows ಮಾತ್ರ ತೆಗೆಯುತ್ತೆ; ಖಾಲಿ `dropna()` row ನಲ್ಲಿ ಬೇರೆಲ್ಲೋ gap ಇರುವುದರಿಂದ ಒಳ್ಳೆಯ results ಎಸೆಯುತ್ತೆ."},
        },
        {
            "heading": "Missing values, ಎರಡನೇ ಆಯ್ಕೆ: fillna()",
            "md": "Row ತೆಗೆಯುವ ಬದಲು `fillna()` ಅದರ gaps ಗೆ ಒಂದು value ತುಂಬುತ್ತೆ. ಸಾಮಾನ್ಯ ಆಯ್ಕೆ column ನ median, ನಡುವಿನ value, ಅಸಾಮಾನ್ಯ batch mean ಅನ್ನು ಎಳೆದ ಹಾಗೆ ಇದನ್ನು ಎಳೆಯಲು ಆಗಲ್ಲ.\n\n" + E.C_FILL + "\n" + E.O_FILL + "\n\nಉಳಿದ ಏಳು batches ನ median hardness 6.3 kp, ಮತ್ತು B107 ನ gap ನಲ್ಲಿ ಈಗ 6.3 ಇದೆ. Hardness ನಲ್ಲಿ gap ಇಲ್ಲ, ಹಾಗಾಗಿ value ಬೇಕಾದ calculation ಗೆ ಪ್ರತಿ row ಹೋಗಬಹುದು. ಮೇಲೆ B106 ನೋಡಿ: ಅದರ dissolution ಇನ್ನೂ `NaN`, ಯಾಕೆಂದರೆ hardness column ಮಾತ್ರ ತುಂಬಲಾಯಿತು.\n\nಯಾವುದೇ value ತುಂಬಬಹುದು: ಖಾಲಿ ಅಂದರೆ ನಿಜವಾಗಿ ಸೊನ್ನೆ ಆಗಿರುವ stock count ಗೆ `fillna(0)`, text column ಗೆ `fillna(\"not recorded\")`, ಅಥವಾ mean.",
            "callout": {"title": "QC record ನಲ್ಲಿ result ಎಂದೂ ತುಂಬಬೇಡಿ", "md": "6.3 ಒಂದು ಅಂದಾಜು. B107 ನ hardness ಯಾರೂ ಅಳೆದಿಲ್ಲ. Batch record ಅಥವಾ regulator ಓದಬಹುದಾದ report ನಲ್ಲಿ ತುಂಬಿದ number ಕಲ್ಪಿತ data ಮತ್ತು data-integrity failure: ಪ್ರಾಮಾಣಿಕ entry missing, ಮತ್ತು batch ಮತ್ತೆ test ಆಗುತ್ತೆ. `fillna()` ಅನ್ನು analysis ಗಾಗಿ ಮಾಡಿದ copy ಮೇಲೆ ಮಾತ್ರ ಬಳಸಿ, chart ಅಥವಾ trend ತರಹ, ಮತ್ತು values ತುಂಬಿದ್ದೀರಿ ಮತ್ತು ಹೇಗೆ ಅಂತ report ನಲ್ಲಿ ಹೇಳಿ."},
        },
    ],
    "walkthrough": {
        "intro": "ಈ program QC lab ನ file ಅನ್ನು ಶುರುವಿನಿಂದ ಕೊನೆಯವರೆಗೆ ಸ್ವಚ್ಛ ಮಾಡುತ್ತೆ — ಹೆಸರುಗಳು, numbers, duplicate — ನಂತರ ಇನ್ನೂ ಏನು missing ಅಂತ ಹೇಳಿ ಸ್ವಚ್ಛ copy save ಮಾಡುತ್ತೆ.",
        "keyTerms": [
            {"meaning": "ಹಿಂದಿನ row ನ ನಿಖರ copy ಆಗಿರುವ rows ಇಲ್ಲದ table."},
            {"meaning": "Text column ನ ಪ್ರತಿ value ನ ತುದಿಗಳ spaces ತೆಗೆಯುವುದು / ಪ್ರತಿ ಪದ capital ಮಾಡುವುದು."},
            {"meaning": "Column ಅನ್ನು numbers ಆಗಿ ಬದಲಿಸುವುದು; number ಅಲ್ಲದ್ದು NaN ಆಗುತ್ತೆ."},
            {"meaning": "List ನ columns ನಲ್ಲಿ value ಇಲ್ಲದ rows ಇಲ್ಲದ table."},
            {"meaning": "ಪ್ರತಿ NaN ಅನ್ನು ಆ value ಇಂದ ಬದಲಿಸಿದ column."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors ಇಡೀ column ಅನ್ನು ಒಂದೇ value ತರಹ ನೋಡುವುದರಿಂದ ಬರುತ್ತವೆ.",
        "examples": [
            {"title": "ಪದ ಇರುವ column ಅನ್ನು ಬದಲಿಸುವುದು", "md": "`astype(float)` ಪ್ರತಿ value ಬದಲಿಸಬೇಕು, ಮತ್ತು `pending` number ಅಲ್ಲ. Message ತಡೆದ ಪದದ ಹೆಸರು ಹೇಳುತ್ತೆ, ಮೊದಲು ತಿಳಿಯಬೇಕಾದದ್ದು ಅದೇ. ಆ ಪದದ ಅರ್ಥ ಏನು ಅಂತ ತೀರ್ಮಾನಿಸಿ; ಅದು ಖಾಲಿ ಆಗಬೇಕಾದರೆ `pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")` ಬಳಸಿ."},
            {"title": ".str ಇಲ್ಲದೆ string method", "md": "`strip()` ಒಂದೇ string ಗೆ ಸೇರಿದ್ದು, ಮತ್ತು `qc[\"drug\"]` ಇಡೀ column, ಒಂದು Series. Method ಪ್ರತಿ value ಮೇಲೆ ನಡೆಯಲಿ ಅಂತ ನಡುವೆ `.str` ಹಾಕಿ: `qc[\"drug\"].str.strip()`."},
        ],
    },
    "mistakes": [
        {"mistake": "`qc.dropna()` ಅಥವಾ `qc.drop_duplicates()` ಅನ್ನು ಒಂಟಿ line ನಲ್ಲಿ ಬರೆಯುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ `isna().sum()` ಮತ್ತು `shape` ಏನೂ ಬದಲಾಗಿಲ್ಲ ಅಂತ ತೋರಿಸುತ್ತವೆ", "fix": "ಈ methods **ಹೊಸ** table ಕೊಡುತ್ತವೆ. ಅದನ್ನು ಉಳಿಸಿ: `qc = qc.dropna(subset=[\"dissolution\"])`."},
        {"mistake": "ಒಂದೇ column ಮುಖ್ಯವಾದಾಗಲೂ ಖಾಲಿ `dropna()` ಬಳಸುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಒಳ್ಳೆಯ results ಇರುವ batches ಮಾಯ: 8 ಇಂದ 5", "fix": "Column ಹೆಸರು ಕೊಡಿ: `dropna(subset=[\"dissolution\"])` ಆ value ಇಲ್ಲದ rows ಮಾತ್ರ ತೆಗೆಯುತ್ತೆ."},
        {"mistake": "`.str.title()` ಇಂದ ಸ್ವಚ್ಛ ಮಾಡಿ `.str.strip()` ಮಾಡದಿರುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ `value_counts()` ನಲ್ಲಿ `Metformin` ಇನ್ನೂ ಎರಡು ಸಲ", "fix": "ಹಿಂದಿನ space table ನಲ್ಲಿ ಕಾಣಲ್ಲ. ಮೊದಲು strip, ನಂತರ case: `.str.strip().str.title()`, ಮತ್ತು `list(column.unique())` ಇಂದ check ಮಾಡಿ."},
        {"mistake": "Record ನಲ್ಲಿ missing QC results ಅನ್ನು mean ಅಥವಾ median ಇಂದ ತುಂಬುವುದು", "see": "Error ಇಲ್ಲ, report ಪೂರ್ಣವಾಗಿ ಕಾಣುತ್ತೆ — ಯಾರೂ ಅಳೆಯದ numbers ಜೊತೆ", "fix": "Missing result ಅನ್ನು missing ಆಗಿಯೇ ಬಿಡಿ, retest ಮಾಡಿ. Analysis copy ನಲ್ಲಿ ಮಾತ್ರ ತುಂಬಿ, ಮತ್ತು ಹೇಳಿ."},
    ],
    "tasks": [
        {"title": "Duplicate ತೆಗೆಯಿರಿ", "md": "**ಎಷ್ಟು** rows duplicate ಅಂತ print ಮಾಡಿ, ನಂತರ ಅವನ್ನು ತೆಗೆದು ಫಲಿತಾಂಶ `qc` ನಲ್ಲಿ ಉಳಿಸಿ, ಹೊಸ **shape** print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["duplicated() ಪ್ರತಿ copy ಗೆ True ಕೊಡುತ್ತೆ; .sum() Trues ಎಣಿಸುತ್ತೆ.", "print(qc.duplicated().sum()), ನಂತರ qc = qc.drop_duplicates(), ನಂತರ print(qc.shape)"]},
        {"title": "ಪ್ರತಿ drug ಗೆ ಒಂದು spelling", "md": "Starter ಹೆಸರುಗಳನ್ನು ಬಂದ ಹಾಗೇ print ಮಾಡುತ್ತೆ. **drug** column ಸ್ವಚ್ಛ ಮಾಡಿ, ತುದಿಗಳ spaces ಹೋಗಲಿ ಮತ್ತು ಪ್ರತಿ ಹೆಸರು capital ಅಕ್ಷರದಿಂದ ಶುರುವಾಗಲಿ. ನಂತರ ಬೇರೆ ಹೆಸರುಗಳ list ಅನ್ನು ಮತ್ತೆ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["qc[\"drug\"] ಮೇಲೆ .str.strip() ಮತ್ತು .str.title() ಬಳಸಿ, ಫಲಿತಾಂಶವನ್ನು ಮತ್ತೆ qc[\"drug\"] ಗೆ ಹಾಕಿ.", "qc[\"drug\"] = qc[\"drug\"].str.strip().str.title(), ನಂತರ print(list(qc[\"drug\"].unique()))"]},
        {"title": "Dissolution ಅನ್ನು number ಮಾಡಿ", "md": "**dissolution** column ಅನ್ನು numbers ಆಗಿ ಬದಲಿಸಿ, number ಅಲ್ಲದ್ದನ್ನು `NaN` ಮಾಡಿ. ನಂತರ column ನ **type** ಮತ್ತು ಅದರಲ್ಲಿ ಎಷ್ಟು values **missing** ಅಂತ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\"), ಮತ್ತೆ qc[\"dissolution\"] ಗೆ ಹಾಕಿ.", "ನಂತರ print(qc[\"dissolution\"].dtype) ಮತ್ತು print(qc[\"dissolution\"].isna().sum())"],
         "solutionNote": "ಎರಡು missing, ಒಂದಲ್ಲ: ಖಾಲಿ cell, ಮತ್ತು coerce NaN ಮಾಡಿದ `pending`. ಯಾವುದು ಯಾವುದು ಅಂತ ತಿಳಿಯುವುದು ಮುಖ್ಯ — B105 ಇನ್ನೂ test ಆಗಬೇಕು."},
        {"title": "Chart ಗಾಗಿ hardness gap ತುಂಬಿ", "md": "ನೀವು hardness chart ಮಾಡುತ್ತಿದ್ದೀರಿ, ಅದರಲ್ಲಿ ಪ್ರತಿ batch ಗೆ value ಬೇಕು. Duplicate ಈಗಾಗಲೇ ತೆಗೆಯಲಾಗಿದೆ. **median** hardness ಕಂಡುಹಿಡಿದು print ಮಾಡಿ, gap ಅನ್ನು ಅದರಿಂದ ತುಂಬಿ, ಇನ್ನೂ ಎಷ್ಟು hardness values missing ಅಂತ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["middle = qc[\"hardness\"].median()", "qc[\"hardness\"] = qc[\"hardness\"].fillna(middle), ನಂತರ print(qc[\"hardness\"].isna().sum())"],
         "solutionNote": "ಮೊದಲು duplicate ತೆಗೆದರೆ median 6.3; B104 ಎರಡು ಸಲ ಇರಲು ಬಿಟ್ಟರೆ 6.45 ಆಗುತ್ತೆ. Cleaning ನ ಕ್ರಮ numbers ಬದಲಿಸುತ್ತೆ. ಮತ್ತು chart ನ caption ಒಂದು point ಅಂದಾಜು ಅಂತ ಹೇಳಬೇಕು."},
    ],
    "quiz": [
        {"q": "`qc.drop_duplicates()` ಯಾವ rows ತೆಗೆಯುತ್ತೆ?", "why": "ಅದು ನಿಖರ copies ತೆಗೆದು ಮೊದಲನೆಯದನ್ನು ಉಳಿಸುತ್ತೆ. ಒಂದೇ column ಹೋಲಿಸಲು subset=[\"batch\"] ಬಳಸಿ."},
        {"q": "Drug column ನಲ್ಲಿ `\" paracetamol \"` value ಇದೆ. `.str.strip().str.title()` ಅದನ್ನು ಏನು ಮಾಡುತ್ತೆ?", "why": "strip ಎರಡೂ ತುದಿಗಳ spaces ತೆಗೆಯುತ್ತೆ; title ಪ್ರತಿ ಪದದ ಮೊದಲ ಅಕ್ಷರ capital ಮಾಡುತ್ತೆ."},
        {"q": "`pd.to_numeric(qc[\"dissolution\"], errors=\"coerce\")` ಗೆ `pending` ಪದ ಸಿಗುತ್ತೆ. ಏನಾಗುತ್ತೆ?", "why": "coerce number ಅಲ್ಲದ್ದನ್ನೆಲ್ಲಾ NaN ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ coerce ಮಾಡುವ ಮೊದಲು ಪದಗಳನ್ನು ನೋಡಿ."},
        {"q": "8 batches: ಎರಡಕ್ಕೆ dissolution ಇಲ್ಲ, ಬೇರೆ ಒಂದಕ್ಕೆ hardness ಇಲ್ಲ. `qc.dropna()` ಎಷ್ಟು rows ಉಳಿಸುತ್ತೆ?", "why": "ಖಾಲಿ dropna() ಯಾವುದೇ column ನಲ್ಲಿ gap ಇರುವ row ತೆಗೆಯುತ್ತೆ: ಮೂರು rows ಹೋಗುತ್ತವೆ, ಐದು ಉಳಿಯುತ್ತವೆ."},
        {"q": "Hardness missing ಆಗಿದ್ದರೂ dissolution result ಇರುವ ಪ್ರತಿ batch ಅನ್ನು ಯಾವ line ಉಳಿಸುತ್ತೆ?", "why": "subset ಇಂದ dropna ನೀವು ಕೊಡುವ columns ಮಾತ್ರ ನೋಡುತ್ತೆ."},
        {"q": "B107 ನ hardness ಎಂದೂ ಅಳೆದಿಲ್ಲ. Batch record ನಲ್ಲಿ ನೀವು ಏನು ಮಾಡಬೇಕು?", "why": "ತುಂಬಿದ value ಅಂದಾಜು. Record ನಲ್ಲಿ ಅದು ಕಲ್ಪಿತ data; analysis copy ನಲ್ಲಿ ಮಾತ್ರ ತುಂಬಿ, ಮತ್ತು ಹೇಳಿ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 4.4 · Data cleaning",
        "children": [
            {"label": "Duplicates", "children": [{"label": "duplicated().sum()"}, {"label": "drop_duplicates()"}, {"label": "subset=[\"batch\"]"}]},
            {"label": "Text", "children": [{"label": ".str.strip()"}, {"label": ".str.title()"}, {"label": "unique() ಇಂದ check"}]},
            {"label": "Numbers", "children": [{"label": "ಪದದ ಮೇಲೆ astype fail"}, {"label": "to_numeric(errors=\"coerce\")"}, {"label": "ಪದ → NaN"}]},
            {"label": "dropna()", "children": [{"label": "ಯಾವುದೇ gap → row ಹೋಯಿತು"}, {"label": "subset=[\"col\"]"}, {"label": "mean() NaN ಬಿಡುತ್ತೆ"}]},
            {"label": "fillna()", "children": [{"label": "Value, mean, median"}, {"label": "Analysis copy ಮಾತ್ರ"}, {"label": "Record ನಲ್ಲಿ ಎಂದೂ ಇಲ್ಲ"}]},
        ],
    },
    "summary": [
        "**Cleaning** table ನ problems ಅನ್ನು code ನಲ್ಲಿ ಸರಿಪಡಿಸುತ್ತೆ, ಪ್ರತಿ ಬದಲಾವಣೆ record ಆಗಿ ಉಳಿದು ಮುಂದಿನ file ಮೇಲೆ ಪುನರಾವರ್ತಿಸಬಹುದು.",
        "`duplicated().sum()` ಪುನರಾವರ್ತಿತ rows ಎಣಿಸುತ್ತೆ ಮತ್ತು `drop_duplicates()` ಅವನ್ನು ತೆಗೆಯುತ್ತೆ; copies match ಆಗಲಿ ಅಂತ ಮೊದಲು text ಸ್ವಚ್ಛ ಮಾಡಿ.",
        "`.str.strip().str.title()` text column ನ ಪ್ರತಿ value ಗೆ ಒಂದೇ spelling ಕೊಡುತ್ತೆ; `list(column.unique())` ಇಂದ check ಮಾಡಿ.",
        "`pd.to_numeric(column, errors=\"coerce\")` text column ಅನ್ನು numbers ಆಗಿ, ಮತ್ತು ಪ್ರತಿ ಪದವನ್ನು `NaN` ಆಗಿ ಬದಲಿಸುತ್ತೆ — ಹಾಗಾಗಿ ಮೊದಲು ಪದಗಳನ್ನು ನೋಡಿ.",
        "`dropna(subset=[...])` ಬೇಕಾದ values ಇಲ್ಲದ rows ತೆಗೆಯುತ್ತೆ; `fillna()` ಅಂದಾಜು ತುಂಬುತ್ತೆ, ಅದು analysis copy ನಲ್ಲಿ ಸರಿ, QC record ನಲ್ಲಿ ಎಂದೂ ಇಲ್ಲ.",
    ],
}

NARR = {
    "hi": [
        "यह program QC lab की बिखरी file लेता है, हर line में एक problem ठीक करता है, और एक साफ़ copy save करता है।",
        "File का text: नौ rows, जिनमें दोहराया B एक सौ चार, दो बिखरे drug names, शब्द pending, और दो खाली cells। Lines पंद्रह से अठारह उसे save करके q c में पढ़ती हैं।",
        "पहले नाम। str dot strip भटके spaces हटाता है, str dot title हर शब्द capital करता है, और नतीजा वापस drug column में जाता है।",
        "to numeric, errors coerce के साथ, dissolution को number column बनाता है। शब्द pending NaN बन जाता है।",
        "drop duplicates दूसरा B एक सौ चार हटाता है। नाम पहले साफ़ हो चुके थे, इसलिए अलग spelling वाली copy भी बच नहीं सकती थी।",
        "आठ batches, हर एक एक बार गिना हुआ।",
        "value counts अब पाँच नहीं, तीन drugs पाता है: चार Paracetamol, तीन Metformin, एक Amoxicillin।",
        "दो dissolution results और एक hardness result missing हैं। Cleaning उन्हें पैदा नहीं करता; उन्हें दिखाई देने लायक बनाता है।",
        "dropna, subset dissolution के साथ, उन छह batches को रखता है जिनका dissolution result है, और कुछ और नहीं खोता।",
        "छह batches tested, और mean dissolution पचासी point छह सात percent।",
        "आखिर में, to csv साफ़ table को नए नाम से save करता है। Raw file ठीक वैसी ही रहती है जैसी lab ने भेजी।",
    ],
    "kn": [
        "ಈ program QC lab ನ ಅಸ್ತವ್ಯಸ್ತ file ತೆಗೆದುಕೊಂಡು, ಪ್ರತಿ line ನಲ್ಲಿ ಒಂದು problem ಸರಿಪಡಿಸಿ, ಸ್ವಚ್ಛ copy save ಮಾಡುತ್ತೆ.",
        "File ನ text: ಒಂಬತ್ತು rows, ಅದರಲ್ಲಿ ಪುನರಾವರ್ತಿತ B ನೂರ ನಾಲ್ಕು, ಎರಡು ಅಸ್ತವ್ಯಸ್ತ drug names, pending ಪದ, ಮತ್ತು ಎರಡು ಖಾಲಿ cells. ಹದಿನೈದರಿಂದ ಹದಿನೆಂಟರವರೆಗಿನ lines ಅದನ್ನು save ಮಾಡಿ q c ಗೆ ಓದುತ್ತವೆ.",
        "ಮೊದಲು ಹೆಸರುಗಳು. str dot strip ದಾರಿತಪ್ಪಿದ spaces ತೆಗೆಯುತ್ತೆ, str dot title ಪ್ರತಿ ಪದ capital ಮಾಡುತ್ತೆ, ಫಲಿತಾಂಶ ಮತ್ತೆ drug column ಗೆ ಹೋಗುತ್ತೆ.",
        "to numeric, errors coerce ಜೊತೆ, dissolution ಅನ್ನು number column ಮಾಡುತ್ತೆ. pending ಪದ NaN ಆಗುತ್ತೆ.",
        "drop duplicates ಎರಡನೇ B ನೂರ ನಾಲ್ಕು ತೆಗೆಯುತ್ತೆ. ಹೆಸರುಗಳು ಮೊದಲೇ ಸ್ವಚ್ಛವಾಗಿದ್ದವು, ಹಾಗಾಗಿ ಬೇರೆ spelling ನ copy ಕೂಡ ತಪ್ಪಿಸಿಕೊಳ್ಳಲು ಆಗುತ್ತಿರಲಿಲ್ಲ.",
        "ಎಂಟು batches, ಪ್ರತಿಯೊಂದೂ ಒಮ್ಮೆ ಎಣಿಕೆ.",
        "value counts ಈಗ ಐದಲ್ಲ, ಮೂರು drugs ಕಾಣುತ್ತೆ: ನಾಲ್ಕು Paracetamol, ಮೂರು Metformin, ಒಂದು Amoxicillin.",
        "ಎರಡು dissolution results ಮತ್ತು ಒಂದು hardness result missing. Cleaning ಅವನ್ನು ಸೃಷ್ಟಿಸಲ್ಲ; ಅವು ಕಾಣುವ ಹಾಗೆ ಮಾಡುತ್ತೆ.",
        "dropna, subset dissolution ಜೊತೆ, dissolution result ಇರುವ ಆರು batches ಉಳಿಸುತ್ತೆ, ಬೇರೇನೂ ಕಳೆಯಲ್ಲ.",
        "ಆರು batches tested, mean dissolution ಎಂಬತ್ತೈದು point ಆರು ಏಳು percent.",
        "ಕೊನೆಗೆ, to csv ಸ್ವಚ್ಛ table ಅನ್ನು ಹೊಸ ಹೆಸರಿನಲ್ಲಿ save ಮಾಡುತ್ತೆ. Raw file lab ಕಳಿಸಿದ ಹಾಗೇ ಇರುತ್ತೆ.",
    ],
}

ANIM = {
    "hi": [
        "Inspection ने QC file में चार problems पाईं। उन्हें एक-एक करके साफ़ कीजिए, हर एक code की एक line से।",
        "पहले नाम। strip Metformin के बाद का space हटाता है, और title paracetamol को capital P देता है। अब हर drug की एक spelling है।",
        "अगला, number column में शब्द pending। to numeric, errors coerce के साथ, उसे NaN बनाता है, और dissolution number column बन जाता है।",
        "B एक सौ चार दो बार type हुआ था। drop duplicates पहली copy रखता है, इसलिए batch एक बार गिना जाता है।",
        "आखिर में gaps। subset के साथ dropna सिर्फ़ result के बिना वाले batches छोड़ता है। fillna अनुमान भरता है, पर सिर्फ़ analysis की copy में, record में कभी नहीं।",
        "Table पर अब भरोसा किया जा सकता है। उसे नए नाम से save कीजिए, और raw file ठीक वैसी ही रखिए जैसी आई।",
    ],
    "kn": [
        "Inspection QC file ನಲ್ಲಿ ನಾಲ್ಕು problems ಕಂಡುಹಿಡಿಯಿತು. ಅವನ್ನು ಒಂದೊಂದಾಗಿ ಸ್ವಚ್ಛ ಮಾಡಿ, ಪ್ರತಿಯೊಂದನ್ನೂ code ನ ಒಂದು line ಇಂದ.",
        "ಮೊದಲು ಹೆಸರುಗಳು. strip Metformin ನಂತರದ space ತೆಗೆಯುತ್ತೆ, title paracetamol ಗೆ capital P ಕೊಡುತ್ತೆ. ಈಗ ಪ್ರತಿ drug ಗೆ ಒಂದೇ spelling.",
        "ಮುಂದೆ, number column ನಲ್ಲಿ pending ಪದ. to numeric, errors coerce ಜೊತೆ, ಅದನ್ನು NaN ಮಾಡುತ್ತೆ, dissolution number column ಆಗುತ್ತೆ.",
        "B ನೂರ ನಾಲ್ಕು ಎರಡು ಸಲ type ಆಗಿತ್ತು. drop duplicates ಮೊದಲ copy ಉಳಿಸುತ್ತೆ, ಹಾಗಾಗಿ batch ಒಮ್ಮೆ ಎಣಿಕೆಯಾಗುತ್ತೆ.",
        "ಕೊನೆಗೆ gaps. subset ಜೊತೆ dropna result ಇಲ್ಲದ batches ಮಾತ್ರ ಬಿಡುತ್ತೆ. fillna ಅಂದಾಜು ತುಂಬುತ್ತೆ, ಆದರೆ analysis copy ನಲ್ಲಿ ಮಾತ್ರ, record ನಲ್ಲಿ ಎಂದೂ ಇಲ್ಲ.",
        "Table ಅನ್ನು ಈಗ ನಂಬಬಹುದು. ಅದನ್ನು ಹೊಸ ಹೆಸರಿನಲ್ಲಿ save ಮಾಡಿ, raw file ಬಂದ ಹಾಗೇ ಇಡಿ.",
    ],
}

if __name__ == "__main__":
    build("4-4", "anim-clean", T, NARR, ANIM)
