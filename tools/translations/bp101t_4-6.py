"""Lesson 4.6 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en46", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_4-6_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "हर drug का एक number",
        "md": "महीने की QA meeting को बारह rows नहीं चाहिए। उसे ऐसे जवाब चाहिए: **हर drug का average dissolution क्या है? कौन-सा drug सबसे ज़्यादा fail होता है? क्या line B, line A से खराब है?**\n\nइन सब सवालों का आकार एक जैसा है। Batches को groups में बाँटो — drug से, या production line से। हर group के लिए एक number निकालो — mean, count, minimum। जवाबों को साथ-साथ रखो।\n\n4.5 की जानकारी से आप यह एक-एक drug करके कर सकते हैं: Paracetamol की rows filter करो, mean लो, फिर Metformin, फिर Amoxicillin। pandas सारे groups `groupby` से **एक** line में करता है। Table को ऐसे summarise करना **aggregation** कहलाता है, और यह batches की list को report में बदल देता है।",
    },
    "learn": [
        "**groupby()** table को groups में कैसे बाँटता है और हर group का एक नतीजा कैसे देता है",
        "**agg()** हर group के लिए कई statistics एक साथ कैसे निकालता है: count, mean, min और max",
        "**size()** से हर group की rows, और mask के sum से हर group के failures कैसे गिनें",
        "दो columns से group कैसे करें, जवाब को **pd.pivot_table()** से **pivot table** में कैसे रखें, और **sort_values()** से rank कैसे करें",
    ],
    "explanation": [
        {
            "heading": "हर group का एक number: groupby()",
            "md": "तीन drugs के बारह batches, lines A और B पर बने। सवाल: हर drug का mean dissolution।\n\n" + E.C_GROUP + "\n" + E.O_GROUP + "\n\nLine को तीन हिस्सों में पढ़िए। `qc.groupby(\"drug\")` rows को हर drug के एक group में **बाँटता** है। `[\"dissolution\"]` वह column चुनता है जिस पर काम करना है। `.mean()` हर group पर **लगाया** जाता है, और जवाब एक Series में **जोड़े** जाते हैं, drug names उसके index बनकर, वर्णमाला के क्रम में।\n\nParacetamol का average 90.0% है, 80% limit से आराम से ऊपर। Metformin का 80.5% मुश्किल से ऊपर है: limit के इतने पास का mean बताता है कि कुछ batches शायद उससे नीचे हैं। अगले sections पता लगाते हैं।",
            "callout": {"title": "groupby(): split, apply, combine", "md": "`df.groupby(\"key\")[\"column\"].mean()` rows को एक जैसे key वाले groups में **split** करता है, हर group के column पर calculation **apply** करता है, और नतीजों को **combine** करता है, हर group का एक। `.sum()`, `.count()`, `.min()`, `.max()` और `.median()` भी ऐसे ही काम करते हैं।"},
        },
        {
            "heading": "हर group के कई numbers: agg()",
            "md": "अकेला mean फैलाव छिपा देता है। `agg()` statistics की list लेता है और हर group के लिए सब निकालता है।\n\n" + E.C_AGG + "\n" + E.O_AGG + "\n\nनतीजा एक table है: हर drug की एक row, हर statistic का एक column। अब Metformin की कहानी साफ़ है: उसका **min** 76 है, 80 से नीचे, इसलिए कम से कम एक batch fail हुआ। Amoxicillin का 79 भी fail है। Paracetamol का सबसे खराब batch, 87, आराम से pass है।\n\n**count** भी मायने रखता है। Paracetamol के पाँच batches पर Amoxicillin के सिर्फ़ तीन: तीन results का mean पाँच के mean से कमज़ोर सबूत है, और report में दोनों दिखने चाहिए।\n\nदूसरा print double brackets से **दो** columns चुनता है, 4.5 की तरह, और हर drug का हर एक का mean पाता है। तीनों drugs का assay लगभग 99% है, इसलिए इस महीने problem dissolution है, content नहीं।",
            "callout": {"title": "हमेशा count दिखाइए", "md": "हर `agg()` list में `\"count\"` पहले रखिए। दो batches पर बना group mean और बीस पर बना mean report में एक जैसे दिखते हैं, जब तक count उनके पास न हो।"},
        },
        {
            "heading": "हर group की गिनती: size() और mask का sum",
            "md": "दो तरह की गिनती बार-बार आती है: हर group में कितने batches हैं, और उनमें से कितने **fail** हुए।\n\n" + E.C_COUNT + "\n" + E.O_COUNT + "\n\n`size()` हर group की rows गिनता है: हर line पर छह batches।\n\nFailures के लिए, पहले एक mask column बनाइए, `fail`, जहाँ dissolution 80 से नीचे है वहाँ True (4.5)। फिर उसे group कीजिए: `.sum()` हर group के Trues गिनता है, क्योंकि True 1 गिना जाता है। Metformin के दो failures, Amoxicillin का एक, Paracetamol का कोई नहीं।\n\nTrue/False column का `.mean()` True वाले हिस्से का **fraction** है, इसलिए 100 से गुणा करने पर percent में failure rate मिलता है। Line A ने 6 में से 1 batch fail किया, 16.7%; line B ने 6 में से 2, 33.3%। Line B का rate line A का दोगुना है, जो meeting में पूछने लायक है।",
            "callout": {"title": "size() और count()", "md": "`groupby(...).size()` हर group की **rows** गिनता है। `groupby(...)[\"column\"].count()` उस column की **भरी** values गिनता है, NaN छोड़कर। Missing results होने पर दोनों अलग होते हैं; वह फ़र्क हर group की missing values की संख्या है।"},
        },
        {
            "heading": "एक साथ दो keys, और pivot_table()",
            "md": "Dissolution की problem drug की है या line की? **दोनों** से group कीजिए।\n\n" + E.C_PIVOT + "\n" + E.O_PIVOT + "\n\nKeys की list, `[\"drug\", \"line\"]`, हर **combination** का एक group बनाती है: छह groups। पहले print में दो levels वाला index है, पहले drug फिर line, जो सही है पर पढ़ने में मुश्किल।\n\n`pd.pivot_table()` उन्हीं numbers को grid में रखता है: `index` rows देता है, `columns` columns, `values` summarise होने वाला column और `aggfunc` calculation। अब जवाब साफ़ दिखता है: **line A पर बना Metformin** औसतन 79.5% है, limit से नीचे। Line B पर Metformin 81.5% पर ठीक है। Problem एक product की एक line पर है — जो कोई भी overall average नहीं दिखाता।",
            "callout": {"title": "Pivot table", "md": "**Pivot table** दो और columns के हर combination के लिए एक column summarise करता है, एक rows की तरह और दूसरा columns की तरह: `pd.pivot_table(df, values=\"dissolution\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")`। यह Excel के pivot table जैसा ही है।"},
        },
        {
            "heading": "जवाबों को rank कीजिए: sort_values()",
            "md": "Group के नतीजे वर्णमाला के क्रम में आते हैं। Report को आमतौर पर उन्हें rank किया हुआ चाहिए।\n\n" + E.C_SORT + "\n" + E.O_SORT + "\n\n`sort_values()` Series को उसकी values से sort करता है, सबसे छोटी पहले; `ascending=False` सबसे बड़ी पहले रखता है। `idxmin()` सबसे छोटी value का **label** देता है और `min()` खुद value: Metformin, 80.5 पर। (`idxmax()` और `max()` उनके साथी हैं।)\n\nDataFrame आपके बताए column से sort होता है। आखिरी print सबसे कम dissolution वाले तीन batches दिखाता है — B203, B211 और B206, तीनों failures — सिर्फ़ उन columns के साथ जो कारण बताते हैं। उनके index labels, 2, 10 और 5, अब भी `qc` में उनकी rows की ओर इशारा करते हैं।",
            "callout": {"title": "सबसे खराब पहले", "md": "QC report के लिए ऐसे sort कीजिए कि problem सबसे ऊपर हो: failures घटते क्रम में, dissolution बढ़ते क्रम में। पढ़ने वाले को पहले वह दिखना चाहिए जिस पर action चाहिए, फिर वह जो ठीक रहा।"},
        },
    ],
    "walkthrough": {
        "intro": "यह program बारह batch results को उन तीन जवाबों में बदलता है जो QA meeting को चाहिए: हर drug का dissolution summary, हर drug के failures, और हर line का failure rate।",
        "keyTerms": [
            {"meaning": "एक जैसे key वाली rows के हर group के लिए col का एक mean।"},
            {"meaning": "हर group के कई statistics, हर एक का एक column।"},
            {"meaning": "हर group में rows की संख्या।"},
            {"meaning": "हर group के Trues / True वाला fraction।"},
            {"meaning": "Groups के हर जोड़े के लिए एक statistic का grid।"},
            {"meaning": "Values क्रम में, सबसे बड़ी पहले।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors spelling की हैं: ऐसा नाम जो pandas को नहीं मिलता।",
        "examples": [
            {"title": "ऐसे column से group करना जो है ही नहीं", "md": "Column `drug` है, छोटे d के साथ। Column names बिल्कुल match होते हैं, जैसा 4.1 से हर lesson में। उन्हें `list(qc.columns)` से copy कीजिए।"},
            {"title": "ऐसा statistic जो pandas नहीं जानता", "md": "`agg()` list का हर नाम pandas method होना चाहिए। `average` method नहीं है; mean `\"mean\"` है। आम नाम हैं `count`, `sum`, `mean`, `median`, `min`, `max` और `std`।"},
        ],
    },
    "mistakes": [
        {"mistake": "बिना calculation के `qc.groupby(\"drug\")` print करना", "see": "कोई error नहीं, पर numbers की जगह `<pandas.core.groupby.generic.DataFrameGroupBy object at 0x...>`", "fix": "groupby सिर्फ़ बाँटता है। बताइए क्या निकालना है: `qc.groupby(\"drug\")[\"dissolution\"].mean()`।"},
        {"mistake": "पूरी grouped table का average: `qc.groupby(\"drug\").mean()`", "see": "`numeric_only` के बारे में लंबी `FutureWarning`; pandas 2 और बाद में `TypeError`, क्योंकि `batch` और `line` text हैं", "fix": "Average करने वाले columns का नाम दीजिए: `qc.groupby(\"drug\")[[\"assay\", \"dissolution\"]].mean()`।"},
        {"mistake": "उम्मीद करना कि `sort_values()` सबसे बड़ी पहले रखेगा", "see": "कोई error नहीं, पर सबसे अच्छा drug report में सबसे नीचे", "fix": "Default सबसे छोटी पहले है। सबसे बड़ी पहले के लिए `sort_values(ascending=False)`।"},
        {"mistake": "Group mean को उसके count के बिना report करना", "see": "कोई error नहीं, पर दो batches का mean बीस के mean जितना पक्का दिखता है", "fix": "`agg([\"count\", \"mean\", ...])` use कीजिए ताकि हर mean के पास batches की संख्या हो।"},
    ],
    "tasks": [
        {"title": "हर drug का mean assay", "md": "**हर drug का mean assay** print कीजिए, **1** decimal तक round करके। Output बिल्कुल यह होना चाहिए:",
         "hints": ["drug से group कीजिए, assay column चुनिए, फिर mean लीजिए।", "print(qc.groupby(\"drug\")[\"assay\"].mean().round(1))"]},
        {"title": "हर line की assay range", "md": "**agg()** से हर production **line** का **सबसे कम और सबसे ज़्यादा assay** print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["agg statistic names की list लेता है: [\"min\", \"max\"]।", "print(qc.groupby(\"line\")[\"assay\"].agg([\"min\", \"max\"]))"],
         "solutionNote": "Line B का सबसे कम assay, 94.1, 95 से नीचे है: B202 assay में भी fail है। दोनों tests पर line B ही देखने लायक है।"},
        {"title": "हर line के failures", "md": "`fail` column आपके लिए बना दिया गया है: जहाँ dissolution 80 से नीचे है वहाँ True। **हर line के failures की संख्या** print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["True 1 गिना जाता है, इसलिए group के अंदर fail का sum उसके failures गिनता है।", "print(qc.groupby(\"line\")[\"fail\"].sum())"]},
        {"title": "Drug और line से assay", "md": "**Mean assay** का **pivot table** बनाइए, **drugs rows** में और **lines columns** में, **1** decimal तक round करके। Output बिल्कुल यह होना चाहिए:",
         "hints": ["pd.pivot_table(qc, values=\"assay\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")", "नतीजा एक variable में रखिए, फिर print(table.round(1))।"],
         "solutionNote": "Metformin को छोड़कर हर product का average line B पर line A से कम है। t2 के साथ मिलाकर, यह line B के dissolution के साथ उसके assay की ओर भी इशारा करता है।"},
    ],
    "quiz": [
        {"q": "`qc.groupby(\"drug\")[\"dissolution\"].mean()` क्या लौटाता है?", "why": "groupby drug से बाँटता है, हर group पर mean लगता है, और जवाब जुड़ते हैं: हर drug का एक।"},
        {"q": "कौन-सा हर drug के dissolution का count, mean और max एक table में देता है?", "why": "agg statistics की list लेता है और हर एक का column बनाता है, हर group की एक row।"},
        {"q": "`fail` हर failed batch के लिए True है। `qc.groupby(\"line\")[\"fail\"].mean()` क्या देता है?", "why": "True 1 और False 0 गिना जाता है, इसलिए mean True वाला fraction है। sum() गिनती देता।"},
        {"q": "`groupby(...).size()` और `groupby(...)[\"col\"].count()` में क्या फ़र्क है?", "why": "Missing values होने पर count, size से हर group के NaN की संख्या जितना कम होता है।"},
        {"q": "`pd.pivot_table(qc, values=\"dissolution\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")` में rows क्या हैं?", "why": "index rows तय करता है और columns columns; values वह column है जो summarise होता है।"},
        {"q": "Group means की Series को सबसे बड़ी पहले कैसे list करें?", "why": "sort_values default रूप से सबसे छोटी पहले sort करता है; ascending=False उसे उलट देता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 4.6 · Grouping और aggregation",
        "children": [
            {"label": "groupby()", "children": [{"label": "Key से split"}, {"label": "mean, sum... apply"}, {"label": "Combine: हर group का एक"}]},
            {"label": "agg()", "children": [{"label": "[\"count\", \"mean\", \"min\"]"}, {"label": "हर एक का column"}, {"label": "Count दिखाइए"}]},
            {"label": "गिनती", "children": [{"label": "size() = rows"}, {"label": "mask.sum() = failures"}, {"label": "mask.mean() = rate"}]},
            {"label": "दो keys", "children": [{"label": "groupby([\"drug\", \"line\"])"}, {"label": "pd.pivot_table()"}, {"label": "index / columns / values"}]},
            {"label": "Ranking", "children": [{"label": "sort_values()"}, {"label": "ascending=False"}, {"label": "idxmin() / idxmax()"}]},
        ],
    },
    "summary": [
        "`df.groupby(\"key\")[\"col\"].mean()` rows को key से **split** करता है, हर group पर mean **apply** करता है और जवाब **combine** करता है: हर group का एक।",
        "`.agg([\"count\", \"mean\", \"min\", \"max\"])` हर group के कई statistics देता है; mean के साथ हमेशा count दिखाइए।",
        "`size()` हर group की rows गिनता है; True/False column का हर group में sum failures गिनता है, और उसका mean failure fraction है।",
        "हर combination के लिए keys की list से group कीजिए, या `pd.pivot_table(df, values, index, columns, aggfunc)` से grid बनाइए।",
        "`sort_values(ascending=False)` नतीजों को rank करता है, सबसे बड़ा पहले; `idxmin()` और `idxmax()` सबसे छोटी या बड़ी value वाले group का नाम बताते हैं।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ಪ್ರತಿ drug ಗೆ ಒಂದು number",
        "md": "ತಿಂಗಳ QA meeting ಗೆ ಹನ್ನೆರಡು rows ಬೇಡ. ಅದಕ್ಕೆ ಇಂಥ ಉತ್ತರಗಳು ಬೇಕು: **ಪ್ರತಿ drug ನ average dissolution ಎಷ್ಟು? ಯಾವ drug ಹೆಚ್ಚಾಗಿ fail ಆಗುತ್ತೆ? Line B, line A ಗಿಂತ ಕೆಟ್ಟದಾ?**\n\nಈ ಎಲ್ಲಾ ಪ್ರಶ್ನೆಗಳ ಆಕಾರ ಒಂದೇ. Batches ಅನ್ನು groups ಆಗಿ ವಿಭಜಿಸಿ — drug ಇಂದ, ಅಥವಾ production line ಇಂದ. ಪ್ರತಿ group ಗೆ ಒಂದು number ಲೆಕ್ಕ ಹಾಕಿ — mean, count, minimum. ಉತ್ತರಗಳನ್ನು ಅಕ್ಕಪಕ್ಕ ಇಡಿ.\n\n4.5 ರಲ್ಲಿ ಕಲಿತದ್ದರಿಂದ ಇದನ್ನು ಒಂದೊಂದೇ drug ಆಗಿ ಮಾಡಬಹುದು: Paracetamol rows filter ಮಾಡಿ, mean ತೆಗೆಯಿರಿ, ನಂತರ Metformin, ನಂತರ Amoxicillin. pandas ಎಲ್ಲಾ groups ಅನ್ನು `groupby` ಇಂದ **ಒಂದೇ** line ನಲ್ಲಿ ಮಾಡುತ್ತೆ. Table ಅನ್ನು ಹೀಗೆ summarise ಮಾಡುವುದನ್ನು **aggregation** ಅನ್ನುತ್ತಾರೆ, ಮತ್ತು ಅದು batches ನ list ಅನ್ನು report ಆಗಿ ಬದಲಿಸುತ್ತೆ.",
    },
    "learn": [
        "**groupby()** table ಅನ್ನು groups ಆಗಿ ಹೇಗೆ ವಿಭಜಿಸಿ ಪ್ರತಿ group ಗೆ ಒಂದು ಫಲಿತಾಂಶ ಕೊಡುತ್ತೆ",
        "**agg()** ಪ್ರತಿ group ಗೆ ಹಲವು statistics ಅನ್ನು ಒಟ್ಟಿಗೆ ಹೇಗೆ ಲೆಕ್ಕ ಹಾಕುತ್ತೆ: count, mean, min ಮತ್ತು max",
        "**size()** ಇಂದ ಪ್ರತಿ group ನ rows, ಮತ್ತು mask ನ sum ಇಂದ ಪ್ರತಿ group ನ failures ಎಣಿಸುವುದು ಹೇಗೆ",
        "ಎರಡು columns ಇಂದ group ಮಾಡುವುದು, ಉತ್ತರವನ್ನು **pd.pivot_table()** ಇಂದ **pivot table** ಆಗಿ ಇಡುವುದು, ಮತ್ತು **sort_values()** ಇಂದ rank ಮಾಡುವುದು ಹೇಗೆ",
    ],
    "explanation": [
        {
            "heading": "ಪ್ರತಿ group ಗೆ ಒಂದು number: groupby()",
            "md": "ಮೂರು drugs ನ ಹನ್ನೆರಡು batches, lines A ಮತ್ತು B ಮೇಲೆ ಮಾಡಿದವು. ಪ್ರಶ್ನೆ: ಪ್ರತಿ drug ನ mean dissolution.\n\n" + E.C_GROUP + "\n" + E.O_GROUP + "\n\nLine ಅನ್ನು ಮೂರು ಭಾಗಗಳಲ್ಲಿ ಓದಿ. `qc.groupby(\"drug\")` rows ಅನ್ನು ಪ್ರತಿ drug ಗೆ ಒಂದು group ಆಗಿ **ವಿಭಜಿಸುತ್ತೆ**. `[\"dissolution\"]` ಕೆಲಸ ಮಾಡಬೇಕಾದ column ಆಯ್ಕೆ ಮಾಡುತ್ತೆ. `.mean()` ಪ್ರತಿ group ಮೇಲೆ **ಅನ್ವಯಿಸಲಾಗುತ್ತೆ**, ಮತ್ತು ಉತ್ತರಗಳನ್ನು ಒಂದು Series ಆಗಿ **ಜೋಡಿಸಲಾಗುತ್ತೆ**, drug names ಅದರ index ಆಗಿ, ಅಕ್ಷರ ಕ್ರಮದಲ್ಲಿ.\n\nParacetamol ನ average 90.0%, 80% limit ಗಿಂತ ಆರಾಮವಾಗಿ ಮೇಲೆ. Metformin ನ 80.5% ಕಷ್ಟಪಟ್ಟು ಮೇಲಿದೆ: limit ಗೆ ಅಷ್ಟು ಹತ್ತಿರದ mean ಅಂದರೆ ಕೆಲವು batches ಬಹುಶಃ ಅದರ ಕೆಳಗಿವೆ. ಮುಂದಿನ sections ಕಂಡುಹಿಡಿಯುತ್ತವೆ.",
            "callout": {"title": "groupby(): split, apply, combine", "md": "`df.groupby(\"key\")[\"column\"].mean()` rows ಅನ್ನು ಒಂದೇ key ಇರುವ groups ಆಗಿ **split** ಮಾಡುತ್ತೆ, ಪ್ರತಿ group ನ column ಮೇಲೆ calculation **apply** ಮಾಡುತ್ತೆ, ಮತ್ತು ಫಲಿತಾಂಶಗಳನ್ನು **combine** ಮಾಡುತ್ತೆ, ಪ್ರತಿ group ಗೆ ಒಂದು. `.sum()`, `.count()`, `.min()`, `.max()` ಮತ್ತು `.median()` ಕೂಡ ಹೀಗೇ ಕೆಲಸ ಮಾಡುತ್ತವೆ."},
        },
        {
            "heading": "ಪ್ರತಿ group ಗೆ ಹಲವು numbers: agg()",
            "md": "ಒಂಟಿ mean ಹರಡುವಿಕೆಯನ್ನು ಅಡಗಿಸುತ್ತೆ. `agg()` statistics ನ list ತೆಗೆದುಕೊಂಡು ಪ್ರತಿ group ಗೆ ಎಲ್ಲವನ್ನೂ ಲೆಕ್ಕ ಹಾಕುತ್ತೆ.\n\n" + E.C_AGG + "\n" + E.O_AGG + "\n\nಫಲಿತಾಂಶ ಒಂದು table: ಪ್ರತಿ drug ಗೆ ಒಂದು row, ಪ್ರತಿ statistic ಗೆ ಒಂದು column. ಈಗ Metformin ನ ಕಥೆ ಸ್ಪಷ್ಟ: ಅದರ **min** 76, 80 ಕ್ಕಿಂತ ಕೆಳಗೆ, ಹಾಗಾಗಿ ಕನಿಷ್ಠ ಒಂದು batch fail. Amoxicillin ನ 79 ಕೂಡ fail. Paracetamol ನ ಅತ್ಯಂತ ಕೆಟ್ಟ batch, 87, ಆರಾಮವಾಗಿ pass.\n\n**count** ಕೂಡ ಮುಖ್ಯ. Paracetamol ಗೆ ಐದು batches, Amoxicillin ಗೆ ಮೂರೇ: ಮೂರು results ನ mean ಐದರ mean ಗಿಂತ ದುರ್ಬಲ ಸಾಕ್ಷಿ, ಮತ್ತು report ಎರಡನ್ನೂ ತೋರಿಸಬೇಕು.\n\nಎರಡನೇ print double brackets ಇಂದ **ಎರಡು** columns ಆಯ್ಕೆ ಮಾಡುತ್ತೆ, 4.5 ರ ಹಾಗೆ, ಮತ್ತು ಪ್ರತಿ drug ಗೆ ಪ್ರತಿಯೊಂದರ mean ಪಡೆಯುತ್ತೆ. ಮೂರೂ drugs ನ assay ಸುಮಾರು 99%, ಹಾಗಾಗಿ ಈ ತಿಂಗಳ problem dissolution, content ಅಲ್ಲ.",
            "callout": {"title": "ಯಾವಾಗಲೂ count ತೋರಿಸಿ", "md": "ಪ್ರತಿ `agg()` list ನಲ್ಲಿ `\"count\"` ಮೊದಲು ಇಡಿ. ಎರಡು batches ನ group mean ಮತ್ತು ಇಪ್ಪತ್ತರ mean, count ಪಕ್ಕದಲ್ಲಿ ಇಲ್ಲದಿದ್ದರೆ report ನಲ್ಲಿ ಒಂದೇ ತರಹ ಕಾಣುತ್ತವೆ."},
        },
        {
            "heading": "ಪ್ರತಿ group ನ ಎಣಿಕೆ: size() ಮತ್ತು mask ನ sum",
            "md": "ಎರಡು ರೀತಿಯ ಎಣಿಕೆ ಪದೇ ಪದೇ ಬರುತ್ತೆ: ಪ್ರತಿ group ನಲ್ಲಿ ಎಷ್ಟು batches, ಮತ್ತು ಅವುಗಳಲ್ಲಿ ಎಷ್ಟು **fail** ಆದವು.\n\n" + E.C_COUNT + "\n" + E.O_COUNT + "\n\n`size()` ಪ್ರತಿ group ನ rows ಎಣಿಸುತ್ತೆ: ಪ್ರತಿ line ಮೇಲೆ ಆರು batches.\n\nFailures ಗಾಗಿ, ಮೊದಲು `fail` ಅನ್ನುವ mask column ಮಾಡಿ, dissolution 80 ಕ್ಕಿಂತ ಕಡಿಮೆ ಇರುವಲ್ಲಿ True (4.5). ನಂತರ ಅದನ್ನು group ಮಾಡಿ: `.sum()` ಪ್ರತಿ group ನ Trues ಎಣಿಸುತ್ತೆ, ಯಾಕೆಂದರೆ True 1 ಅಂತ ಎಣಿಕೆ. Metformin ಗೆ ಎರಡು failures, Amoxicillin ಗೆ ಒಂದು, Paracetamol ಗೆ ಇಲ್ಲ.\n\nTrue/False column ನ `.mean()` True ಆಗಿರುವ **ಭಾಗ**, ಹಾಗಾಗಿ 100 ಇಂದ ಗುಣಿಸಿದರೆ percent ನಲ್ಲಿ failure rate. Line A 6 ರಲ್ಲಿ 1 batch fail, 16.7%; line B 6 ರಲ್ಲಿ 2, 33.3%. Line B ನ rate line A ನ ಎರಡರಷ್ಟು, meeting ನಲ್ಲಿ ಕೇಳಬೇಕಾದ ಪ್ರಶ್ನೆ.",
            "callout": {"title": "size() ಮತ್ತು count()", "md": "`groupby(...).size()` ಪ್ರತಿ group ನ **rows** ಎಣಿಸುತ್ತೆ. `groupby(...)[\"column\"].count()` ಆ column ನ **ತುಂಬಿದ** values ಎಣಿಸುತ್ತೆ, NaN ಬಿಟ್ಟು. Missing results ಇದ್ದಾಗ ಎರಡೂ ಬೇರೆ; ಆ ವ್ಯತ್ಯಾಸವೇ ಪ್ರತಿ group ನ missing values ಸಂಖ್ಯೆ."},
        },
        {
            "heading": "ಒಟ್ಟಿಗೆ ಎರಡು keys, ಮತ್ತು pivot_table()",
            "md": "Dissolution problem drug ದಾ ಅಥವಾ line ದಾ? **ಎರಡರಿಂದಲೂ** group ಮಾಡಿ.\n\n" + E.C_PIVOT + "\n" + E.O_PIVOT + "\n\nKeys ನ list, `[\"drug\", \"line\"]`, ಪ್ರತಿ **combination** ಗೆ ಒಂದು group ಮಾಡುತ್ತೆ: ಆರು groups. ಮೊದಲ print ಗೆ ಎರಡು levels ನ index, ಮೊದಲು drug ನಂತರ line, ಸರಿ ಆದರೆ ಓದಲು ಕಷ್ಟ.\n\n`pd.pivot_table()` ಅದೇ numbers ಅನ್ನು grid ಆಗಿ ಇಡುತ್ತೆ: `index` rows ಕೊಡುತ್ತೆ, `columns` columns, `values` summarise ಆಗುವ column ಮತ್ತು `aggfunc` calculation. ಈಗ ಉತ್ತರ ಎದ್ದು ಕಾಣುತ್ತೆ: **line A ಮೇಲೆ ಮಾಡಿದ Metformin** ನ average 79.5%, limit ಗಿಂತ ಕೆಳಗೆ. Line B ಮೇಲಿನ Metformin 81.5% ನಲ್ಲಿ ಸರಿ. Problem ಒಂದು product ನ ಒಂದು line ನಲ್ಲಿ — ಯಾವ overall average ಕೂಡ ತೋರಿಸುತ್ತಿರಲಿಲ್ಲ.",
            "callout": {"title": "Pivot table", "md": "**Pivot table** ಇನ್ನೆರಡು columns ನ ಪ್ರತಿ combination ಗೆ ಒಂದು column ಅನ್ನು summarise ಮಾಡುತ್ತೆ, ಒಂದನ್ನು rows ಆಗಿ ಇನ್ನೊಂದನ್ನು columns ಆಗಿ: `pd.pivot_table(df, values=\"dissolution\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")`. ಇದು Excel ನ pivot table ನಂತೆಯೇ."},
        },
        {
            "heading": "ಉತ್ತರಗಳನ್ನು rank ಮಾಡಿ: sort_values()",
            "md": "Group ಫಲಿತಾಂಶಗಳು ಅಕ್ಷರ ಕ್ರಮದಲ್ಲಿ ಬರುತ್ತವೆ. Report ಗೆ ಸಾಮಾನ್ಯವಾಗಿ rank ಮಾಡಿದವು ಬೇಕು.\n\n" + E.C_SORT + "\n" + E.O_SORT + "\n\n`sort_values()` Series ಅನ್ನು ಅದರ values ಇಂದ sort ಮಾಡುತ್ತೆ, ಚಿಕ್ಕದು ಮೊದಲು; `ascending=False` ದೊಡ್ಡದನ್ನು ಮೊದಲು ಇಡುತ್ತೆ. `idxmin()` ಚಿಕ್ಕ value ನ **label** ಕೊಡುತ್ತೆ ಮತ್ತು `min()` value ಅನ್ನೇ: Metformin, 80.5 ನಲ್ಲಿ. (`idxmax()` ಮತ್ತು `max()` ಅವುಗಳ ಜೊತೆಗಾರರು.)\n\nDataFrame ನೀವು ಹೇಳಿದ column ಇಂದ sort ಆಗುತ್ತೆ. ಕೊನೆಯ print ಅತಿ ಕಡಿಮೆ dissolution ಇರುವ ಮೂರು batches ಪಟ್ಟಿ ಮಾಡುತ್ತೆ — B203, B211 ಮತ್ತು B206, ಮೂರೂ failures — ಕಾರಣ ವಿವರಿಸುವ columns ಮಾತ್ರ ಜೊತೆ. ಅವುಗಳ index labels, 2, 10 ಮತ್ತು 5, ಇನ್ನೂ `qc` ನಲ್ಲಿ ಅವುಗಳ rows ಕಡೆ ತೋರಿಸುತ್ತವೆ.",
            "callout": {"title": "ಕೆಟ್ಟದ್ದು ಮೊದಲು", "md": "QC report ಗೆ problem ಮೇಲೆ ಇರುವ ಹಾಗೆ sort ಮಾಡಿ: failures ಇಳಿಕೆ ಕ್ರಮದಲ್ಲಿ, dissolution ಏರಿಕೆ ಕ್ರಮದಲ್ಲಿ. ಓದುವವರಿಗೆ ಸರಿ ಹೋದದ್ದಕ್ಕಿಂತ ಮೊದಲು action ಬೇಕಾದದ್ದು ಕಾಣಬೇಕು."},
        },
    ],
    "walkthrough": {
        "intro": "ಈ program ಹನ್ನೆರಡು batch results ಅನ್ನು QA meeting ಗೆ ಬೇಕಾದ ಮೂರು ಉತ್ತರಗಳಾಗಿ ಬದಲಿಸುತ್ತೆ: ಪ್ರತಿ drug ನ dissolution summary, ಪ್ರತಿ drug ನ failures, ಮತ್ತು ಪ್ರತಿ line ನ failure rate.",
        "keyTerms": [
            {"meaning": "ಒಂದೇ key ಇರುವ rows ನ ಪ್ರತಿ group ಗೆ col ನ ಒಂದು mean."},
            {"meaning": "ಪ್ರತಿ group ಗೆ ಹಲವು statistics, ಪ್ರತಿಯೊಂದಕ್ಕೆ ಒಂದು column."},
            {"meaning": "ಪ್ರತಿ group ನಲ್ಲಿರುವ rows ಸಂಖ್ಯೆ."},
            {"meaning": "ಪ್ರತಿ group ನ Trues / True ಆಗಿರುವ ಭಾಗ."},
            {"meaning": "Groups ನ ಪ್ರತಿ ಜೋಡಿಗೆ ಒಂದು statistic ನ grid."},
            {"meaning": "Values ಕ್ರಮದಲ್ಲಿ, ದೊಡ್ಡದು ಮೊದಲು."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors spelling ದು: pandas ಗೆ ಸಿಗದ ಹೆಸರು.",
        "examples": [
            {"title": "ಇಲ್ಲದ column ಇಂದ group ಮಾಡುವುದು", "md": "Column `drug`, ಸಣ್ಣ d ಜೊತೆ. Column names ನಿಖರವಾಗಿ match ಆಗಬೇಕು, 4.1 ಇಂದ ಪ್ರತಿ lesson ನಲ್ಲಿ ಹಾಗೆ. ಅವನ್ನು `list(qc.columns)` ಇಂದ copy ಮಾಡಿ."},
            {"title": "pandas ಗೆ ಗೊತ್ತಿಲ್ಲದ statistic", "md": "`agg()` list ನ ಪ್ರತಿ ಹೆಸರು pandas method ಆಗಿರಬೇಕು. `average` method ಅಲ್ಲ; mean ಅಂದರೆ `\"mean\"`. ಸಾಮಾನ್ಯ ಹೆಸರುಗಳು `count`, `sum`, `mean`, `median`, `min`, `max` ಮತ್ತು `std`."},
        ],
    },
    "mistakes": [
        {"mistake": "Calculation ಇಲ್ಲದೆ `qc.groupby(\"drug\")` print ಮಾಡುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ numbers ಬದಲು `<pandas.core.groupby.generic.DataFrameGroupBy object at 0x...>`", "fix": "groupby ವಿಭಜಿಸುತ್ತೆ ಅಷ್ಟೇ. ಏನು ಲೆಕ್ಕ ಹಾಕಬೇಕು ಅಂತ ಹೇಳಿ: `qc.groupby(\"drug\")[\"dissolution\"].mean()`."},
        {"mistake": "ಇಡೀ grouped table ನ average: `qc.groupby(\"drug\").mean()`", "see": "`numeric_only` ಬಗ್ಗೆ ಉದ್ದದ `FutureWarning`; pandas 2 ಮತ್ತು ನಂತರ `TypeError`, ಯಾಕೆಂದರೆ `batch` ಮತ್ತು `line` text", "fix": "Average ಮಾಡಬೇಕಾದ columns ಹೆಸರಿಸಿ: `qc.groupby(\"drug\")[[\"assay\", \"dissolution\"]].mean()`."},
        {"mistake": "`sort_values()` ದೊಡ್ಡದನ್ನು ಮೊದಲು ಇಡುತ್ತೆ ಅಂತ ನಿರೀಕ್ಷಿಸುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಅತ್ಯುತ್ತಮ drug report ನ ಕೆಳಗೆ", "fix": "Default ಚಿಕ್ಕದು ಮೊದಲು. ದೊಡ್ಡದು ಮೊದಲು ಬೇಕಾದರೆ `sort_values(ascending=False)`."},
        {"mistake": "Group mean ಅನ್ನು ಅದರ count ಇಲ್ಲದೆ report ಮಾಡುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಎರಡು batches ನ mean ಇಪ್ಪತ್ತರ mean ನಷ್ಟೇ ಗಟ್ಟಿಯಾಗಿ ಕಾಣುತ್ತೆ", "fix": "`agg([\"count\", \"mean\", ...])` ಬಳಸಿ, ಪ್ರತಿ mean ಪಕ್ಕ batches ಸಂಖ್ಯೆ ಇರಲಿ."},
    ],
    "tasks": [
        {"title": "ಪ್ರತಿ drug ನ mean assay", "md": "**ಪ್ರತಿ drug ನ mean assay** ಅನ್ನು **1** decimal ಗೆ round ಮಾಡಿ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["drug ಇಂದ group ಮಾಡಿ, assay column ಆಯ್ಕೆ ಮಾಡಿ, ನಂತರ mean ತೆಗೆಯಿರಿ.", "print(qc.groupby(\"drug\")[\"assay\"].mean().round(1))"]},
        {"title": "ಪ್ರತಿ line ನ assay range", "md": "**agg()** ಇಂದ ಪ್ರತಿ production **line** ನ **ಅತಿ ಕಡಿಮೆ ಮತ್ತು ಅತಿ ಹೆಚ್ಚು assay** print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["agg statistic names ನ list ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ: [\"min\", \"max\"].", "print(qc.groupby(\"line\")[\"assay\"].agg([\"min\", \"max\"]))"],
         "solutionNote": "Line B ನ ಅತಿ ಕಡಿಮೆ assay, 94.1, 95 ಕ್ಕಿಂತ ಕೆಳಗೆ: B202 assay ನಲ್ಲೂ fail. ಎರಡೂ tests ನಲ್ಲಿ ನೋಡಬೇಕಾದದ್ದು line B."},
        {"title": "ಪ್ರತಿ line ನ failures", "md": "`fail` column ನಿಮಗಾಗಿ ಮಾಡಲಾಗಿದೆ: dissolution 80 ಕ್ಕಿಂತ ಕಡಿಮೆ ಇರುವಲ್ಲಿ True. **ಪ್ರತಿ line ನ failures ಸಂಖ್ಯೆ** print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["True 1 ಅಂತ ಎಣಿಕೆ, ಹಾಗಾಗಿ group ಒಳಗೆ fail ನ sum ಅದರ failures ಎಣಿಸುತ್ತೆ.", "print(qc.groupby(\"line\")[\"fail\"].sum())"]},
        {"title": "Drug ಮತ್ತು line ಇಂದ assay", "md": "**Mean assay** ನ **pivot table** ಮಾಡಿ, **drugs rows** ಆಗಿ ಮತ್ತು **lines columns** ಆಗಿ, **1** decimal ಗೆ round ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["pd.pivot_table(qc, values=\"assay\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")", "ಫಲಿತಾಂಶವನ್ನು variable ನಲ್ಲಿ ಇಡಿ, ನಂತರ print(table.round(1))."],
         "solutionNote": "Metformin ಬಿಟ್ಟು ಪ್ರತಿ product ನ average line B ಮೇಲೆ line A ಗಿಂತ ಕಡಿಮೆ. t2 ಜೊತೆ ಸೇರಿ, ಇದು line B ನ dissolution ಜೊತೆ ಅದರ assay ಕಡೆಗೂ ತೋರಿಸುತ್ತೆ."},
    ],
    "quiz": [
        {"q": "`qc.groupby(\"drug\")[\"dissolution\"].mean()` ಏನು ಕೊಡುತ್ತೆ?", "why": "groupby drug ಇಂದ ವಿಭಜಿಸುತ್ತೆ, ಪ್ರತಿ group ಮೇಲೆ mean ಅನ್ವಯವಾಗುತ್ತೆ, ಉತ್ತರಗಳು ಜೋಡಣೆ: ಪ್ರತಿ drug ಗೆ ಒಂದು."},
        {"q": "ಪ್ರತಿ drug ನ dissolution ನ count, mean ಮತ್ತು max ಅನ್ನು ಒಂದೇ table ನಲ್ಲಿ ಯಾವುದು ಕೊಡುತ್ತೆ?", "why": "agg statistics ನ list ತೆಗೆದುಕೊಂಡು ಪ್ರತಿಯೊಂದಕ್ಕೆ column ಮಾಡುತ್ತೆ, ಪ್ರತಿ group ಗೆ ಒಂದು row."},
        {"q": "ಪ್ರತಿ failed batch ಗೆ `fail` True. `qc.groupby(\"line\")[\"fail\"].mean()` ಏನು ಕೊಡುತ್ತೆ?", "why": "True 1 ಮತ್ತು False 0 ಅಂತ ಎಣಿಕೆ, ಹಾಗಾಗಿ mean True ಆಗಿರುವ ಭಾಗ. sum() ಎಣಿಕೆ ಕೊಡುತ್ತಿತ್ತು."},
        {"q": "`groupby(...).size()` ಮತ್ತು `groupby(...)[\"col\"].count()` ನಡುವಿನ ವ್ಯತ್ಯಾಸ ಏನು?", "why": "Missing values ಇದ್ದಾಗ count, size ಗಿಂತ ಪ್ರತಿ group ನ NaN ಸಂಖ್ಯೆಯಷ್ಟು ಕಡಿಮೆ."},
        {"q": "`pd.pivot_table(qc, values=\"dissolution\", index=\"drug\", columns=\"line\", aggfunc=\"mean\")` ನಲ್ಲಿ rows ಯಾವುವು?", "why": "index rows ನಿರ್ಧರಿಸುತ್ತೆ, columns columns; values summarise ಆಗುವ column."},
        {"q": "Group means ನ Series ಅನ್ನು ದೊಡ್ಡದು ಮೊದಲು ಹೇಗೆ ಪಟ್ಟಿ ಮಾಡುವುದು?", "why": "sort_values default ಆಗಿ ಚಿಕ್ಕದು ಮೊದಲು sort ಮಾಡುತ್ತೆ; ascending=False ಅದನ್ನು ತಿರುಗಿಸುತ್ತೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 4.6 · Grouping ಮತ್ತು aggregation",
        "children": [
            {"label": "groupby()", "children": [{"label": "Key ಇಂದ split"}, {"label": "mean, sum... apply"}, {"label": "Combine: ಪ್ರತಿ group ಗೆ ಒಂದು"}]},
            {"label": "agg()", "children": [{"label": "[\"count\", \"mean\", \"min\"]"}, {"label": "ಪ್ರತಿಯೊಂದಕ್ಕೆ column"}, {"label": "Count ತೋರಿಸಿ"}]},
            {"label": "ಎಣಿಕೆ", "children": [{"label": "size() = rows"}, {"label": "mask.sum() = failures"}, {"label": "mask.mean() = rate"}]},
            {"label": "ಎರಡು keys", "children": [{"label": "groupby([\"drug\", \"line\"])"}, {"label": "pd.pivot_table()"}, {"label": "index / columns / values"}]},
            {"label": "Ranking", "children": [{"label": "sort_values()"}, {"label": "ascending=False"}, {"label": "idxmin() / idxmax()"}]},
        ],
    },
    "summary": [
        "`df.groupby(\"key\")[\"col\"].mean()` rows ಅನ್ನು key ಇಂದ **split** ಮಾಡಿ, ಪ್ರತಿ group ಮೇಲೆ mean **apply** ಮಾಡಿ, ಉತ್ತರಗಳನ್ನು **combine** ಮಾಡುತ್ತೆ: ಪ್ರತಿ group ಗೆ ಒಂದು.",
        "`.agg([\"count\", \"mean\", \"min\", \"max\"])` ಪ್ರತಿ group ಗೆ ಹಲವು statistics ಕೊಡುತ್ತೆ; mean ಪಕ್ಕ ಯಾವಾಗಲೂ count ತೋರಿಸಿ.",
        "`size()` ಪ್ರತಿ group ನ rows ಎಣಿಸುತ್ತೆ; True/False column ನ ಪ್ರತಿ group sum failures ಎಣಿಸುತ್ತೆ, ಅದರ mean failure ಭಾಗ.",
        "ಪ್ರತಿ combination ಗೆ keys ನ list ಇಂದ group ಮಾಡಿ, ಅಥವಾ `pd.pivot_table(df, values, index, columns, aggfunc)` ಇಂದ grid ಮಾಡಿ.",
        "`sort_values(ascending=False)` ಫಲಿತಾಂಶಗಳನ್ನು rank ಮಾಡುತ್ತೆ, ದೊಡ್ಡದು ಮೊದಲು; `idxmin()` ಮತ್ತು `idxmax()` ಚಿಕ್ಕ ಅಥವಾ ದೊಡ್ಡ value ಇರುವ group ನ ಹೆಸರು ಹೇಳುತ್ತವೆ.",
    ],
}

NARR = {
    "hi": [
        "यह program बारह batches को drug और production line से summarise करता है।",
        "QC results: तीन drugs के बारह batches, हर एक line A या line B पर बना। Lines अठारह से इक्कीस उन्हें save करके q c में पढ़ती हैं।",
        "एक mask column, fail: हर उस batch के लिए True जिसका dissolution अस्सी से नीचे है।",
        "group by drug batches को तीन groups में बाँटता है, और agg हर एक का count, mean और minimum dissolution निकालता है।",
        "हर drug की एक row। Metformin का minimum, छिहत्तर, और Amoxicillin का, उन्यासी, limit से नीचे हैं। Paracetamol का सबसे खराब batch pass है।",
        "हर drug के अंदर fail column का sum उसके failures गिनता है, क्योंकि True एक गिना जाता है।",
        "सबसे बड़ा पहले sort किया हुआ: Metformin दो, Amoxicillin एक, Paracetamol कोई नहीं।",
        "True या False column का mean True वाला fraction है। सौ से गुणा करने पर यह हर line का percent में failure rate है।",
        "Line A ने छह में से एक batch fail किया, सोलह point सात percent। Line B ने छह में से दो, तैंतीस point तीन। यही meeting का सवाल है।",
    ],
    "kn": [
        "ಈ program ಹನ್ನೆರಡು batches ಅನ್ನು drug ಮತ್ತು production line ಇಂದ summarise ಮಾಡುತ್ತೆ.",
        "QC results: ಮೂರು drugs ನ ಹನ್ನೆರಡು batches, ಪ್ರತಿಯೊಂದೂ line A ಅಥವಾ line B ಮೇಲೆ ಮಾಡಿದ್ದು. ಹದಿನೆಂಟರಿಂದ ಇಪ್ಪತ್ತೊಂದರವರೆಗಿನ lines ಅವನ್ನು save ಮಾಡಿ q c ಗೆ ಓದುತ್ತವೆ.",
        "fail ಅನ್ನುವ mask column: dissolution ಎಂಬತ್ತಕ್ಕಿಂತ ಕಡಿಮೆ ಇರುವ ಪ್ರತಿ batch ಗೆ True.",
        "group by drug batches ಅನ್ನು ಮೂರು groups ಆಗಿ ವಿಭಜಿಸುತ್ತೆ, ಮತ್ತು agg ಪ್ರತಿಯೊಂದರ count, mean ಮತ್ತು minimum dissolution ಲೆಕ್ಕ ಹಾಕುತ್ತೆ.",
        "ಪ್ರತಿ drug ಗೆ ಒಂದು row. Metformin ನ minimum, ಎಪ್ಪತ್ತಾರು, ಮತ್ತು Amoxicillin ನದು, ಎಪ್ಪತ್ತೊಂಬತ್ತು, limit ಗಿಂತ ಕೆಳಗೆ. Paracetamol ನ ಅತ್ಯಂತ ಕೆಟ್ಟ batch pass.",
        "ಪ್ರತಿ drug ಒಳಗೆ fail column ನ sum ಅದರ failures ಎಣಿಸುತ್ತೆ, ಯಾಕೆಂದರೆ True ಒಂದು ಅಂತ ಎಣಿಕೆ.",
        "ದೊಡ್ಡದು ಮೊದಲು sort ಮಾಡಿದ್ದು: Metformin ಎರಡು, Amoxicillin ಒಂದು, Paracetamol ಇಲ್ಲ.",
        "True ಅಥವಾ False column ನ mean True ಆಗಿರುವ ಭಾಗ. ನೂರರಿಂದ ಗುಣಿಸಿದರೆ ಪ್ರತಿ line ನ percent failure rate.",
        "Line A ಆರರಲ್ಲಿ ಒಂದು batch fail, ಹದಿನಾರು point ಏಳು percent. Line B ಆರರಲ್ಲಿ ಎರಡು, ಮೂವತ್ತಮೂರು point ಮೂರು. Meeting ನ ಪ್ರಶ್ನೆ ಇದೇ.",
    ],
}

ANIM = {
    "hi": [
        "यहाँ तीन drugs के batches हैं, मिले-जुले जैसे lab ने record किए। सवाल है हर drug का mean dissolution।",
        "पहला step, split। group by drug rows को उन groups में छाँटता है जिनका drug name एक है। ये रहीं Metformin की rows।",
        "दूसरा step, apply। Mean हर group के अंदर अलग से निकलता है: छिहत्तर और पचासी से Metformin का अस्सी point पाँच।",
        "बाकी हर group के लिए भी यही होता है, एक ही समय में।",
        "तीसरा step, combine। जवाब एक Series में जोड़े जाते हैं, drug names उसके labels बनकर।",
        "Split, apply, combine: pandas की एक line, और बारह rows हों या बारह हज़ार, हर drug का एक जवाब बन जाता है।",
    ],
    "kn": [
        "ಇಲ್ಲಿ ಮೂರು drugs ನ batches ಇವೆ, lab record ಮಾಡಿದ ಹಾಗೆ ಬೆರೆತು. ಪ್ರಶ್ನೆ ಪ್ರತಿ drug ನ mean dissolution.",
        "ಮೊದಲ step, split. group by drug rows ಅನ್ನು ಒಂದೇ drug name ಇರುವ groups ಆಗಿ ವಿಂಗಡಿಸುತ್ತೆ. ಇವು Metformin rows.",
        "ಎರಡನೇ step, apply. Mean ಪ್ರತಿ group ಒಳಗೆ ಪ್ರತ್ಯೇಕವಾಗಿ ಲೆಕ್ಕವಾಗುತ್ತೆ: ಎಪ್ಪತ್ತಾರು ಮತ್ತು ಎಂಬತ್ತೈದು Metformin ಗೆ ಎಂಬತ್ತು point ಐದು ಕೊಡುತ್ತವೆ.",
        "ಉಳಿದ ಪ್ರತಿ group ಗೂ ಇದೇ ಆಗುತ್ತೆ, ಒಂದೇ ಸಮಯದಲ್ಲಿ.",
        "ಮೂರನೇ step, combine. ಉತ್ತರಗಳನ್ನು ಒಂದು Series ಆಗಿ ಜೋಡಿಸಲಾಗುತ್ತೆ, drug names ಅದರ labels ಆಗಿ.",
        "Split, apply, combine: pandas ನ ಒಂದು line, ಹನ್ನೆರಡು rows ಆಗಲಿ ಹನ್ನೆರಡು ಸಾವಿರ ಆಗಲಿ, ಪ್ರತಿ drug ಗೆ ಒಂದು ಉತ್ತರ.",
    ],
}

if __name__ == "__main__":
    build("4-6", "anim-groupby", T, NARR, ANIM)
