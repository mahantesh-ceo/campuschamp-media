"""Lesson 4.2 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en42", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_4-2_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "Data कोई type नहीं करता",
        "md": "कोई भी असली dataset Python program के अंदर पैदा नहीं होता। QC lab का instrument CSV file export करता है। Dissolution tester एक text file save करता है। Purchase department Excel में workbook रखता है, हर महीने की एक sheet। आपका काम उसी पल शुरू होता है जब वह file आपकी desk पर आती है।\n\nLesson 3.5 में आपने CSV file `csv.DictReader` से पढ़ी थी: lines पर एक loop, और हर number पर `float()`, एक-एक value करके। pandas यह सब **एक line** में करता है, और आपको 4.1 वाला DataFrame लौटाता है, numbers पहले से numbers।\n\nयह lesson उसी line के बारे में है, और उन कुछ settings के बारे में जो तय करती हैं कि आपकी file सही पढ़ी जाएगी या नहीं।",
    },
    "learn": [
        "CSV file को **pd.read_csv()** से DataFrame में पढ़ना, numbers numbers बनकर आते हैं",
        "**index_col** से row labels चुनना, और **usecols** से सिर्फ़ ज़रूरी columns",
        "Comma के अलावा किसी और चीज़ से बँटी files पढ़ना, जैसे tab-separated instrument exports, **sep** से",
        "**pd.read_excel()** से **Excel** workbook पढ़ना और उसकी **sheet** चुनना, और **to_csv()** से नतीजे लिखना",
    ],
    "explanation": [
        {
            "heading": "Loop की जगह एक line",
            "md": "यहाँ pharmacy की stock file पढ़ी जा रही है। `with open(...)` वाला block सिर्फ़ file बनाता है, store के email करने की जगह; असली line `pd.read_csv` है।\n\n" + E.C_READ + "\n" + E.O_READ + "\n\nतीन चीज़ें हुईं जिनके लिए 3.5 में पूरा loop लगता था। **Header** row column के नाम बन गई। हर line एक row बन गई। और `stock` और `price` **numbers** बनकर आए, क्योंकि pandas ने हर column देखकर आपके लिए उसका type तय किया — कहीं `float()` नहीं।\n\nबाईं तरफ़ का `0 1 2 3` pandas का बनाया index है, क्योंकि किसी ने नहीं बताया कि labels किस column में हैं। यही पहली setting है जो सीखनी है।",
            "callout": {"title": "pd.read_csv()", "md": "`pd.read_csv(\"file.csv\")` CSV file को DataFrame में पढ़ता है। पहली line header (column के नाम) मानी जाती है, बाकी हर line एक row बनती है, और numbers वाले columns numbers बन जाते हैं।"},
        },
        {
            "heading": "Labels और columns चुनिए: index_col और usecols",
            "md": "**index_col** उस column का नाम है जो row labels बनेगा। **usecols** उन्हीं columns की list है जो आप पढ़ना चाहते हैं।\n\n" + E.C_COLS + "\n" + E.O_COLS + "\n\nMedicines के नाम अब index हैं, इसलिए `register[\"stock\"][\"Metformin\"]` बिल्कुल 4.1 की तरह चलता है। `price` column load ही नहीं हुआ। अपनी अलग line पर लिखा `medicine` शब्द **index का नाम** है: pandas याद रखता है कि labels किस column से आए।\n\nध्यान दीजिए, `usecols` में `index_col` वाला column होना चाहिए, वरना pandas के पास labels ही नहीं होंगे।",
            "callout": {"title": "जितना चाहिए उतना पढ़िए", "md": "Hospital pharmacy के export में चालीस columns हो सकते हैं: supplier codes, GST rates, rack numbers। `usecols` आपकी table को उन तीन तक रखता है जिनके बारे में आप सच में पूछ रहे हैं, जिससे आगे का हर print पढ़ने लायक और हर गलती पकड़ने में आसान रहती है।"},
        },
        {
            "heading": "हर file comma use नहीं करती: sep",
            "md": "Line को बाँटने का comma सिर्फ़ एक तरीका है। कई lab instruments **tab-separated** text save करते हैं। ऐसी file को comma वाली समझकर पढ़ेंगे तो pandas शिकायत नहीं करेगा — बस गलत पढ़ेगा।\n\n" + E.C_SEP + "\n" + E.O_SEP + "\n\n`wrong` में **एक** column है, क्योंकि बाँटने के लिए कोई comma था ही नहीं: tabs समेत हर पूरी line एक value बन गई। `sep=\"\\t\"` (tab का code) से असली **delimiter** बताने पर वे दो columns मिलते हैं जो instrument का मतलब था।",
            "callout": {"title": "एक column मतलब गलत separator", "md": "अगर `shape` कहे कि file में सिर्फ़ **एक** column है जबकि आपको कई दिख रहे हैं, तो separator गलत है। File को text की तरह खोलिए, देखिए values के बीच क्या है (`,` `;` या tab), और उसे `sep` में दीजिए।"},
        },
        {
            "heading": "Excel workbooks और उनकी sheets",
            "md": "Excel file एक **workbook** है, और workbook में एक या ज़्यादा **sheets** होती हैं। `pd.read_excel` एक sheet को DataFrame में पढ़ता है; `sheet_name` बताता है कौन-सी। ऊपर वाला function सिर्फ़ वह workbook बनाता है जो purchase department आपको भेजता।\n\n" + E.C_XL + "\n" + E.O_XL + "\n\n`sheet_name=\"April\"` से April मिलता है। `sheet_name` छोड़ दें तो **पहली** sheet मिलती है, उसका नाम जो भी हो। और `sheet_name=None` एक साथ हर sheet को dictionary में पढ़ता है, sheet का नाम से DataFrame, इसी तरह दूसरे print ने दोनों महीने दिखाए।\n\npandas `.xlsx` files **openpyxl** नाम की helper library से पढ़ता है। अपने laptop पर इसे एक बार `pip install openpyxl` से install कीजिए। Champ Lab में यह पहली बार Excel code चलाने पर अपने आप आ जाती है, जिसमें कुछ seconds लगते हैं।",
            "callout": {"title": "Workbook और sheet", "md": "**Workbook** एक Excel file (`.xlsx`) है। **Sheet** उसके अंदर एक tab है: एक table। `pd.read_excel(\"file.xlsx\", sheet_name=\"April\")` April नाम की sheet पढ़ता है।"},
        },
        {
            "heading": "नतीजे लिखना: to_csv",
            "md": "पढ़ना आधा काम है। कुछ निकाल लेने के बाद, `to_csv` DataFrame को वापस ऐसी file में लिखता है जिसे कोई भी Excel में खोल सके।\n\n" + E.C_WRITE + "\n" + E.O_WRITE + "\n\nनया `value` column हर row के लिए एक साथ stock गुणा price है, वही vectorised arithmetic जो आपने NumPy में देखा। Index पहले column के रूप में, अपने नाम `medicine` के नीचे लिखा गया, जो तब सही है जब index में असली labels हों।\n\nजब index सिर्फ़ बनाया हुआ `0 1 2` हो, तो वह data नहीं है, और उसे लिखना मुश्किल खड़ी करता है:\n\n" + E.C_NOINDEX + "\n" + E.O_NOINDEX + "\n\nFile वापस पढ़िए तो पुराना index `Unnamed: 0` नाम के column के रूप में लौट आता है। ऐसी tables `to_csv(\"orders.csv\", index=False)` से लिखिए।",
            "callout": {"title": "जो file पढ़ी, उस पर कभी मत लिखिए", "md": "नतीजों को **नया** file name दीजिए, जैसे `stock_value.csv`। Store की अपनी `stock.csv` पर `to_csv` किया तो original चला गया, ठीक 3.7 के `open(\"qc.csv\", \"w\")` की तरह।"},
        },
    ],
    "walkthrough": {
        "intro": "यह program store की stock file लेता है, medicines के नाम को labels बनाकर उसे DataFrame में पढ़ता है, और उसका पहला सवाल हल करता है।",
        "keyTerms": [
            {"meaning": "CSV file को DataFrame में पढ़ता है; header column के नाम बनता है।"},
            {"meaning": "उस column को row labels बनाता है।"},
            {"meaning": "सिर्फ़ list वाले columns पढ़ता है।"},
            {"meaning": "Values को अलग करने वाला character; \\t एक tab है।"},
            {"meaning": "Excel workbook की एक sheet को DataFrame में पढ़ता है।"},
            {"meaning": "DataFrame को CSV file में लिखता है, बनाए हुए 0 1 2 index के बिना।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors किसी चीज़ को ऐसे नाम से माँगने से आती हैं जो बिल्कुल सही नहीं: एक file, या एक column।",
        "examples": [
            {"title": "ऐसा file name जो है ही नहीं", "md": "File `stock.csv` है, छोटे s के साथ। File names labels की तरह बिल्कुल match होते हैं। Spelling और extension check कीजिए, और याद रखिए कि नाम उस folder में ढूँढा जाता है जहाँ से आपका program चलता है। (Champ Lab में message `[Errno 2]` की जगह `[Errno 44]` कहता है, क्योंकि वहाँ Python आपके browser के अंदर चलता है; मतलब वही है।)"},
            {"title": "usecols में ऐसा column जो file में नहीं", "md": "pandas तो यह भी बताता है कि कौन-सा नाम नहीं मिला: `Stock`, जबकि header में `stock` है। Column names header से ही copy कीजिए, या file को एक बार `usecols` के बिना पढ़कर `list(df.columns)` print कीजिए।"},
        ],
    },
    "mistakes": [
        {"mistake": "Tab-separated file को `sep=\"\\t\"` के बिना पढ़ना", "see": "कोई error नहीं, पर table में पूरी lines वाला एक ही column", "fix": "पढ़ते ही `shape` check कीजिए। एक column मतलब separator गलत है; असली वाला `sep` में दीजिए।"},
        {"mistake": "Workbook को `sheet_name` के बिना पढ़ना", "see": "कोई error नहीं, पर आप April की जगह March का analysis करते हैं", "fix": "छोड़ने पर **पहली** sheet पढ़ी जाती है। जो sheet चाहिए हमेशा उसका नाम दीजिए।"},
        {"mistake": "बनाए हुए index वाली table को सीधे `to_csv(\"file.csv\")` से लिखना", "see": "अभी कोई error नहीं; वापस पढ़ने पर `Unnamed: 0` नाम का column जुड़ जाता है", "fix": "Index सिर्फ़ `0 1 2` हो तो `index=False` use कीजिए। Index असली labels हों, जैसे medicines के नाम, तो रखिए।"},
        {"mistake": "नतीजे उसी नाम से save करना जो file पढ़ी थी", "see": "कोई error नहीं, पर store का original data overwrite हो जाता है", "fix": "नए file name में लिखिए, जैसे `stock_value.csv`।"},
    ],
    "tasks": [
        {"title": "QC file पढ़िए", "md": "QC lab की file `qc.csv` आपके लिए बना दी गई है। उसे **pd.read_csv** से `qc` नाम के DataFrame में पढ़िए और print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["pd.read_csv file का नाम string के रूप में लेता है।", "qc = pd.read_csv(\"qc.csv\") फिर print(qc)"]},
        {"title": "Batch numbers को labels बनाइए", "md": "वही file दोबारा पढ़िए, इस बार **batch** column को index बनाकर। फिर batch **B103** का assay print कीजिए, और table का shape। Output बिल्कुल यह होना चाहिए:",
         "hints": ["pd.read_csv(\"qc.csv\", index_col=\"batch\")", "qc[\"assay\"] batch से labelled Series है, इसलिए qc[\"assay\"][\"B103\"] एक value है।"]},
        {"title": "Instrument file ठीक कीजिए", "md": "Dissolution tester ने अपनी readings **tabs से अलग** करके save कीं। यह program file को comma वाली समझकर पढ़ता है, इसलिए एक column पाता है और फिर fail होता है। पढ़ने वाली line ठीक कीजिए ताकि output बिल्कुल यह हो:",
         "hints": ["Values tabs से अलग हैं, commas से नहीं। कौन-सी setting pandas को separator बताती है?", "pd.read_csv(\"dissolution.txt\", sep=\"\\t\")"],
         "solutionNote": "`sep` के बिना pandas ने commas ढूँढे, कोई नहीं मिला, और हर पूरी line को एक value रखा: एक column, और `percent` नाम का कोई column नहीं। `sep=\"\\t\"` से tab हर line को उसकी दो values में बाँटता है।"},
        {"title": "April की खरीद", "md": "Purchase department की workbook `purchase.xlsx` में **March** sheet और **April** sheet है। **April** sheet को `april` में पढ़िए, print कीजिए, फिर कुल ordered strips print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["pd.read_excel(\"purchase.xlsx\", sheet_name=\"April\")", "print(\"Total strips:\", april[\"strips\"].sum())"],
         "solutionNote": "`sheet_name=\"April\"` के बिना आप पहली sheet, March, पढ़ते और बिना किसी error के 280 strips print करते। Sheet का नाम देना ही पूरा task है।"},
    ],
    "quiz": [
        {"q": "`pd.read_csv(\"stock.csv\")` आपको क्या देता है?", "why": "read_csv DataFrame बनाता है: header row column के नाम, बाकी हर line एक row।"},
        {"q": "File में `batch` column है। Batch numbers को row labels कैसे बनाएँ?", "why": "index_col उस column का नाम है जो index बनता है। usecols सिर्फ़ यह चुनता है कि कौन-से columns पढ़े जाएँ।"},
        {"q": "आपने instrument file पढ़ी और `shape` कहता है (40, 1), जबकि आपको उसमें numbers के तीन columns दिख रहे हैं। सबसे संभावित कारण क्या है?", "why": "एक column मतलब pandas को बाँटने के लिए कुछ नहीं मिला। असली separator ढूँढिए, अक्सर tab, और उसे sep में दीजिए।"},
        {"q": "March और April sheets वाली workbook पर `pd.read_excel(\"purchase.xlsx\")` चलाया। कौन-सी sheet पढ़ी जाती है?", "why": "sheet_name के बिना read_excel पहली sheet पढ़ता है। जो sheet चाहिए उसका नाम दीजिए।"},
        {"q": "Index 0, 1, 2 वाला DataFrame `df.to_csv(\"orders.csv\")` से save करके वापस पढ़ा। क्या दिखता है?", "why": "to_csv ने बनाया हुआ index बिना नाम के column की तरह लिख दिया। ऐसी tables के लिए index=False use कीजिए।"},
        {"q": "read_csv से आए numbers को csv.DictReader की तरह float() की ज़रूरत क्यों नहीं?", "why": "csv.DictReader हर value text में देता है। read_csv हर column देखकर numbers को numbers की तरह रखता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 4.2 · CSV और Excel पढ़ना",
        "children": [
            {"label": "read_csv", "children": [{"label": "pd.read_csv(\"file.csv\")"}, {"label": "Header → column के नाम"}, {"label": "Numbers numbers बनकर"}]},
            {"label": "चुनना", "children": [{"label": "index_col = labels"}, {"label": "usecols = सिर्फ़ ये"}, {"label": "पहले shape देखो"}]},
            {"label": "Separator", "children": [{"label": "default sep=\",\""}, {"label": "tabs के लिए sep=\"\\t\""}, {"label": "1 column = गलत sep"}]},
            {"label": "Excel", "children": [{"label": "pd.read_excel()"}, {"label": "sheet_name=\"April\""}, {"label": "openpyxl चाहिए"}]},
            {"label": "लिखना", "children": [{"label": "df.to_csv(\"new.csv\")"}, {"label": "0 1 2 के लिए index=False"}, {"label": "Source कभी overwrite नहीं"}]},
        ],
    },
    "summary": [
        "`pd.read_csv(\"file.csv\")` CSV file को एक line में DataFrame में पढ़ता है: header से column के नाम, lines से rows, number columns से numbers।",
        "**index_col** एक column को row labels बनाता है; **usecols** सिर्फ़ list वाले columns पढ़ता है।",
        "**sep** separator तय करता है। Instrument files अक्सर tab-separated होती हैं (`sep=\"\\t\"`); पढ़ने के बाद एक column मतलब separator गलत।",
        "`pd.read_excel(\"file.xlsx\", sheet_name=\"April\")` **workbook** की एक **sheet** पढ़ता है; `sheet_name` के बिना पहली sheet मिलती है।",
        "`df.to_csv(\"new.csv\")` नतीजे लिखता है। Index सिर्फ़ 0 1 2 हो तो `index=False`, और जो file पढ़ी उस पर कभी मत लिखिए।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "Data ಯಾರೂ type ಮಾಡಲ್ಲ",
        "md": "ಯಾವ ನಿಜವಾದ dataset ಕೂಡ Python program ಒಳಗೆ ಹುಟ್ಟಲ್ಲ. QC lab ನ instrument CSV file export ಮಾಡುತ್ತೆ. Dissolution tester ಒಂದು text file save ಮಾಡುತ್ತೆ. Purchase department Excel ನಲ್ಲಿ workbook ಇಡುತ್ತೆ, ಪ್ರತಿ ತಿಂಗಳಿಗೆ ಒಂದು sheet. ಆ file ನಿಮ್ಮ desk ಗೆ ಬಂದ ಕ್ಷಣದಿಂದಲೇ ನಿಮ್ಮ ಕೆಲಸ ಶುರು.\n\nLesson 3.5 ರಲ್ಲಿ CSV file ಅನ್ನು `csv.DictReader` ಇಂದ ಓದಿದ್ದಿರಿ: lines ಮೇಲೆ ಒಂದು loop, ಮತ್ತು ಪ್ರತಿ number ಮೇಲೆ `float()`, ಒಂದೊಂದೇ value. pandas ಇದೆಲ್ಲವನ್ನೂ **ಒಂದು line** ನಲ್ಲಿ ಮಾಡಿ, 4.1 ರ DataFrame ಅನ್ನೇ ಕೊಡುತ್ತೆ, numbers ಮೊದಲೇ numbers ಆಗಿ.\n\nಈ lesson ಆ line ಬಗ್ಗೆ, ಮತ್ತು ನಿಮ್ಮ file ಸರಿಯಾಗಿ ಓದಲ್ಪಡುತ್ತಾ ಇಲ್ಲವಾ ಅಂತ ನಿರ್ಧರಿಸುವ ಕೆಲವು settings ಬಗ್ಗೆ.",
    },
    "learn": [
        "CSV file ಅನ್ನು **pd.read_csv()** ಇಂದ DataFrame ಗೆ ಓದುವುದು, numbers numbers ಆಗಿಯೇ ಬರುತ್ತವೆ",
        "**index_col** ಇಂದ row labels ಆರಿಸುವುದು, **usecols** ಇಂದ ಬೇಕಾದ columns ಮಾತ್ರ",
        "Comma ಬಿಟ್ಟು ಬೇರೆ ಯಾವುದರಿಂದ ಬೇರ್ಪಟ್ಟ files ಓದುವುದು, tab-separated instrument exports ತರಹ, **sep** ಇಂದ",
        "**pd.read_excel()** ಇಂದ **Excel** workbook ಓದಿ ಅದರ **sheet** ಆರಿಸುವುದು, ಮತ್ತು **to_csv()** ಇಂದ ಫಲಿತಾಂಶ ಬರೆಯುವುದು",
    ],
    "explanation": [
        {
            "heading": "Loop ಬದಲು ಒಂದು line",
            "md": "ಇಲ್ಲಿ pharmacy ಯ stock file ಓದಲಾಗುತ್ತಿದೆ. `with open(...)` block file ಅನ್ನು ಮಾತ್ರ ಮಾಡುತ್ತೆ, store email ಮಾಡುವ ಬದಲಿಗೆ; ಮುಖ್ಯ line `pd.read_csv`.\n\n" + E.C_READ + "\n" + E.O_READ + "\n\n3.5 ರಲ್ಲಿ ಇಡೀ loop ಬೇಕಾಗಿದ್ದ ಮೂರು ಕೆಲಸ ಆದವು. **Header** row column ಹೆಸರುಗಳಾಯಿತು. ಪ್ರತಿ line ಒಂದು row ಆಯಿತು. ಮತ್ತು `stock` ಮತ್ತು `price` **numbers** ಆಗಿ ಬಂದವು, ಯಾಕೆಂದರೆ pandas ಪ್ರತಿ column ನೋಡಿ ಅದರ type ನಿಮಗಾಗಿ ನಿರ್ಧರಿಸಿತು — ಎಲ್ಲೂ `float()` ಇಲ್ಲ.\n\nಎಡಗಡೆಯ `0 1 2 3` pandas ಮಾಡಿದ index, ಯಾಕೆಂದರೆ labels ಯಾವ column ನಲ್ಲಿವೆ ಅಂತ ಯಾರೂ ಹೇಳಲಿಲ್ಲ. ಕಲಿಯಬೇಕಾದ ಮೊದಲ setting ಅದೇ.",
            "callout": {"title": "pd.read_csv()", "md": "`pd.read_csv(\"file.csv\")` CSV file ಅನ್ನು DataFrame ಗೆ ಓದುತ್ತೆ. ಮೊದಲ line header (column ಹೆಸರುಗಳು), ಉಳಿದ ಪ್ರತಿ line ಒಂದು row, ಮತ್ತು numbers ಇರುವ columns numbers ಆಗುತ್ತವೆ."},
        },
        {
            "heading": "Labels ಮತ್ತು columns ಆರಿಸಿ: index_col ಮತ್ತು usecols",
            "md": "**index_col** row labels ಆಗಬೇಕಾದ column ಹೆಸರು. **usecols** ನೀವು ಓದಬೇಕಾದ columns ನ list ಮಾತ್ರ.\n\n" + E.C_COLS + "\n" + E.O_COLS + "\n\nMedicines ಹೆಸರುಗಳು ಈಗ index, ಹಾಗಾಗಿ `register[\"stock\"][\"Metformin\"]` 4.1 ರ ಹಾಗೇ ನಡೆಯುತ್ತೆ. `price` column load ಆಗಲೇ ಇಲ್ಲ. ತನ್ನದೇ line ನಲ್ಲಿರುವ `medicine` ಪದ **index ನ ಹೆಸರು**: labels ಯಾವ column ಇಂದ ಬಂದವು ಅಂತ pandas ನೆನಪಿಡುತ್ತೆ.\n\nಗಮನಿಸಿ, `usecols` ನಲ್ಲಿ `index_col` ನ column ಇರಬೇಕು, ಇಲ್ಲದಿದ್ದರೆ pandas ಗೆ labels ಇರಲ್ಲ.",
            "callout": {"title": "ಬೇಕಾದಷ್ಟೇ ಓದಿ", "md": "Hospital pharmacy export ನಲ್ಲಿ ನಲವತ್ತು columns ಇರಬಹುದು: supplier codes, GST rates, rack numbers. `usecols` ನಿಮ್ಮ table ಅನ್ನು ನೀವು ನಿಜವಾಗಿ ಕೇಳುತ್ತಿರುವ ಮೂರಕ್ಕೆ ಸೀಮಿತಗೊಳಿಸುತ್ತೆ, ಮುಂದಿನ ಪ್ರತಿ print ಓದಲು ಸುಲಭ, ಪ್ರತಿ ತಪ್ಪು ಹಿಡಿಯಲು ಸುಲಭ."},
        },
        {
            "heading": "ಎಲ್ಲಾ files comma ಬಳಸಲ್ಲ: sep",
            "md": "Line ಅನ್ನು ಬೇರ್ಪಡಿಸಲು comma ಒಂದು ದಾರಿ ಮಾತ್ರ. ಹಲವು lab instruments **tab-separated** text save ಮಾಡುತ್ತವೆ. ಅಂಥ file ಅನ್ನು comma file ಅಂತ ಓದಿದರೆ pandas ದೂರಲ್ಲ — ತಪ್ಪಾಗಿ ಓದುತ್ತೆ ಅಷ್ಟೇ.\n\n" + E.C_SEP + "\n" + E.O_SEP + "\n\n`wrong` ಗೆ **ಒಂದೇ** column, ಯಾಕೆಂದರೆ ಬೇರ್ಪಡಿಸಲು comma ಇರಲಿಲ್ಲ: tabs ಸಮೇತ ಪ್ರತಿ ಪೂರ್ಣ line ಒಂದು value ಆಯಿತು. `sep=\"\\t\"` (tab ನ code) ಇಂದ ನಿಜವಾದ **delimiter** ಹೇಳಿದಾಗ instrument ಉದ್ದೇಶಿಸಿದ ಎರಡು columns ಸಿಗುತ್ತವೆ.",
            "callout": {"title": "ಒಂದು column ಅಂದರೆ ತಪ್ಪು separator", "md": "ನಿಮಗೆ ಹಲವು columns ಕಾಣುತ್ತಿದ್ದರೂ `shape` file ಗೆ **ಒಂದೇ** column ಅಂದರೆ, separator ತಪ್ಪು. File ಅನ್ನು text ಆಗಿ ತೆಗೆದು values ನಡುವೆ ಏನಿದೆ ನೋಡಿ (`,` `;` ಅಥವಾ tab), ಅದನ್ನು `sep` ಗೆ ಕೊಡಿ."},
        },
        {
            "heading": "Excel workbooks ಮತ್ತು ಅವುಗಳ sheets",
            "md": "Excel file ಒಂದು **workbook**, workbook ನಲ್ಲಿ ಒಂದು ಅಥವಾ ಹೆಚ್ಚು **sheets**. `pd.read_excel` ಒಂದು sheet ಅನ್ನು DataFrame ಗೆ ಓದುತ್ತೆ; `sheet_name` ಯಾವುದು ಅಂತ ಹೇಳುತ್ತೆ. ಮೇಲಿನ function purchase department ಕಳಿಸುವ workbook ಅನ್ನು ಮಾತ್ರ ಮಾಡುತ್ತೆ.\n\n" + E.C_XL + "\n" + E.O_XL + "\n\n`sheet_name=\"April\"` ಇಂದ April ಸಿಗುತ್ತೆ. `sheet_name` ಬಿಟ್ಟರೆ **ಮೊದಲ** sheet, ಅದರ ಹೆಸರು ಏನೇ ಇರಲಿ. ಮತ್ತು `sheet_name=None` ಎಲ್ಲಾ sheets ಅನ್ನು ಒಮ್ಮೆಲೇ dictionary ಗೆ ಓದುತ್ತೆ, sheet ಹೆಸರು ಇಂದ DataFrame, ಹಾಗೇ ಎರಡನೇ print ಎರಡೂ ತಿಂಗಳು ತೋರಿಸಿತು.\n\npandas `.xlsx` files ಅನ್ನು **openpyxl** ಅನ್ನುವ helper library ಇಂದ ಓದುತ್ತೆ. ನಿಮ್ಮ laptop ನಲ್ಲಿ ಒಮ್ಮೆ `pip install openpyxl` ಇಂದ install ಮಾಡಿ. Champ Lab ನಲ್ಲಿ ಮೊದಲ ಸಲ Excel code ಓಡಿಸಿದಾಗ ತಾನೇ ಬರುತ್ತೆ, ಕೆಲವು seconds ಬೇಕು.",
            "callout": {"title": "Workbook ಮತ್ತು sheet", "md": "**Workbook** ಅಂದರೆ ಒಂದು Excel file (`.xlsx`). **Sheet** ಅದರೊಳಗಿನ ಒಂದು tab: ಒಂದು table. `pd.read_excel(\"file.xlsx\", sheet_name=\"April\")` April ಅನ್ನುವ sheet ಓದುತ್ತೆ."},
        },
        {
            "heading": "ಫಲಿತಾಂಶ ಬರೆಯುವುದು: to_csv",
            "md": "ಓದುವುದು ಅರ್ಧ ಕೆಲಸ. ಏನಾದರೂ ಕಂಡುಹಿಡಿದ ಮೇಲೆ, `to_csv` DataFrame ಅನ್ನು ಯಾರು ಬೇಕಾದರೂ Excel ನಲ್ಲಿ ತೆಗೆಯಬಹುದಾದ file ಗೆ ಬರೆಯುತ್ತೆ.\n\n" + E.C_WRITE + "\n" + E.O_WRITE + "\n\nಹೊಸ `value` column ಪ್ರತಿ row ಗೂ ಒಮ್ಮೆಲೇ stock ಗುಣಿಸು price, NumPy ನಲ್ಲಿ ನೋಡಿದ ಅದೇ vectorised arithmetic. Index ಮೊದಲ column ಆಗಿ, ತನ್ನ ಹೆಸರು `medicine` ಅಡಿಯಲ್ಲಿ ಬರೆಯಲಾಯಿತು, index ನಲ್ಲಿ ನಿಜವಾದ labels ಇದ್ದಾಗ ಅದೇ ಬೇಕು.\n\nIndex ಕೇವಲ ಮಾಡಿದ `0 1 2` ಆಗಿದ್ದರೆ, ಅದು data ಅಲ್ಲ, ಬರೆದರೆ ತೊಂದರೆ:\n\n" + E.C_NOINDEX + "\n" + E.O_NOINDEX + "\n\nFile ಅನ್ನು ವಾಪಸ್ ಓದಿದರೆ ಹಳೆಯ index `Unnamed: 0` ಅನ್ನುವ column ಆಗಿ ಮರಳುತ್ತೆ. ಅಂಥ tables ಅನ್ನು `to_csv(\"orders.csv\", index=False)` ಇಂದ ಬರೆಯಿರಿ.",
            "callout": {"title": "ಓದಿದ file ಮೇಲೆ ಎಂದೂ ಬರೆಯಬೇಡಿ", "md": "ಫಲಿತಾಂಶಗಳಿಗೆ **ಹೊಸ** file ಹೆಸರು ಕೊಡಿ, `stock_value.csv` ತರಹ. Store ನ ಸ್ವಂತ `stock.csv` ಮೇಲೆ `to_csv` ಮಾಡಿದರೆ original ಹೋಯಿತು, 3.7 ರ `open(\"qc.csv\", \"w\")` ತರಹವೇ."},
        },
    ],
    "walkthrough": {
        "intro": "ಈ program store ನ stock file ಪಡೆದು, medicines ಹೆಸರುಗಳನ್ನು labels ಆಗಿಟ್ಟು DataFrame ಗೆ ಓದಿ, ಅದರ ಮೊದಲ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುತ್ತೆ.",
        "keyTerms": [
            {"meaning": "CSV file ಅನ್ನು DataFrame ಗೆ ಓದುತ್ತೆ; header column ಹೆಸರುಗಳಾಗುತ್ತೆ."},
            {"meaning": "ಆ column ಅನ್ನು row labels ಆಗಿ ಬಳಸುತ್ತೆ."},
            {"meaning": "List ನಲ್ಲಿರುವ columns ಮಾತ್ರ ಓದುತ್ತೆ."},
            {"meaning": "Values ಬೇರ್ಪಡಿಸುವ character; \\t ಒಂದು tab."},
            {"meaning": "Excel workbook ನ ಒಂದು sheet ಅನ್ನು DataFrame ಗೆ ಓದುತ್ತೆ."},
            {"meaning": "DataFrame ಅನ್ನು CSV file ಗೆ ಬರೆಯುತ್ತೆ, ಮಾಡಿದ 0 1 2 index ಇಲ್ಲದೆ."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors ಸರಿಯಾಗಿಲ್ಲದ ಹೆಸರಿನಿಂದ ಏನನ್ನಾದರೂ ಕೇಳಿದಾಗ ಬರುತ್ತವೆ: ಒಂದು file, ಅಥವಾ ಒಂದು column.",
        "examples": [
            {"title": "ಇಲ್ಲದ file ಹೆಸರು", "md": "File `stock.csv`, ಸಣ್ಣ s ಜೊತೆ. File ಹೆಸರುಗಳು labels ತರಹ ನಿಖರವಾಗಿ match ಆಗಬೇಕು. Spelling ಮತ್ತು extension check ಮಾಡಿ, ಮತ್ತು ನಿಮ್ಮ program ಓಡುವ folder ನಲ್ಲಿ ಹೆಸರನ್ನು ಹುಡುಕಲಾಗುತ್ತೆ ಅಂತ ನೆನಪಿಡಿ. (Champ Lab ನಲ್ಲಿ message `[Errno 2]` ಬದಲು `[Errno 44]` ಅನ್ನುತ್ತೆ, ಯಾಕೆಂದರೆ ಅಲ್ಲಿ Python ನಿಮ್ಮ browser ಒಳಗೆ ಓಡುತ್ತೆ; ಅರ್ಥ ಅದೇ.)"},
            {"title": "File ನಲ್ಲಿ ಇಲ್ಲದ column usecols ನಲ್ಲಿ", "md": "ಯಾವ ಹೆಸರು ಸಿಗಲಿಲ್ಲ ಅಂತ pandas ಹೇಳುತ್ತೆ ಕೂಡ: `Stock`, header ನಲ್ಲಿ `stock` ಇದೆ. Column ಹೆಸರುಗಳನ್ನು header ಇಂದಲೇ copy ಮಾಡಿ, ಅಥವಾ file ಅನ್ನು ಒಮ್ಮೆ `usecols` ಇಲ್ಲದೆ ಓದಿ `list(df.columns)` print ಮಾಡಿ."},
        ],
    },
    "mistakes": [
        {"mistake": "Tab-separated file ಅನ್ನು `sep=\"\\t\"` ಇಲ್ಲದೆ ಓದುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ table ನಲ್ಲಿ ಪೂರ್ಣ lines ಇರುವ ಒಂದೇ column", "fix": "ಓದಿದ ತಕ್ಷಣ `shape` check ಮಾಡಿ. ಒಂದು column ಅಂದರೆ separator ತಪ್ಪು; ನಿಜವಾದದ್ದನ್ನು `sep` ಗೆ ಕೊಡಿ."},
        {"mistake": "Workbook ಅನ್ನು `sheet_name` ಇಲ್ಲದೆ ಓದುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ April ಬದಲು March ವಿಶ್ಲೇಷಿಸುತ್ತೀರಿ", "fix": "ಬಿಟ್ಟರೆ **ಮೊದಲ** sheet ಓದಲಾಗುತ್ತೆ. ಬೇಕಾದ sheet ಹೆಸರನ್ನು ಯಾವಾಗಲೂ ಕೊಡಿ."},
        {"mistake": "ಮಾಡಿದ index ಇರುವ table ಅನ್ನು ನೇರ `to_csv(\"file.csv\")` ಇಂದ ಬರೆಯುವುದು", "see": "ಈಗ error ಇಲ್ಲ; ವಾಪಸ್ ಓದಿದಾಗ `Unnamed: 0` ಅನ್ನುವ column ಸೇರುತ್ತೆ", "fix": "Index ಕೇವಲ `0 1 2` ಆದರೆ `index=False` ಬಳಸಿ. Index ನಿಜವಾದ labels ಆದರೆ, medicines ಹೆಸರು ತರಹ, ಇಡಿ."},
        {"mistake": "ಓದಿದ file ನ ಹೆಸರಿನಲ್ಲೇ ಫಲಿತಾಂಶ save ಮಾಡುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ store ನ original data overwrite ಆಗುತ್ತೆ", "fix": "ಹೊಸ file ಹೆಸರಿಗೆ ಬರೆಯಿರಿ, `stock_value.csv` ತರಹ."},
    ],
    "tasks": [
        {"title": "QC file ಓದಿ", "md": "QC lab ನ file `qc.csv` ನಿಮಗಾಗಿ ಮಾಡಲಾಗಿದೆ. ಅದನ್ನು **pd.read_csv** ಇಂದ `qc` ಅನ್ನುವ DataFrame ಗೆ ಓದಿ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["pd.read_csv file ಹೆಸರನ್ನು string ಆಗಿ ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ.", "qc = pd.read_csv(\"qc.csv\") ನಂತರ print(qc)"]},
        {"title": "Batch numbers labels ಆಗಿ", "md": "ಅದೇ file ಅನ್ನು ಮತ್ತೆ ಓದಿ, ಈ ಸಲ **batch** column ಅನ್ನು index ಆಗಿ. ನಂತರ batch **B103** ನ assay, ಮತ್ತು table ನ shape print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["pd.read_csv(\"qc.csv\", index_col=\"batch\")", "qc[\"assay\"] batch ಇಂದ labelled Series, ಹಾಗಾಗಿ qc[\"assay\"][\"B103\"] ಒಂದು value."]},
        {"title": "Instrument file ಸರಿ ಮಾಡಿ", "md": "Dissolution tester ತನ್ನ readings ಅನ್ನು **tabs ಇಂದ ಬೇರ್ಪಡಿಸಿ** save ಮಾಡಿತು. ಈ program file ಅನ್ನು comma file ಅಂತ ಓದುತ್ತೆ, ಹಾಗಾಗಿ ಒಂದು column ಪಡೆದು ನಂತರ fail ಆಗುತ್ತೆ. ಓದುವ line ಸರಿ ಮಾಡಿ, output ನಿಖರವಾಗಿ ಹೀಗಿರಲಿ:",
         "hints": ["Values tabs ಇಂದ ಬೇರ್ಪಟ್ಟಿವೆ, commas ಇಂದ ಅಲ್ಲ. ಯಾವ setting pandas ಗೆ separator ಹೇಳುತ್ತೆ?", "pd.read_csv(\"dissolution.txt\", sep=\"\\t\")"],
         "solutionNote": "`sep` ಇಲ್ಲದೆ pandas commas ಹುಡುಕಿತು, ಸಿಗಲಿಲ್ಲ, ಪ್ರತಿ ಪೂರ್ಣ line ಅನ್ನು ಒಂದು value ಆಗಿ ಇಟ್ಟಿತು: ಒಂದು column, `percent` ಅನ್ನುವ column ಇಲ್ಲ. `sep=\"\\t\"` ಇಂದ tab ಪ್ರತಿ line ಅನ್ನು ಅದರ ಎರಡು values ಆಗಿ ಬೇರ್ಪಡಿಸುತ್ತೆ."},
        {"title": "April ನ ಖರೀದಿ", "md": "Purchase department ನ workbook `purchase.xlsx` ನಲ್ಲಿ **March** sheet ಮತ್ತು **April** sheet ಇವೆ. **April** sheet ಅನ್ನು `april` ಗೆ ಓದಿ, print ಮಾಡಿ, ನಂತರ ಒಟ್ಟು order ಮಾಡಿದ strips print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["pd.read_excel(\"purchase.xlsx\", sheet_name=\"April\")", "print(\"Total strips:\", april[\"strips\"].sum())"],
         "solutionNote": "`sheet_name=\"April\"` ಇಲ್ಲದೆ ನೀವು ಮೊದಲ sheet, March, ಓದಿ ಯಾವ error ಇಲ್ಲದೆ 280 strips print ಮಾಡುತ್ತಿದ್ದಿರಿ. Sheet ಹೆಸರು ಕೊಡುವುದೇ ಇಡೀ task."},
    ],
    "quiz": [
        {"q": "`pd.read_csv(\"stock.csv\")` ನಿಮಗೆ ಏನು ಕೊಡುತ್ತೆ?", "why": "read_csv DataFrame ಕಟ್ಟುತ್ತೆ: header row column ಹೆಸರುಗಳು, ಉಳಿದ ಪ್ರತಿ line ಒಂದು row."},
        {"q": "File ನಲ್ಲಿ `batch` column ಇದೆ. Batch numbers ಅನ್ನು row labels ಮಾಡುವುದು ಹೇಗೆ?", "why": "index_col index ಆಗುವ column ಹೆಸರು. usecols ಯಾವ columns ಓದಬೇಕು ಅಂತ ಮಾತ್ರ ಆರಿಸುತ್ತೆ."},
        {"q": "Instrument file ಓದಿದಿರಿ, `shape` (40, 1) ಅನ್ನುತ್ತೆ, ಆದರೆ ಅದರಲ್ಲಿ numbers ನ ಮೂರು columns ಕಾಣುತ್ತವೆ. ಹೆಚ್ಚು ಸಾಧ್ಯವಿರುವ ಕಾರಣ ಯಾವುದು?", "why": "ಒಂದು column ಅಂದರೆ pandas ಗೆ ಬೇರ್ಪಡಿಸಲು ಏನೂ ಸಿಗಲಿಲ್ಲ. ನಿಜವಾದ separator ಹುಡುಕಿ, ಹೆಚ್ಚಾಗಿ tab, ಅದನ್ನು sep ಗೆ ಕೊಡಿ."},
        {"q": "March ಮತ್ತು April sheets ಇರುವ workbook ಮೇಲೆ `pd.read_excel(\"purchase.xlsx\")` ಓಡಿಸಲಾಯಿತು. ಯಾವ sheet ಓದಲಾಗುತ್ತೆ?", "why": "sheet_name ಇಲ್ಲದೆ read_excel ಮೊದಲ sheet ಓದುತ್ತೆ. ಬೇಕಾದ sheet ಹೆಸರು ಕೊಡಿ."},
        {"q": "Index 0, 1, 2 ಇರುವ DataFrame ಅನ್ನು `df.to_csv(\"orders.csv\")` ಇಂದ save ಮಾಡಿ ವಾಪಸ್ ಓದಲಾಯಿತು. ಏನು ಕಾಣುತ್ತೆ?", "why": "to_csv ಮಾಡಿದ index ಅನ್ನು ಹೆಸರಿಲ್ಲದ column ಆಗಿ ಬರೆಯಿತು. ಅಂಥ tables ಗೆ index=False ಬಳಸಿ."},
        {"q": "read_csv ಇಂದ ಬಂದ numbers ಗೆ csv.DictReader ತರಹ float() ಯಾಕೆ ಬೇಡ?", "why": "csv.DictReader ಪ್ರತಿ value ಅನ್ನು text ಆಗಿ ಕೊಡುತ್ತೆ. read_csv ಪ್ರತಿ column ನೋಡಿ numbers ಅನ್ನು numbers ಆಗಿ ಇಡುತ್ತೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 4.2 · CSV ಮತ್ತು Excel ಓದುವುದು",
        "children": [
            {"label": "read_csv", "children": [{"label": "pd.read_csv(\"file.csv\")"}, {"label": "Header → column ಹೆಸರುಗಳು"}, {"label": "Numbers numbers ಆಗಿ"}]},
            {"label": "ಆರಿಸುವುದು", "children": [{"label": "index_col = labels"}, {"label": "usecols = ಇವು ಮಾತ್ರ"}, {"label": "ಮೊದಲು shape ನೋಡಿ"}]},
            {"label": "Separator", "children": [{"label": "default sep=\",\""}, {"label": "tabs ಗೆ sep=\"\\t\""}, {"label": "1 column = ತಪ್ಪು sep"}]},
            {"label": "Excel", "children": [{"label": "pd.read_excel()"}, {"label": "sheet_name=\"April\""}, {"label": "openpyxl ಬೇಕು"}]},
            {"label": "ಬರೆಯುವುದು", "children": [{"label": "df.to_csv(\"new.csv\")"}, {"label": "0 1 2 ಗೆ index=False"}, {"label": "Source ಎಂದೂ overwrite ಇಲ್ಲ"}]},
        ],
    },
    "summary": [
        "`pd.read_csv(\"file.csv\")` CSV file ಅನ್ನು ಒಂದೇ line ನಲ್ಲಿ DataFrame ಗೆ ಓದುತ್ತೆ: header ಇಂದ column ಹೆಸರುಗಳು, lines ಇಂದ rows, number columns ಇಂದ numbers.",
        "**index_col** ಒಂದು column ಅನ್ನು row labels ಮಾಡುತ್ತೆ; **usecols** list ನ columns ಮಾತ್ರ ಓದುತ್ತೆ.",
        "**sep** separator ನಿರ್ಧರಿಸುತ್ತೆ. Instrument files ಹೆಚ್ಚಾಗಿ tab-separated (`sep=\"\\t\"`); ಓದಿದ ಮೇಲೆ ಒಂದು column ಅಂದರೆ separator ತಪ್ಪು.",
        "`pd.read_excel(\"file.xlsx\", sheet_name=\"April\")` **workbook** ನ ಒಂದು **sheet** ಓದುತ್ತೆ; `sheet_name` ಇಲ್ಲದೆ ಮೊದಲ sheet.",
        "`df.to_csv(\"new.csv\")` ಫಲಿತಾಂಶ ಬರೆಯುತ್ತೆ. Index ಕೇವಲ 0 1 2 ಆದರೆ `index=False`, ಓದಿದ file ಮೇಲೆ ಎಂದೂ ಬರೆಯಬೇಡಿ.",
    ],
}

NARR = {
    "hi": [
        "यह program pharmacy की stock file को DataFrame में पढ़ता है और उसके बारे में एक सवाल हल करता है।",
        "पहले pandas, अपने आम छोटे नाम pd के साथ।",
        "ये lines सिर्फ़ file बनाती हैं, store के उसे भेजने की जगह। असली काम में file पहले से आपके computer पर होती।",
        "File की पहली line header है: चार columns के नाम, commas से अलग।",
        "फिर हर medicine की एक line: उसका नाम, stock, price और expiry का महीना।",
        "यह पूरा import है: read csv, index col को medicine रखकर, ताकि नाम row labels बन जाएँ।",
        "File से पढ़ा गया register। अपनी अलग line पर लिखा medicine शब्द index का नाम है।",
        "चार rows और तीन columns। Medicines के नाम अब labels हैं, इसलिए उन्हें column नहीं गिना जाता।",
        "और क्योंकि stock numbers बनकर आया, उसे तुरंत जोड़ा जा सकता है: चार सौ पचहत्तर strips। कहीं float नहीं।",
    ],
    "kn": [
        "ಈ program pharmacy ಯ stock file ಅನ್ನು DataFrame ಗೆ ಓದಿ ಅದರ ಬಗ್ಗೆ ಒಂದು ಪ್ರಶ್ನೆಗೆ ಉತ್ತರಿಸುತ್ತೆ.",
        "ಮೊದಲು pandas, ಅದರ ಸಾಮಾನ್ಯ ಸಣ್ಣ ಹೆಸರು pd ಜೊತೆ.",
        "ಈ lines file ಅನ್ನು ಮಾತ್ರ ಮಾಡುತ್ತವೆ, store ಅದನ್ನು ಕಳಿಸುವ ಬದಲಿಗೆ. ನಿಜವಾದ ಕೆಲಸದಲ್ಲಿ file ಮೊದಲೇ ನಿಮ್ಮ computer ನಲ್ಲಿ ಇರುತ್ತೆ.",
        "File ನ ಮೊದಲ line header: ನಾಲ್ಕು columns ಹೆಸರುಗಳು, commas ಇಂದ ಬೇರ್ಪಟ್ಟು.",
        "ನಂತರ ಪ್ರತಿ medicine ಗೆ ಒಂದು line: ಅದರ ಹೆಸರು, stock, price ಮತ್ತು expiry ತಿಂಗಳು.",
        "ಇದೇ ಇಡೀ import: read csv, index col ಅನ್ನು medicine ಆಗಿಟ್ಟು, ಹೆಸರುಗಳು row labels ಆಗಲಿ ಅಂತ.",
        "File ಇಂದ ಓದಿದ register. ತನ್ನದೇ line ನಲ್ಲಿರುವ medicine ಪದ index ನ ಹೆಸರು.",
        "ನಾಲ್ಕು rows ಮತ್ತು ಮೂರು columns. Medicines ಹೆಸರುಗಳು ಈಗ labels, ಹಾಗಾಗಿ ಅವನ್ನು column ಅಂತ ಎಣಿಸಲ್ಲ.",
        "Stock numbers ಆಗಿ ಬಂದಿದ್ದರಿಂದ ತಕ್ಷಣ ಕೂಡಿಸಬಹುದು: ನಾನೂರ ಎಪ್ಪತ್ತೈದು strips. ಎಲ್ಲೂ float ಇಲ್ಲ.",
    ],
}

ANIM = {
    "hi": [
        "Store का stock एक CSV file के रूप में आता है: सादा text, values के बीच commas।",
        "read csv पहली line, header, लेकर उसे column के नाम बना देता है।",
        "बाकी हर line अपने commas पर बँटकर एक row की values बनती है।",
        "जिन columns में सिर्फ़ numbers हैं वे numbers की तरह रखे जाते हैं, इसलिए float लिखने की ज़रूरत नहीं।",
        "index col को medicine रखने पर नाम row labels बन जाते हैं, और file अब एक DataFrame है।",
        "एक line ने पूरी file पढ़ ली। Stock column तुरंत जोड़ा जा सकता है: चार सौ पचहत्तर strips।",
    ],
    "kn": [
        "Store ನ stock ಒಂದು CSV file ಆಗಿ ಬರುತ್ತೆ: ಸಾದಾ text, values ನಡುವೆ commas.",
        "read csv ಮೊದಲ line, header, ತೆಗೆದುಕೊಂಡು ಅದನ್ನು column ಹೆಸರುಗಳಾಗಿ ಮಾಡುತ್ತೆ.",
        "ಉಳಿದ ಪ್ರತಿ line ತನ್ನ commas ನಲ್ಲಿ ಬೇರ್ಪಟ್ಟು ಒಂದು row ನ values ಆಗುತ್ತೆ.",
        "Numbers ಮಾತ್ರ ಇರುವ columns numbers ಆಗಿ ಇಡಲಾಗುತ್ತವೆ, ಹಾಗಾಗಿ float ಬರೆಯುವ ಅಗತ್ಯ ಇಲ್ಲ.",
        "index col ಅನ್ನು medicine ಆಗಿಟ್ಟಾಗ ಹೆಸರುಗಳು row labels ಆಗುತ್ತವೆ, file ಈಗ ಒಂದು DataFrame.",
        "ಒಂದು line ಇಡೀ file ಓದಿತು. Stock column ತಕ್ಷಣ ಕೂಡಿಸಬಹುದು: ನಾನೂರ ಎಪ್ಪತ್ತೈದು strips.",
    ],
}

if __name__ == "__main__":
    build("4-2", "anim-readcsv", T, NARR, ANIM)
