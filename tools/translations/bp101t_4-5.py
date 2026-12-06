"""Lesson 4.5 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en45", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_4-5_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "कौन-से batches release हो सकते हैं?",
        "md": "QC table अब साफ़ है: दस batches, हर value एक number, कुछ भी दो बार type नहीं। QA head एक सवाल पूछते हैं: **कौन-से batches release हो सकते हैं, और कौन-से hold करने होंगे?**\n\nLimits specification में लिखी हैं। Assay 95% से 105% के बीच। Dissolution कम से कम 80%। Unit II में आप इसका जवाब `for` loop से देते, उसके अंदर एक `if`, और failures जमा करने के लिए एक list, एक-एक batch करके।\n\npandas यह सवाल पूरे column से एक साथ पूछता है। आप condition लिखते हैं — `assay 95 से कम` — और वह ठीक वही rows लौटाता है जहाँ यह सच है। यही **filtering** है, और table analyse करने का ज़्यादातर मतलब यही है: वे rows और columns चुनना जो आपके सवाल का जवाब दें।",
    },
    "learn": [
        "**[\"name\"]** और **[[\"a\", \"b\"]]** से एक column, या कई, कैसे चुनें",
        "**qc[\"assay\"] < 95** जैसी condition True और False का column कैसे बनती है, जिसे **mask** कहते हैं, और mask rows को कैसे filter करता है",
        "Conditions को **&** (and), **|** (or) और **~** (not) से कैसे जोड़ें, और **between()** व **isin()** कैसे use करें",
        "**.loc** rows और columns एक साथ कैसे चुनता है, और चुनी rows में values कैसे set करता है",
    ],
    "explanation": [
        {
            "heading": "Columns: एक या कई",
            "md": "Single brackets आपने 4.1 में देखे। Single brackets में एक नाम एक column देता है, एक Series। नामों की **list** एक छोटी table देती है।\n\n" + E.C_COLS + "\n" + E.O_COLS + "\n\nबाहर के brackets selection हैं; अंदर के brackets list `[\"batch\", \"assay\"]` बनाते हैं। इसीलिए double brackets। पहला print एक Series है, नीचे `Name:` line के साथ; दूसरा DataFrame है, column headings के साथ। Columns आप चुनते हैं, जिस क्रम में चाहें।",
            "callout": {"title": "वही columns दिखाइए जो सवाल का जवाब दें", "md": "Failed assays की report को `batch` और `assay` चाहिए, hardness नहीं। `qc[[\"batch\", \"assay\"]]` printout को उतना रखता है जितना पढ़ने वाले को देखना है।"},
        },
        {
            "heading": "Condition True और False का column है",
            "md": "पूरे column की तुलना किसी number से करें तो pandas **हर** value की तुलना करता है, जैसे Unit III में NumPy ने arrays के साथ किया।\n\n" + E.C_MASK + "\n" + E.O_MASK + "\n\n`low` में हर batch के लिए एक True या False है, `qc` वाले ही index के साथ। सिर्फ़ label 1, B102, True है: उसका assay, 94.1, 95 से कम है। ऐसे True/False column को **mask** कहते हैं, क्योंकि आप इसे table पर रखकर सिर्फ़ True rows को गुज़रने देंगे।\n\n`low.sum()` Trues गिनता है — वही trick जो आपने 4.1 और 4.3 में use की — इसलिए एक batch का assay कम है। गिनने के लिए `.sum()` use कीजिए, `len()` नहीं: `len(low)` 10 है, check हुए batches की संख्या।",
            "callout": {"title": "Boolean mask", "md": "**Mask** True और False values की Series है, हर row के लिए एक, जो `qc[\"assay\"] < 95` जैसी condition से बनती है। Comparisons हैं `<`, `<=`, `>`, `>=`, `==` (बराबर) और `!=` (बराबर नहीं)।"},
        },
        {
            "heading": "जहाँ True है वे rows रखिए",
            "md": "Mask को table के brackets के अंदर रखिए और आपको सिर्फ़ वे rows मिलती हैं जहाँ वह True है।\n\n" + E.C_FILTER + "\n" + E.O_FILTER + "\n\n`qc[qc[\"assay\"] < 95]` को अंदर से बाहर पढ़िए: mask बनाओ, फिर उसकी marked rows रखो। पहला print B102 है; दूसरा 80% dissolution limit से नीचे वाले दो batches दिखाता है, B103 और B106।\n\nRows अपने original labels रखती हैं, 1, 2 और 5, ताकि आप हमेशा बता सकें कि वे `qc` की कौन-सी rows थीं। और `qc` खुद नहीं बदलता: filtering आपको एक नई, छोटी table देती है।",
            "callout": {"title": "Filtering", "md": "**Filtering** का मतलब है सिर्फ़ वे rows रखना जो condition पूरी करती हैं: `df[condition]`। नतीजा एक नया DataFrame है, वही columns और कम rows के साथ।"},
        },
        {
            "heading": "दो conditions: & और |",
            "md": "Assay की दो limits हैं, इसलिए fail होने का मतलब है 95 से नीचे **या** 105 से ऊपर। Python के `and` और `or` पूरे columns को नहीं जोड़ सकते; pandas or के लिए `|` और and के लिए `&` use करता है।\n\n" + E.C_BOTH + "\n" + E.O_BOTH + "\n\n`|` row रखता है अगर **कोई भी** condition True हो: B102 बहुत कम है, B108 बहुत ज़्यादा। `&` row तभी रखता है जब **दोनों** True हों: वे Metformin batches जो dissolution में भी pass हुए — B103 Metformin है, पर उसका 76% fail है।\n\nहर condition को अपने **round brackets** चाहिए। `&` और `|` `<` और `==` से पहले हल होते हैं, इसलिए brackets के बिना Python पहले `95 | qc[\"assay\"]` करने की कोशिश करता है और उलझाने वाली TypeError देता है।",
            "callout": {"title": "& और |, brackets में", "md": "`(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)` लिखिए: `|` और `&`, कभी `or` और `and` नहीं, और हर condition अपने brackets में। ये दो नियम filtering की लगभग हर error को कवर करते हैं।"},
        },
        {
            "heading": "Limits और lists: between(), ~ और isin()",
            "md": "Specifications ranges होती हैं, और pandas के पास ठीक इसी के लिए method है। List से test करने का भी तेज़ तरीका है।\n\n" + E.C_RANGE + "\n" + E.O_RANGE + "\n\n`between(95, 105)` तब True है जब value range के अंदर हो, 95 और 105 खुद **शामिल** — ठीक वैसे जैसे pharmacopoeial limit पढ़ी जाती है। आठ batches अंदर हैं।\n\n`~` हर True को False और हर False को True बना देता है, इसलिए `qc[~ok]` limits के **बाहर** वाले batches हैं: B102 और B108, वही दो जो `|` condition ने ढूँढे, ज़्यादा सीधे लिखे हुए।\n\n`isin([...])` तब True है जब value list की कोई भी item हो: यहाँ हर Metformin या Amoxicillin batch। यह `|` से जुड़ी `==` conditions की लंबी कड़ी की जगह लेता है।",
            "callout": {"title": "अपने masks को नाम दीजिए", "md": "`ok = qc[\"assay\"].between(95, 105)` specification जैसा पढ़ा जाता है, और आप इसे दोबारा use कर सकते हैं: passes के लिए `qc[ok]`, failures के लिए `qc[~ok]`, गिनने के लिए `ok.sum()`। नाम वाला mask दो बार type की गई लंबी condition से check करने में आसान है।"},
        },
        {
            "heading": ".loc: rows और columns एक साथ, और values set करना",
            "md": "`.loc[rows, columns]` rows **और** columns एक ही step में चुनता है, और जो चुनता है उसकी values **बदल** भी सकता है।\n\n" + E.C_LOC + "\n" + E.O_LOC + "\n\nपहला print rows के लिए mask और columns के लिए list use करता है: failed batches, सिर्फ़ वे दो columns दिखाते हुए जो मायने रखते हैं।\n\nफिर एक नया `status` column बनता है, सबके लिए `Pass`। `qc.loc[mask, \"status\"] = \"Fail\"` उसे सिर्फ़ उन rows में बदलता है जहाँ dissolution 80 से कम है। आठ batches pass और दो fail।\n\n`.loc` labels से काम करता है, इसलिए `qc.loc[2, \"assay\"]` 101.5 है, label 2 वाली row का assay। उसका साथी `.iloc` positions से काम करता है, list की तरह; masks के साथ `.loc` ही use कीजिए।",
            "callout": {"title": "Values .loc से table पर ही बदलिए", "md": "`fails = qc[qc[\"dissolution\"] < 80]` एक नई, अलग table बनाता है। `fails[\"status\"] = \"Fail\"` लिखने से वह copy बदलती है, `qc` नहीं, और pandas एक लंबी `SettingWithCopyWarning` print करता है। `qc` बदलने के लिए `qc.loc[condition, \"column\"] = value` use कीजिए।"},
        },
    ],
    "walkthrough": {
        "intro": "यह program दस batches को specification से check करता है, हर एक को Release या Hold mark करता है, और Paracetamol के वे batches बताता है जो बाहर जा सकते हैं।",
        "keyTerms": [
            {"meaning": "सिर्फ़ list वाले columns के साथ छोटी table।"},
            {"meaning": "सिर्फ़ वे rows जहाँ condition True है।"},
            {"meaning": "Masks के लिए and / or / not। हर condition brackets में।"},
            {"meaning": "जहाँ value range के अंदर हो वहाँ True, सिरे शामिल।"},
            {"meaning": "जहाँ value list की कोई item हो वहाँ True।"},
            {"meaning": "Labels या mask से चुनना; = के साथ वे values set करता है।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors pandas को सादे Python की तरह लिखने से आती हैं।",
        "examples": [
            {"title": "& की जगह and", "md": "`and` को दोनों तरफ़ एक True या False चाहिए, पर यहाँ हर तरफ़ उनका पूरा column है, इसलिए Python तय नहीं कर पाता। `&` use कीजिए, जो दोनों masks को row-by-row जोड़ता है: `(qc[\"assay\"] >= 95) & (qc[\"dissolution\"] >= 80)`। यही error `or` (`|` use कीजिए) और `not` (`~` use कीजिए) से भी आती है।"},
            {"title": "Single brackets में दो column names", "md": "Single brackets में pandas **एक** column ढूँढता है जिसका नाम जोड़ा `('batch', 'assay')` हो, और ऐसा कोई नहीं। कई columns के लिए brackets के अंदर list चाहिए: `qc[[\"batch\", \"assay\"]]`।"},
        ],
    },
    "mistakes": [
        {"mistake": "हर condition के brackets छोड़ देना: `qc[qc[\"assay\"] < 95 | qc[\"assay\"] > 105]`", "see": "TypeError: Cannot perform 'ror_' with a dtyped [float64] array and scalar of type [bool]", "fix": "`|` `<` से पहले हल होता है। हर condition को brackets दीजिए: `(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)`।"},
        {"mistake": "Table में `Metformin` है और filter `\"metformin\"` से करना", "see": "कोई error नहीं, पर `Empty DataFrame` — कोई row नहीं", "fix": "`==` को capitals समेत बिल्कुल match चाहिए। `qc[\"drug\"].unique()` से spelling check कीजिए, और पहले text साफ़ कीजिए (4.4)।"},
        {"mistake": "Filtered table पर values set करना: `fails = qc[mask]` फिर `fails[\"status\"] = \"Fail\"`", "see": "एक लंबी `SettingWithCopyWarning`, और `qc` नहीं बदला", "fix": "Original को `.loc` से बदलिए: `qc.loc[mask, \"status\"] = \"Fail\"`।"},
        {"mistake": "Matches को `len(mask)` से गिनना", "see": "कोई error नहीं, पर हर बार 10, चाहे कितने भी batches fail हों", "fix": "`len()` mask की सारी rows गिनता है। Trues `mask.sum()` से गिनिए, या filtered rows `len(qc[mask])` से।"},
    ],
    "tasks": [
        {"title": "दो columns", "md": "**पहले 3** batches के लिए सिर्फ़ **batch** और **dissolution** columns print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["कई columns के लिए brackets के अंदर list चाहिए: qc[[\"batch\", \"dissolution\"]]।", "print(qc[[\"batch\", \"dissolution\"]].head(3))"]},
        {"title": "Dissolution failures", "md": "Dissolution limit **कम से कम 80** है। जो batches **80 से नीचे** हैं उनकी rows print कीजिए, फिर वे **कितने** हैं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["low = qc[\"dissolution\"] < 80 mask बनाता है।", "print(qc[low]), फिर print(low.sum())"]},
        {"title": "Assay limits के बाहर", "md": "**between()** और **~** से उन batch numbers की list print कीजिए जिनका assay **95 से 105 के बाहर** है। Output बिल्कुल यह होना चाहिए:",
         "hints": ["ok = qc[\"assay\"].between(95, 105); बाहर वाले batches के लिए ~ok True है।", "print(list(qc[~ok][\"batch\"]))"],
         "solutionNote": "`qc.loc[~ok, \"batch\"]` वही column एक step में चुनता है। दोनों B102 देते हैं, 94.1 पर बहुत कम, और B108, 106.2 पर बहुत ज़्यादा।"},
        {"title": "सख़्त Metformin tablets flag कीजिए", "md": "एक **note** column बनाइए जो हर batch के लिए `OK` कहे। फिर **.loc** से उसे `Check` कीजिए उन **Metformin** batches के लिए जिनका **hardness 7 से ऊपर** है। हर note कितने हैं, print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["hard = (qc[\"drug\"] == \"Metformin\") & (qc[\"hardness\"] > 7)", "qc[\"note\"] = \"OK\", फिर qc.loc[hard, \"note\"] = \"Check\", फिर print(qc[\"note\"].value_counts())"],
         "solutionNote": "B103 (7.4) और B107 (7.2) flag होते हैं। B104 भी Metformin है, पर 7.0, 7 से ऊपर नहीं: `>` limit को छोड़ता है, `>=` उसे शामिल करता।"},
    ],
    "quiz": [
        {"q": "`qc[[\"batch\", \"assay\"]]` आपको क्या देता है?", "why": "अंदर के brackets नामों की list बनाते हैं; columns की list छोटा DataFrame देती है।"},
        {"q": "`qc[\"assay\"] < 95` क्या है?", "why": "Column पर comparison mask देता है। उसे qc[...] के अंदर रखने से rows रखी जाती हैं।"},
        {"q": "कौन-सा उन batches को रखता है जिनका assay 95 से नीचे **या** 105 से ऊपर है?", "why": "| का मतलब or है, और हर condition को brackets चाहिए। & दोनों एक साथ माँगता, जो कोई value नहीं हो सकती।"},
        {"q": "एक batch का assay ठीक 105.0 है। क्या उसके लिए `qc[\"assay\"].between(95, 105)` True है?", "why": "between() default रूप से दोनों सिरे शामिल करता है, जैसे pharmacopoeial range।"},
        {"q": "`ok` limits के अंदर वाले batches का mask है। कौन-सा बाहर वाले batches देता है?", "why": "~ mask के हर True और False को पलट देता है। not सिर्फ़ एक अकेले True या False पर काम करता है।"},
        {"q": "कौन-सी line `qc` में ही failing batches का status Hold करती है?", "why": ".loc[rows, column] = value original table को सिर्फ़ उन rows में बदलता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 4.5 · Filtering और selecting",
        "children": [
            {"label": "Columns", "children": [{"label": "df[\"a\"] → Series"}, {"label": "df[[\"a\", \"b\"]] → table"}, {"label": "List वाला क्रम"}]},
            {"label": "Mask", "children": [{"label": "df[\"a\"] < 95"}, {"label": "हर row True / False"}, {"label": "mask.sum() गिनता है"}]},
            {"label": "Filter", "children": [{"label": "df[mask]"}, {"label": "Labels रहते हैं"}, {"label": "Original नहीं बदलता"}]},
            {"label": "जोड़ना", "children": [{"label": "& and, | or, ~ not"}, {"label": "हर एक brackets में"}, {"label": "between(), isin()"}]},
            {"label": ".loc", "children": [{"label": "loc[rows, cols]"}, {"label": "loc[mask, \"col\"] = value"}, {"label": "iloc = positions"}]},
        ],
    },
    "summary": [
        "`df[\"a\"]` एक column चुनता है (Series); `df[[\"a\", \"b\"]]` कई चुनता है (DataFrame)।",
        "`df[\"assay\"] < 95` जैसी condition **mask** बनाती है: हर row के लिए True या False। `mask.sum()` Trues गिनता है।",
        "`df[mask]` **filter** करता है: सिर्फ़ True rows उनके labels के साथ रखता है, और `df` को नहीं बदलता।",
        "Masks को `&`, `|` और `~` से जोड़िए, हर condition brackets में; `between(low, high)` range test करता है, सिरे शामिल, और `isin([...])` list test करता है।",
        "`df.loc[rows, columns]` label या mask से चुनता है, और `df.loc[mask, \"col\"] = value` original table की सिर्फ़ उन rows को बदलता है।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ಯಾವ batches release ಮಾಡಬಹುದು?",
        "md": "QC table ಈಗ ಸ್ವಚ್ಛ: ಹತ್ತು batches, ಪ್ರತಿ value ಒಂದು number, ಏನೂ ಎರಡು ಸಲ type ಆಗಿಲ್ಲ. QA head ಒಂದು ಪ್ರಶ್ನೆ ಕೇಳುತ್ತಾರೆ: **ಯಾವ batches release ಮಾಡಬಹುದು, ಯಾವುದನ್ನು hold ಮಾಡಬೇಕು?**\n\nLimits specification ನಲ್ಲಿ ಬರೆದಿವೆ. Assay 95% ಇಂದ 105% ನಡುವೆ. Dissolution ಕನಿಷ್ಠ 80%. Unit II ನಲ್ಲಿ ನೀವು ಇದಕ್ಕೆ `for` loop, ಅದರೊಳಗೆ `if`, ಮತ್ತು failures ಸಂಗ್ರಹಿಸಲು ಒಂದು list ಇಂದ ಉತ್ತರಿಸುತ್ತಿದ್ದಿರಿ, ಒಂದೊಂದೇ batch.\n\npandas ಈ ಪ್ರಶ್ನೆಯನ್ನು ಇಡೀ column ಗೆ ಒಟ್ಟಿಗೆ ಕೇಳುತ್ತೆ. ನೀವು condition ಬರೆಯುತ್ತೀರಿ — `assay 95 ಕ್ಕಿಂತ ಕಡಿಮೆ` — ಅದು ನಿಜ ಆಗಿರುವ rows ಅನ್ನೇ ನಿಖರವಾಗಿ ಕೊಡುತ್ತೆ. ಅದೇ **filtering**, ಮತ್ತು table analyse ಮಾಡುವುದರ ಹೆಚ್ಚಿನ ಅರ್ಥ ಇದೇ: ನಿಮ್ಮ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರ ಕೊಡುವ rows ಮತ್ತು columns ಆಯ್ಕೆ ಮಾಡುವುದು.",
    },
    "learn": [
        "**[\"name\"]** ಮತ್ತು **[[\"a\", \"b\"]]** ಇಂದ ಒಂದು column, ಅಥವಾ ಹಲವು, ಆಯ್ಕೆ ಮಾಡುವುದು ಹೇಗೆ",
        "**qc[\"assay\"] < 95** ತರಹದ condition True ಮತ್ತು False ಗಳ column ಆಗಿ ಹೇಗೆ ಬದಲಾಗುತ್ತೆ, ಅದನ್ನು **mask** ಅನ್ನುತ್ತಾರೆ, ಮತ್ತು mask rows ಅನ್ನು ಹೇಗೆ filter ಮಾಡುತ್ತೆ",
        "Conditions ಅನ್ನು **&** (and), **|** (or) ಮತ್ತು **~** (not) ಇಂದ ಜೋಡಿಸುವುದು, ಮತ್ತು **between()** ಹಾಗೂ **isin()** ಬಳಸುವುದು ಹೇಗೆ",
        "**.loc** rows ಮತ್ತು columns ಅನ್ನು ಒಟ್ಟಿಗೆ ಹೇಗೆ ಆಯ್ಕೆ ಮಾಡುತ್ತೆ, ಮತ್ತು ಆಯ್ದ rows ನಲ್ಲಿ values ಹೇಗೆ set ಮಾಡುತ್ತೆ",
    ],
    "explanation": [
        {
            "heading": "Columns: ಒಂದು ಅಥವಾ ಹಲವು",
            "md": "Single brackets ಅನ್ನು 4.1 ನಲ್ಲಿ ನೋಡಿದಿರಿ. Single brackets ನಲ್ಲಿ ಒಂದು ಹೆಸರು ಒಂದು column ಕೊಡುತ್ತೆ, ಒಂದು Series. ಹೆಸರುಗಳ **list** ಚಿಕ್ಕ table ಕೊಡುತ್ತೆ.\n\n" + E.C_COLS + "\n" + E.O_COLS + "\n\nಹೊರಗಿನ brackets selection; ಒಳಗಿನ brackets list `[\"batch\", \"assay\"]` ಮಾಡುತ್ತವೆ. ಅದಕ್ಕೇ double brackets. ಮೊದಲ print ಒಂದು Series, ಕೆಳಗೆ `Name:` line ಜೊತೆ; ಎರಡನೆಯದು DataFrame, column headings ಜೊತೆ. Columns ಅನ್ನು ನೀವು ಆಯ್ಕೆ ಮಾಡುತ್ತೀರಿ, ನಿಮಗೆ ಬೇಕಾದ ಕ್ರಮದಲ್ಲಿ.",
            "callout": {"title": "ಪ್ರಶ್ನೆಗೆ ಉತ್ತರ ಕೊಡುವ columns ತೋರಿಸಿ", "md": "Failed assays ನ report ಗೆ `batch` ಮತ್ತು `assay` ಬೇಕು, hardness ಅಲ್ಲ. `qc[[\"batch\", \"assay\"]]` printout ಅನ್ನು ಓದುವವರು ನೋಡಬೇಕಾದಷ್ಟಕ್ಕೆ ಇಡುತ್ತೆ."},
        },
        {
            "heading": "Condition ಅಂದರೆ True ಮತ್ತು False ಗಳ column",
            "md": "ಇಡೀ column ಅನ್ನು ಒಂದು number ಜೊತೆ ಹೋಲಿಸಿದರೆ pandas **ಪ್ರತಿ** value ಹೋಲಿಸುತ್ತೆ, Unit III ನಲ್ಲಿ NumPy arrays ಜೊತೆ ಮಾಡಿದ ಹಾಗೆ.\n\n" + E.C_MASK + "\n" + E.O_MASK + "\n\n`low` ನಲ್ಲಿ ಪ್ರತಿ batch ಗೆ ಒಂದು True ಅಥವಾ False, `qc` ನ ಅದೇ index ಜೊತೆ. Label 1, B102, ಮಾತ್ರ True: ಅದರ assay, 94.1, 95 ಕ್ಕಿಂತ ಕಡಿಮೆ. ಇಂಥ True/False column ಅನ್ನು **mask** ಅನ್ನುತ್ತಾರೆ, ಯಾಕೆಂದರೆ ನೀವು ಇದನ್ನು table ಮೇಲೆ ಇಟ್ಟು True rows ಮಾತ್ರ ಹಾದುಹೋಗಲು ಬಿಡುತ್ತೀರಿ.\n\n`low.sum()` Trues ಎಣಿಸುತ್ತೆ — 4.1 ಮತ್ತು 4.3 ನಲ್ಲಿ ಬಳಸಿದ ಅದೇ trick — ಹಾಗಾಗಿ ಒಂದು batch ನ assay ಕಡಿಮೆ. ಎಣಿಸಲು `.sum()` ಬಳಸಿ, `len()` ಅಲ್ಲ: `len(low)` 10, check ಆದ batches ಸಂಖ್ಯೆ.",
            "callout": {"title": "Boolean mask", "md": "**Mask** ಅಂದರೆ True ಮತ್ತು False values ನ Series, ಪ್ರತಿ row ಗೆ ಒಂದು, `qc[\"assay\"] < 95` ತರಹದ condition ಇಂದ ಮಾಡಿದ್ದು. Comparisons: `<`, `<=`, `>`, `>=`, `==` (ಸಮ) ಮತ್ತು `!=` (ಸಮ ಅಲ್ಲ)."},
        },
        {
            "heading": "True ಇರುವ rows ಉಳಿಸಿ",
            "md": "Mask ಅನ್ನು table ನ brackets ಒಳಗೆ ಇಡಿ, ಅದು True ಆಗಿರುವ rows ಮಾತ್ರ ಸಿಗುತ್ತವೆ.\n\n" + E.C_FILTER + "\n" + E.O_FILTER + "\n\n`qc[qc[\"assay\"] < 95]` ಅನ್ನು ಒಳಗಿನಿಂದ ಹೊರಗೆ ಓದಿ: mask ಮಾಡು, ನಂತರ ಅದು ಗುರುತಿಸಿದ rows ಉಳಿಸು. ಮೊದಲ print B102; ಎರಡನೆಯದು 80% dissolution limit ಗಿಂತ ಕೆಳಗಿನ ಎರಡು batches ತೋರಿಸುತ್ತೆ, B103 ಮತ್ತು B106.\n\nRows ತಮ್ಮ ಮೂಲ labels ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ, 1, 2 ಮತ್ತು 5, ಹಾಗಾಗಿ ಅವು `qc` ನ ಯಾವ rows ಅಂತ ಯಾವಾಗಲೂ ಹೇಳಬಹುದು. ಮತ್ತು `qc` ಸ್ವತಃ ಬದಲಾಗಲ್ಲ: filtering ನಿಮಗೆ ಹೊಸ, ಚಿಕ್ಕ table ಕೊಡುತ್ತೆ.",
            "callout": {"title": "Filtering", "md": "**Filtering** ಅಂದರೆ condition ಪೂರೈಸುವ rows ಅನ್ನು ಮಾತ್ರ ಉಳಿಸುವುದು: `df[condition]`. ಫಲಿತಾಂಶ ಹೊಸ DataFrame, ಅದೇ columns ಮತ್ತು ಕಡಿಮೆ rows ಜೊತೆ."},
        },
        {
            "heading": "ಎರಡು conditions: & ಮತ್ತು |",
            "md": "Assay ಗೆ ಎರಡು limits, ಹಾಗಾಗಿ fail ಅಂದರೆ 95 ಕ್ಕಿಂತ ಕೆಳಗೆ **ಅಥವಾ** 105 ಕ್ಕಿಂತ ಮೇಲೆ. Python ನ `and` ಮತ್ತು `or` ಇಡೀ columns ಜೋಡಿಸಲಾರವು; pandas or ಗೆ `|` ಮತ್ತು and ಗೆ `&` ಬಳಸುತ್ತೆ.\n\n" + E.C_BOTH + "\n" + E.O_BOTH + "\n\n`|` **ಯಾವುದಾದರೂ** condition True ಆದರೆ row ಉಳಿಸುತ್ತೆ: B102 ತುಂಬಾ ಕಡಿಮೆ, B108 ತುಂಬಾ ಹೆಚ್ಚು. `&` **ಎರಡೂ** True ಆದಾಗ ಮಾತ್ರ row ಉಳಿಸುತ್ತೆ: dissolution ನಲ್ಲೂ pass ಆದ Metformin batches — B103 Metformin, ಆದರೆ ಅದರ 76% fail.\n\nಪ್ರತಿ condition ಗೆ ತನ್ನದೇ **round brackets** ಬೇಕು. `&` ಮತ್ತು `|` `<` ಮತ್ತು `==` ಗಿಂತ ಮೊದಲು ಲೆಕ್ಕವಾಗುತ್ತವೆ, ಹಾಗಾಗಿ brackets ಇಲ್ಲದೆ Python ಮೊದಲು `95 | qc[\"assay\"]` ಮಾಡಲು ಹೋಗಿ ಗೊಂದಲದ TypeError ಕೊಡುತ್ತೆ.",
            "callout": {"title": "& ಮತ್ತು |, brackets ನಲ್ಲಿ", "md": "`(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)` ಬರೆಯಿರಿ: `|` ಮತ್ತು `&`, ಎಂದೂ `or` ಮತ್ತು `and` ಅಲ್ಲ, ಮತ್ತು ಪ್ರತಿ condition ತನ್ನದೇ brackets ನಲ್ಲಿ. ಈ ಎರಡು ನಿಯಮಗಳು filtering ನ ಬಹುತೇಕ ಎಲ್ಲಾ errors ಅನ್ನು ಒಳಗೊಳ್ಳುತ್ತವೆ."},
        },
        {
            "heading": "Limits ಮತ್ತು lists: between(), ~ ಮತ್ತು isin()",
            "md": "Specifications ranges, ಮತ್ತು pandas ಗೆ ಅದಕ್ಕೆಂದೇ ಒಂದು method ಇದೆ. List ಜೊತೆ test ಮಾಡಲು ಸುಲಭ ದಾರಿಯೂ ಇದೆ.\n\n" + E.C_RANGE + "\n" + E.O_RANGE + "\n\n`between(95, 105)` value range ಒಳಗಿದ್ದಾಗ True, 95 ಮತ್ತು 105 ಸ್ವತಃ **ಸೇರಿ** — pharmacopoeial limit ಓದುವ ಹಾಗೆಯೇ. ಎಂಟು batches ಒಳಗಿವೆ.\n\n`~` ಪ್ರತಿ True ಅನ್ನು False ಮತ್ತು ಪ್ರತಿ False ಅನ್ನು True ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ `qc[~ok]` limits **ಹೊರಗಿನ** batches: B102 ಮತ್ತು B108, `|` condition ಕಂಡ ಅದೇ ಎರಡು, ಇನ್ನೂ ಸರಳವಾಗಿ ಬರೆದದ್ದು.\n\n`isin([...])` value list ನ ಯಾವುದೇ item ಆಗಿದ್ದಾಗ True: ಇಲ್ಲಿ ಪ್ರತಿ Metformin ಅಥವಾ Amoxicillin batch. ಇದು `|` ಇಂದ ಜೋಡಿಸಿದ `==` conditions ನ ಸರಪಳಿಯ ಬದಲು.",
            "callout": {"title": "ನಿಮ್ಮ masks ಗೆ ಹೆಸರು ಕೊಡಿ", "md": "`ok = qc[\"assay\"].between(95, 105)` specification ತರಹ ಓದುತ್ತೆ, ಮತ್ತು ಅದನ್ನು ಮತ್ತೆ ಬಳಸಬಹುದು: passes ಗೆ `qc[ok]`, failures ಗೆ `qc[~ok]`, ಎಣಿಸಲು `ok.sum()`. ಎರಡು ಸಲ type ಮಾಡಿದ ಉದ್ದದ condition ಗಿಂತ ಹೆಸರಿರುವ mask check ಮಾಡಲು ಸುಲಭ."},
        },
        {
            "heading": ".loc: rows ಮತ್ತು columns ಒಟ್ಟಿಗೆ, ಮತ್ತು values set ಮಾಡುವುದು",
            "md": "`.loc[rows, columns]` rows **ಮತ್ತು** columns ಅನ್ನು ಒಂದೇ step ನಲ್ಲಿ ಆಯ್ಕೆ ಮಾಡುತ್ತೆ, ಮತ್ತು ಆಯ್ದ values ಅನ್ನು **ಬದಲಿಸಲೂ** ಬಲ್ಲದು.\n\n" + E.C_LOC + "\n" + E.O_LOC + "\n\nಮೊದಲ print rows ಗೆ mask ಮತ್ತು columns ಗೆ list ಬಳಸುತ್ತೆ: failed batches, ಮುಖ್ಯವಾದ ಎರಡು columns ಮಾತ್ರ ತೋರಿಸಿ.\n\nನಂತರ ಹೊಸ `status` column ಮಾಡಲಾಗುತ್ತೆ, ಎಲ್ಲರಿಗೂ `Pass`. `qc.loc[mask, \"status\"] = \"Fail\"` dissolution 80 ಕ್ಕಿಂತ ಕಡಿಮೆ ಇರುವ rows ನಲ್ಲಿ ಮಾತ್ರ ಅದನ್ನು ಬದಲಿಸುತ್ತೆ. ಎಂಟು batches pass, ಎರಡು fail.\n\n`.loc` labels ಜೊತೆ ಕೆಲಸ ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ `qc.loc[2, \"assay\"]` 101.5, label 2 ರ row ನ assay. ಅದರ ಜೊತೆಗಾರ `.iloc` positions ಜೊತೆ ಕೆಲಸ ಮಾಡುತ್ತೆ, list ತರಹ; masks ಜೊತೆ ಬಳಸಬೇಕಾದದ್ದು `.loc`.",
            "callout": {"title": "Values ಅನ್ನು .loc ಇಂದ table ಮೇಲೆಯೇ ಬದಲಿಸಿ", "md": "`fails = qc[qc[\"dissolution\"] < 80]` ಹೊಸ, ಬೇರೆ table ಮಾಡುತ್ತೆ. `fails[\"status\"] = \"Fail\"` ಬರೆದರೆ ಆ copy ಬದಲಾಗುತ್ತೆ, `qc` ಅಲ್ಲ, ಮತ್ತು pandas ಉದ್ದದ `SettingWithCopyWarning` print ಮಾಡುತ್ತೆ. `qc` ಬದಲಿಸಲು `qc.loc[condition, \"column\"] = value` ಬಳಸಿ."},
        },
    ],
    "walkthrough": {
        "intro": "ಈ program ಹತ್ತು batches ಅನ್ನು specification ಜೊತೆ check ಮಾಡಿ, ಪ್ರತಿಯೊಂದನ್ನು Release ಅಥವಾ Hold ಅಂತ ಗುರುತಿಸಿ, ಹೊರಗೆ ಹೋಗಬಹುದಾದ Paracetamol batches ಪಟ್ಟಿ ಮಾಡುತ್ತೆ.",
        "keyTerms": [
            {"meaning": "List ನ columns ಮಾತ್ರ ಇರುವ ಚಿಕ್ಕ table."},
            {"meaning": "Condition True ಆಗಿರುವ rows ಮಾತ್ರ."},
            {"meaning": "Masks ಗಾಗಿ and / or / not. ಪ್ರತಿ condition brackets ನಲ್ಲಿ."},
            {"meaning": "Value range ಒಳಗಿದ್ದಲ್ಲಿ True, ತುದಿಗಳು ಸೇರಿ."},
            {"meaning": "Value list ನ ಯಾವುದಾದರೂ item ಆಗಿದ್ದಲ್ಲಿ True."},
            {"meaning": "Labels ಅಥವಾ mask ಇಂದ ಆಯ್ಕೆ; = ಜೊತೆ ಆ values set ಮಾಡುತ್ತೆ."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors pandas ಅನ್ನು ಸಾದಾ Python ತರಹ ಬರೆಯುವುದರಿಂದ ಬರುತ್ತವೆ.",
        "examples": [
            {"title": "& ಬದಲು and", "md": "`and` ಗೆ ಎರಡೂ ಕಡೆ ಒಂದು True ಅಥವಾ False ಬೇಕು, ಆದರೆ ಇಲ್ಲಿ ಪ್ರತಿ ಕಡೆ ಅವುಗಳ ಇಡೀ column, ಹಾಗಾಗಿ Python ತೀರ್ಮಾನಿಸಲಾರದು. `&` ಬಳಸಿ, ಅದು ಎರಡು masks ಅನ್ನು row-by-row ಜೋಡಿಸುತ್ತೆ: `(qc[\"assay\"] >= 95) & (qc[\"dissolution\"] >= 80)`. ಇದೇ error `or` (`|` ಬಳಸಿ) ಮತ್ತು `not` (`~` ಬಳಸಿ) ಇಂದಲೂ ಬರುತ್ತೆ."},
            {"title": "Single brackets ನಲ್ಲಿ ಎರಡು column names", "md": "Single brackets ನಲ್ಲಿ pandas `('batch', 'assay')` ಜೋಡಿ ಹೆಸರಿರುವ **ಒಂದು** column ಹುಡುಕುತ್ತೆ, ಅಂಥದ್ದು ಇಲ್ಲ. ಹಲವು columns ಗೆ brackets ಒಳಗೆ list ಬೇಕು: `qc[[\"batch\", \"assay\"]]`."},
        ],
    },
    "mistakes": [
        {"mistake": "ಪ್ರತಿ condition ನ brackets ಬಿಡುವುದು: `qc[qc[\"assay\"] < 95 | qc[\"assay\"] > 105]`", "see": "TypeError: Cannot perform 'ror_' with a dtyped [float64] array and scalar of type [bool]", "fix": "`|` `<` ಗಿಂತ ಮೊದಲು ಲೆಕ್ಕವಾಗುತ್ತೆ. ಪ್ರತಿ condition ಗೆ brackets ಹಾಕಿ: `(qc[\"assay\"] < 95) | (qc[\"assay\"] > 105)`."},
        {"mistake": "Table ನಲ್ಲಿ `Metformin` ಇರುವಾಗ `\"metformin\"` ಗೆ filter ಮಾಡುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ `Empty DataFrame` — rows ಇಲ್ಲ", "fix": "`==` ಗೆ capitals ಸೇರಿ ನಿಖರ match ಬೇಕು. `qc[\"drug\"].unique()` ಇಂದ spelling check ಮಾಡಿ, ಮತ್ತು ಮೊದಲು text ಸ್ವಚ್ಛ ಮಾಡಿ (4.4)."},
        {"mistake": "Filter ಮಾಡಿದ table ಮೇಲೆ values set ಮಾಡುವುದು: `fails = qc[mask]` ನಂತರ `fails[\"status\"] = \"Fail\"`", "see": "ಉದ್ದದ `SettingWithCopyWarning`, ಮತ್ತು `qc` ಬದಲಾಗಿಲ್ಲ", "fix": "ಮೂಲವನ್ನು `.loc` ಇಂದ ಬದಲಿಸಿ: `qc.loc[mask, \"status\"] = \"Fail\"`."},
        {"mistake": "Matches ಅನ್ನು `len(mask)` ಇಂದ ಎಣಿಸುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಎಷ್ಟು batches fail ಆದರೂ ಪ್ರತಿ ಸಲ 10", "fix": "`len()` mask ನ ಎಲ್ಲಾ rows ಎಣಿಸುತ್ತೆ. Trues ಅನ್ನು `mask.sum()` ಇಂದ, ಅಥವಾ filter ಆದ rows ಅನ್ನು `len(qc[mask])` ಇಂದ ಎಣಿಸಿ."},
    ],
    "tasks": [
        {"title": "ಎರಡು columns", "md": "**ಮೊದಲ 3** batches ಗೆ **batch** ಮತ್ತು **dissolution** columns ಮಾತ್ರ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["ಹಲವು columns ಗೆ brackets ಒಳಗೆ list ಬೇಕು: qc[[\"batch\", \"dissolution\"]].", "print(qc[[\"batch\", \"dissolution\"]].head(3))"]},
        {"title": "Dissolution failures", "md": "Dissolution limit **ಕನಿಷ್ಠ 80**. **80 ಕ್ಕಿಂತ ಕಡಿಮೆ** ಇರುವ batches ನ rows print ಮಾಡಿ, ನಂತರ ಅವು **ಎಷ್ಟು**. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["low = qc[\"dissolution\"] < 80 mask ಮಾಡುತ್ತೆ.", "print(qc[low]), ನಂತರ print(low.sum())"]},
        {"title": "Assay limits ಹೊರಗೆ", "md": "**between()** ಮತ್ತು **~** ಬಳಸಿ, assay **95 ಇಂದ 105 ರ ಹೊರಗೆ** ಇರುವ batch numbers ನ list print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["ok = qc[\"assay\"].between(95, 105); ಹೊರಗಿನ batches ಗೆ ~ok True.", "print(list(qc[~ok][\"batch\"]))"],
         "solutionNote": "`qc.loc[~ok, \"batch\"]` ಅದೇ column ಅನ್ನು ಒಂದೇ step ನಲ್ಲಿ ಆಯ್ಕೆ ಮಾಡುತ್ತೆ. ಎರಡೂ B102 ಕೊಡುತ್ತವೆ, 94.1 ರಲ್ಲಿ ತುಂಬಾ ಕಡಿಮೆ, ಮತ್ತು B108, 106.2 ರಲ್ಲಿ ತುಂಬಾ ಹೆಚ್ಚು."},
        {"title": "ಗಟ್ಟಿ Metformin tablets flag ಮಾಡಿ", "md": "ಪ್ರತಿ batch ಗೆ `OK` ಅನ್ನುವ **note** column ಮಾಡಿ. ನಂತರ **.loc** ಇಂದ, **hardness 7 ಕ್ಕಿಂತ ಹೆಚ್ಚು** ಇರುವ **Metformin** batches ಗೆ ಅದನ್ನು `Check` ಮಾಡಿ. ಪ್ರತಿ note ಎಷ್ಟು ಅಂತ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["hard = (qc[\"drug\"] == \"Metformin\") & (qc[\"hardness\"] > 7)", "qc[\"note\"] = \"OK\", ನಂತರ qc.loc[hard, \"note\"] = \"Check\", ನಂತರ print(qc[\"note\"].value_counts())"],
         "solutionNote": "B103 (7.4) ಮತ್ತು B107 (7.2) flag ಆಗುತ್ತವೆ. B104 ಕೂಡ Metformin, ಆದರೆ 7.0, 7 ಕ್ಕಿಂತ ಹೆಚ್ಚಲ್ಲ: `>` limit ಅನ್ನು ಬಿಡುತ್ತೆ, `>=` ಸೇರಿಸುತ್ತಿತ್ತು."},
    ],
    "quiz": [
        {"q": "`qc[[\"batch\", \"assay\"]]` ನಿಮಗೆ ಏನು ಕೊಡುತ್ತೆ?", "why": "ಒಳಗಿನ brackets ಹೆಸರುಗಳ list ಮಾಡುತ್ತವೆ; columns ನ list ಚಿಕ್ಕ DataFrame ಕೊಡುತ್ತೆ."},
        {"q": "`qc[\"assay\"] < 95` ಏನು?", "why": "Column ಮೇಲಿನ comparison mask ಕೊಡುತ್ತೆ. ಅದನ್ನು qc[...] ಒಳಗೆ ಇಟ್ಟಾಗ rows ಉಳಿಯುತ್ತವೆ."},
        {"q": "Assay 95 ಕ್ಕಿಂತ ಕೆಳಗೆ **ಅಥವಾ** 105 ಕ್ಕಿಂತ ಮೇಲೆ ಇರುವ batches ಅನ್ನು ಯಾವುದು ಉಳಿಸುತ್ತೆ?", "why": "| ಅಂದರೆ or, ಮತ್ತು ಪ್ರತಿ condition ಗೆ brackets ಬೇಕು. & ಎರಡನ್ನೂ ಒಟ್ಟಿಗೆ ಕೇಳುತ್ತೆ, ಯಾವ value ಕೂಡ ಹಾಗಿರಲಾರದು."},
        {"q": "ಒಂದು batch ನ assay ನಿಖರವಾಗಿ 105.0. ಅದಕ್ಕೆ `qc[\"assay\"].between(95, 105)` True ಆಗುತ್ತಾ?", "why": "between() default ಆಗಿ ಎರಡೂ ತುದಿ ಸೇರಿಸುತ್ತೆ, pharmacopoeial range ತರಹ."},
        {"q": "`ok` limits ಒಳಗಿನ batches ನ mask. ಹೊರಗಿನ batches ಅನ್ನು ಯಾವುದು ಕೊಡುತ್ತೆ?", "why": "~ mask ನ ಪ್ರತಿ True ಮತ್ತು False ಅನ್ನು ತಿರುಗಿಸುತ್ತೆ. not ಒಂದೇ True ಅಥವಾ False ಮೇಲೆ ಮಾತ್ರ ಕೆಲಸ ಮಾಡುತ್ತೆ."},
        {"q": "`qc` ನಲ್ಲೇ failing batches ನ status ಅನ್ನು Hold ಮಾಡುವ line ಯಾವುದು?", "why": ".loc[rows, column] = value ಮೂಲ table ಅನ್ನು ಆ rows ನಲ್ಲಿ ಮಾತ್ರ ಬದಲಿಸುತ್ತೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 4.5 · Filtering ಮತ್ತು selecting",
        "children": [
            {"label": "Columns", "children": [{"label": "df[\"a\"] → Series"}, {"label": "df[[\"a\", \"b\"]] → table"}, {"label": "List ನ ಕ್ರಮ"}]},
            {"label": "Mask", "children": [{"label": "df[\"a\"] < 95"}, {"label": "ಪ್ರತಿ row True / False"}, {"label": "mask.sum() ಎಣಿಸುತ್ತೆ"}]},
            {"label": "Filter", "children": [{"label": "df[mask]"}, {"label": "Labels ಉಳಿಯುತ್ತವೆ"}, {"label": "ಮೂಲ ಬದಲಾಗಲ್ಲ"}]},
            {"label": "ಜೋಡಿಸಿ", "children": [{"label": "& and, | or, ~ not"}, {"label": "ಪ್ರತಿಯೊಂದು brackets ನಲ್ಲಿ"}, {"label": "between(), isin()"}]},
            {"label": ".loc", "children": [{"label": "loc[rows, cols]"}, {"label": "loc[mask, \"col\"] = value"}, {"label": "iloc = positions"}]},
        ],
    },
    "summary": [
        "`df[\"a\"]` ಒಂದು column ಆಯ್ಕೆ ಮಾಡುತ್ತೆ (Series); `df[[\"a\", \"b\"]]` ಹಲವು (DataFrame).",
        "`df[\"assay\"] < 95` ತರಹದ condition **mask** ಮಾಡುತ್ತೆ: ಪ್ರತಿ row ಗೆ True ಅಥವಾ False. `mask.sum()` Trues ಎಣಿಸುತ್ತೆ.",
        "`df[mask]` **filter** ಮಾಡುತ್ತೆ: True rows ಅನ್ನು ಮಾತ್ರ ಅವುಗಳ labels ಜೊತೆ ಉಳಿಸುತ್ತೆ, `df` ಅನ್ನು ಬದಲಿಸಲ್ಲ.",
        "Masks ಅನ್ನು `&`, `|` ಮತ್ತು `~` ಇಂದ ಜೋಡಿಸಿ, ಪ್ರತಿ condition brackets ನಲ್ಲಿ; `between(low, high)` range test ಮಾಡುತ್ತೆ, ತುದಿಗಳು ಸೇರಿ, `isin([...])` list test ಮಾಡುತ್ತೆ.",
        "`df.loc[rows, columns]` label ಅಥವಾ mask ಇಂದ ಆಯ್ಕೆ ಮಾಡುತ್ತೆ, ಮತ್ತು `df.loc[mask, \"col\"] = value` ಮೂಲ table ನ ಆ rows ಅನ್ನು ಮಾತ್ರ ಬದಲಿಸುತ್ತೆ.",
    ],
}

NARR = {
    "hi": [
        "यह program specification को हर batch पर एक साथ लगाता है और तय करता है कि कौन-से release हो सकते हैं।",
        "साफ़ किए गए QC results: दस batches, assay, dissolution और hardness के साथ। Lines सोलह से उन्नीस उन्हें save करके q c में पढ़ती हैं।",
        "पूरी specification एक line में। Assay पचानवे और एक सौ पाँच के बीच, और, ampersand के साथ, dissolution कम से कम अस्सी। in spec हर उस batch के लिए True है जो दोनों पूरी करता है।",
        "एक नया status column, शुरुआत में हर batch के लिए Release।",
        "Tilde mask को पलट देता है। loc spec से बाहर वाले batches चुनता है और उनका status Hold करता है।",
        "फिर loc, इस बार hold किए batches को सिर्फ़ उन तीन columns के साथ दिखाने के लिए जो कारण बताते हैं। B एक सौ दो और B एक सौ आठ assay में fail; B एक सौ तीन और B एक सौ छह dissolution में।",
        "Status column पर value counts: छह release, चार hold।",
        "Ampersand से जुड़ी दो conditions, हर एक अपने brackets में: Paracetamol, और released।",
        "Paracetamol के तीन batches बाहर जा सकते हैं: B एक सौ एक, B एक सौ पाँच और B एक सौ नौ।",
    ],
    "kn": [
        "ಈ program specification ಅನ್ನು ಪ್ರತಿ batch ಮೇಲೆ ಒಟ್ಟಿಗೆ ಅನ್ವಯಿಸಿ ಯಾವುದನ್ನು release ಮಾಡಬಹುದು ಅಂತ ತೀರ್ಮಾನಿಸುತ್ತೆ.",
        "ಸ್ವಚ್ಛ ಮಾಡಿದ QC results: ಹತ್ತು batches, assay, dissolution ಮತ್ತು hardness ಜೊತೆ. ಹದಿನಾರರಿಂದ ಹತ್ತೊಂಬತ್ತರವರೆಗಿನ lines ಅವನ್ನು save ಮಾಡಿ q c ಗೆ ಓದುತ್ತವೆ.",
        "ಇಡೀ specification ಒಂದೇ line ನಲ್ಲಿ. Assay ತೊಂಬತ್ತೈದು ಮತ್ತು ನೂರ ಐದರ ನಡುವೆ, ಮತ್ತು, ampersand ಜೊತೆ, dissolution ಕನಿಷ್ಠ ಎಂಬತ್ತು. ಎರಡನ್ನೂ ಪೂರೈಸುವ ಪ್ರತಿ batch ಗೆ in spec True.",
        "ಹೊಸ status column, ಮೊದಲಿಗೆ ಪ್ರತಿ batch ಗೆ Release.",
        "Tilde mask ಅನ್ನು ತಿರುಗಿಸುತ್ತೆ. loc spec ಹೊರಗಿನ batches ಆಯ್ಕೆ ಮಾಡಿ ಅವುಗಳ status ಅನ್ನು Hold ಮಾಡುತ್ತೆ.",
        "ಮತ್ತೆ loc, ಈ ಸಲ hold ಆದ batches ಅನ್ನು ಕಾರಣ ವಿವರಿಸುವ ಮೂರು columns ಜೊತೆ ಮಾತ್ರ ತೋರಿಸಲು. B ನೂರ ಎರಡು ಮತ್ತು B ನೂರ ಎಂಟು assay ನಲ್ಲಿ fail; B ನೂರ ಮೂರು ಮತ್ತು B ನೂರ ಆರು dissolution ನಲ್ಲಿ.",
        "Status column ಮೇಲೆ value counts: ಆರು release, ನಾಲ್ಕು hold.",
        "Ampersand ಇಂದ ಜೋಡಿಸಿದ ಎರಡು conditions, ಪ್ರತಿಯೊಂದೂ ತನ್ನದೇ brackets ನಲ್ಲಿ: Paracetamol, ಮತ್ತು released.",
        "ಮೂರು Paracetamol batches ಹೊರಗೆ ಹೋಗಬಹುದು: B ನೂರ ಒಂದು, B ನೂರ ಐದು ಮತ್ತು B ನೂರ ಒಂಬತ್ತು.",
    ],
}

ANIM = {
    "hi": [
        "यह assay column है। Specification कहती है पचानवे से एक सौ पाँच। कौन-से batches इसे पूरा करते हैं?",
        "between हर value एक साथ check करता है और हर batch के लिए True या False लौटाता है। जवाबों का वह column mask है।",
        "Tilde mask को पलट देता है, इसलिए अब True limits के बाहर वाले batches को mark करता है: B एक सौ दो और B एक सौ आठ।",
        "Mask को brackets के अंदर रखिए, और सिर्फ़ True rows गुज़रती हैं। Table filter हो गई।",
        "और loc के साथ, वही mask तय करता है कि कौन-सी rows बदलें: वे दो batches Hold mark होते हैं, और बाकी Release रहते हैं।",
        "Condition, mask, filter। कोई loop नहीं, कोई if नहीं, और यही तीन steps दस batches पर भी चलते हैं और दस हज़ार पर भी।",
    ],
    "kn": [
        "ಇದು assay column. Specification ತೊಂಬತ್ತೈದರಿಂದ ನೂರ ಐದು ಅನ್ನುತ್ತೆ. ಯಾವ batches ಅದನ್ನು ಪೂರೈಸುತ್ತವೆ?",
        "between ಪ್ರತಿ value ಅನ್ನು ಒಟ್ಟಿಗೆ check ಮಾಡಿ ಪ್ರತಿ batch ಗೆ True ಅಥವಾ False ಕೊಡುತ್ತೆ. ಉತ್ತರಗಳ ಆ column ಏ mask.",
        "Tilde mask ಅನ್ನು ತಿರುಗಿಸುತ್ತೆ, ಹಾಗಾಗಿ ಈಗ True limits ಹೊರಗಿನ batches ಅನ್ನು ಗುರುತಿಸುತ್ತೆ: B ನೂರ ಎರಡು ಮತ್ತು B ನೂರ ಎಂಟು.",
        "Mask ಅನ್ನು brackets ಒಳಗೆ ಇಡಿ, True rows ಮಾತ್ರ ಹಾದುಬರುತ್ತವೆ. Table filter ಆಯಿತು.",
        "ಮತ್ತು loc ಜೊತೆ, ಅದೇ mask ಯಾವ rows ಬದಲಿಸಬೇಕು ಅಂತ ಆಯ್ಕೆ ಮಾಡುತ್ತೆ: ಆ ಎರಡು batches Hold ಆಗುತ್ತವೆ, ಉಳಿದವು Release ಆಗಿಯೇ ಇರುತ್ತವೆ.",
        "Condition, mask, filter. Loop ಇಲ್ಲ, if ಇಲ್ಲ, ಮತ್ತು ಇದೇ ಮೂರು steps ಹತ್ತು batches ಗೂ ಹತ್ತು ಸಾವಿರಕ್ಕೂ ಕೆಲಸ ಮಾಡುತ್ತವೆ.",
    ],
}

if __name__ == "__main__":
    build("4-5", "anim-mask", T, NARR, ANIM)
