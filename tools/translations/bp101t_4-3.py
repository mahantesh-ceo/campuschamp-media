"""Lesson 4.3 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en43", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_4-3_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "Calculate करने से पहले देखिए",
        "md": "Pharmacist label पढ़े बिना bottle से dispense नहीं करता। नाम, strength, batch और expiry पहले, गिनती बाद में। Dataset भी इसी इज़्ज़त का हक़दार है।\n\n4.2 में आपने QC lab की file एक line में पढ़ना सीखा। अब खतरा यह है कि वही एक line सीधे average पर कूदना आसान बना देती है। पर file में कोई batch बिना dissolution result के हो सकता है, numbers का कोई column जिसे pandas ने text पढ़ा, या कोई value जो किसी ने type ही नहीं की। उसका average एक भरोसेमंद दिखने वाला गलत जवाब है।\n\nयह lesson वही label पढ़ना है: कुछ commands जो एक minute से कम में बता देते हैं कि table में क्या है और उसमें क्या गड़बड़ है, कुछ भी calculate करने से **पहले**।",
    },
    "learn": [
        "**head()** और **tail()** से पहली और आखिरी rows कैसे देखें",
        "**shape**, **columns** और **dtypes** से table का size, column के नाम और column के types कैसे पढ़ें",
        "**info()** और **describe()** पूरी table को एक screen पर कैसे summarise करते हैं, और उनके numbers क्या बताते हैं",
        "**value_counts()** से categories कैसे गिनें और **isna().sum()** से **missing values** कैसे ढूँढें",
    ],
    "explanation": [
        {
            "heading": "पहली नज़र: head() और tail()",
            "md": "QC lab ने आठ batches के results भेजे हैं: assay, dissolution और tablet hardness। `data` text file का content है, यहाँ इसलिए लिखा है ताकि program के पास पढ़ने को file हो। सबसे पहले ऊपर और नीचे देखिए।\n\n" + E.C_HEAD + "\n" + E.O_HEAD + "\n\n`head()` पहली पाँच rows दिखाता है, `tail(2)` आखिरी दो; brackets में कोई भी number दीजिए। File का निचला हिस्सा वह जगह है जहाँ problems छिपती हैं: आधी भरी आखिरी row, data के नीचे किसी का type किया total, एक खाली line। यहाँ एक पहले से दिख रही है: B108 के hardness में `NaN` है — pandas का **missing** value का निशान।",
            "callout": {"title": "पूरी table कभी print मत कीजिए", "md": "असली QC export में हज़ारों rows होती हैं। उस पर `print(qc)` पहली और आखिरी कुछ rows बीच में `...` के साथ दिखाता है, और यह मान लेना आसान है कि आपने सब देख लिया। इसकी जगह `head()` और `tail()` की आदत डालिए।"},
        },
        {
            "heading": "Size, नाम और types: shape, columns, dtypes",
            "md": "अगला, table के बारे में तीन बातें।\n\n" + E.C_TYPES + "\n" + E.O_TYPES + "\n\nआठ rows, पाँच columns, और उनके नाम। `dtypes` हर column का **type** देता है: `object` मतलब text, `float64` मतलब दशमलव numbers, `int64` पूर्ण संख्याएँ।\n\nअब `dissolution` देखिए। File में हर value पूर्ण संख्या है — 92, 88, 76 — फिर भी उसका type `float64` है, और `head()` ने `92.0` print किया। यह संयोग नहीं, सुराग है: एक cell खाली है, और खाली cell सिर्फ़ `NaN` के रूप में रखा जा सकता है, जो दशमलव है। पूर्ण संख्याओं वाला column अगर `float64` बनकर आए तो उसमें आमतौर पर कोई gap होता है।",
            "callout": {"title": "Numbers जो object कहें", "md": "अगर numbers का column `object` बनकर आए, तो कम से कम एक cell text है: `<LOQ`, `NA`, comma वाला `12,5`, कोई भटका हुआ space। उसका mean fail होगा या बेमतलब निकलेगा। हर file पढ़ने पर `dtypes` check कीजिए; lesson 4.4 इसे ठीक करना सिखाता है। (pandas 3.0 और बाद वाले text columns के लिए `object` की जगह `str` print करते हैं।)"},
        },
        {
            "heading": "एक screen का summary: info()",
            "md": "`info()` इसका ज़्यादातर हिस्सा एक screen पर रखता है, और सबसे काम की गिनती जोड़ता है।\n\n" + E.C_INFO + "\n" + E.O_INFO + "\n\nऊपर से नीचे पढ़िए: 8 rows, 0 से 7 तक numbered; 5 columns; और हर column के लिए कितने cells **non-null** (सच में भरे) हैं और उसका type। `assay` में 8 में से 8। `dissolution` और `hardness` में 8 में से **7** — हर एक में एक result missing है। आखिरी line table की memory है; 64-bit laptop पर यह number Champ Lab से थोड़ा बड़ा होता है, क्योंकि Champ Lab आपके browser के अंदर चलता है।\n\nध्यान दीजिए, `info()` खुद print करता है। इसे `print()` में मत लपेटिए।",
            "callout": {"title": "info()", "md": "`df.info()` DataFrame का summary print करता है: rows की संख्या, और हर column का नाम, non-null count और type। Rows से कम non-null count मतलब missing values।"},
        },
        {
            "heading": "Numbers एक नज़र में: describe()",
            "md": "`describe()` हर number column को एक साथ summarise करता है: वही statistics जो आपने Unit III में NumPy से एक-एक करके निकाले थे।\n\n" + E.C_DESC + "\n" + E.O_DESC + "\n\nRows हैं: भरी values का **count**, **mean**, **standard deviation**, **min**, 25th, 50th (median) और 75th percentiles, और **max**। `.round(2)` सिर्फ़ printout को पढ़ने लायक रखता है।\n\nअब इसे QC pharmacist की तरह पढ़िए। Assay mean, 99.71%, ठीक दिखता है। पर **min** 94.10 है, 95% limit से नीचे: कम से कम एक batch fail है, अच्छे average के पीछे छिपा हुआ। Dissolution का min, 76, 80 से कम है: एक और failure। और 7 वाले counts वही दोहराते हैं जो `info()` ने कहा: उन दोनों columns में एक-एक result missing।",
            "callout": {"title": "describe()", "md": "`df.describe()` हर number column का count, mean, std, min, quartiles और max देता है। **count** को rows की संख्या से, और **min** व **max** को अपनी limits से मिलाकर पढ़िए।"},
        },
        {
            "heading": "Text columns और gaps: value_counts() और isna()",
            "md": "`describe()` text columns छोड़ देता है। उनके लिए categories गिनिए। और आखिर में, gaps सीधे गिनिए।\n\n" + E.C_COUNT + "\n" + E.O_COUNT + "\n\n`value_counts()` column की हर अलग value को उसकी गिनती के साथ दिखाता है: तीन Paracetamol batches, तीन Metformin, दो Amoxicillin। पहली line, `drug`, वह column है जिसे गिना गया, और आखिर में `Name: count` बताता है कि ये numbers गिनती हैं। Spelling की गलती भी ऐसे ही पकड़ी जाती है — `Paracetamol` और `paracetamol` दो अलग rows की तरह दिखेंगे। `nunique()` सिर्फ़ अलग values की संख्या देता है।\n\n`isna()` हर missing cell को True बनाता है, और `.sum()` उन्हें हर column में गिनता है: True को 1 गिनने वाली वही trick जो आपने 4.1 में use की। एक dissolution result और एक hardness result missing है। Inspection बताता है कि **क्या** गलत है; lesson 4.4 इस बारे में है कि उसके साथ क्या करें।",
            "callout": {"title": "पाँच lines की आदत", "md": "हर नई file पढ़ने पर: `head()`, `tail()`, `info()`, `describe()`, `isna().sum()`। एक minute, और उसके किसी भी number पर भरोसा करने से पहले आप table का size, types, gaps और outliers जान जाते हैं।"},
        },
    ],
    "walkthrough": {
        "intro": "यह program QC lab के आठ batches के results पढ़ता है और उन्हें inspect करता है: size, पहली rows, हर drug के कितने batches, और क्या missing है।",
        "keyTerms": [
            {"meaning": "पहली या आखिरी n rows (number न दें तो 5)।"},
            {"meaning": "हर column का type: object (text), int64, float64।"},
            {"meaning": "Rows, columns, non-null counts और types एक screen पर। यह खुद print करता है।"},
            {"meaning": "हर number column का count, mean, std, min, quartiles और max।"},
            {"meaning": "Column में हर अलग value कितनी बार आती है।"},
            {"meaning": "हर column में missing values की संख्या।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors DataFrame की दो तरह की चीज़ों को मिलाने से आती हैं: values जो आप पढ़ते हैं, और methods जिन्हें आप call करते हैं।",
        "examples": [
            {"title": "shape को method की तरह call करना", "md": "`shape` एक value है जो table के पास पहले से है — tuple `(3, 1)` — कोई action नहीं। Brackets `()` का मतलब है \"यह करो\", और tuple को किया नहीं जा सकता। `qc.shape` लिखिए। `columns` और `dtypes` के साथ भी यही है।"},
            {"title": "describe() के brackets भूल जाना", "md": "`describe` एक method है, इसलिए पहले उसे call करना होगा: `qc.describe()` summary table बनाता है, और उसके बाद ही आप उसमें से column ले सकते हैं: `qc.describe()[\"assay\"]`।"},
        ],
    },
    "mistakes": [
        {"mistake": "Brackets के बिना `print(qc.head)` लिखना", "see": "कोई error नहीं, पर rows की जगह `<bound method NDFrame.head` से शुरू होने वाली लंबी line", "fix": "`head` एक method है: उसे call कीजिए, `qc.head()`। Brackets के बिना आपने method को ही print कर दिया।"},
        {"mistake": "`describe()` के `count` को batches की संख्या समझना", "see": "कोई error नहीं, पर 8 batches होने पर भी आप 7 report करते हैं", "fix": "`count` सिर्फ़ **भरी** values गिनता है। Rows की संख्या `len(qc)` या `qc.shape[0]` है; फ़र्क missing values हैं।"},
        {"mistake": "Batches को सिर्फ़ mean से परखना", "see": "कोई error नहीं, पर fail batch अच्छे average के पीछे छिप जाता है", "fix": "`describe()` के `min` और `max` को अपनी limits से मिलाइए। 99.7% का mean 94.1% वाले batch के बारे में कुछ नहीं बताता।"},
        {"mistake": "मान लेना कि numbers का column numbers बनकर पढ़ा गया", "see": "अभी कोई error नहीं; बाद में mean fail होता है, या 100, 95 से पहले sort होता है", "fix": "पढ़ते ही `dtypes` check कीजिए। `object` दिखाने वाले number column में कहीं text है; 4.4 उसे साफ़ करना सिखाता है।"},
    ],
    "tasks": [
        {"title": "ऊपर और नीचे", "md": "QC file आपके लिए `qc` में पढ़ दी गई है। उसकी **पहली 2 rows** print कीजिए, फिर उसकी **आखिरी row**। Output बिल्कुल यह होना चाहिए:",
         "hints": ["head और tail उतनी rows की संख्या लेते हैं जितनी आपको चाहिए।", "print(qc.head(2)) और print(qc.tail(1))"]},
        {"title": "Size और types", "md": "Table का **shape** print कीजिए, फिर **हर column का type**। Output बिल्कुल यह होना चाहिए:",
         "hints": ["shape और dtypes values हैं, methods नहीं: उनके बाद brackets नहीं।", "print(qc.shape) और print(qc.dtypes)"]},
        {"title": "Assay का summary", "md": "सिर्फ़ **assay** column का **describe()** summary print कीजिए, **2** decimals तक round करके। Output बिल्कुल यह होना चाहिए:",
         "hints": ["पहले column लीजिए, qc[\"assay\"], फिर उस पर describe() call कीजिए।", "print(qc[\"assay\"].describe().round(2))"],
         "solutionNote": "Mean, 99.71, 95 से 105 के अंदर है। Min, 94.10, नहीं है। describe() की एक line ने fail होने वाला batch ढूँढ लिया।"},
        {"title": "कितने drugs, और क्या missing है", "md": "File में कितने **अलग drugs** हैं यह print कीजिए, फिर **हर column में missing values** की संख्या। Output बिल्कुल यह होना चाहिए:",
         "hints": ["nunique() column की अलग values गिनता है।", "print(qc[\"drug\"].nunique()) और print(qc.isna().sum())"]},
    ],
    "quiz": [
        {"q": "कोई number न देने पर `qc.head()` क्या दिखाता है?", "why": "head() default रूप से 5 rows दिखाता है। head(3) 3 दिखाता है।"},
        {"q": "File में एक column में सिर्फ़ पूर्ण संख्याएँ हैं, पर `dtypes` कहता है `float64`। सबसे संभावित कारण क्या है?", "why": "NaN एक float है, इसलिए एक gap पूर्ण संख्याओं वाले column को float64 बना देता है।"},
        {"q": "`qc.info()` में dissolution column `7 non-null` दिखाता है और table में 8 rows हैं। इससे क्या पता चलता है?", "why": "Non-null मतलब भरा हुआ। 8 में से 7 भरे मतलब एक value missing है।"},
        {"q": "`describe()` assay mean 99.7 और min 94.1 दिखाता है। Limit 95 से 105 है। आप क्या निष्कर्ष निकालेंगे?", "why": "Mean failure को छिपा सकता है। Limits से min और max मिलाए जाते हैं।"},
        {"q": "कौन-सा method बताता है कि हर drug के कितने batches हैं?", "why": "value_counts() हर अलग value को उसकी गिनती के साथ दिखाता है।"},
        {"q": "`print(qc.shape())` error देता है। क्यों?", "why": "shape, columns और dtypes values हैं; head(), info() और describe() methods हैं।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 4.3 · Data inspect करना",
        "children": [
            {"label": "देखो", "children": [{"label": "head() पहली 5"}, {"label": "tail() आखिरी 5"}, {"label": "पूरी कभी print नहीं"}]},
            {"label": "Structure", "children": [{"label": "shape = (rows, cols)"}, {"label": "columns = नाम"}, {"label": "dtypes: object = text"}]},
            {"label": "info()", "children": [{"label": "Non-null count"}, {"label": "Rows से कम = gaps"}, {"label": "खुद print करता है"}]},
            {"label": "describe()", "children": [{"label": "count, mean, std"}, {"label": "min / max बनाम limits"}, {"label": "सिर्फ़ number columns"}]},
            {"label": "गिनो", "children": [{"label": "value_counts()"}, {"label": "nunique()"}, {"label": "isna().sum()"}]},
        ],
    },
    "summary": [
        "कुछ भी calculate करने से **पहले** table inspect कीजिए: problems data में छिपती हैं, code में नहीं।",
        "`head()` और `tail()` पहली और आखिरी rows दिखाते हैं; `shape`, `columns` और `dtypes` size, नाम और types देते हैं (`object` मतलब text)।",
        "`info()` हर column का non-null count और type दिखाता है; rows से कम non-null मतलब **missing values**।",
        "`describe()` count, mean, std, min, quartiles और max देता है; **min और max** को अपनी limits से मिलाइए, क्योंकि अच्छा mean fail batch को छिपा सकता है।",
        "`value_counts()` categories गिनता है, `nunique()` अलग values गिनता है, और `isna().sum()` हर column के gaps गिनता है।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "Calculate ಮಾಡುವ ಮೊದಲು ನೋಡಿ",
        "md": "Pharmacist label ಓದದೆ bottle ಇಂದ dispense ಮಾಡಲ್ಲ. ಹೆಸರು, strength, batch ಮತ್ತು expiry ಮೊದಲು, ಎಣಿಕೆ ನಂತರ. Dataset ಗೂ ಅದೇ ಗೌರವ ಬೇಕು.\n\n4.2 ನಲ್ಲಿ QC lab ನ file ಅನ್ನು ಒಂದೇ line ನಲ್ಲಿ ಓದುವುದನ್ನು ಕಲಿತಿರಿ. ಈಗ ಅಪಾಯ ಏನೆಂದರೆ ಅದೇ ಒಂದು line ನೇರವಾಗಿ average ಗೆ ಹಾರುವುದನ್ನು ಸುಲಭ ಮಾಡುತ್ತೆ. ಆದರೆ file ನಲ್ಲಿ dissolution result ಇಲ್ಲದ batch ಇರಬಹುದು, pandas text ಆಗಿ ಓದಿದ numbers column ಇರಬಹುದು, ಅಥವಾ ಯಾರೂ type ಮಾಡದ value ಇರಬಹುದು. ಅದರ average ಆತ್ಮವಿಶ್ವಾಸದಿಂದ ಕೂಡಿದ ತಪ್ಪು ಉತ್ತರ.\n\nಈ lesson ಅದೇ label ಓದುವುದು: ಏನನ್ನಾದರೂ calculate ಮಾಡುವ **ಮೊದಲು**, ಒಂದು minute ಒಳಗೆ table ನಲ್ಲಿ ಏನಿದೆ ಮತ್ತು ಅದರಲ್ಲಿ ಏನು ತಪ್ಪಿದೆ ಅಂತ ಹೇಳುವ ಕೆಲವು commands.",
    },
    "learn": [
        "**head()** ಮತ್ತು **tail()** ಇಂದ ಮೊದಲ ಮತ್ತು ಕೊನೆಯ rows ನೋಡುವುದು ಹೇಗೆ",
        "**shape**, **columns** ಮತ್ತು **dtypes** ಇಂದ table ನ size, column ಹೆಸರುಗಳು ಮತ್ತು column types ಓದುವುದು ಹೇಗೆ",
        "**info()** ಮತ್ತು **describe()** ಇಡೀ table ಅನ್ನು ಒಂದೇ screen ನಲ್ಲಿ ಹೇಗೆ summarise ಮಾಡುತ್ತವೆ, ಮತ್ತು ಅವುಗಳ numbers ಏನು ತಿಳಿಸುತ್ತವೆ",
        "**value_counts()** ಇಂದ categories ಎಣಿಸುವುದು ಮತ್ತು **isna().sum()** ಇಂದ **missing values** ಹುಡುಕುವುದು ಹೇಗೆ",
    ],
    "explanation": [
        {
            "heading": "ಮೊದಲ ನೋಟ: head() ಮತ್ತು tail()",
            "md": "QC lab ಎಂಟು batches ನ results ಕಳಿಸಿದೆ: assay, dissolution ಮತ್ತು tablet hardness. `data` text file ನ content, program ಗೆ ಓದಲು file ಇರಲಿ ಅಂತ ಇಲ್ಲಿ ಬರೆದಿದೆ. ಎಲ್ಲಕ್ಕಿಂತ ಮೊದಲು ಮೇಲೆ ಮತ್ತು ಕೆಳಗೆ ನೋಡಿ.\n\n" + E.C_HEAD + "\n" + E.O_HEAD + "\n\n`head()` ಮೊದಲ ಐದು rows ತೋರಿಸುತ್ತೆ, `tail(2)` ಕೊನೆಯ ಎರಡು; brackets ನಲ್ಲಿ ಯಾವುದೇ number ಕೊಡಿ. File ನ ಕೆಳಭಾಗದಲ್ಲೇ problems ಅಡಗಿರುತ್ತವೆ: ಅರ್ಧ ತುಂಬಿದ ಕೊನೆಯ row, data ಕೆಳಗೆ ಯಾರೋ type ಮಾಡಿದ total, ಖಾಲಿ line. ಇಲ್ಲಿ ಈಗಾಗಲೇ ಒಂದು ಕಾಣುತ್ತೆ: B108 ನ hardness ನಲ್ಲಿ `NaN` ಇದೆ — **missing** value ಗೆ pandas ನ ಗುರುತು.",
            "callout": {"title": "ಇಡೀ table ಎಂದೂ print ಮಾಡಬೇಡಿ", "md": "ನಿಜವಾದ QC export ನಲ್ಲಿ ಸಾವಿರಾರು rows ಇರುತ್ತವೆ. ಅದರ ಮೇಲೆ `print(qc)` ಮೊದಲ ಮತ್ತು ಕೊನೆಯ ಕೆಲವು rows ಅನ್ನು ನಡುವೆ `...` ಜೊತೆ ತೋರಿಸುತ್ತೆ, ಎಲ್ಲಾ ನೋಡಿದ್ದೀರಿ ಅಂತ ನಂಬುವುದು ಸುಲಭ. ಬದಲಿಗೆ `head()` ಮತ್ತು `tail()` ಅಭ್ಯಾಸ ಮಾಡಿಕೊಳ್ಳಿ."},
        },
        {
            "heading": "Size, ಹೆಸರುಗಳು ಮತ್ತು types: shape, columns, dtypes",
            "md": "ಮುಂದೆ, table ಬಗ್ಗೆ ಮೂರು ವಿಷಯಗಳು.\n\n" + E.C_TYPES + "\n" + E.O_TYPES + "\n\nಎಂಟು rows, ಐದು columns, ಮತ್ತು ಅವುಗಳ ಹೆಸರುಗಳು. `dtypes` ಪ್ರತಿ column ನ **type** ಕೊಡುತ್ತೆ: `object` ಅಂದರೆ text, `float64` ಅಂದರೆ ದಶಮಾಂಶ numbers, `int64` ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳು.\n\nಈಗ `dissolution` ನೋಡಿ. File ನಲ್ಲಿ ಪ್ರತಿ value ಪೂರ್ಣ ಸಂಖ್ಯೆ — 92, 88, 76 — ಆದರೂ ಅದರ type `float64`, ಮತ್ತು `head()` `92.0` print ಮಾಡಿತು. ಇದು ಆಕಸ್ಮಿಕ ಅಲ್ಲ, ಸುಳಿವು: ಒಂದು cell ಖಾಲಿ ಇದೆ, ಮತ್ತು ಖಾಲಿ cell ಅನ್ನು `NaN` ಆಗಿ ಮಾತ್ರ ಇಡಬಹುದು, ಅದು ದಶಮಾಂಶ. ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳ column `float64` ಆಗಿ ಬಂದರೆ ಸಾಮಾನ್ಯವಾಗಿ ಅದರಲ್ಲಿ ಒಂದು gap ಇರುತ್ತೆ.",
            "callout": {"title": "object ಅನ್ನುವ numbers", "md": "Numbers column `object` ಆಗಿ ಬಂದರೆ, ಕನಿಷ್ಠ ಒಂದು cell text: `<LOQ`, `NA`, comma ಇರುವ `12,5`, ದಾರಿತಪ್ಪಿದ space. ಅದರ mean fail ಆಗುತ್ತೆ ಅಥವಾ ಅರ್ಥಹೀನ ಆಗುತ್ತೆ. ಪ್ರತಿ file ಓದಿದಾಗ `dtypes` check ಮಾಡಿ; lesson 4.4 ಅದನ್ನು ಸರಿಪಡಿಸುವುದು ಹೇಗೆ ಅಂತ ತೋರಿಸುತ್ತೆ. (pandas 3.0 ಮತ್ತು ನಂತರದವು text columns ಗೆ `object` ಬದಲು `str` print ಮಾಡುತ್ತವೆ.)"},
        },
        {
            "heading": "ಒಂದು screen ನ summary: info()",
            "md": "`info()` ಇದರ ಹೆಚ್ಚಿನ ಭಾಗವನ್ನು ಒಂದೇ screen ನಲ್ಲಿ ಇಡುತ್ತೆ, ಮತ್ತು ಎಲ್ಲಕ್ಕಿಂತ ಉಪಯುಕ್ತ ಎಣಿಕೆ ಸೇರಿಸುತ್ತೆ.\n\n" + E.C_INFO + "\n" + E.O_INFO + "\n\nಮೇಲಿಂದ ಕೆಳಗೆ ಓದಿ: 8 rows, 0 ಇಂದ 7 ರವರೆಗೆ numbered; 5 columns; ಮತ್ತು ಪ್ರತಿ column ಗೆ ಎಷ್ಟು cells **non-null** (ನಿಜವಾಗಿ ತುಂಬಿದ) ಮತ್ತು ಅದರ type. `assay` ನಲ್ಲಿ 8 ರಲ್ಲಿ 8. `dissolution` ಮತ್ತು `hardness` ನಲ್ಲಿ 8 ರಲ್ಲಿ **7** — ಪ್ರತಿಯೊಂದರಲ್ಲೂ ಒಂದು result missing. ಕೊನೆಯ line table ಬಳಸುವ memory; 64-bit laptop ನಲ್ಲಿ ಈ number Champ Lab ಗಿಂತ ಸ್ವಲ್ಪ ದೊಡ್ಡದು, ಯಾಕೆಂದರೆ Champ Lab ನಿಮ್ಮ browser ಒಳಗೆ ನಡೆಯುತ್ತೆ.\n\nಗಮನಿಸಿ, `info()` ತಾನೇ print ಮಾಡುತ್ತೆ. ಅದನ್ನು `print()` ಒಳಗೆ ಹಾಕಬೇಡಿ.",
            "callout": {"title": "info()", "md": "`df.info()` DataFrame ನ summary print ಮಾಡುತ್ತೆ: rows ಸಂಖ್ಯೆ, ಮತ್ತು ಪ್ರತಿ column ನ ಹೆಸರು, non-null count ಮತ್ತು type. Rows ಗಿಂತ ಕಡಿಮೆ non-null count ಅಂದರೆ missing values."},
        },
        {
            "heading": "Numbers ಒಂದೇ ನೋಟದಲ್ಲಿ: describe()",
            "md": "`describe()` ಪ್ರತಿ number column ಅನ್ನು ಒಟ್ಟಿಗೆ summarise ಮಾಡುತ್ತೆ: Unit III ನಲ್ಲಿ NumPy ಇಂದ ಒಂದೊಂದಾಗಿ ಲೆಕ್ಕ ಹಾಕಿದ ಅದೇ statistics.\n\n" + E.C_DESC + "\n" + E.O_DESC + "\n\nRows ಇವು: ತುಂಬಿದ values ನ **count**, **mean**, **standard deviation**, **min**, 25th, 50th (median) ಮತ್ತು 75th percentiles, ಮತ್ತು **max**. `.round(2)` printout ಓದಲು ಸುಲಭವಾಗಿರಲಿ ಅಂತ ಮಾತ್ರ.\n\nಈಗ ಇದನ್ನು QC pharmacist ತರಹ ಓದಿ. Assay mean, 99.71%, ಚೆನ್ನಾಗಿ ಕಾಣುತ್ತೆ. ಆದರೆ **min** 94.10, 95% limit ಗಿಂತ ಕಡಿಮೆ: ಕನಿಷ್ಠ ಒಂದು batch fail, ಒಳ್ಳೆಯ average ಹಿಂದೆ ಅಡಗಿದೆ. Dissolution ನ min, 76, 80 ಗಿಂತ ಕಡಿಮೆ: ಇನ್ನೊಂದು failure. ಮತ್ತು 7 ರ counts `info()` ಹೇಳಿದ್ದನ್ನೇ ಪುನರಾವರ್ತಿಸುತ್ತವೆ: ಆ ಎರಡು columns ನಲ್ಲಿ ತಲಾ ಒಂದು result missing.",
            "callout": {"title": "describe()", "md": "`df.describe()` ಪ್ರತಿ number column ನ count, mean, std, min, quartiles ಮತ್ತು max ಕೊಡುತ್ತೆ. **count** ಅನ್ನು rows ಸಂಖ್ಯೆಯ ಜೊತೆ, ಮತ್ತು **min** ಮತ್ತು **max** ಅನ್ನು ನಿಮ್ಮ limits ಜೊತೆ ಹೋಲಿಸಿ ಓದಿ."},
        },
        {
            "heading": "Text columns ಮತ್ತು gaps: value_counts() ಮತ್ತು isna()",
            "md": "`describe()` text columns ಬಿಟ್ಟುಬಿಡುತ್ತೆ. ಅವುಗಳಿಗೆ categories ಎಣಿಸಿ. ಕೊನೆಗೆ, gaps ಅನ್ನು ನೇರವಾಗಿ ಎಣಿಸಿ.\n\n" + E.C_COUNT + "\n" + E.O_COUNT + "\n\n`value_counts()` column ನ ಪ್ರತಿ ಬೇರೆ value ಅನ್ನು ಅದು ಎಷ್ಟು ಸಲ ಬರುತ್ತೆ ಅನ್ನುವುದರ ಜೊತೆ ತೋರಿಸುತ್ತೆ: ಮೂರು Paracetamol batches, ಮೂರು Metformin, ಎರಡು Amoxicillin. ಮೊದಲ line, `drug`, ಎಣಿಸಿದ column, ಮತ್ತು ಕೊನೆಯ `Name: count` ಈ numbers ಎಣಿಕೆಗಳು ಅಂತ ಹೇಳುತ್ತೆ. Spelling ತಪ್ಪುಗಳನ್ನೂ ಹೀಗೇ ಹಿಡಿಯಬಹುದು — `Paracetamol` ಮತ್ತು `paracetamol` ಎರಡು ಬೇರೆ rows ಆಗಿ ಕಾಣುತ್ತವೆ. `nunique()` ಬೇರೆ values ನ ಸಂಖ್ಯೆಯನ್ನು ಮಾತ್ರ ಕೊಡುತ್ತೆ.\n\n`isna()` ಪ್ರತಿ missing cell ಅನ್ನು True ಮಾಡುತ್ತೆ, ಮತ್ತು `.sum()` ಅವನ್ನು ಪ್ರತಿ column ನಲ್ಲಿ ಎಣಿಸುತ್ತೆ: 4.1 ನಲ್ಲಿ ಬಳಸಿದ True ಅನ್ನು 1 ಅಂತ ಎಣಿಸುವ ಅದೇ trick. ಒಂದು dissolution result ಮತ್ತು ಒಂದು hardness result missing. Inspection **ಏನು** ತಪ್ಪಿದೆ ಅಂತ ಹೇಳುತ್ತೆ; ಅದರ ಜೊತೆ ಏನು ಮಾಡಬೇಕು ಅನ್ನುವುದು lesson 4.4.",
            "callout": {"title": "ಐದು lines ನ ಅಭ್ಯಾಸ", "md": "ಪ್ರತಿ ಹೊಸ file ಓದಿದಾಗ: `head()`, `tail()`, `info()`, `describe()`, `isna().sum()`. ಒಂದು minute, ಮತ್ತು ಅದರ ಯಾವುದೇ number ನಂಬುವ ಮೊದಲು table ನ size, types, gaps ಮತ್ತು outliers ನಿಮಗೆ ಗೊತ್ತಾಗುತ್ತೆ."},
        },
    ],
    "walkthrough": {
        "intro": "ಈ program QC lab ನ ಎಂಟು batches ನ results ಓದಿ ಅವನ್ನು inspect ಮಾಡುತ್ತೆ: size, ಮೊದಲ rows, ಪ್ರತಿ drug ನ ಎಷ್ಟು batches, ಮತ್ತು ಏನು missing.",
        "keyTerms": [
            {"meaning": "ಮೊದಲ ಅಥವಾ ಕೊನೆಯ n rows (number ಕೊಡದಿದ್ದರೆ 5)."},
            {"meaning": "ಪ್ರತಿ column ನ type: object (text), int64, float64."},
            {"meaning": "Rows, columns, non-null counts ಮತ್ತು types ಒಂದೇ screen ನಲ್ಲಿ. ಇದು ತಾನೇ print ಮಾಡುತ್ತೆ."},
            {"meaning": "ಪ್ರತಿ number column ನ count, mean, std, min, quartiles ಮತ್ತು max."},
            {"meaning": "Column ನಲ್ಲಿ ಪ್ರತಿ ಬೇರೆ value ಎಷ್ಟು ಸಲ ಬರುತ್ತೆ."},
            {"meaning": "ಪ್ರತಿ column ನಲ್ಲಿ missing values ಸಂಖ್ಯೆ."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors DataFrame ನ ಎರಡು ರೀತಿಯ ವಿಷಯಗಳನ್ನು ಬೆರೆಸುವುದರಿಂದ ಬರುತ್ತವೆ: ನೀವು ಓದುವ values, ಮತ್ತು ನೀವು call ಮಾಡುವ methods.",
        "examples": [
            {"title": "shape ಅನ್ನು method ತರಹ call ಮಾಡುವುದು", "md": "`shape` table ಹತ್ತಿರ ಮೊದಲೇ ಇರುವ value — tuple `(3, 1)` — action ಅಲ್ಲ. Brackets `()` ಅಂದರೆ \"ಇದನ್ನು ಮಾಡು\", tuple ಅನ್ನು ಮಾಡಲು ಆಗಲ್ಲ. `qc.shape` ಬರೆಯಿರಿ. `columns` ಮತ್ತು `dtypes` ಗೂ ಇದೇ."},
            {"title": "describe() ನ brackets ಮರೆಯುವುದು", "md": "`describe` ಒಂದು method, ಹಾಗಾಗಿ ಮೊದಲು ಅದನ್ನು call ಮಾಡಬೇಕು: `qc.describe()` summary table ಮಾಡುತ್ತೆ, ಅದಾದ ಮೇಲೆಯೇ ಅದರಿಂದ column ತೆಗೆದುಕೊಳ್ಳಬಹುದು: `qc.describe()[\"assay\"]`."},
        ],
    },
    "mistakes": [
        {"mistake": "Brackets ಇಲ್ಲದೆ `print(qc.head)` ಬರೆಯುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ rows ಬದಲು `<bound method NDFrame.head` ಇಂದ ಶುರುವಾಗುವ ಉದ್ದದ line", "fix": "`head` ಒಂದು method: ಅದನ್ನು call ಮಾಡಿ, `qc.head()`. Brackets ಇಲ್ಲದೆ method ಅನ್ನೇ print ಮಾಡಿದಿರಿ."},
        {"mistake": "`describe()` ನ `count` ಅನ್ನು batches ಸಂಖ್ಯೆ ಅಂತ ಓದುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ 8 batches ಇದ್ದರೂ 7 ಅಂತ report ಮಾಡುತ್ತೀರಿ", "fix": "`count` **ತುಂಬಿದ** values ಅನ್ನು ಮಾತ್ರ ಎಣಿಸುತ್ತೆ. Rows ಸಂಖ್ಯೆ `len(qc)` ಅಥವಾ `qc.shape[0]`; ವ್ಯತ್ಯಾಸವೇ missing values."},
        {"mistake": "Batches ಅನ್ನು mean ಒಂದರಿಂದಲೇ ತೀರ್ಮಾನಿಸುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ fail batch ಒಳ್ಳೆಯ average ಹಿಂದೆ ಅಡಗುತ್ತೆ", "fix": "`describe()` ನ `min` ಮತ್ತು `max` ಅನ್ನು ನಿಮ್ಮ limits ಜೊತೆ ಹೋಲಿಸಿ. 99.7% ನ mean 94.1% batch ಬಗ್ಗೆ ಏನೂ ಹೇಳಲ್ಲ."},
        {"mistake": "Numbers column numbers ಆಗಿಯೇ ಓದಲಾಗಿದೆ ಅಂತ ನಂಬುವುದು", "see": "ಈಗ error ಇಲ್ಲ; ನಂತರ mean fail ಆಗುತ್ತೆ, ಅಥವಾ 100, 95 ಕ್ಕಿಂತ ಮೊದಲು sort ಆಗುತ್ತೆ", "fix": "ಓದಿದ ತಕ್ಷಣ `dtypes` check ಮಾಡಿ. `object` ತೋರಿಸುವ number column ನಲ್ಲಿ ಎಲ್ಲೋ text ಇದೆ; 4.4 ಅದನ್ನು ಸ್ವಚ್ಛ ಮಾಡುವುದು ಹೇಗೆ ಅಂತ ತೋರಿಸುತ್ತೆ."},
    ],
    "tasks": [
        {"title": "ಮೇಲೆ ಮತ್ತು ಕೆಳಗೆ", "md": "QC file ನಿಮಗಾಗಿ `qc` ಗೆ ಓದಲಾಗಿದೆ. ಅದರ **ಮೊದಲ 2 rows** print ಮಾಡಿ, ನಂತರ ಅದರ **ಕೊನೆಯ row**. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["head ಮತ್ತು tail ನಿಮಗೆ ಬೇಕಾದ rows ಸಂಖ್ಯೆ ತೆಗೆದುಕೊಳ್ಳುತ್ತವೆ.", "print(qc.head(2)) ಮತ್ತು print(qc.tail(1))"]},
        {"title": "Size ಮತ್ತು types", "md": "Table ನ **shape** print ಮಾಡಿ, ನಂತರ **ಪ್ರತಿ column ನ type**. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["shape ಮತ್ತು dtypes values, methods ಅಲ್ಲ: ಅವುಗಳ ನಂತರ brackets ಇಲ್ಲ.", "print(qc.shape) ಮತ್ತು print(qc.dtypes)"]},
        {"title": "Assay ನ summary", "md": "**assay** column ಒಂದರ **describe()** summary ಅನ್ನು **2** decimals ಗೆ round ಮಾಡಿ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["ಮೊದಲು column ತೆಗೆದುಕೊಳ್ಳಿ, qc[\"assay\"], ನಂತರ ಅದರ ಮೇಲೆ describe() call ಮಾಡಿ.", "print(qc[\"assay\"].describe().round(2))"],
         "solutionNote": "Mean, 99.71, 95 ರಿಂದ 105 ಒಳಗಿದೆ. Min, 94.10, ಇಲ್ಲ. describe() ನ ಒಂದು line fail ಆಗುವ batch ಅನ್ನು ಈಗಾಗಲೇ ಹುಡುಕಿದೆ."},
        {"title": "ಎಷ್ಟು drugs, ಮತ್ತು ಏನು missing", "md": "File ನಲ್ಲಿ ಎಷ್ಟು **ಬೇರೆ drugs** ಇವೆ ಅಂತ print ಮಾಡಿ, ನಂತರ **ಪ್ರತಿ column ನ missing values** ಸಂಖ್ಯೆ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["nunique() column ನ ಬೇರೆ values ಎಣಿಸುತ್ತೆ.", "print(qc[\"drug\"].nunique()) ಮತ್ತು print(qc.isna().sum())"]},
    ],
    "quiz": [
        {"q": "Number ಕೊಡದಿದ್ದಾಗ `qc.head()` ಏನು ತೋರಿಸುತ್ತೆ?", "why": "head() default ಆಗಿ 5 rows ತೋರಿಸುತ್ತೆ. head(3) 3 ತೋರಿಸುತ್ತೆ."},
        {"q": "File ನಲ್ಲಿ ಒಂದು column ನಲ್ಲಿ ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳು ಮಾತ್ರ ಇವೆ, ಆದರೆ `dtypes` `float64` ಅನ್ನುತ್ತೆ. ಹೆಚ್ಚು ಸಾಧ್ಯತೆಯ ಕಾರಣ ಏನು?", "why": "NaN ಒಂದು float, ಹಾಗಾಗಿ ಒಂದು gap ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳ column ಅನ್ನು float64 ಮಾಡುತ್ತೆ."},
        {"q": "`qc.info()` ನಲ್ಲಿ dissolution column `7 non-null` ತೋರಿಸುತ್ತೆ ಮತ್ತು table ನಲ್ಲಿ 8 rows ಇವೆ. ಇದು ಏನು ಹೇಳುತ್ತೆ?", "why": "Non-null ಅಂದರೆ ತುಂಬಿದ. 8 ರಲ್ಲಿ 7 ತುಂಬಿದೆ ಅಂದರೆ ಒಂದು value missing."},
        {"q": "`describe()` assay mean 99.7 ಮತ್ತು min 94.1 ತೋರಿಸುತ್ತೆ. Limit 95 ರಿಂದ 105. ನಿಮ್ಮ ತೀರ್ಮಾನ ಏನು?", "why": "Mean failure ಅನ್ನು ಅಡಗಿಸಬಹುದು. Limits ಜೊತೆ ಹೋಲಿಸಬೇಕಾದದ್ದು min ಮತ್ತು max."},
        {"q": "ಪ್ರತಿ drug ನ ಎಷ್ಟು batches ಇವೆ ಅಂತ ಯಾವ method ಹೇಳುತ್ತೆ?", "why": "value_counts() ಪ್ರತಿ ಬೇರೆ value ಅನ್ನು ಅದು ಎಷ್ಟು ಸಲ ಬರುತ್ತೆ ಅನ್ನುವುದರ ಜೊತೆ ತೋರಿಸುತ್ತೆ."},
        {"q": "`print(qc.shape())` error ಕೊಡುತ್ತೆ. ಯಾಕೆ?", "why": "shape, columns ಮತ್ತು dtypes values; head(), info() ಮತ್ತು describe() methods."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 4.3 · Data inspect ಮಾಡುವುದು",
        "children": [
            {"label": "ನೋಡಿ", "children": [{"label": "head() ಮೊದಲ 5"}, {"label": "tail() ಕೊನೆಯ 5"}, {"label": "ಎಲ್ಲಾ ಎಂದೂ print ಬೇಡ"}]},
            {"label": "Structure", "children": [{"label": "shape = (rows, cols)"}, {"label": "columns = ಹೆಸರುಗಳು"}, {"label": "dtypes: object = text"}]},
            {"label": "info()", "children": [{"label": "Non-null count"}, {"label": "Rows ಗಿಂತ ಕಡಿಮೆ = gaps"}, {"label": "ತಾನೇ print ಮಾಡುತ್ತೆ"}]},
            {"label": "describe()", "children": [{"label": "count, mean, std"}, {"label": "min / max vs limits"}, {"label": "Number columns ಮಾತ್ರ"}]},
            {"label": "ಎಣಿಸಿ", "children": [{"label": "value_counts()"}, {"label": "nunique()"}, {"label": "isna().sum()"}]},
        ],
    },
    "summary": [
        "ಏನನ್ನಾದರೂ calculate ಮಾಡುವ **ಮೊದಲು** table inspect ಮಾಡಿ: problems data ನಲ್ಲಿ ಅಡಗಿರುತ್ತವೆ, code ನಲ್ಲಿ ಅಲ್ಲ.",
        "`head()` ಮತ್ತು `tail()` ಮೊದಲ ಮತ್ತು ಕೊನೆಯ rows ತೋರಿಸುತ್ತವೆ; `shape`, `columns` ಮತ್ತು `dtypes` size, ಹೆಸರುಗಳು ಮತ್ತು types ಕೊಡುತ್ತವೆ (`object` ಅಂದರೆ text).",
        "`info()` ಪ್ರತಿ column ನ non-null count ಮತ್ತು type ತೋರಿಸುತ್ತೆ; rows ಗಿಂತ ಕಡಿಮೆ non-null ಅಂದರೆ **missing values**.",
        "`describe()` count, mean, std, min, quartiles ಮತ್ತು max ಕೊಡುತ್ತೆ; **min ಮತ್ತು max** ಅನ್ನು ನಿಮ್ಮ limits ಜೊತೆ ಹೋಲಿಸಿ, ಯಾಕೆಂದರೆ ಒಳ್ಳೆಯ mean fail batch ಅನ್ನು ಅಡಗಿಸಬಹುದು.",
        "`value_counts()` categories ಎಣಿಸುತ್ತೆ, `nunique()` ಬೇರೆ values ಎಣಿಸುತ್ತೆ, ಮತ್ತು `isna().sum()` ಪ್ರತಿ column ನ gaps ಎಣಿಸುತ್ತೆ.",
    ],
}

NARR = {
    "hi": [
        "यह program QC results के आठ batches पढ़ता है और कुछ भी calculate होने से पहले उन्हें inspect करता है।",
        "pandas, pd के रूप में।",
        "Triple quotes file का text कई lines में रखते हैं: एक header और आठ batches। B एक सौ छह को ध्यान से देखिए, उसका dissolution result नहीं है, और B एक सौ आठ का hardness नहीं है।",
        "ये दो lines text को CSV file के रूप में save करती हैं, lab के उसे भेजने की जगह।",
        "read csv उसे q c नाम के DataFrame में load करता है।",
        "पहले, size: आठ batches, पाँच columns।",
        "head तीन पहली तीन rows दिखाता है। Dissolution बानवे point शून्य print होता है, एक दशमलव, जबकि file में पूर्ण संख्याएँ हैं। यह column में कहीं gap होने का निशान है।",
        "value counts हर drug के batches गिनता है: तीन, तीन और दो।",
        "और is n a, जोड़कर, हर column के missing cells गिनता है: एक dissolution और एक hardness result। अब आप जानते हैं कि किसी भी average पर भरोसा करने से पहले क्या ठीक करना है।",
    ],
    "kn": [
        "ಈ program QC results ನ ಎಂಟು batches ಓದಿ, ಏನನ್ನೂ calculate ಮಾಡುವ ಮೊದಲು ಅವನ್ನು inspect ಮಾಡುತ್ತೆ.",
        "pandas, pd ಆಗಿ.",
        "Triple quotes file ನ text ಅನ್ನು ಹಲವು lines ನಲ್ಲಿ ಇಡುತ್ತವೆ: ಒಂದು header ಮತ್ತು ಎಂಟು batches. B ನೂರ ಆರು ಅನ್ನು ಗಮನವಿಟ್ಟು ನೋಡಿ, ಅದಕ್ಕೆ dissolution result ಇಲ್ಲ, ಮತ್ತು B ನೂರ ಎಂಟಕ್ಕೆ hardness ಇಲ್ಲ.",
        "ಈ ಎರಡು lines text ಅನ್ನು CSV file ಆಗಿ save ಮಾಡುತ್ತವೆ, lab ಅದನ್ನು ಕಳಿಸುವ ಬದಲಿಗೆ.",
        "read csv ಅದನ್ನು q c ಅನ್ನುವ DataFrame ಗೆ load ಮಾಡುತ್ತೆ.",
        "ಮೊದಲು, size: ಎಂಟು batches, ಐದು columns.",
        "head ಮೂರು ಮೊದಲ ಮೂರು rows ತೋರಿಸುತ್ತೆ. Dissolution ತೊಂಬತ್ತೆರಡು point ಸೊನ್ನೆ ಆಗಿ print ಆಗುತ್ತೆ, ದಶಮಾಂಶ, file ನಲ್ಲಿ ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳಿದ್ದರೂ. ಇದು column ನಲ್ಲಿ ಎಲ್ಲೋ gap ಇರುವುದರ ಗುರುತು.",
        "value counts ಪ್ರತಿ drug ನ batches ಎಣಿಸುತ್ತೆ: ಮೂರು, ಮೂರು ಮತ್ತು ಎರಡು.",
        "ಮತ್ತು is n a, ಕೂಡಿಸಿದಾಗ, ಪ್ರತಿ column ನ missing cells ಎಣಿಸುತ್ತೆ: ಒಂದು dissolution ಮತ್ತು ಒಂದು hardness result. ಯಾವುದೇ average ನಂಬುವ ಮೊದಲು ಏನು ಸರಿಪಡಿಸಬೇಕು ಅಂತ ಈಗ ನಿಮಗೆ ಗೊತ್ತು.",
    ],
}

ANIM = {
    "hi": [
        "QC lab से एक नई file आई है। कुछ भी calculate करने से पहले, उससे पाँच सवाल पूछिए।",
        "एक: यह दिखती कैसी है? head पहली rows दिखाता है, और आप check करते हैं कि columns समझ में आते हैं।",
        "दो: यह कितनी बड़ी है? shape कहता है आठ batches और पाँच columns।",
        "तीन: numbers या text? dtypes dissolution को दशमलव type दिखाता है, जबकि file में पूर्ण संख्याएँ हैं। उसमें कुछ missing है।",
        "चार: limits के अंदर? describe अच्छा mean assay दिखाता है, पर minimum चौरानवे point एक, पंचानवे से नीचे।",
        "पाँच: क्या missing है? B एक सौ छह का dissolution result नहीं है, और B एक सौ आठ का hardness नहीं। अब आप जानते हैं कि किसी भी number पर भरोसा करने से पहले क्या ठीक करना है।",
    ],
    "kn": [
        "QC lab ಇಂದ ಹೊಸ file ಬಂದಿದೆ. ಏನನ್ನೂ calculate ಮಾಡುವ ಮೊದಲು, ಅದಕ್ಕೆ ಐದು ಪ್ರಶ್ನೆ ಕೇಳಿ.",
        "ಒಂದು: ಅದು ಹೇಗೆ ಕಾಣುತ್ತೆ? head ಮೊದಲ rows ತೋರಿಸುತ್ತೆ, columns ಅರ್ಥವಾಗುತ್ತವೆಯೇ ಅಂತ ನೀವು check ಮಾಡುತ್ತೀರಿ.",
        "ಎರಡು: ಅದು ಎಷ್ಟು ದೊಡ್ಡದು? shape ಎಂಟು batches ಮತ್ತು ಐದು columns ಅನ್ನುತ್ತೆ.",
        "ಮೂರು: numbers ಅಥವಾ text? dtypes dissolution ಅನ್ನು ದಶಮಾಂಶ type ಆಗಿ ತೋರಿಸುತ್ತೆ, file ನಲ್ಲಿ ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳಿದ್ದರೂ. ಅದರಲ್ಲಿ ಏನೋ missing.",
        "ನಾಲ್ಕು: limits ಒಳಗಿದೆಯೇ? describe ಒಳ್ಳೆಯ mean assay ತೋರಿಸುತ್ತೆ, ಆದರೆ minimum ತೊಂಬತ್ತನಾಲ್ಕು point ಒಂದು, ತೊಂಬತ್ತೈದಕ್ಕಿಂತ ಕಡಿಮೆ.",
        "ಐದು: ಏನು missing? B ನೂರ ಆರಕ್ಕೆ dissolution result ಇಲ್ಲ, ಮತ್ತು B ನೂರ ಎಂಟಕ್ಕೆ hardness ಇಲ್ಲ. ಯಾವುದೇ number ನಂಬುವ ಮೊದಲು ಏನು ಸರಿಪಡಿಸಬೇಕು ಅಂತ ಈಗ ನಿಮಗೆ ಗೊತ್ತು.",
    ],
}

if __name__ == "__main__":
    build("4-3", "anim-inspect", T, NARR, ANIM)
