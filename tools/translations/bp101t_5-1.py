"""Lesson 5.1 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en51", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_5-1_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "Numbers नहीं, trend देखिए",
        "md": "Stability study एक ही batch को बार-बार test करती है: 0, 3, 6, 9 और 12 महीने पर। ये रहे assay results: 100.1, 99.6, 99.0, 98.7, 98.1।\n\nक्या drug की potency घट रही है? धीरे या तेज़ी से? क्या 24 महीने पर भी यह 95% से ऊपर रहेगा? एक line में पाँच numbers आपसे हिसाब लगवाते हैं। **Line plot** यह एक नज़र में दिखा देता है: हर test का एक point, समय के क्रम में जुड़ा हुआ, और line का slope ही जवाब *है*।\n\nयह unit **Matplotlib** use करती है, वह library जिस पर लगभग हर Python chart बनता है। यह Champ Lab में चलती है: program run कीजिए और chart उसके output के नीचे आ जाता है। इस lesson में आप stability data और temperature logs के line plots बनाएँगे — वे charts जो QA department हर हफ़्ते देखता है।",
    },
    "learn": [
        "**plt.plot(x, y)** से line plot कैसे बनाएँ और **plt.show()** से कैसे दिखाएँ",
        "Line का look कैसे बदलें: **marker**, **color** और **linestyle**, और **plt.xlabel()** व **plt.ylabel()** से axes को नाम कैसे दें",
        "एक chart पर दो lines कैसे रखें और **label=** व **plt.legend()** से उन्हें अलग कैसे पहचानें",
        "**plt.axhline()** से limit line कैसे बनाएँ, और pandas table के columns को plot कैसे करें",
    ],
    "explanation": [
        {
            "heading": "आपका पहला line plot: plt.plot(x, y)",
            "md": "Matplotlib के drawing commands उसके `pyplot` module में हैं। सब इसे छोटे नाम `plt` से import करते हैं।\n\n" + E.C_FIRST + "\n" + E.O_FIRST + "\n" + E.img("s1", "Month के सामने assay का line plot: पाँच points एक line से जुड़े, 100.1 से 98.1 तक गिरते हुए") + "\n\n`plt.plot(months, assay)` बराबर length की दो lists लेता है। पहली **x** values देती है, नीचे की ओर; दूसरी **y** values, side में ऊपर की ओर। Point by point: month 0 के साथ 100.1, month 3 के साथ 99.6, और आगे। Matplotlib हर जोड़ी पर एक point रखता है और उन्हें lists के क्रम में सीधी lines से जोड़ता है।\n\n`plt.show()` बताता है कि chart पूरा हो गया। Computer पर यह window खोलता है; Champ Lab में chart output के नीचे आता है। `print` हमेशा की तरह चलता है।\n\nLine एक साल में लगभग 2% गिरती है। अब y axis पढ़िए: यह सिर्फ़ 98 से 100 तक है। Matplotlib data पर zoom करता है, इसलिए छोटी 2% गिरावट पूरी ऊँचाई भर देती है और तेज़ दिखती है। हमेशा axes के numbers पढ़िए, सिर्फ़ shape नहीं; lesson 5.7 इस पर वापस आता है।",
            "callout": {"title": "Line plot", "md": "**Line plot** दिखाता है कि एक quantity दूसरी के साथ कैसे बदलती है — आम तौर पर समय के साथ। हर (x, y) जोड़ी एक point है, और points क्रम से जुड़ते हैं। `plt.plot(x, y)` इसे बनाता है; `x` और `y` में values की संख्या बराबर होनी चाहिए।"},
        },
        {
            "heading": "Markers, colour, line style और labels",
            "md": "सादी line यह छुपा देती है कि असली measurements कहाँ हैं। Keyword arguments line का look बदलते हैं, और तीन और lines chart को नाम देती हैं।\n\n" + E.C_STYLE + "\n" + E.O_STYLE + "\n" + E.img("s2", "वही line, हरी और dashed, हर point पर circle, axis labels और title के साथ") + "\n\n- `marker=\"o\"` हर measured point पर circle लगाता है। दूसरे: `\"s\"` square, `\"^\"` triangle, `\"x\"` cross।\n- `color=\"green\"` रंग तय करता है: `\"red\"`, `\"blue\"`, `\"black\"`, `\"orange\"`...\n- `linestyle=\"--\"` इसे dashed बनाता है। `\"-\"` solid (default), `\":\"` dotted, `\"-.\"` dash-dot।\n\n`plt.xlabel()` और `plt.ylabel()` axes को units के साथ नाम देते हैं, और `plt.title()` chart को। Lesson 5.3 labels, titles और legends को विस्तार से सिखाता है; अब से इस course के हर chart में axis labels होंगे।",
            "callout": {"title": "असली points को mark कीजिए", "md": "जब points measurements हों तो marker ज़रूर लगाइए। दो tests के बीच की सीधी line सिर्फ़ अंदाज़ा है कि बीच में क्या हुआ; markers दिखाते हैं कि कौन-सी values सच में measure हुईं।"},
        },
        {
            "heading": "एक chart पर दो lines: label= और plt.legend()",
            "md": "`plt.show()` से पहले का हर `plt.plot()` **उसी** chart पर एक और line जोड़ता है। Accelerated study product को 40 °C पर रखती है ताकि छह महीने में दिख जाए कि दो साल में क्या हो सकता है।\n\n" + E.C_TWO + "\n" + E.O_TWO + "\n" + E.img("s3", "Legend के साथ दो lines: 25 °C line लगभग 100% पर रहती है, 40 °C line 94.6 तक गिरती है") + "\n\nMatplotlib हर line को अपने-आप अलग रंग देता है। `label=` हर line को नाम देता है, और `plt.legend()` वह box बनाता है जो नामों को रंगों से मिलाता है। Legend के बिना कोई नहीं बता सकता कौन-सी line कौन-सी है।\n\nChart तुलना तुरंत दिखा देता है: 25 °C पर line लगभग सपाट है, 0.9% गिरावट। 40 °C पर यह तेज़ी से गिरती है, छह महीने में 5.5%। गर्मी degradation को तेज़ करती है, इसीलिए हर label पर storage conditions छपी होती हैं।",
            "callout": {"title": "Legend", "md": "**Legend** वह key है जो बताती है कौन-सी line कौन-सी है। हर `plt.plot()` को `label=\"...\"` दीजिए, फिर `plt.show()` से पहले एक बार `plt.legend()` call कीजिए।"},
        },
        {
            "heading": "Limit line: plt.axhline()",
            "md": "QC chart को limit के सामने पढ़ा जाता है। `plt.axhline(y)` उस y value पर पूरे chart के आर-पार एक horizontal line बनाता है।\n\n" + E.C_LIMIT + "\n" + E.O_LIMIT + "\n" + E.img("s4", "95% पर लाल dashed line के साथ 40 °C line; आखिरी point, month 6, उसके नीचे है") + "\n\nलाल dashed line 95% assay limit है। इसके नीचे का कोई भी point specification से बाहर है, और आँख उसे तुरंत पकड़ लेती है: month 6। Loop वही point numbers में ढूँढता है, इसलिए chart और printed report एक बात कहते हैं।\n\n`plt.axvline(x)` इसका साथी है: vertical line, जैसे उस दिन को mark करने के लिए जब process बदला।",
            "callout": {"title": "Chart को कभी साफ़-सुथरा मत बनाइए", "md": "अगर कोई point limit से नीचे है, तो वह chart पर रहता है। Chart साफ़ दिखे इसलिए उसे delete करना, बदलना या छोड़ देना data falsification है। QC record के chart में हर measured result दिखना चाहिए।"},
        },
        {
            "heading": "Table के columns plot करना",
            "md": "असली results files में आते हैं। `plt.plot()` में pandas column बिल्कुल list की तरह काम करता है।\n\n" + E.C_PANDAS + "\n" + E.O_PANDAS + "\n" + E.img("s5", "Table के month column के सामने assay column का line plot") + "\n\n`stab[\"month\"]` x है और `stab[\"assay\"]` y। नीचे की axis देखिए: months 3 से 6 को 0 से 1 से दोगुनी जगह मिलती है, क्योंकि Matplotlib हर point को उसकी असली x value पर रखता है। इसीलिए x हमेशा दिया जाता है। सिर्फ़ `plt.plot(stab[\"assay\"])` से Matplotlib points को 0, 1, 2, 3, 4 number देता और month 6 को month 4 जैसा बनाता।",
            "callout": {"title": "x हमेशा दीजिए", "md": "अकेला `plt.plot(y)` x के लिए 0, 1, 2 ... use करता है। यह तभी सही है जब measurements बराबर दूरी पर हों और 0 से शुरू हों। असली times दीजिए: `plt.plot(times, values)`।"},
        },
    ],
    "walkthrough": {
        "intro": "Vaccine fridge 2 से 8 °C के बीच रहना चाहिए। यह program एक दिन की readings दोनों limits के साथ plot करता है, और उनसे बाहर की हर reading list करता है।",
        "plot": {"alt": "24 घंटे का fridge temperature, 2 और 8 °C पर लाल dashed lines; hour 12 की reading, 9.4, ऊपर वाली line से ऊपर है"},
        "keyTerms": [
            {"meaning": "Matplotlib के plotting commands, छोटे नाम plt से।"},
            {"meaning": "हर (x, y) जोड़ी पर एक point, क्रम से lines से जुड़े।"},
            {"meaning": "Points पर circles, line का रंग, dashed line।"},
            {"meaning": "y = 8 पर chart के आर-पार horizontal line: एक limit।"},
            {"meaning": "Axes और chart के नाम।"},
            {"meaning": "Chart पूरा हुआ: दिखाओ।"},
        ],
    },
    "errors": {
        "intro": "दो errors जो आपके पहले charts में मिलेंगी। दोनों plt.plot() के अंदर से आने वाली ValueErrors हैं।",
        "examples": [
            {"title": "x और y की length अलग", "md": "पाँच months पर सिर्फ़ चार assay values। हर x को उसका y चाहिए। Shapes (5,) और (4,) दोनों lengths हैं; `len(months)` और `len(assay)` से check कीजिए और छूटा हुआ result ढूँढिए।"},
            {"title": "ऐसा colour name जो Matplotlib नहीं जानता", "md": "Spelling की गलती: `\"green\"`। Colour names, marker codes और line styles तय शब्द हैं। गलत marker से भी ऐसी ही error आती है: `marker=\"circle\"` से `Unrecognized marker style 'circle'`; circle `\"o\"` है।"},
        ],
    },
    "mistakes": [
        {"mistake": "सिर्फ़ y plot करना: `plt.plot(assay)`", "see": "कोई error नहीं, पर x axis असली months 0, 3, 6, 9, 12 की जगह 0, 1, 2, 3, 4 चलती है", "fix": "हमेशा x values पहले दीजिए: `plt.plot(months, assay)`।"},
        {"mistake": "Import भूल जाना", "see": "`NameError: name 'plt' is not defined`", "fix": "हर chart program `import matplotlib.pyplot as plt` से शुरू कीजिए।"},
        {"mistake": "Lines को `label=` देना पर `plt.legend()` नहीं", "see": "कोई error नहीं, पर दो रंगीन lines और पहचानने का कोई तरीका नहीं", "fix": "`plt.plot()` lines के बाद और `plt.show()` से पहले एक बार `plt.legend()` call कीजिए।"},
        {"mistake": "Chart साफ़ दिखे इसलिए limit से बाहर की reading छोड़ देना", "see": "एक साफ़ chart जो excursion छुपाता है। QC record में यह data falsification है", "fix": "हर measured value plot कीजिए, `plt.axhline()` से limit बनाइए, और जो बाहर है उसे report कीजिए।"},
    ],
    "tasks": [
        {"title": "Compression run के दौरान hardness", "md": "`samples` (x) के सामने `hardness` (y) का **line plot** बनाइए। फिर samples की संख्या और आखिरी hardness print कीजिए। Chart आना चाहिए, और output बिल्कुल यह होना चाहिए:",
         "hints": ["पहले x, फिर y: plt.plot(samples, hardness), फिर plt.show()।", "len(samples) गिनती देता है; hardness[-1] आखिरी value है।"],
         "solutionNote": "Run के दौरान hardness 7.4 से 6.3 kN तक धीरे-धीरे गिरती है। ऐसा steady trend table में आसानी से छूट जाता है और chart पर साफ़ दिखता है: अगले run से पहले press check करने लायक।"},
        {"title": "Markers के साथ drying curve", "md": "`minutes` के सामने `moisture` को **circle markers** और **dashed line** के साथ plot कीजिए, और axes को `Minutes` और `Moisture (%)` label दीजिए। फिर final moisture print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.plot(minutes, moisture, marker=\"o\", linestyle=\"--\")", "plt.xlabel(\"Minutes\") और plt.ylabel(\"Moisture (%)\"), फिर plt.show()। moisture[-1] final value है।"]},
        {"title": "दो drying temperatures", "md": "**दोनों** drying curves एक chart पर plot कीजिए। उन्हें labels `50 °C` और `60 °C` दीजिए और **legend** जोड़िए। फिर दोनों final moisture values print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.show() से पहले दो plt.plot() calls, हर एक का अपना label=\"...\"।", "plt.legend() key बनाता है। dry_50[-1] और dry_60[-1] final values हैं।"],
         "solutionNote": "60 °C पर granules लगभग 30 minutes में 2% moisture तक पहुँचते हैं; 50 °C पर लगभग 40 लगते हैं। तेज़ drying ठीक है या नहीं, यह इस पर निर्भर है कि drug 60 °C पर stable है या नहीं।"},
        {"title": "Excursion पकड़िए", "md": "`hours` के सामने `temp` को circle markers और `plt.axhline()` से बनी **8 पर limit line** के साथ plot कीजिए। फिर loop से **8 से ऊपर की readings गिनिए**। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.axhline(8, color=\"red\", linestyle=\"--\") limit बनाता है।", "count = 0 से शुरू कीजिए; temp के हर t के लिए, अगर t > 8, तो 1 जोड़िए। फिर print(\"Readings above 8:\", count)।"],
         "solutionNote": "लगातार दो readings 8 °C से ऊपर: shipment कम से कम चार घंटे गर्म रहा। इसे बिल्कुल recorded रूप में QA को report किया जाता है; vaccine अब भी use हो सकती है या नहीं, यह उसके stability data से तय होता है, log edit करके कभी नहीं।"},
    ],
    "quiz": [
        {"q": "`plt.plot(months, assay)` में `months` क्या देता है?", "why": "पहली list x है और दूसरी y। हर जोड़ी एक point बनती है।"},
        {"q": "`plt.plot([0, 3, 6], [100.1, 99.6])` क्या करता है?", "why": "तीन x values पर दो y values। हर x को उसका y चाहिए।"},
        {"q": "कौन-सा points पर circles और dashed line बनाता है?", "why": "marker point का symbol तय करता है (\"o\" circle है) और linestyle line (\"--\" dashed है)।"},
        {"q": "दो lines में `label=` है, पर chart पर कोई key नहीं। क्या छूटा है?", "why": "label= सिर्फ़ line को नाम देता है; plt.legend() वह key बनाता है जो नाम दिखाती है।"},
        {"q": "`plt.axhline(95)` क्या बनाता है?", "why": "axhline किसी y value पर horizontal line है, limits के लिए। axvline vertical है।"},
        {"q": "Fridge की 9.4 °C reading 8 °C limit से ऊपर है। QC record का chart क्या दिखाए?", "why": "Record chart में हर measured value दिखनी चाहिए। Excursion छुपाना या बदलना data falsification है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 5.1 · Line plots",
        "children": [
            {"label": "plt.plot(x, y)", "children": [{"label": "import matplotlib.pyplot as plt"}, {"label": "x और y की length बराबर"}, {"label": "plt.show()"}]},
            {"label": "Style", "children": [{"label": "marker=\"o\""}, {"label": "color=\"green\""}, {"label": "linestyle=\"--\""}]},
            {"label": "Labels", "children": [{"label": "xlabel / ylabel"}, {"label": "title"}, {"label": "Axes पर units"}]},
            {"label": "कई lines", "children": [{"label": "हर एक का plot()"}, {"label": "label=\"...\""}, {"label": "plt.legend()"}]},
            {"label": "Limits", "children": [{"label": "plt.axhline(y)"}, {"label": "plt.axvline(x)"}, {"label": "कोई point मत छुपाइए"}]},
        ],
    },
    "summary": [
        "`import matplotlib.pyplot as plt`, फिर `plt.plot(x, y)` line plot बनाता है: हर (x, y) जोड़ी पर एक point, क्रम से जुड़े; `plt.show()` उसे दिखाता है।",
        "x और y की length बराबर होनी चाहिए; हमेशा असली x values दीजिए, वरना Matplotlib points को 0, 1, 2 ... number देता है।",
        "`marker=\"o\"`, `color=\"green\"` और `linestyle=\"--\"` look बदलते हैं; `plt.xlabel()`, `plt.ylabel()` और `plt.title()` axes और chart को नाम देते हैं।",
        "कई `plt.plot()` calls एक chart पर कई lines बनाते हैं; `label=` और `plt.legend()` बताते हैं कौन-सी कौन-सी है।",
        "`plt.axhline(y)` limit line बनाता है। QC chart हर measured value दिखाता है, limit से बाहर वाली भी।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "Numbers ಅಲ್ಲ, trend ನೋಡಿ",
        "md": "Stability study ಒಂದೇ batch ಅನ್ನು ಮತ್ತೆ ಮತ್ತೆ test ಮಾಡುತ್ತೆ: 0, 3, 6, 9 ಮತ್ತು 12 ತಿಂಗಳಲ್ಲಿ. ಇವು assay results: 100.1, 99.6, 99.0, 98.7, 98.1.\n\nDrug ನ potency ಕಡಿಮೆಯಾಗುತ್ತಿದೆಯೇ? ನಿಧಾನವಾಗಿಯೇ, ವೇಗವಾಗಿಯೇ? 24 ತಿಂಗಳಲ್ಲೂ 95% ಗಿಂತ ಮೇಲೆ ಇರುತ್ತದೆಯೇ? ಸಾಲಾಗಿ ಐದು numbers ನಿಮ್ಮನ್ನು ಲೆಕ್ಕ ಹಾಕುವಂತೆ ಮಾಡುತ್ತವೆ. **Line plot** ಅದನ್ನು ಒಂದೇ ನೋಟದಲ್ಲಿ ತೋರಿಸುತ್ತೆ: ಪ್ರತಿ test ಗೆ ಒಂದು point, ಸಮಯದ ಕ್ರಮದಲ್ಲಿ ಜೋಡಿಸಿದ್ದು, ಮತ್ತು line ನ slope ತಾನೇ ಉತ್ತರ.\n\nಈ unit **Matplotlib** ಬಳಸುತ್ತೆ, ಬಹುತೇಕ ಪ್ರತಿ Python chart ಕಟ್ಟಿರುವ library. ಇದು Champ Lab ನಲ್ಲಿ ಓಡುತ್ತೆ: program run ಮಾಡಿ, chart ಅದರ output ಕೆಳಗೆ ಬರುತ್ತೆ. ಈ lesson ನಲ್ಲಿ ನೀವು stability data ಮತ್ತು temperature logs ನ line plots ಬರೆಯುತ್ತೀರಿ — QA department ಪ್ರತಿ ವಾರ ನೋಡುವ charts.",
    },
    "learn": [
        "**plt.plot(x, y)** ಇಂದ line plot ಬರೆಯುವುದು ಮತ್ತು **plt.show()** ಇಂದ ತೋರಿಸುವುದು ಹೇಗೆ",
        "Line ನ look ಬದಲಿಸುವುದು ಹೇಗೆ: **marker**, **color** ಮತ್ತು **linestyle**, ಮತ್ತು **plt.xlabel()** ಹಾಗೂ **plt.ylabel()** ಇಂದ axes ಗೆ ಹೆಸರು ಕೊಡುವುದು",
        "ಒಂದು chart ಮೇಲೆ ಎರಡು lines ಇಡುವುದು ಮತ್ತು **label=** ಹಾಗೂ **plt.legend()** ಇಂದ ಅವನ್ನು ಗುರುತಿಸುವುದು ಹೇಗೆ",
        "**plt.axhline()** ಇಂದ limit line ಬರೆಯುವುದು, ಮತ್ತು pandas table ನ columns ಅನ್ನು plot ಮಾಡುವುದು ಹೇಗೆ",
    ],
    "explanation": [
        {
            "heading": "ನಿಮ್ಮ ಮೊದಲ line plot: plt.plot(x, y)",
            "md": "Matplotlib ನ drawing commands ಅದರ `pyplot` module ನಲ್ಲಿವೆ. ಎಲ್ಲರೂ ಅದನ್ನು `plt` ಅನ್ನುವ ಚಿಕ್ಕ ಹೆಸರಿನಲ್ಲಿ import ಮಾಡುತ್ತಾರೆ.\n\n" + E.C_FIRST + "\n" + E.O_FIRST + "\n" + E.img("s1", "Month ಎದುರು assay ನ line plot: ಐದು points ಒಂದು line ಇಂದ ಜೋಡಿಸಿದ್ದು, 100.1 ಇಂದ 98.1 ಕ್ಕೆ ಇಳಿಯುತ್ತಾ") + "\n\n`plt.plot(months, assay)` ಒಂದೇ length ನ ಎರಡು lists ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ. ಮೊದಲನೆಯದು **x** values, ಕೆಳಭಾಗದಲ್ಲಿ; ಎರಡನೆಯದು **y** values, ಪಕ್ಕದಲ್ಲಿ ಮೇಲಕ್ಕೆ. Point by point: month 0 ಜೊತೆ 100.1, month 3 ಜೊತೆ 99.6, ಹೀಗೆ. Matplotlib ಪ್ರತಿ ಜೋಡಿಗೆ ಒಂದು point ಇಟ್ಟು, lists ನ ಕ್ರಮದಲ್ಲಿ ನೇರ lines ಇಂದ ಜೋಡಿಸುತ್ತೆ.\n\n`plt.show()` chart ಮುಗಿಯಿತು ಎಂದು ಹೇಳುತ್ತೆ. Computer ನಲ್ಲಿ ಇದು window ತೆರೆಯುತ್ತೆ; Champ Lab ನಲ್ಲಿ chart output ಕೆಳಗೆ ಬರುತ್ತೆ. `print` ಎಂದಿನಂತೆ ಓಡುತ್ತೆ.\n\nLine ಒಂದು ವರ್ಷದಲ್ಲಿ ಸುಮಾರು 2% ಇಳಿಯುತ್ತೆ. ಈಗ y axis ಓದಿ: ಅದು 98 ಇಂದ 100 ರವರೆಗೆ ಮಾತ್ರ. Matplotlib data ಮೇಲೆ zoom ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ ಸಣ್ಣ 2% ಇಳಿತ ಪೂರ್ತಿ ಎತ್ತರ ತುಂಬಿ ಕಡಿದಾಗಿ ಕಾಣುತ್ತೆ. ಯಾವಾಗಲೂ axes ಮೇಲಿನ numbers ಓದಿ, ಕೇವಲ shape ಅಲ್ಲ; lesson 5.7 ಇದಕ್ಕೆ ಮತ್ತೆ ಬರುತ್ತೆ.",
            "callout": {"title": "Line plot", "md": "**Line plot** ಒಂದು quantity ಇನ್ನೊಂದರ ಜೊತೆ ಹೇಗೆ ಬದಲಾಗುತ್ತೆ ಎಂದು ತೋರಿಸುತ್ತೆ — ಸಾಮಾನ್ಯವಾಗಿ ಸಮಯದ ಜೊತೆ. ಪ್ರತಿ (x, y) ಜೋಡಿ ಒಂದು point, ಮತ್ತು points ಕ್ರಮವಾಗಿ ಜೋಡಿಸಲ್ಪಡುತ್ತವೆ. `plt.plot(x, y)` ಇದನ್ನು ಬರೆಯುತ್ತೆ; `x` ಮತ್ತು `y` ನಲ್ಲಿ values ಸಂಖ್ಯೆ ಸಮವಾಗಿರಬೇಕು."},
        },
        {
            "heading": "Markers, colour, line style ಮತ್ತು labels",
            "md": "ಸಾದಾ line ನಿಜವಾದ measurements ಎಲ್ಲಿವೆ ಎಂದು ಮರೆಮಾಡುತ್ತೆ. Keyword arguments line ನ look ಬದಲಿಸುತ್ತವೆ, ಮತ್ತು ಇನ್ನೂ ಮೂರು lines chart ಗೆ ಹೆಸರು ಕೊಡುತ್ತವೆ.\n\n" + E.C_STYLE + "\n" + E.O_STYLE + "\n" + E.img("s2", "ಅದೇ line, ಹಸಿರು ಮತ್ತು dashed, ಪ್ರತಿ point ನಲ್ಲಿ circle, axis labels ಮತ್ತು title ಜೊತೆ") + "\n\n- `marker=\"o\"` ಪ್ರತಿ measured point ಮೇಲೆ circle ಇಡುತ್ತೆ. ಇತರೆ: `\"s\"` square, `\"^\"` triangle, `\"x\"` cross.\n- `color=\"green\"` ಬಣ್ಣ ನಿರ್ಧರಿಸುತ್ತೆ: `\"red\"`, `\"blue\"`, `\"black\"`, `\"orange\"`...\n- `linestyle=\"--\"` ಅದನ್ನು dashed ಮಾಡುತ್ತೆ. `\"-\"` solid (default), `\":\"` dotted, `\"-.\"` dash-dot.\n\n`plt.xlabel()` ಮತ್ತು `plt.ylabel()` axes ಗೆ units ಜೊತೆ ಹೆಸರು ಕೊಡುತ್ತವೆ, ಮತ್ತು `plt.title()` chart ಗೆ. Lesson 5.3 labels, titles ಮತ್ತು legends ಅನ್ನು ವಿವರವಾಗಿ ಕಲಿಸುತ್ತೆ; ಇನ್ನು ಮುಂದೆ ಈ course ನ ಪ್ರತಿ chart ನಲ್ಲಿ axis labels ಇರುತ್ತವೆ.",
            "callout": {"title": "ನಿಜವಾದ points ಗುರುತಿಸಿ", "md": "Points measurements ಆಗಿದ್ದಾಗ marker ಬಳಸಿ. ಎರಡು tests ನಡುವಿನ ನೇರ line ನಡುವೆ ಏನಾಯಿತು ಎಂಬ ಊಹೆ ಮಾತ್ರ; markers ಯಾವ values ನಿಜವಾಗಿ measure ಆದವು ಎಂದು ತೋರಿಸುತ್ತವೆ."},
        },
        {
            "heading": "ಒಂದು chart ಮೇಲೆ ಎರಡು lines: label= ಮತ್ತು plt.legend()",
            "md": "`plt.show()` ಗಿಂತ ಮೊದಲಿನ ಪ್ರತಿ `plt.plot()` **ಅದೇ** chart ಗೆ ಇನ್ನೊಂದು line ಸೇರಿಸುತ್ತೆ. Accelerated study product ಅನ್ನು 40 °C ನಲ್ಲಿ ಇಡುತ್ತೆ, ಎರಡು ವರ್ಷದಲ್ಲಿ ಏನಾಗಬಹುದು ಎಂದು ಆರು ತಿಂಗಳಲ್ಲಿ ನೋಡಲು.\n\n" + E.C_TWO + "\n" + E.O_TWO + "\n" + E.img("s3", "Legend ಜೊತೆ ಎರಡು lines: 25 °C line ಸುಮಾರು 100% ನಲ್ಲಿ ಇರುತ್ತೆ, 40 °C line 94.6 ಕ್ಕೆ ಇಳಿಯುತ್ತೆ") + "\n\nMatplotlib ಪ್ರತಿ line ಗೆ ತಾನಾಗಿಯೇ ಬೇರೆ ಬಣ್ಣ ಕೊಡುತ್ತೆ. `label=` ಪ್ರತಿ line ಗೆ ಹೆಸರು ಕೊಡುತ್ತೆ, ಮತ್ತು `plt.legend()` ಹೆಸರುಗಳನ್ನು ಬಣ್ಣಗಳಿಗೆ ಹೊಂದಿಸುವ box ಬರೆಯುತ್ತೆ. Legend ಇಲ್ಲದೆ ಯಾವ line ಯಾವುದು ಎಂದು ಯಾರಿಗೂ ಗೊತ್ತಾಗುವುದಿಲ್ಲ.\n\nChart ಹೋಲಿಕೆಯನ್ನು ತಕ್ಷಣ ತೋರಿಸುತ್ತೆ: 25 °C ನಲ್ಲಿ line ಬಹುತೇಕ ಸಮತಟ್ಟು, 0.9% ಇಳಿತ. 40 °C ನಲ್ಲಿ ಅದು ಕಡಿದಾಗಿ ಇಳಿಯುತ್ತೆ, ಆರು ತಿಂಗಳಲ್ಲಿ 5.5%. ಬಿಸಿ degradation ಅನ್ನು ವೇಗಗೊಳಿಸುತ್ತೆ, ಅದಕ್ಕೇ ಪ್ರತಿ label ಮೇಲೆ storage conditions ಮುದ್ರಿಸಿರುತ್ತಾರೆ.",
            "callout": {"title": "Legend", "md": "**Legend** ಯಾವ line ಯಾವುದು ಎಂದು ಹೇಳುವ key. ಪ್ರತಿ `plt.plot()` ಗೆ `label=\"...\"` ಕೊಡಿ, ನಂತರ `plt.show()` ಗಿಂತ ಮೊದಲು ಒಮ್ಮೆ `plt.legend()` ಕರೆಯಿರಿ."},
        },
        {
            "heading": "Limit line: plt.axhline()",
            "md": "QC chart ಅನ್ನು limit ಎದುರು ಓದಲಾಗುತ್ತೆ. `plt.axhline(y)` ಆ y value ನಲ್ಲಿ ಪೂರ್ತಿ chart ಅಡ್ಡಲಾಗಿ horizontal line ಬರೆಯುತ್ತೆ.\n\n" + E.C_LIMIT + "\n" + E.O_LIMIT + "\n" + E.img("s4", "95% ನಲ್ಲಿ ಕೆಂಪು dashed line ಜೊತೆ 40 °C line; ಕೊನೆಯ point, month 6, ಅದರ ಕೆಳಗಿದೆ") + "\n\nಕೆಂಪು dashed line 95% assay limit. ಅದರ ಕೆಳಗಿನ ಯಾವುದೇ point specification ಇಂದ ಹೊರಗೆ, ಮತ್ತು ಕಣ್ಣು ಅದನ್ನು ತಕ್ಷಣ ಹಿಡಿಯುತ್ತೆ: month 6. Loop ಅದೇ point ಅನ್ನು numbers ನಲ್ಲಿ ಹುಡುಕುತ್ತೆ, ಹಾಗಾಗಿ chart ಮತ್ತು printed report ಒಂದೇ ಮಾತು ಹೇಳುತ್ತವೆ.\n\n`plt.axvline(x)` ಇದರ ಜೋಡಿ: vertical line, ಉದಾ. process ಬದಲಾದ ದಿನ ಗುರುತಿಸಲು.",
            "callout": {"title": "Chart ಅನ್ನು ಎಂದೂ ಅಚ್ಚುಕಟ್ಟು ಮಾಡಬೇಡಿ", "md": "ಒಂದು point limit ಗಿಂತ ಕೆಳಗಿದ್ದರೆ, ಅದು chart ಮೇಲೆ ಉಳಿಯುತ್ತೆ. Chart ಅಚ್ಚುಕಟ್ಟಾಗಿ ಕಾಣಲು ಅದನ್ನು delete ಮಾಡುವುದು, ಬದಲಿಸುವುದು ಅಥವಾ ಬಿಡುವುದು data falsification. QC record ನ chart ಪ್ರತಿ measured result ತೋರಿಸಬೇಕು."},
        },
        {
            "heading": "Table ನ columns plot ಮಾಡುವುದು",
            "md": "ನಿಜವಾದ results files ನಲ್ಲಿ ಬರುತ್ತವೆ. `plt.plot()` ನಲ್ಲಿ pandas column ಥೇಟ್ list ತರಹ ಕೆಲಸ ಮಾಡುತ್ತೆ.\n\n" + E.C_PANDAS + "\n" + E.O_PANDAS + "\n" + E.img("s5", "Table ನ month column ಎದುರು assay column ನ line plot") + "\n\n`stab[\"month\"]` x ಮತ್ತು `stab[\"assay\"]` y. ಕೆಳಗಿನ axis ನೋಡಿ: months 3 ಇಂದ 6 ಕ್ಕೆ 0 ಇಂದ 1 ರ ಎರಡರಷ್ಟು ಜಾಗ, ಯಾಕೆಂದರೆ Matplotlib ಪ್ರತಿ point ಅನ್ನು ಅದರ ನಿಜವಾದ x value ನಲ್ಲಿ ಇಡುತ್ತೆ. ಅದಕ್ಕೇ x ಯಾವಾಗಲೂ ಕೊಡಲಾಗುತ್ತೆ. ಕೇವಲ `plt.plot(stab[\"assay\"])` ಇಂದ Matplotlib points ಗೆ 0, 1, 2, 3, 4 number ಕೊಟ್ಟು month 6 ಅನ್ನು month 4 ತರಹ ಬರೆಯುತ್ತಿತ್ತು.",
            "callout": {"title": "x ಯಾವಾಗಲೂ ಕೊಡಿ", "md": "ಒಂಟಿ `plt.plot(y)` x ಗೆ 0, 1, 2 ... ಬಳಸುತ್ತೆ. Measurements ಸಮ ಅಂತರದಲ್ಲಿದ್ದು 0 ಇಂದ ಶುರುವಾದಾಗ ಮಾತ್ರ ಅದು ಸರಿ. ನಿಜವಾದ times ಕೊಡಿ: `plt.plot(times, values)`."},
        },
    ],
    "walkthrough": {
        "intro": "Vaccine fridge 2 ಮತ್ತು 8 °C ನಡುವೆ ಇರಬೇಕು. ಈ program ಒಂದು ದಿನದ readings ಅನ್ನು ಎರಡೂ limits ಜೊತೆ plot ಮಾಡುತ್ತೆ, ಮತ್ತು ಅವುಗಳ ಹೊರಗಿನ ಪ್ರತಿ reading ಪಟ್ಟಿ ಮಾಡುತ್ತೆ.",
        "plot": {"alt": "24 ಗಂಟೆಗಳ fridge temperature, 2 ಮತ್ತು 8 °C ನಲ್ಲಿ ಕೆಂಪು dashed lines; hour 12 ರ reading, 9.4, ಮೇಲಿನ line ಗಿಂತ ಮೇಲಿದೆ"},
        "keyTerms": [
            {"meaning": "Matplotlib ನ plotting commands, plt ಅನ್ನುವ ಚಿಕ್ಕ ಹೆಸರಿನಲ್ಲಿ."},
            {"meaning": "ಪ್ರತಿ (x, y) ಜೋಡಿಗೆ ಒಂದು point, ಕ್ರಮವಾಗಿ lines ಇಂದ ಜೋಡಿಸಿದ್ದು."},
            {"meaning": "Points ಮೇಲೆ circles, line ನ ಬಣ್ಣ, dashed line."},
            {"meaning": "y = 8 ರಲ್ಲಿ chart ಅಡ್ಡಲಾಗಿ horizontal line: ಒಂದು limit."},
            {"meaning": "Axes ಮತ್ತು chart ನ ಹೆಸರುಗಳು."},
            {"meaning": "Chart ಮುಗಿಯಿತು: ತೋರಿಸು."},
        ],
    },
    "errors": {
        "intro": "ನಿಮ್ಮ ಮೊದಲ charts ನಲ್ಲಿ ಸಿಗುವ ಎರಡು errors. ಎರಡೂ plt.plot() ಒಳಗಿಂದ ಬರುವ ValueErrors.",
        "examples": [
            {"title": "x ಮತ್ತು y ನ length ಬೇರೆ", "md": "ಐದು months ಗೆ ಕೇವಲ ನಾಲ್ಕು assay values. ಪ್ರತಿ x ಗೆ ಅದರ y ಬೇಕು. Shapes (5,) ಮತ್ತು (4,) ಎರಡು lengths; `len(months)` ಮತ್ತು `len(assay)` ಇಂದ check ಮಾಡಿ, ಕಾಣೆಯಾದ result ಹುಡುಕಿ."},
            {"title": "Matplotlib ಗೆ ಗೊತ್ತಿಲ್ಲದ colour name", "md": "Spelling ತಪ್ಪು: `\"green\"`. Colour names, marker codes ಮತ್ತು line styles ನಿಗದಿತ ಪದಗಳು. ತಪ್ಪು marker ಕೂಡ ಇದೇ ತರಹದ error ಕೊಡುತ್ತೆ: `marker=\"circle\"` ಇಂದ `Unrecognized marker style 'circle'`; circle `\"o\"`."},
        ],
    },
    "mistakes": [
        {"mistake": "ಕೇವಲ y plot ಮಾಡುವುದು: `plt.plot(assay)`", "see": "Error ಇಲ್ಲ, ಆದರೆ x axis ನಿಜವಾದ months 0, 3, 6, 9, 12 ಬದಲು 0, 1, 2, 3, 4", "fix": "ಯಾವಾಗಲೂ x values ಮೊದಲು ಕೊಡಿ: `plt.plot(months, assay)`."},
        {"mistake": "Import ಮರೆಯುವುದು", "see": "`NameError: name 'plt' is not defined`", "fix": "ಪ್ರತಿ chart program ಅನ್ನು `import matplotlib.pyplot as plt` ಇಂದ ಶುರು ಮಾಡಿ."},
        {"mistake": "Lines ಗೆ `label=` ಕೊಟ್ಟು `plt.legend()` ಇಲ್ಲದಿರುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಎರಡು ಬಣ್ಣದ lines ಮತ್ತು ಗುರುತಿಸಲು ದಾರಿಯಿಲ್ಲ", "fix": "`plt.plot()` lines ನಂತರ ಮತ್ತು `plt.show()` ಗಿಂತ ಮೊದಲು ಒಮ್ಮೆ `plt.legend()` ಕರೆಯಿರಿ."},
        {"mistake": "Chart ಅಚ್ಚುಕಟ್ಟಾಗಿ ಕಾಣಲು limit ಹೊರಗಿನ reading ಬಿಡುವುದು", "see": "Excursion ಮರೆಮಾಡುವ ಅಚ್ಚುಕಟ್ಟು chart. QC record ನಲ್ಲಿ ಇದು data falsification", "fix": "ಪ್ರತಿ measured value plot ಮಾಡಿ, `plt.axhline()` ಇಂದ limit ಬರೆಯಿರಿ, ಮತ್ತು ಹೊರಗೆ ಬಿದ್ದದ್ದನ್ನು report ಮಾಡಿ."},
    ],
    "tasks": [
        {"title": "Compression run ನಲ್ಲಿ hardness", "md": "`samples` (x) ಎದುರು `hardness` (y) ನ **line plot** ಬರೆಯಿರಿ. ನಂತರ samples ಸಂಖ್ಯೆ ಮತ್ತು ಕೊನೆಯ hardness print ಮಾಡಿ. Chart ಬರಬೇಕು, ಮತ್ತು output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["ಮೊದಲು x, ನಂತರ y: plt.plot(samples, hardness), ನಂತರ plt.show().", "len(samples) ಎಣಿಕೆ ಕೊಡುತ್ತೆ; hardness[-1] ಕೊನೆಯ value."],
         "solutionNote": "Run ಉದ್ದಕ್ಕೂ hardness 7.4 ಇಂದ 6.3 kN ಗೆ ನಿಧಾನವಾಗಿ ಇಳಿಯುತ್ತೆ. ಅಂತಹ steady trend table ನಲ್ಲಿ ಸುಲಭವಾಗಿ ತಪ್ಪಿಹೋಗುತ್ತೆ, chart ಮೇಲೆ ಸ್ಪಷ್ಟ: ಮುಂದಿನ run ಗೆ ಮೊದಲು press check ಮಾಡಬೇಕಾದ್ದು."},
        {"title": "Markers ಜೊತೆ drying curve", "md": "`minutes` ಎದುರು `moisture` ಅನ್ನು **circle markers** ಮತ್ತು **dashed line** ಜೊತೆ plot ಮಾಡಿ, axes ಗೆ `Minutes` ಮತ್ತು `Moisture (%)` label ಕೊಡಿ. ನಂತರ final moisture print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.plot(minutes, moisture, marker=\"o\", linestyle=\"--\")", "plt.xlabel(\"Minutes\") ಮತ್ತು plt.ylabel(\"Moisture (%)\"), ನಂತರ plt.show(). moisture[-1] final value."]},
        {"title": "ಎರಡು drying temperatures", "md": "**ಎರಡೂ** drying curves ಅನ್ನು ಒಂದು chart ಮೇಲೆ plot ಮಾಡಿ. ಅವಕ್ಕೆ `50 °C` ಮತ್ತು `60 °C` labels ಕೊಟ್ಟು **legend** ಸೇರಿಸಿ. ನಂತರ ಎರಡು final moisture values print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.show() ಗಿಂತ ಮೊದಲು ಎರಡು plt.plot() calls, ಪ್ರತಿಯೊಂದಕ್ಕೂ ತನ್ನದೇ label=\"...\".", "plt.legend() key ಬರೆಯುತ್ತೆ. dry_50[-1] ಮತ್ತು dry_60[-1] final values."],
         "solutionNote": "60 °C ನಲ್ಲಿ granules ಸುಮಾರು 30 minutes ನಲ್ಲಿ 2% moisture ತಲುಪುತ್ತವೆ; 50 °C ನಲ್ಲಿ ಸುಮಾರು 40. ವೇಗದ drying ಒಪ್ಪಬಹುದೇ ಎಂಬುದು drug 60 °C ನಲ್ಲಿ stable ಆಗಿದೆಯೇ ಎಂಬುದರ ಮೇಲೆ ನಿಂತಿದೆ."},
        {"title": "Excursion ಹಿಡಿಯಿರಿ", "md": "`hours` ಎದುರು `temp` ಅನ್ನು circle markers ಮತ್ತು `plt.axhline()` ಇಂದ ಬರೆದ **8 ರಲ್ಲಿ limit line** ಜೊತೆ plot ಮಾಡಿ. ನಂತರ loop ಇಂದ **8 ಕ್ಕಿಂತ ಮೇಲಿನ readings ಎಣಿಸಿ**. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.axhline(8, color=\"red\", linestyle=\"--\") limit ಬರೆಯುತ್ತೆ.", "count = 0 ಇಂದ ಶುರು ಮಾಡಿ; temp ನ ಪ್ರತಿ t ಗೆ, t > 8 ಆದರೆ 1 ಸೇರಿಸಿ. ನಂತರ print(\"Readings above 8:\", count)."],
         "solutionNote": "ಸತತ ಎರಡು readings 8 °C ಗಿಂತ ಮೇಲೆ: shipment ಕನಿಷ್ಠ ನಾಲ್ಕು ಗಂಟೆ ಬಿಸಿಯಾಗಿತ್ತು. ಇದನ್ನು record ಆದಂತೆಯೇ QA ಗೆ report ಮಾಡಲಾಗುತ್ತೆ; vaccine ಇನ್ನೂ ಬಳಸಬಹುದೇ ಎಂಬುದು ಅದರ stability data ಇಂದ ನಿರ್ಧಾರವಾಗುತ್ತೆ, log edit ಮಾಡಿ ಎಂದೂ ಅಲ್ಲ."},
    ],
    "quiz": [
        {"q": "`plt.plot(months, assay)` ನಲ್ಲಿ `months` ಏನು ಕೊಡುತ್ತೆ?", "why": "ಮೊದಲ list x ಮತ್ತು ಎರಡನೆಯದು y. ಪ್ರತಿ ಜೋಡಿ ಒಂದು point ಆಗುತ್ತೆ."},
        {"q": "`plt.plot([0, 3, 6], [100.1, 99.6])` ಏನು ಮಾಡುತ್ತೆ?", "why": "ಮೂರು x values ಗೆ ಎರಡು y values. ಪ್ರತಿ x ಗೆ ಅದರ y ಬೇಕು."},
        {"q": "ಯಾವುದು points ಮೇಲೆ circles ಮತ್ತು dashed line ಬರೆಯುತ್ತೆ?", "why": "marker point ನ symbol ನಿರ್ಧರಿಸುತ್ತೆ (\"o\" circle) ಮತ್ತು linestyle line (\"--\" dashed)."},
        {"q": "ಎರಡು lines ಗೆ `label=` ಇದೆ, ಆದರೆ chart ಮೇಲೆ key ಇಲ್ಲ. ಏನು ಕಾಣೆಯಾಗಿದೆ?", "why": "label= line ಗೆ ಹೆಸರು ಮಾತ್ರ ಕೊಡುತ್ತೆ; plt.legend() ಹೆಸರುಗಳನ್ನು ತೋರಿಸುವ key ಬರೆಯುತ್ತೆ."},
        {"q": "`plt.axhline(95)` ಏನು ಬರೆಯುತ್ತೆ?", "why": "axhline ಒಂದು y value ನಲ್ಲಿ horizontal line, limits ಗಾಗಿ. axvline vertical."},
        {"q": "Fridge ನ 9.4 °C reading 8 °C limit ಗಿಂತ ಮೇಲಿದೆ. QC record ನ chart ಏನು ತೋರಿಸಬೇಕು?", "why": "Record chart ಪ್ರತಿ measured value ತೋರಿಸಬೇಕು. Excursion ಮರೆಮಾಡುವುದು ಅಥವಾ ಬದಲಿಸುವುದು data falsification."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 5.1 · Line plots",
        "children": [
            {"label": "plt.plot(x, y)", "children": [{"label": "import matplotlib.pyplot as plt"}, {"label": "x ಮತ್ತು y ಒಂದೇ length"}, {"label": "plt.show()"}]},
            {"label": "Style", "children": [{"label": "marker=\"o\""}, {"label": "color=\"green\""}, {"label": "linestyle=\"--\""}]},
            {"label": "Labels", "children": [{"label": "xlabel / ylabel"}, {"label": "title"}, {"label": "Axes ಮೇಲೆ units"}]},
            {"label": "ಹಲವು lines", "children": [{"label": "ಪ್ರತಿಯೊಂದಕ್ಕೆ plot()"}, {"label": "label=\"...\""}, {"label": "plt.legend()"}]},
            {"label": "Limits", "children": [{"label": "plt.axhline(y)"}, {"label": "plt.axvline(x)"}, {"label": "ಯಾವ point ಅನ್ನೂ ಮರೆಮಾಡಬೇಡಿ"}]},
        ],
    },
    "summary": [
        "`import matplotlib.pyplot as plt`, ನಂತರ `plt.plot(x, y)` line plot ಬರೆಯುತ್ತೆ: ಪ್ರತಿ (x, y) ಜೋಡಿಗೆ ಒಂದು point, ಕ್ರಮವಾಗಿ ಜೋಡಿಸಿದ್ದು; `plt.show()` ಅದನ್ನು ತೋರಿಸುತ್ತೆ.",
        "x ಮತ್ತು y ಒಂದೇ length ಇರಬೇಕು; ಯಾವಾಗಲೂ ನಿಜವಾದ x values ಕೊಡಿ, ಇಲ್ಲದಿದ್ದರೆ Matplotlib points ಗೆ 0, 1, 2 ... number ಕೊಡುತ್ತೆ.",
        "`marker=\"o\"`, `color=\"green\"` ಮತ್ತು `linestyle=\"--\"` look ಬದಲಿಸುತ್ತವೆ; `plt.xlabel()`, `plt.ylabel()` ಮತ್ತು `plt.title()` axes ಮತ್ತು chart ಗೆ ಹೆಸರು ಕೊಡುತ್ತವೆ.",
        "ಹಲವು `plt.plot()` calls ಒಂದು chart ಮೇಲೆ ಹಲವು lines ಬರೆಯುತ್ತವೆ; `label=` ಮತ್ತು `plt.legend()` ಯಾವುದು ಯಾವುದು ಎಂದು ಹೇಳುತ್ತವೆ.",
        "`plt.axhline(y)` limit line ಬರೆಯುತ್ತೆ. QC chart ಪ್ರತಿ measured value ತೋರಿಸುತ್ತೆ, limit ಹೊರಗಿನವನ್ನೂ.",
    ],
}

NARR = {
    "hi": [
        "यह program vaccine fridge के temperature log का एक दिन, उसकी limits के साथ, chart पर बनाता है।",
        "Matplotlib का plotting module छोटे नाम p l t से import होता है। Pandas file पढ़ता है।",
        "बारह readings, हर दो घंटे पर एक। Lines उन्नीस से बाईस उन्हें save करके log में पढ़ती हैं।",
        "plot hour को x और temperature को y लेता है, और हर reading पर एक circle लगाता है।",
        "Chart के आर-पार दो लाल dashed lines: ऊपरी limit, आठ degree, और निचली limit, दो।",
        "Units के साथ axis labels, और एक title।",
        "show chart पूरा करता है। उसे देखिए: एक point, hour बारह पर, लाल line से ऊपर है। शायद दरवाज़ा खुला रह गया था।",
        "एक mask, जैसा lesson 4.5 में, आठ से ऊपर की rows रखता है। Chart ने problem दिखाई; table सटीक record देती है।",
        "बारह readings।",
        "उनमें से एक आठ degree से ऊपर।",
        "Hour बारह, नौ point चार degree। यह excursion report में बिल्कुल वैसे ही जाता है जैसा measure हुआ।",
    ],
    "kn": [
        "ಈ program vaccine fridge ನ temperature log ನ ಒಂದು ದಿನವನ್ನು, ಅದರ limits ಜೊತೆ, chart ಮೇಲೆ ಬರೆಯುತ್ತೆ.",
        "Matplotlib ನ plotting module ಅನ್ನು p l t ಅನ್ನುವ ಚಿಕ್ಕ ಹೆಸರಿನಲ್ಲಿ import ಮಾಡಲಾಗುತ್ತೆ. Pandas file ಓದುತ್ತೆ.",
        "ಹನ್ನೆರಡು readings, ಪ್ರತಿ ಎರಡು ಗಂಟೆಗೆ ಒಂದು. ಹತ್ತೊಂಬತ್ತರಿಂದ ಇಪ್ಪತ್ತೆರಡರವರೆಗಿನ lines ಅವನ್ನು save ಮಾಡಿ log ಗೆ ಓದುತ್ತವೆ.",
        "plot hour ಅನ್ನು x ಆಗಿ ಮತ್ತು temperature ಅನ್ನು y ಆಗಿ ತೆಗೆದುಕೊಂಡು, ಪ್ರತಿ reading ಮೇಲೆ circle ಇಡುತ್ತೆ.",
        "Chart ಅಡ್ಡಲಾಗಿ ಎರಡು ಕೆಂಪು dashed lines: ಮೇಲಿನ limit, ಎಂಟು degree, ಮತ್ತು ಕೆಳಗಿನ limit, ಎರಡು.",
        "Units ಜೊತೆ axis labels, ಮತ್ತು ಒಂದು title.",
        "show chart ಮುಗಿಸುತ್ತೆ. ಅದನ್ನು ನೋಡಿ: ಒಂದು point, hour ಹನ್ನೆರಡರಲ್ಲಿ, ಕೆಂಪು line ಗಿಂತ ಮೇಲಿದೆ. ಬಹುಶಃ ಬಾಗಿಲು ತೆರೆದೇ ಇತ್ತು.",
        "ಒಂದು mask, lesson 4.5 ರ ಹಾಗೆ, ಎಂಟಕ್ಕಿಂತ ಮೇಲಿನ rows ಇಟ್ಟುಕೊಳ್ಳುತ್ತೆ. Chart problem ತೋರಿಸಿತು; table ನಿಖರ record ಕೊಡುತ್ತೆ.",
        "ಹನ್ನೆರಡು readings.",
        "ಅವುಗಳಲ್ಲಿ ಒಂದು ಎಂಟು degree ಗಿಂತ ಮೇಲೆ.",
        "Hour ಹನ್ನೆರಡು, ಒಂಬತ್ತು point ನಾಲ್ಕು degree. ಈ excursion measure ಆದಂತೆಯೇ report ಗೆ ಹೋಗುತ್ತೆ.",
    ],
}

ANIM = {
    "hi": [
        "बराबर length की दो lists: stability study के months, और हर एक पर measure हुआ assay।",
        "पहला step। plot पहले x को पहले y से जोड़ता है, दूसरे को दूसरे से, और आगे।",
        "दूसरा step। हर जोड़ी एक point बनती है: x value तक आगे, y value तक ऊपर।",
        "तीसरा step। Points lists के क्रम में सीधी lines से जुड़ते हैं।",
        "Line धीरे-धीरे नीचे जाती है। एक साल में लगभग दो percent कम: वह trend जो numbers की line में नहीं दिखता था।",
    ],
    "kn": [
        "ಒಂದೇ length ನ ಎರಡು lists: stability study ಯ months, ಮತ್ತು ಪ್ರತಿಯೊಂದರಲ್ಲಿ measure ಆದ assay.",
        "ಮೊದಲ step. plot ಮೊದಲ x ಅನ್ನು ಮೊದಲ y ಜೊತೆ, ಎರಡನೆಯದನ್ನು ಎರಡನೆಯದರ ಜೊತೆ, ಹೀಗೆ ಜೋಡಿಸುತ್ತೆ.",
        "ಎರಡನೇ step. ಪ್ರತಿ ಜೋಡಿ ಒಂದು point ಆಗುತ್ತೆ: x value ವರೆಗೆ ಅಡ್ಡ, y value ವರೆಗೆ ಮೇಲೆ.",
        "ಮೂರನೇ step. Points lists ನ ಕ್ರಮದಲ್ಲಿ ನೇರ lines ಇಂದ ಜೋಡಿಸಲ್ಪಡುತ್ತವೆ.",
        "Line ನಿಧಾನವಾಗಿ ಕೆಳಗೆ ಇಳಿಯುತ್ತೆ. ಒಂದು ವರ್ಷದಲ್ಲಿ ಸುಮಾರು ಎರಡು percent ಕಡಿಮೆ: numbers ಸಾಲಿನಲ್ಲಿ ಕಾಣದಿದ್ದ trend.",
    ],
}

if __name__ == "__main__":
    build("5-1", "anim-lineplot", T, NARR, ANIM)
