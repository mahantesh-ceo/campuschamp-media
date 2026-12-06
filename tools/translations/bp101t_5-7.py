"""Lesson 5.7 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en57", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_5-7_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "Chart सच्चा होकर भी गुमराह कर सकता है",
        "md": "इस unit का हर chart असली जैसे numbers से बना था। पर chart एक तर्क भी है: axis की range, points से खींची गई line, चुनी गई तुलना, सब reader को किसी नतीजे की ओर धकेलते हैं।\n\n5.1 में assay की line तब तक तेज़ गिरती दिखी जब तक आपने y axis नहीं पढ़ा। Pharmacists ऐसे charts रोज़ देखते हैं: stability reports में, clinical papers में, और medical representatives के लाए brochures में।\n\nयह lesson plot को scientist की तरह पढ़ने के बारे में है। आप axes को उस limit से जाँचेंगे जो मायने रखती है, **trend line** fit करके पूछेंगे कि उस पर कितना भरोसा करें, बिना कारण माने **correlation** परखेंगे, अंतर की तुलना फैलाव से करेंगे, और \"50% कमी\" को उन मरीज़ों की संख्या में बदलेंगे जिन्हें सच में फ़ायदा होता है।",
    },
    "learn": [
        "**Truncated axis** chart के संदेश को कैसे बदलता है, और बदलाव को उसकी limit से कैसे परखें",
        "**np.polyfit()** से **trend line** कैसे fit करें, और data से आगे **extrapolation** में सावधानी क्यों चाहिए",
        "**np.corrcoef()** से **correlation coefficient** कैसे निकालें, और correlation कारण साबित क्यों नहीं करता",
        "अंतर की तुलना फैलाव से कैसे करें, और relative risk reduction को **absolute** reduction और **number needed to treat** में कैसे बदलें",
    ],
    "explanation": [
        {
            "heading": "पहले axes पढ़िए",
            "md": "Matplotlib y axis को data के हिसाब से fit करता है। Detail देखने में यह मददगार है, पर छोटा बदलाव पूरा chart भर सकता है। वही data `plt.subplots()` (5.4) से दो बार बनाइए:\n\n" + E.C_AXES + "\n" + E.O_AXES + "\n" + E.img("s1", "वही पाँच points दो बार: बाईं ओर y axis 98 से 100 तक है और line तेज़ गिरती है; दाईं ओर 90 से 102 तक, 95 पर लाल limit के साथ, और line लगभग सपाट है") + "\n\n- बाईं ओर axis सिर्फ़ लगभग 98 से 100 तक है: एक **truncated axis**। 2% की गिरावट पूरी ऊँचाई भर देती है और डरावनी दिखती है।\n- दाईं ओर `ax2.set_ylim(90, 102)` range चौड़ी करता है, और `ax2.axhline(95, ...)` specification limit बनाता है। अब reviewer का असली सवाल दिखता है: एक साल बाद batch अपनी limit से 3.1% ऊपर है।\n- `assay[-1]` आख़िरी value है, यहाँ महीना 12।\n\nकोई भी chart गलत नहीं है। बायाँ trend साफ़ दिखाता है; दायाँ दिखाता है कि वह मायने रखता है या नहीं। कोई भी shape पढ़ने से पहले दोनों axes के numbers पढ़िए, और पूछिए: **किससे तुलना में?**",
            "callout": {"title": "Bars zero से शुरू होती हैं", "md": "**Line** chart के लिए छोटी y range ठीक है, जब तक reader numbers देख सके। **Bar** chart में bar की लंबाई ही value है, इसलिए उसका axis 0 से शुरू होना चाहिए: 97 से बनी 98 की bar, 97.5 की bar से दोगुनी ऊँची दिखती है।"},
        },
        {
            "heading": "Trend line, और उस पर कितना भरोसा करें",
            "md": "Stability study पूछती है कि product कितने समय तक अपनी limits में रहता है। Points से सबसे अच्छी सीधी line fit कीजिए और देखिए वह limit से कहाँ मिलती है।\n\n" + E.C_TREND + "\n" + E.O_TREND + "\n" + E.img("s2", "पाँच मापे गए points और महीना 36 तक चलती dashed trend line, जो लगभग महीना 31 पर लाल 95% limit को काटती है") + "\n\n- `np.polyfit(months, assay, 1)` सीधी line (degree 1) fit करता है और दो numbers देता है: **slope**, यानी हर महीने का बदलाव, और **start**, यानी महीना 0 पर value।\n- `slope * future + start` महीना 0 और 36 पर line की value निकालता है; NumPy दोनों का गणित एक साथ करता है।\n- Line 95 से कहाँ मिलती है: `(95 - start) / slope`, महीना 31.1।\n\nData महीना 12 पर रुकता है; line महीना 36 तक जाती है। Data से आगे line खींचना **extrapolation** है। यह मानता है कि कुछ नहीं बदलेगा: वही rate, वही storage, कोई अचानक टूटन नहीं। Data से जितना दूर, उतना कम भरोसा। इसीलिए stability studies test करती रहती हैं, और shelf life मुख्य रूप से असली data पर टिकी होती है।",
            "callout": {"title": "Stability data से shelf life", "md": "दवा की **shelf life** वह समय है जब तक वह label के अनुसार रखने पर हर specification में रहती है। **ICH Q1E** जैसी guidelines तय करती हैं कि इसे stability data से कैसे निकालें, line की जगह confidence limits से, और data से कितना आगे जा सकते हैं। `np.polyfit()` की सीधी line पहला कदम है, पूरा तरीका नहीं।"},
        },
        {
            "heading": "Correlation कारण नहीं है",
            "md": "Scatter plot (5.2) दिखाता है कि दो चीज़ें साथ-साथ बढ़ती हैं या नहीं। **Correlation coefficient**, **r**, इसे एक संख्या देता है: +1 एकदम बढ़ती line, −1 एकदम घटती line, और 0 मतलब कोई सीधी-line संबंध नहीं।\n\n" + E.C_CORR + "\n" + E.O_CORR + "\n" + E.img("s3", "आठ districts बिंदुओं के रूप में, नीचे बाएँ से ऊपर दाएँ बढ़ते हुए: जहाँ dengue cases ज़्यादा वहाँ paracetamol ज़्यादा बिका") + "\n\n- `np.corrcoef(x, y)` correlations की 2 × 2 table देता है; `[0, 1]` x और y के बीच वाली चुनता है।\n- 0.97 का r बहुत मज़बूत correlation है।\n\nक्या paracetamol dengue का कारण है? बिल्कुल नहीं। तीर उल्टा चलता है: dengue बुखार लाता है, और बुखार लोगों को paracetamol खरीदने भेजता है। मज़बूत r सिर्फ़ इतना कहता है कि दो चीज़ें साथ चलती हैं। यह नहीं बता सकता कि कौन किसका कारण है, या कोई तीसरी चीज़ दोनों को चला रही है।",
            "callout": {"title": "Confounder ढूँढिए", "md": "मान लीजिए नींद की गोली लेने वाले मरीज़ ज़्यादा गिरते हैं। गोली इसका कारण हो सकती है, पर नींद की गोलियाँ बुज़ुर्ग मरीज़ों को भी ज़्यादा दी जाती हैं, जो वैसे भी ज़्यादा गिरते हैं। उम्र एक **confounder** है: दोनों से जुड़ा तीसरा factor। इसीलिए नए treatments **randomised** trials में test होते हैं, जहाँ doctor की पसंद नहीं, संयोग तय करता है कि drug किसे मिले।"},
        },
        {
            "heading": "क्या अंतर फैलाव से बड़ा है?",
            "md": "दो means कभी बिल्कुल बराबर नहीं होते। यह कहने से पहले कि एक drug बेहतर काम करती है, अंतर की तुलना इससे कीजिए कि मरीज़ कितने अलग हैं।\n\n" + E.C_SPREAD + "\n" + E.O_SPREAD + "\n" + E.img("s4", "दो bars, 4.0 और 4.5, इतनी लंबी error bars के साथ कि उनकी ranges लगभग पूरी तरह overlap करती हैं") + "\n\n- `plt.bar(..., yerr=sds, capsize=8)` bars पर error bars जोड़ता है, जैसे 5.6 में `plt.errorbar()` ने points पर किया।\n- Means में अंतर 0.5 है, पर हर group के अंदर मरीज़ 1 से 1.4 points (SD) अलग हैं। Error bars लगभग पूरी तरह overlap करती हैं।\n\nछह-छह मरीज़ों और इतने फैलाव के साथ, data दोनों drugs को अलग नहीं कर सकता। \"Drug B दर्द में ज़्यादा कमी देती है\" ऐसा दावा होगा जिसे chart support नहीं करता। सही फ़ैसले के लिए ज़्यादा मरीज़ और statistical test चाहिए, जो आप biostatistics में पढ़ेंगे।",
            "callout": {"title": "n जाँचिए", "md": "हमेशा **n** देखिए, हर mean के पीछे मरीज़ों या samples की संख्या। 6 मरीज़ों का mean एक मरीज़ बदलने से बहुत हिल सकता है; 600 का mean मुश्किल से हिलता है। बिना n, या बिना error bars का chart छिपा देता है कि कोई कितना पक्का हो सकता है।"},
        },
        {
            "heading": "Relative और absolute: \"50% कम\" का मतलब",
            "md": "Trial results अक्सर **relative** बदलाव के रूप में दिए जाते हैं: \"heart attacks 50% घटाती है\"। यह बड़ा लगता है। असली rates देखिए।\n\n" + E.C_RISK + "\n" + E.O_RISK + "\n" + E.img("s5", "0 से 2.5 तक के axis पर दो bars: placebo 2.0% और drug 1.0%") + "\n\n- `plt.ylim(0, 2.5)` axis 0 से शुरू करता है, ताकि bars की लंबाई ईमानदार रहे; `plt.bar_label(bars, fmt=\"%.1f %%\")` हर value उसकी bar पर लिखता है (5.5)। `fmt` में `%.1f` मतलब एक decimal और `%%` एक % चिह्न print करता है।\n- **Relative risk reduction**: (2.0 − 1.0) / 2.0 = 50%।\n- **Absolute risk reduction**: 2.0 − 1.0 = 1.0 percentage point, 100 में 1 मरीज़।\n- **Number needed to treat (NNT)**: 100 / 1.0 = एक heart attack रोकने के लिए 100 मरीज़ों का एक साल treatment।\n\nतीनों सच हैं। 50% असली है, पर इसका मतलब है 100 में 1 मरीज़ को फ़ायदा, जबकि सभी 100 drug लेते हैं, उसका पैसा देते हैं, और उसके side effects का खतरा उठाते हैं। फ़ैसला करने वाले मरीज़ को absolute numbers चाहिए।",
            "callout": {"title": "Drug promotion में charts", "md": "जो brochure सिर्फ़ relative reduction दिखाए, या 0.9 से शुरू होने वाले axis पर bars, वह छोटे फ़ायदे को बड़ा बना सकता है। भारत का **Uniform Code for Pharmaceutical Marketing Practices (UCPMP 2024)** माँगता है कि drug promotion के दावे सटीक, संतुलित और evidence पर आधारित हों। Pharmacist के रूप में axis पढ़िए, absolute numbers और n माँगिए, और मरीज़ों को दोनों दीजिए।"},
        },
    ],
    "walkthrough": {
        "intro": "एक program में stability review: तीन batches, हर एक की trend line data से आगे तक, limit और आख़िरी test mark किए हुए, और वह batch जो limit तक सबसे पहले पहुँचता है।",
        "plot": {"alt": "गिरते points वाले तीन batches, महीना 36 तक चलती dashed trend lines के साथ; 95 पर लाल limit और महीना 24 पर dotted line; नारंगी batch B2 महीना 24 के ठीक बाद limit को सबसे पहले काटता है"},
        "keyTerms": [
            {"meaning": "सबसे अच्छी सीधी line fit करता है; उसका slope और x = 0 पर value देता है।"},
            {"meaning": "Array future के x values पर line की values।"},
            {"meaning": "वह x value जहाँ line limit से मिलती है।"},
            {"meaning": "Dotted खड़ी line, यहाँ असली data का अंत दिखाती है।"},
            {"meaning": "किसी भी असली जवाब से बड़ी शुरुआती value, ताकि पहली तुलना उसे बदल दे।"},
            {"meaning": "Shelf life उस batch से तय होती है जो limit तक सबसे पहले पहुँचता है, औसत से नहीं।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors fit करने और मापने वाले NumPy functions से आती हैं।",
        "examples": [
            {"title": "अलग-अलग लंबाई के x और y", "md": "`np.polyfit()` को हर x value के लिए एक y value चाहिए। यहाँ `assay` में महीना 12 का result नहीं है। `len(months)` और `len(assay)` से जाँचिए; छूटा result report करने वाली कमी है, गढ़ने वाली संख्या नहीं।"},
            {"title": "पूरी correlation table को round करना", "md": "`np.corrcoef()` एक संख्या नहीं, 2 × 2 array देता है, और Python का `round()` array round नहीं कर सकता। पहले एक value चुनिए: `r = np.corrcoef(x, y)[0, 1]`।"},
        ],
    },
    "mistakes": [
        {"mistake": "बदलाव को line की ढलान से आँकना", "see": "2% की गिरावट जो पतन जैसी दिखे, या असली समस्या जो सपाट दिखे", "fix": "Axis के numbers पढ़िए, और `plt.axhline()` से limit बनाइए ताकि बदलाव को उससे आँका जाए जो मायने रखता है।"},
        {"mistake": "Data से बहुत आगे trend line पर भरोसा करना", "see": "12 महीनों के tests से महीना 36 का पक्का अनुमान", "fix": "Data कहाँ खत्म होता है वह mark कीजिए (`plt.axvline()`), और उसके आगे की line को पुष्टि होने वाला अनुमान मानिए।"},
        {"mistake": "मज़बूत r को कारण का सबूत मानना", "see": "\"Paracetamol की बिक्री dengue का कारण है\"", "fix": "पूछिए तीर किस ओर चल सकता है, और कौन-सा तीसरा factor दोनों को चला सकता है।"},
        {"mistake": "सिर्फ़ relative risk reduction बताना", "see": "100 में 1 मरीज़ के फ़ायदे के लिए \"50% कम heart attacks\"", "fix": "असली rates से absolute reduction और NNT भी दीजिए।"},
    ],
    "tasks": [
        {"title": "Limits के सामने", "md": "y axis **3.5 से 6.5** तक रखिए और **plt.axhline()** से दोनों limits बनाइए। फिर सबसे ज़्यादा pH और यह print कीजिए कि हर value 4.0 से 6.0 के अंदर है या नहीं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.ylim(3.5, 6.5), फिर plt.axhline(4.0, color=\"red\") और plt.axhline(6.0, color=\"red\"), फिर plt.show()।", "max(ph) सबसे ज़्यादा देता है। Limits के अंदर: min(ph) >= 4.0 and max(ph) <= 6.0"],
         "solutionNote": "Automatic axis पर pH तेज़ी से चढ़ता दिखता है। Limits के सामने यह एक साल में 0.5 बढ़ा है और 6.0 से पहले 0.7 बाकी है: अंदर है, और आगे के tests में नज़र रखने लायक।"},
        {"title": "Impurity किधर जा रही है?", "md": "**np.polyfit()** से सीधी line fit कीजिए, उसे महीना 24 तक खींचिए, और महीना 24 पर अनुमानित impurity और यह print कीजिए कि वह 0.5% limit से ऊपर है या नहीं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["slope, start = np.polyfit(months, impurity, 1); future = np.array([0, 24]); plt.plot(future, slope * future + start, \"--\")", "at_24 = slope * 24 + start; print(\"Predicted at month 24:\", round(at_24, 2), \"%\")"],
         "solutionNote": "Line अनुमान लगाती है कि impurity महीना 24 से पहले अपनी limit पार कर लेगी, सिर्फ़ 12 महीनों के data से। यह चेतावनी है, result नहीं: महीना 18 और 24 के tests दिखाएँगे कि बढ़त सच में इसी rate से चलती है या नहीं।"},
        {"title": "एक मज़बूत correlation", "md": "Pharmacies के सामने ADR reports का **scatter plot** बनाइए, फिर **np.corrcoef()** से **r** निकालकर 2 decimals तक print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.scatter(pharmacies, adr_reports), axis labels और plt.show() के साथ।", "r = np.corrcoef(pharmacies, adr_reports)[0, 1], फिर print(\"r:\", round(r, 2))"],
         "solutionNote": "r 0.99 है, फिर भी pharmacies adverse reactions का कारण नहीं हैं। बड़े districts में ज़्यादा लोग हैं, इसलिए ज़्यादा pharmacies, दवा लेने वाले ज़्यादा मरीज़, और ज़्यादा reports। आबादी confounder है; इसकी जगह प्रति 1000 लोगों पर reports (5.5) की तुलना कीजिए।"},
        {"title": "Relative, absolute, NNT", "md": "**Relative risk reduction**, **absolute risk reduction** और **NNT** निकालकर print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["relative = (placebo - drug) / placebo * 100 और absolute = placebo - drug", "round(relative), round(absolute, 1) और round(100 / absolute) print कीजिए।"]},
    ],
    "quiz": [
        {"q": "Assay की line chart 100.1 से 98.1 तक गिरती है और पूरी ऊँचाई भर देती है। पहले क्या जाँचना चाहिए?", "why": "Matplotlib axis को data के हिसाब से fit करता है, इसलिए छोटा बदलाव chart भर सकता है। Axis के numbers दिखाते हैं कि यह असल में कितना बड़ा है।"},
        {"q": "`slope, start = np.polyfit(months, assay, 1)` क्या देता है?", "why": "Degree 1 मतलब सीधी line; polyfit पहले उसका slope, फिर x = 0 पर उसकी value देता है।"},
        {"q": "Tests 12 महीने cover करते हैं। Trend line अनुमान लगाती है कि limit महीना 40 पर पहुँचेगी। सही क्या है?", "why": "Data से आगे line मानती है कि कुछ नहीं बदलेगा। यह अनुमान है, और असली tests को इसकी पुष्टि करनी होगी।"},
        {"q": "Ice cream की बिक्री और heat stroke cases के बीच r = 0.95। आप क्या निष्कर्ष निकाल सकते हैं?", "why": "Correlation दिखाता है कि वे साथ चलते हैं, क्यों नहीं। गर्म मौसम दोनों से जुड़ा confounder है।"},
        {"q": "Placebo 4%, drug 2%। Number needed to treat क्या है?", "why": "Absolute reduction 2 percentage points है, इसलिए NNT = 100 / 2 = 50।"},
        {"q": "एक brochure 1.5% से शुरू होने वाले axis पर bars के साथ \"60% कम strokes\" दिखाता है। Pharmacist को क्या करना चाहिए?", "why": "Relative दावा और truncated axis छोटे फ़ायदे को बड़ा दिखा सकते हैं। Absolute numbers दिखाते हैं कि मरीज़ क्या उम्मीद कर सकता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 5.7 · Plots की व्याख्या",
        "children": [
            {"label": "Axes", "children": [{"label": "Numbers पढ़िए"}, {"label": "Limit से तुलना"}, {"label": "Bars 0 से"}]},
            {"label": "Trend", "children": [{"label": "np.polyfit(x, y, 1)"}, {"label": "Extrapolation"}, {"label": "सबसे खराब batch"}]},
            {"label": "Correlation", "children": [{"label": "np.corrcoef()[0, 1]"}, {"label": "कारण नहीं"}, {"label": "Confounders"}]},
            {"label": "फैलाव", "children": [{"label": "Error bars"}, {"label": "n जाँचिए"}, {"label": "अंतर बनाम SD"}]},
            {"label": "Risk", "children": [{"label": "Relative"}, {"label": "Absolute"}, {"label": "NNT"}]},
        ],
    },
    "summary": [
        "Shape से पहले axes के numbers पढ़िए: Matplotlib range को data के हिसाब से fit करता है। बदलाव को उसकी limit से आँकिए, और bar charts 0 से शुरू कीजिए।",
        "`np.polyfit(x, y, 1)` सीधी **trend line** fit करता है; data से आगे यह **extrapolation** है, एक अनुमान जिसकी पुष्टि आगे के tests करेंगे।",
        "`np.corrcoef(x, y)[0, 1]` **r** देता है; मज़बूत correlation न यह दिखाता है कि कौन किसका कारण है, न **confounder** को खारिज करता है।",
        "Means के अंतर की तुलना फैलाव और n से कीजिए; जब error bars बहुत overlap करें, data groups को अलग नहीं कर सकता।",
        "**Relative** risk reduction बड़ा लग सकता है: **absolute** reduction और **NNT** भी दीजिए, जैसा संतुलित promotion माँगता है।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "Chart ಸತ್ಯವಾಗಿದ್ದೂ ದಾರಿ ತಪ್ಪಿಸಬಹುದು",
        "md": "ಈ unit ನ ಪ್ರತಿ chart ನಿಜದಂತೆ ಕಾಣುವ numbers ಇಂದ ಬರೆಯಲಾಗಿತ್ತು. ಆದರೆ chart ಒಂದು ವಾದವೂ ಹೌದು: axis ನ range, points ಮೂಲಕ ಎಳೆದ line, ಆರಿಸಿದ ಹೋಲಿಕೆ, ಎಲ್ಲವೂ reader ಅನ್ನು ಒಂದು ತೀರ್ಮಾನದ ಕಡೆ ತಳ್ಳುತ್ತವೆ.\n\n5.1 ರಲ್ಲಿ assay line ನೀವು y axis ಓದುವವರೆಗೆ ತೀವ್ರವಾಗಿ ಇಳಿಯುವಂತೆ ಕಂಡಿತು. Pharmacists ಇಂತಹ charts ಅನ್ನು ಪ್ರತಿದಿನ ನೋಡುತ್ತಾರೆ: stability reports ನಲ್ಲಿ, clinical papers ನಲ್ಲಿ, ಮತ್ತು medical representatives ತರುವ brochures ನಲ್ಲಿ.\n\nಈ lesson plot ಅನ್ನು scientist ತರಹ ಓದುವುದರ ಬಗ್ಗೆ. ನೀವು axes ಅನ್ನು ಮುಖ್ಯವಾದ limit ಜೊತೆ ಪರೀಕ್ಷಿಸಿ, **trend line** fit ಮಾಡಿ ಅದನ್ನು ಎಷ್ಟು ನಂಬಬಹುದು ಎಂದು ಕೇಳಿ, ಕಾರಣ ಊಹಿಸದೆ **correlation** ಪರೀಕ್ಷಿಸಿ, ವ್ಯತ್ಯಾಸವನ್ನು ಹರಡುವಿಕೆ ಜೊತೆ ಹೋಲಿಸಿ, ಮತ್ತು \"50% ಕಡಿಮೆ\" ಅನ್ನು ನಿಜವಾಗಿ ಲಾಭ ಪಡೆಯುವ ರೋಗಿಗಳ ಸಂಖ್ಯೆಯಾಗಿ ಬದಲಿಸುತ್ತೀರಿ.",
    },
    "learn": [
        "**Truncated axis** chart ಹೇಳುವುದನ್ನು ಹೇಗೆ ಬದಲಿಸುತ್ತೆ, ಮತ್ತು ಬದಲಾವಣೆಯನ್ನು ಅದರ limit ಜೊತೆ ಹೇಗೆ ನಿರ್ಣಯಿಸುವುದು",
        "**np.polyfit()** ಇಂದ **trend line** fit ಮಾಡುವುದು ಹೇಗೆ, ಮತ್ತು data ಆಚೆಗಿನ **extrapolation** ಗೆ ಎಚ್ಚರ ಯಾಕೆ ಬೇಕು",
        "**np.corrcoef()** ಇಂದ **correlation coefficient** ಲೆಕ್ಕ ಹಾಕುವುದು ಹೇಗೆ, ಮತ್ತು correlation ಕಾರಣವನ್ನು ಯಾಕೆ ಸಾಬೀತು ಮಾಡುವುದಿಲ್ಲ",
        "ವ್ಯತ್ಯಾಸವನ್ನು ಹರಡುವಿಕೆ ಜೊತೆ ಹೋಲಿಸುವುದು, ಮತ್ತು relative risk reduction ಅನ್ನು **absolute** reduction ಮತ್ತು **number needed to treat** ಆಗಿ ಬದಲಿಸುವುದು ಹೇಗೆ",
    ],
    "explanation": [
        {
            "heading": "ಮೊದಲು axes ಓದಿ",
            "md": "Matplotlib y axis ಅನ್ನು data ಗೆ ತಕ್ಕಂತೆ fit ಮಾಡುತ್ತೆ. Detail ನೋಡಲು ಇದು ಸಹಾಯಕ, ಆದರೆ ಸಣ್ಣ ಬದಲಾವಣೆ ಇಡೀ chart ತುಂಬಬಹುದು. ಅದೇ data ಅನ್ನು `plt.subplots()` (5.4) ಇಂದ ಎರಡು ಸಲ ಬರೆಯಿರಿ:\n\n" + E.C_AXES + "\n" + E.O_AXES + "\n" + E.img("s1", "ಅದೇ ಐದು points ಎರಡು ಸಲ: ಎಡಕ್ಕೆ y axis 98 ಇಂದ 100 ವರೆಗೆ ಮತ್ತು line ತೀವ್ರವಾಗಿ ಇಳಿಯುತ್ತೆ; ಬಲಕ್ಕೆ 90 ಇಂದ 102 ವರೆಗೆ, 95 ರಲ್ಲಿ ಕೆಂಪು limit ಜೊತೆ, ಮತ್ತು line ಬಹುತೇಕ ಸಮತಟ್ಟು") + "\n\n- ಎಡಕ್ಕೆ axis ಸುಮಾರು 98 ಇಂದ 100 ವರೆಗೆ ಮಾತ್ರ: ಒಂದು **truncated axis**. 2% ಇಳಿಕೆ ಇಡೀ ಎತ್ತರ ತುಂಬಿ ಆತಂಕಕಾರಿಯಾಗಿ ಕಾಣುತ್ತೆ.\n- ಬಲಕ್ಕೆ `ax2.set_ylim(90, 102)` range ಅಗಲ ಮಾಡುತ್ತೆ, ಮತ್ತು `ax2.axhline(95, ...)` specification limit ಬರೆಯುತ್ತೆ. ಈಗ reviewer ಗೆ ಮುಖ್ಯವಾದ ಪ್ರಶ್ನೆ ಕಾಣುತ್ತೆ: ಒಂದು ವರ್ಷದ ನಂತರ batch ತನ್ನ limit ಗಿಂತ 3.1% ಮೇಲಿದೆ.\n- `assay[-1]` ಕೊನೆಯ value, ಇಲ್ಲಿ ತಿಂಗಳು 12.\n\nಯಾವ chart ಕೂಡ ತಪ್ಪಲ್ಲ. ಎಡದ್ದು trend ಸ್ಪಷ್ಟವಾಗಿ ತೋರಿಸುತ್ತೆ; ಬಲದ್ದು ಅದು ಮುಖ್ಯವೇ ಎಂದು ತೋರಿಸುತ್ತೆ. ಯಾವುದೇ shape ಓದುವ ಮೊದಲು ಎರಡೂ axes ನ numbers ಓದಿ, ಮತ್ತು ಕೇಳಿ: **ಯಾವುದಕ್ಕೆ ಹೋಲಿಸಿದರೆ?**",
            "callout": {"title": "Bars zero ಇಂದ ಶುರು", "md": "**Line** chart ಗೆ ಕಿರಿದಾದ y range ಪರವಾಗಿಲ್ಲ, reader numbers ನೋಡುವವರೆಗೆ. **Bar** chart ನಲ್ಲಿ bar ನ ಉದ್ದವೇ value, ಹಾಗಾಗಿ ಅದರ axis 0 ಇಂದ ಶುರುವಾಗಬೇಕು: 97 ಇಂದ ಬರೆದ 98 ರ bar, 97.5 ರ bar ಗಿಂತ ಎರಡು ಪಟ್ಟು ಎತ್ತರ ಕಾಣುತ್ತೆ."},
        },
        {
            "heading": "Trend line, ಮತ್ತು ಅದನ್ನು ಎಷ್ಟು ನಂಬಬಹುದು",
            "md": "Stability study product ಎಷ್ಟು ಕಾಲ ತನ್ನ limits ಒಳಗಿರುತ್ತೆ ಎಂದು ಕೇಳುತ್ತೆ. Points ಮೂಲಕ ಅತ್ಯುತ್ತಮ ನೇರ line fit ಮಾಡಿ ಅದು limit ಅನ್ನು ಎಲ್ಲಿ ಸೇರುತ್ತೆ ನೋಡಿ.\n\n" + E.C_TREND + "\n" + E.O_TREND + "\n" + E.img("s2", "ಐದು ಅಳೆದ points ಮತ್ತು ತಿಂಗಳು 36 ವರೆಗೆ ಹೋಗುವ dashed trend line, ಸುಮಾರು ತಿಂಗಳು 31 ರಲ್ಲಿ ಕೆಂಪು 95% limit ದಾಟುತ್ತೆ") + "\n\n- `np.polyfit(months, assay, 1)` ನೇರ line (degree 1) fit ಮಾಡಿ ಎರಡು numbers ಕೊಡುತ್ತೆ: **slope**, ಪ್ರತಿ ತಿಂಗಳ ಬದಲಾವಣೆ, ಮತ್ತು **start**, ತಿಂಗಳು 0 ರ value.\n- `slope * future + start` ತಿಂಗಳು 0 ಮತ್ತು 36 ರಲ್ಲಿ line ನ value ಲೆಕ್ಕ ಹಾಕುತ್ತೆ; NumPy ಎರಡರ ಗಣಿತವನ್ನೂ ಒಮ್ಮೆಗೇ ಮಾಡುತ್ತೆ.\n- Line 95 ಅನ್ನು ಎಲ್ಲಿ ಸೇರುತ್ತೆ: `(95 - start) / slope`, ತಿಂಗಳು 31.1.\n\nData ತಿಂಗಳು 12 ಕ್ಕೆ ನಿಲ್ಲುತ್ತೆ; line ತಿಂಗಳು 36 ವರೆಗೆ ಹೋಗುತ್ತೆ. Data ಆಚೆಗೆ line ಎಳೆಯುವುದು **extrapolation**. ಇದು ಏನೂ ಬದಲಾಗದು ಎಂದು ಭಾವಿಸುತ್ತೆ: ಅದೇ rate, ಅದೇ storage, ಹಠಾತ್ ಕುಸಿತ ಇಲ್ಲ. Data ಇಂದ ಎಷ್ಟು ದೂರವೋ, ಅಷ್ಟು ಕಡಿಮೆ ನಂಬಿಕೆ. ಅದಕ್ಕೇ stability studies test ಮುಂದುವರಿಸುತ್ತವೆ, ಮತ್ತು shelf life ಮುಖ್ಯವಾಗಿ ನಿಜವಾದ data ಮೇಲೆ ನಿಂತಿದೆ.",
            "callout": {"title": "Stability data ಇಂದ shelf life", "md": "ಔಷಧಿಯ **shelf life** ಎಂದರೆ label ಪ್ರಕಾರ ಇಟ್ಟಾಗ ಅದು ಪ್ರತಿ specification ಒಳಗಿರುವ ಕಾಲ. **ICH Q1E** ತರಹದ guidelines ಅದನ್ನು stability data ಇಂದ ಹೇಗೆ ಅಂದಾಜಿಸಬೇಕು, line ಬದಲು confidence limits ಬಳಸಿ, ಮತ್ತು data ಆಚೆಗೆ ಎಷ್ಟು ಹೋಗಬಹುದು ಎಂದು ನಿಗದಿ ಮಾಡುತ್ತವೆ. `np.polyfit()` ನ ನೇರ line ಮೊದಲ ಹೆಜ್ಜೆ, ಇಡೀ ವಿಧಾನವಲ್ಲ."},
        },
        {
            "heading": "Correlation ಕಾರಣವಲ್ಲ",
            "md": "Scatter plot (5.2) ಎರಡು ವಿಷಯಗಳು ಜೊತೆಯಾಗಿ ಏರುತ್ತವೆಯೇ ಎಂದು ತೋರಿಸುತ್ತೆ. **Correlation coefficient**, **r**, ಅದಕ್ಕೆ ಒಂದು ಸಂಖ್ಯೆ ಕೊಡುತ್ತೆ: +1 ಪರಿಪೂರ್ಣ ಏರುವ line, −1 ಪರಿಪೂರ್ಣ ಇಳಿಯುವ line, ಮತ್ತು 0 ಎಂದರೆ ನೇರ-line ಸಂಬಂಧವಿಲ್ಲ.\n\n" + E.C_CORR + "\n" + E.O_CORR + "\n" + E.img("s3", "ಎಂಟು districts ಚುಕ್ಕೆಗಳಾಗಿ, ಕೆಳಗಿನ ಎಡದಿಂದ ಮೇಲಿನ ಬಲಕ್ಕೆ ಏರುತ್ತಾ: dengue cases ಹೆಚ್ಚಿರುವಲ್ಲಿ paracetamol ಹೆಚ್ಚು ಮಾರಾಟ") + "\n\n- `np.corrcoef(x, y)` correlations ನ 2 × 2 table ಕೊಡುತ್ತೆ; `[0, 1]` x ಮತ್ತು y ನಡುವಿನದನ್ನು ಆರಿಸುತ್ತೆ.\n- 0.97 ರ r ತುಂಬಾ ಬಲವಾದ correlation.\n\nParacetamol dengue ಗೆ ಕಾರಣವೇ? ಖಂಡಿತ ಇಲ್ಲ. ಬಾಣ ಉಲ್ಟಾ ಹೋಗುತ್ತೆ: dengue ಜ್ವರ ತರುತ್ತೆ, ಮತ್ತು ಜ್ವರ ಜನರನ್ನು paracetamol ಕೊಳ್ಳಲು ಕಳುಹಿಸುತ್ತೆ. ಬಲವಾದ r ಎರಡು ವಿಷಯಗಳು ಜೊತೆಯಾಗಿ ಚಲಿಸುತ್ತವೆ ಎಂದು ಮಾತ್ರ ಹೇಳುತ್ತೆ. ಯಾವುದು ಯಾವುದಕ್ಕೆ ಕಾರಣ, ಅಥವಾ ಮೂರನೇ ವಿಷಯ ಎರಡನ್ನೂ ನಡೆಸುತ್ತಿದೆಯೇ ಎಂದು ಹೇಳಲಾಗದು.",
            "callout": {"title": "Confounder ಹುಡುಕಿ", "md": "ನಿದ್ರೆ ಮಾತ್ರೆ ತೆಗೆದುಕೊಳ್ಳುವ ರೋಗಿಗಳು ಹೆಚ್ಚು ಬೀಳುತ್ತಾರೆ ಎಂದುಕೊಳ್ಳಿ. ಮಾತ್ರೆ ಕಾರಣವಾಗಿರಬಹುದು, ಆದರೆ ನಿದ್ರೆ ಮಾತ್ರೆಗಳನ್ನು ವಯಸ್ಸಾದ ರೋಗಿಗಳಿಗೆ ಹೆಚ್ಚು ಕೊಡಲಾಗುತ್ತೆ, ಅವರು ಹೇಗಿದ್ದರೂ ಹೆಚ್ಚು ಬೀಳುತ್ತಾರೆ. ವಯಸ್ಸು ಒಂದು **confounder**: ಎರಡಕ್ಕೂ ಸಂಬಂಧಿಸಿದ ಮೂರನೇ factor. ಅದಕ್ಕೇ ಹೊಸ treatments ಅನ್ನು **randomised** trials ನಲ್ಲಿ test ಮಾಡಲಾಗುತ್ತೆ, ಅಲ್ಲಿ doctor ನ ಆಯ್ಕೆ ಅಲ್ಲ, ಆಕಸ್ಮಿಕ drug ಯಾರಿಗೆ ಸಿಗಬೇಕು ಎಂದು ನಿರ್ಧರಿಸುತ್ತೆ."},
        },
        {
            "heading": "ವ್ಯತ್ಯಾಸ ಹರಡುವಿಕೆಗಿಂತ ದೊಡ್ಡದೇ?",
            "md": "ಎರಡು means ಎಂದೂ ನಿಖರವಾಗಿ ಸಮವಿರುವುದಿಲ್ಲ. ಒಂದು drug ಉತ್ತಮವಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತೆ ಎನ್ನುವ ಮೊದಲು, ವ್ಯತ್ಯಾಸವನ್ನು ರೋಗಿಗಳು ಎಷ್ಟು ಭಿನ್ನ ಎಂಬುದರ ಜೊತೆ ಹೋಲಿಸಿ.\n\n" + E.C_SPREAD + "\n" + E.O_SPREAD + "\n" + E.img("s4", "ಎರಡು bars, 4.0 ಮತ್ತು 4.5, ಅವುಗಳ ranges ಬಹುತೇಕ ಪೂರ್ತಿ overlap ಆಗುವಷ್ಟು ಉದ್ದದ error bars ಜೊತೆ") + "\n\n- `plt.bar(..., yerr=sds, capsize=8)` bars ಗೆ error bars ಸೇರಿಸುತ್ತೆ, 5.6 ರಲ್ಲಿ `plt.errorbar()` points ಗೆ ಮಾಡಿದಂತೆ.\n- Means ನ ವ್ಯತ್ಯಾಸ 0.5, ಆದರೆ ಪ್ರತಿ group ಒಳಗೆ ರೋಗಿಗಳು 1 ಇಂದ 1.4 points (SD) ಭಿನ್ನ. Error bars ಬಹುತೇಕ ಪೂರ್ತಿ overlap ಆಗುತ್ತವೆ.\n\nಆರಾರು ರೋಗಿಗಳು ಮತ್ತು ಇಷ್ಟು ಹರಡುವಿಕೆ ಜೊತೆ, data ಎರಡು drugs ಅನ್ನು ಬೇರ್ಪಡಿಸಲಾಗದು. \"Drug B ನೋವಿನಲ್ಲಿ ಹೆಚ್ಚು ಇಳಿಕೆ ಕೊಡುತ್ತೆ\" ಎಂಬುದು chart ಬೆಂಬಲಿಸದ ದಾವೆ. ಸರಿಯಾದ ತೀರ್ಮಾನಕ್ಕೆ ಹೆಚ್ಚು ರೋಗಿಗಳು ಮತ್ತು statistical test ಬೇಕು, ಅದನ್ನು ನೀವು biostatistics ನಲ್ಲಿ ಕಲಿಯುತ್ತೀರಿ.",
            "callout": {"title": "n ಪರೀಕ್ಷಿಸಿ", "md": "ಯಾವಾಗಲೂ **n** ನೋಡಿ, ಪ್ರತಿ mean ಹಿಂದಿನ ರೋಗಿಗಳು ಅಥವಾ samples ಸಂಖ್ಯೆ. 6 ರೋಗಿಗಳ mean ಒಬ್ಬ ರೋಗಿ ಬದಲಾದರೆ ತುಂಬಾ ಅಲುಗಾಡಬಹುದು; 600 ರ mean ಅಷ್ಟೇನೂ ಅಲುಗಾಡದು. n ಇಲ್ಲದ, ಅಥವಾ error bars ಇಲ್ಲದ chart ಯಾರು ಎಷ್ಟು ಖಚಿತವಾಗಿರಬಹುದು ಎಂಬುದನ್ನು ಮುಚ್ಚುತ್ತೆ."},
        },
        {
            "heading": "Relative ಮತ್ತು absolute: \"50% ಕಡಿಮೆ\" ಅರ್ಥವೇನು",
            "md": "Trial results ಅನ್ನು ಹೆಚ್ಚಾಗಿ **relative** ಬದಲಾವಣೆಯಾಗಿ ಕೊಡಲಾಗುತ್ತೆ: \"heart attacks ಅನ್ನು 50% ಇಳಿಸುತ್ತೆ\". ಇದು ದೊಡ್ಡದಾಗಿ ಕೇಳಿಸುತ್ತೆ. ನಿಜವಾದ rates ನೋಡಿ.\n\n" + E.C_RISK + "\n" + E.O_RISK + "\n" + E.img("s5", "0 ಇಂದ 2.5 ರ axis ಮೇಲೆ ಎರಡು bars: placebo 2.0% ಮತ್ತು drug 1.0%") + "\n\n- `plt.ylim(0, 2.5)` axis ಅನ್ನು 0 ಇಂದ ಶುರು ಮಾಡುತ್ತೆ, bars ನ ಉದ್ದ ಪ್ರಾಮಾಣಿಕವಾಗಿರಲು; `plt.bar_label(bars, fmt=\"%.1f %%\")` ಪ್ರತಿ value ಅನ್ನು ಅದರ bar ಮೇಲೆ ಬರೆಯುತ್ತೆ (5.5). `fmt` ನಲ್ಲಿ `%.1f` ಎಂದರೆ ಒಂದು decimal ಮತ್ತು `%%` ಒಂದು % ಚಿಹ್ನೆ print ಮಾಡುತ್ತೆ.\n- **Relative risk reduction**: (2.0 − 1.0) / 2.0 = 50%.\n- **Absolute risk reduction**: 2.0 − 1.0 = 1.0 percentage point, 100 ರಲ್ಲಿ 1 ರೋಗಿ.\n- **Number needed to treat (NNT)**: 100 / 1.0 = ಒಂದು heart attack ತಡೆಯಲು 100 ರೋಗಿಗಳಿಗೆ ಒಂದು ವರ್ಷ treatment.\n\nಮೂರೂ ಸತ್ಯ. 50% ನಿಜ, ಆದರೆ ಅದರ ಅರ್ಥ 100 ರಲ್ಲಿ 1 ರೋಗಿಗೆ ಲಾಭ, ಆದರೆ ಎಲ್ಲ 100 ಜನ drug ತೆಗೆದುಕೊಂಡು, ಅದರ ಹಣ ಕೊಟ್ಟು, ಅದರ side effects ಅಪಾಯ ಹೊರುತ್ತಾರೆ. ತೀರ್ಮಾನಿಸುವ ರೋಗಿಗೆ absolute numbers ಬೇಕು.",
            "callout": {"title": "Drug promotion ನಲ್ಲಿ charts", "md": "ಕೇವಲ relative reduction ತೋರಿಸುವ, ಅಥವಾ 0.9 ಇಂದ ಶುರುವಾಗುವ axis ಮೇಲೆ bars ಇರುವ brochure ಸಣ್ಣ ಲಾಭವನ್ನು ದೊಡ್ಡದಾಗಿ ಮಾಡಬಹುದು. ಭಾರತದ **Uniform Code for Pharmaceutical Marketing Practices (UCPMP 2024)** drug promotion ನ ದಾವೆಗಳು ನಿಖರ, ಸಮತೋಲಿತ ಮತ್ತು evidence ಆಧಾರಿತವಾಗಿರಬೇಕು ಎನ್ನುತ್ತೆ. Pharmacist ಆಗಿ axis ಓದಿ, absolute numbers ಮತ್ತು n ಕೇಳಿ, ಮತ್ತು ರೋಗಿಗಳಿಗೆ ಎರಡನ್ನೂ ಕೊಡಿ."},
        },
    ],
    "walkthrough": {
        "intro": "ಒಂದು program ನಲ್ಲಿ stability review: ಮೂರು batches, ಪ್ರತಿಯೊಂದರ trend line data ಆಚೆಗೆ, limit ಮತ್ತು ಕೊನೆಯ test ಗುರುತಿಸಿ, ಮತ್ತು limit ಅನ್ನು ಮೊದಲು ತಲುಪುವ batch.",
        "plot": {"alt": "ಇಳಿಯುವ points ಇರುವ ಮೂರು batches, ತಿಂಗಳು 36 ವರೆಗೆ ಹೋಗುವ dashed trend lines ಜೊತೆ; 95 ರಲ್ಲಿ ಕೆಂಪು limit ಮತ್ತು ತಿಂಗಳು 24 ರಲ್ಲಿ dotted line; ಕಿತ್ತಳೆ batch B2 ತಿಂಗಳು 24 ರ ಸ್ವಲ್ಪ ನಂತರ limit ಅನ್ನು ಮೊದಲು ದಾಟುತ್ತೆ"},
        "keyTerms": [
            {"meaning": "ಅತ್ಯುತ್ತಮ ನೇರ line fit ಮಾಡುತ್ತೆ; ಅದರ slope ಮತ್ತು x = 0 ರ value ಕೊಡುತ್ತೆ."},
            {"meaning": "Array future ನ x values ನಲ್ಲಿ line ನ values."},
            {"meaning": "Line limit ಅನ್ನು ಸೇರುವ x value."},
            {"meaning": "Dotted ನಿಂತ line, ಇಲ್ಲಿ ನಿಜವಾದ data ಯ ಕೊನೆ ಗುರುತಿಸುತ್ತೆ."},
            {"meaning": "ಯಾವುದೇ ನಿಜವಾದ ಉತ್ತರಕ್ಕಿಂತ ದೊಡ್ಡ ಆರಂಭಿಕ value, ಮೊದಲ ಹೋಲಿಕೆ ಅದನ್ನು ಬದಲಿಸಲು."},
            {"meaning": "Shelf life ಅನ್ನು limit ಮೊದಲು ತಲುಪುವ batch ನಿರ್ಧರಿಸುತ್ತೆ, ಸರಾಸರಿ ಅಲ್ಲ."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors fit ಮಾಡುವ ಮತ್ತು ಅಳೆಯುವ NumPy functions ಇಂದ ಬರುತ್ತವೆ.",
        "examples": [
            {"title": "ಬೇರೆ ಬೇರೆ ಉದ್ದದ x ಮತ್ತು y", "md": "`np.polyfit()` ಗೆ ಪ್ರತಿ x value ಗೆ ಒಂದು y value ಬೇಕು. ಇಲ್ಲಿ `assay` ನಲ್ಲಿ ತಿಂಗಳು 12 ರ result ಇಲ್ಲ. `len(months)` ಮತ್ತು `len(assay)` ಇಂದ ಪರೀಕ್ಷಿಸಿ; ಕಾಣೆಯಾದ result report ಮಾಡಬೇಕಾದ ಕೊರತೆ, ಕಲ್ಪಿಸಬೇಕಾದ ಸಂಖ್ಯೆಯಲ್ಲ."},
            {"title": "ಇಡೀ correlation table round ಮಾಡುವುದು", "md": "`np.corrcoef()` ಒಂದು ಸಂಖ್ಯೆ ಅಲ್ಲ, 2 × 2 array ಕೊಡುತ್ತೆ, ಮತ್ತು Python ನ `round()` array round ಮಾಡಲಾಗದು. ಮೊದಲು ಒಂದು value ಆರಿಸಿ: `r = np.corrcoef(x, y)[0, 1]`."},
        ],
    },
    "mistakes": [
        {"mistake": "ಬದಲಾವಣೆಯನ್ನು line ನ ಇಳಿಜಾರಿನಿಂದ ನಿರ್ಣಯಿಸುವುದು", "see": "ಕುಸಿತದಂತೆ ಕಾಣುವ 2% ಇಳಿಕೆ, ಅಥವಾ ಸಮತಟ್ಟಾಗಿ ಕಾಣುವ ನಿಜವಾದ ಸಮಸ್ಯೆ", "fix": "Axis numbers ಓದಿ, ಮತ್ತು `plt.axhline()` ಇಂದ limit ಬರೆಯಿರಿ, ಬದಲಾವಣೆಯನ್ನು ಮುಖ್ಯವಾದದ್ದರ ಜೊತೆ ನಿರ್ಣಯಿಸಲು."},
        {"mistake": "Data ಇಂದ ತುಂಬಾ ಆಚೆಗೆ trend line ನಂಬುವುದು", "see": "12 ತಿಂಗಳ tests ಇಂದ ತಿಂಗಳು 36 ರ ಖಚಿತ ಊಹೆ", "fix": "Data ಎಲ್ಲಿ ಮುಗಿಯುತ್ತೆ ಗುರುತಿಸಿ (`plt.axvline()`), ಮತ್ತು ಅದರ ಆಚೆಗಿನ line ಅನ್ನು ದೃಢೀಕರಿಸಬೇಕಾದ ಊಹೆ ಎಂದು ಪರಿಗಣಿಸಿ."},
        {"mistake": "ಬಲವಾದ r ಅನ್ನು ಕಾರಣದ ಸಾಕ್ಷಿ ಎಂದು ಓದುವುದು", "see": "\"Paracetamol ಮಾರಾಟ dengue ಗೆ ಕಾರಣ\"", "fix": "ಬಾಣ ಯಾವ ಕಡೆ ಹೋಗಬಹುದು, ಮತ್ತು ಯಾವ ಮೂರನೇ factor ಎರಡನ್ನೂ ನಡೆಸಬಹುದು ಎಂದು ಕೇಳಿ."},
        {"mistake": "ಕೇವಲ relative risk reduction ಹೇಳುವುದು", "see": "100 ರಲ್ಲಿ 1 ರೋಗಿಯ ಲಾಭಕ್ಕೆ \"50% ಕಡಿಮೆ heart attacks\"", "fix": "ನಿಜವಾದ rates ಇಂದ absolute reduction ಮತ್ತು NNT ಕೂಡ ಕೊಡಿ."},
    ],
    "tasks": [
        {"title": "Limits ಎದುರು", "md": "y axis ಅನ್ನು **3.5 ಇಂದ 6.5** ಗೆ ಇಡಿ ಮತ್ತು **plt.axhline()** ಇಂದ ಎರಡೂ limits ಬರೆಯಿರಿ. ನಂತರ ಅತಿ ಹೆಚ್ಚಿನ pH ಮತ್ತು ಪ್ರತಿ value 4.0 ಇಂದ 6.0 ಒಳಗಿದೆಯೇ ಎಂದು print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.ylim(3.5, 6.5), ನಂತರ plt.axhline(4.0, color=\"red\") ಮತ್ತು plt.axhline(6.0, color=\"red\"), ನಂತರ plt.show().", "max(ph) ಅತಿ ಹೆಚ್ಚಿನದು ಕೊಡುತ್ತೆ. Limits ಒಳಗೆ: min(ph) >= 4.0 and max(ph) <= 6.0"],
         "solutionNote": "Automatic axis ನಲ್ಲಿ pH ವೇಗವಾಗಿ ಏರುವಂತೆ ಕಾಣುತ್ತೆ. Limits ಎದುರು ಅದು ಒಂದು ವರ್ಷದಲ್ಲಿ 0.5 ಏರಿದೆ ಮತ್ತು 6.0 ಮೊದಲು 0.7 ಉಳಿದಿದೆ: ಒಳಗಿದೆ, ಮತ್ತು ಮುಂದಿನ tests ನಲ್ಲಿ ಗಮನಿಸಲು ಯೋಗ್ಯ."},
        {"title": "Impurity ಎತ್ತ ಸಾಗುತ್ತಿದೆ?", "md": "**np.polyfit()** ಇಂದ ನೇರ line fit ಮಾಡಿ, ಅದನ್ನು ತಿಂಗಳು 24 ವರೆಗೆ ಎಳೆಯಿರಿ, ಮತ್ತು ತಿಂಗಳು 24 ರ ಊಹಿತ impurity ಹಾಗೂ ಅದು 0.5% limit ಮೀರುತ್ತದೆಯೇ ಎಂದು print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["slope, start = np.polyfit(months, impurity, 1); future = np.array([0, 24]); plt.plot(future, slope * future + start, \"--\")", "at_24 = slope * 24 + start; print(\"Predicted at month 24:\", round(at_24, 2), \"%\")"],
         "solutionNote": "Impurity ತಿಂಗಳು 24 ಕ್ಕಿಂತ ಮೊದಲೇ ತನ್ನ limit ದಾಟುತ್ತೆ ಎಂದು line ಊಹಿಸುತ್ತೆ, ಕೇವಲ 12 ತಿಂಗಳ data ಇಂದ. ಇದು ಎಚ್ಚರಿಕೆ, result ಅಲ್ಲ: ತಿಂಗಳು 18 ಮತ್ತು 24 ರ tests ಏರಿಕೆ ನಿಜವಾಗಿ ಇದೇ rate ನಲ್ಲಿ ಮುಂದುವರಿಯುತ್ತಾ ಎಂದು ತೋರಿಸುತ್ತವೆ."},
        {"title": "ಒಂದು ಬಲವಾದ correlation", "md": "Pharmacies ಎದುರು ADR reports ನ **scatter plot** ಬರೆಯಿರಿ, ನಂತರ **np.corrcoef()** ಇಂದ **r** ಲೆಕ್ಕ ಹಾಕಿ 2 decimals ಗೆ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.scatter(pharmacies, adr_reports), axis labels ಮತ್ತು plt.show() ಜೊತೆ.", "r = np.corrcoef(pharmacies, adr_reports)[0, 1], ನಂತರ print(\"r:\", round(r, 2))"],
         "solutionNote": "r 0.99, ಆದರೂ pharmacies adverse reactions ಗೆ ಕಾರಣವಲ್ಲ. ದೊಡ್ಡ districts ನಲ್ಲಿ ಹೆಚ್ಚು ಜನ, ಹಾಗಾಗಿ ಹೆಚ್ಚು pharmacies, ಔಷಧಿ ತೆಗೆದುಕೊಳ್ಳುವ ಹೆಚ್ಚು ರೋಗಿಗಳು, ಮತ್ತು ಹೆಚ್ಚು reports. ಜನಸಂಖ್ಯೆ confounder; ಬದಲಿಗೆ ಪ್ರತಿ 1000 ಜನರಿಗೆ reports (5.5) ಹೋಲಿಸಿ."},
        {"title": "Relative, absolute, NNT", "md": "**Relative risk reduction**, **absolute risk reduction** ಮತ್ತು **NNT** ಲೆಕ್ಕ ಹಾಕಿ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["relative = (placebo - drug) / placebo * 100 ಮತ್ತು absolute = placebo - drug", "round(relative), round(absolute, 1) ಮತ್ತು round(100 / absolute) print ಮಾಡಿ."]},
    ],
    "quiz": [
        {"q": "Assay ನ line chart 100.1 ಇಂದ 98.1 ಗೆ ಇಳಿದು ಇಡೀ ಎತ್ತರ ತುಂಬುತ್ತೆ. ಮೊದಲು ಏನು ಪರೀಕ್ಷಿಸಬೇಕು?", "why": "Matplotlib axis ಅನ್ನು data ಗೆ ತಕ್ಕಂತೆ fit ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ ಸಣ್ಣ ಬದಲಾವಣೆ chart ತುಂಬಬಹುದು. Axis numbers ಅದು ನಿಜವಾಗಿ ಎಷ್ಟು ದೊಡ್ಡದು ಎಂದು ತೋರಿಸುತ್ತವೆ."},
        {"q": "`slope, start = np.polyfit(months, assay, 1)` ಏನು ಕೊಡುತ್ತೆ?", "why": "Degree 1 ಎಂದರೆ ನೇರ line; polyfit ಮೊದಲು ಅದರ slope, ನಂತರ x = 0 ರ value ಕೊಡುತ್ತೆ."},
        {"q": "Tests 12 ತಿಂಗಳು cover ಮಾಡುತ್ತವೆ. Limit ತಿಂಗಳು 40 ರಲ್ಲಿ ತಲುಪುತ್ತೆ ಎಂದು trend line ಊಹಿಸುತ್ತೆ. ಸರಿ ಯಾವುದು?", "why": "Data ಆಚೆಗೆ line ಏನೂ ಬದಲಾಗದು ಎಂದು ಭಾವಿಸುತ್ತೆ. ಇದು ಊಹೆ, ಮತ್ತು ನಿಜವಾದ tests ಅದನ್ನು ದೃಢೀಕರಿಸಬೇಕು."},
        {"q": "Ice cream ಮಾರಾಟ ಮತ್ತು heat stroke cases ನಡುವೆ r = 0.95. ನೀವು ಏನು ತೀರ್ಮಾನಿಸಬಹುದು?", "why": "Correlation ಅವು ಜೊತೆಯಾಗಿ ಚಲಿಸುತ್ತವೆ ಎಂದು ತೋರಿಸುತ್ತೆ, ಯಾಕೆ ಎಂದಲ್ಲ. ಬಿಸಿ ಹವಾಮಾನ ಎರಡಕ್ಕೂ ಸಂಬಂಧಿಸಿದ confounder."},
        {"q": "Placebo 4%, drug 2%. Number needed to treat ಎಷ್ಟು?", "why": "Absolute reduction 2 percentage points, ಹಾಗಾಗಿ NNT = 100 / 2 = 50."},
        {"q": "ಒಂದು brochure 1.5% ಇಂದ ಶುರುವಾಗುವ axis ಮೇಲೆ bars ಜೊತೆ \"60% ಕಡಿಮೆ strokes\" ತೋರಿಸುತ್ತೆ. Pharmacist ಏನು ಮಾಡಬೇಕು?", "why": "Relative ದಾವೆ ಮತ್ತು truncated axis ಸಣ್ಣ ಲಾಭವನ್ನು ದೊಡ್ಡದಾಗಿ ತೋರಿಸಬಹುದು. ರೋಗಿ ಏನನ್ನು ನಿರೀಕ್ಷಿಸಬಹುದು ಎಂದು absolute numbers ತೋರಿಸುತ್ತವೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 5.7 · Plots ವ್ಯಾಖ್ಯಾನ",
        "children": [
            {"label": "Axes", "children": [{"label": "Numbers ಓದಿ"}, {"label": "Limit ಜೊತೆ ಹೋಲಿಕೆ"}, {"label": "Bars 0 ಇಂದ"}]},
            {"label": "Trend", "children": [{"label": "np.polyfit(x, y, 1)"}, {"label": "Extrapolation"}, {"label": "ಅತಿ ಕೆಟ್ಟ batch"}]},
            {"label": "Correlation", "children": [{"label": "np.corrcoef()[0, 1]"}, {"label": "ಕಾರಣವಲ್ಲ"}, {"label": "Confounders"}]},
            {"label": "ಹರಡುವಿಕೆ", "children": [{"label": "Error bars"}, {"label": "n ಪರೀಕ್ಷಿಸಿ"}, {"label": "ವ್ಯತ್ಯಾಸ vs SD"}]},
            {"label": "Risk", "children": [{"label": "Relative"}, {"label": "Absolute"}, {"label": "NNT"}]},
        ],
    },
    "summary": [
        "Shape ಗಿಂತ ಮೊದಲು axes ನ numbers ಓದಿ: Matplotlib range ಅನ್ನು data ಗೆ ತಕ್ಕಂತೆ fit ಮಾಡುತ್ತೆ. ಬದಲಾವಣೆಯನ್ನು ಅದರ limit ಜೊತೆ ನಿರ್ಣಯಿಸಿ, ಮತ್ತು bar charts ಅನ್ನು 0 ಇಂದ ಶುರು ಮಾಡಿ.",
        "`np.polyfit(x, y, 1)` ನೇರ **trend line** fit ಮಾಡುತ್ತೆ; data ಆಚೆಗೆ ಅದು **extrapolation**, ಮುಂದಿನ tests ದೃಢೀಕರಿಸಬೇಕಾದ ಊಹೆ.",
        "`np.corrcoef(x, y)[0, 1]` **r** ಕೊಡುತ್ತೆ; ಬಲವಾದ correlation ಯಾವುದು ಯಾವುದಕ್ಕೆ ಕಾರಣ ಎಂದು ತೋರಿಸುವುದಿಲ್ಲ, **confounder** ಅನ್ನು ತಳ್ಳಿಹಾಕುವುದೂ ಇಲ್ಲ.",
        "Means ನ ವ್ಯತ್ಯಾಸವನ್ನು ಹರಡುವಿಕೆ ಮತ್ತು n ಜೊತೆ ಹೋಲಿಸಿ; error bars ಹೆಚ್ಚು overlap ಆದಾಗ data groups ಅನ್ನು ಬೇರ್ಪಡಿಸಲಾಗದು.",
        "**Relative** risk reduction ದೊಡ್ಡದಾಗಿ ಕೇಳಿಸಬಹುದು: **absolute** reduction ಮತ್ತು **NNT** ಕೂಡ ಕೊಡಿ, ಸಮತೋಲಿತ promotion ಬಯಸುವಂತೆ.",
    ],
}

NARR = {
    "hi": [
        "यह program stability study को वैसे पढ़ता है जैसे quality reviewer पढ़ेगा: तीन batches, हर एक की trend line, और यह सवाल कि product कितने समय तक अपनी limit में रहता है।",
        "Test के महीने, चौबीस तक, NumPy array के रूप में ताकि उन पर गणित कर सकें।",
        "एक dictionary: हर batch का नाम उसके assay results की list से जुड़ा है।",
        "हर batch का एक रंग, ताकि batch के points और उसकी trend line मेल खाएँ।",
        "दो महीने, शून्य और छत्तीस, हर trend line के सिरे। छत्तीस जानबूझकर data से आगे है।",
        "किसी भी असली जवाब से बड़ी शुरुआती value, ताकि पहला batch उसे बदल दे।",
        "np dot polyfit, degree एक के साथ, इस batch के points से सबसे अच्छी सीधी line ढूँढता है: उसका slope, और महीना शून्य पर वह कहाँ से शुरू होती है।",
        "वह line limit से कहाँ मिलती है: पंचानवे में से start घटाकर, slope से भाग।",
        "Trend line, dashed, महीना छत्तीस तक खींची गई।",
        "Batch B1 के महीना चालीस point पाँच पर पंचानवे percent तक पहुँचने का अनुमान है।",
        "अगर यह batch अब तक के किसी से भी जल्दी पहुँचता है, तो उसे याद रखिए।",
        "B2 तेज़ी से गिरता है: महीना छब्बीस point नौ। और B3, महीना चवालीस point सात।",
        "Limit लाल line के रूप में, ताकि हर trend उसके सामने पढ़ा जा सके।",
        "महीना चौबीस पर dotted line: इसके दाईं ओर सब अनुमान है, माप नहीं।",
        "y axis नब्बे से एक सौ दो तक, इतना चौड़ा कि limit जगह के साथ दिखे।",
        "तीन गिरते batches। नारंगी वाला, B2, आख़िरी test के ठीक बाद, limit को सबसे पहले काटता है।",
        "Shelf life सबसे खराब batch से तय होती है, औसत से नहीं: B2, महीना छब्बीस point नौ पर।",
        "वह point data से सिर्फ़ दो point नौ महीने आगे है। किनारे के करीब, और line एक अनुमान है: अगले tests को इसकी पुष्टि करनी होगी।",
    ],
    "kn": [
        "ಈ program stability study ಅನ್ನು quality reviewer ಓದುವಂತೆ ಓದುತ್ತೆ: ಮೂರು batches, ಪ್ರತಿಯೊಂದರ trend line, ಮತ್ತು product ಎಷ್ಟು ಕಾಲ ತನ್ನ limit ಒಳಗಿರುತ್ತೆ ಎಂಬ ಪ್ರಶ್ನೆ.",
        "Test ತಿಂಗಳುಗಳು, ಇಪ್ಪತ್ನಾಲ್ಕರವರೆಗೆ, NumPy array ಆಗಿ, ಅವುಗಳ ಮೇಲೆ ಗಣಿತ ಮಾಡಲು.",
        "ಒಂದು dictionary: ಪ್ರತಿ batch ಹೆಸರು ಅದರ assay results ನ list ಗೆ ಜೋಡಣೆ.",
        "ಪ್ರತಿ batch ಗೆ ಒಂದು ಬಣ್ಣ, batch ನ points ಮತ್ತು ಅದರ trend line ಹೊಂದುವಂತೆ.",
        "ಎರಡು ತಿಂಗಳುಗಳು, ಸೊನ್ನೆ ಮತ್ತು ಮೂವತ್ತಾರು, ಪ್ರತಿ trend line ನ ತುದಿಗಳು. ಮೂವತ್ತಾರು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ data ಆಚೆಗಿದೆ.",
        "ಯಾವುದೇ ನಿಜವಾದ ಉತ್ತರಕ್ಕಿಂತ ದೊಡ್ಡ ಆರಂಭಿಕ value, ಮೊದಲ batch ಅದನ್ನು ಬದಲಿಸಲು.",
        "np dot polyfit, degree ಒಂದು ಜೊತೆ, ಈ batch ನ points ಮೂಲಕ ಅತ್ಯುತ್ತಮ ನೇರ line ಹುಡುಕುತ್ತೆ: ಅದರ slope, ಮತ್ತು ತಿಂಗಳು ಸೊನ್ನೆಯಲ್ಲಿ ಅದು ಎಲ್ಲಿ ಶುರುವಾಗುತ್ತೆ.",
        "ಆ line limit ಅನ್ನು ಎಲ್ಲಿ ಸೇರುತ್ತೆ: ತೊಂಬತ್ತೈದರಿಂದ start ಕಳೆದು, slope ಇಂದ ಭಾಗಿಸಿ.",
        "Trend line, dashed, ತಿಂಗಳು ಮೂವತ್ತಾರರವರೆಗೆ ಎಳೆಯಲಾಗಿದೆ.",
        "Batch B1 ತಿಂಗಳು ನಲವತ್ತು point ಐದರಲ್ಲಿ ತೊಂಬತ್ತೈದು percent ತಲುಪುತ್ತೆ ಎಂಬ ಊಹೆ.",
        "ಈ batch ಇದುವರೆಗಿನ ಯಾವುದಕ್ಕಿಂತಲೂ ಬೇಗ ತಲುಪಿದರೆ, ಅದನ್ನು ನೆನಪಿಡಿ.",
        "B2 ವೇಗವಾಗಿ ಇಳಿಯುತ್ತೆ: ತಿಂಗಳು ಇಪ್ಪತ್ತಾರು point ಒಂಬತ್ತು. ಮತ್ತು B3, ತಿಂಗಳು ನಲವತ್ತನಾಲ್ಕು point ಏಳು.",
        "Limit ಕೆಂಪು line ಆಗಿ, ಪ್ರತಿ trend ಅನ್ನು ಅದರ ಎದುರು ಓದಲು.",
        "ತಿಂಗಳು ಇಪ್ಪತ್ನಾಲ್ಕರಲ್ಲಿ dotted line: ಅದರ ಬಲಕ್ಕಿರುವುದೆಲ್ಲ ಊಹೆ, ಅಳತೆಯಲ್ಲ.",
        "y axis ತೊಂಬತ್ತರಿಂದ ನೂರಾ ಎರಡರವರೆಗೆ, limit ಅನ್ನು ಜಾಗದೊಂದಿಗೆ ತೋರಿಸುವಷ್ಟು ಅಗಲ.",
        "ಮೂರು ಇಳಿಯುವ batches. ಕಿತ್ತಳೆಯದು, B2, ಕೊನೆಯ test ನ ಸ್ವಲ್ಪ ನಂತರ, limit ಅನ್ನು ಮೊದಲು ದಾಟುತ್ತೆ.",
        "Shelf life ಅನ್ನು ಅತಿ ಕೆಟ್ಟ batch ನಿರ್ಧರಿಸುತ್ತೆ, ಸರಾಸರಿ ಅಲ್ಲ: B2, ತಿಂಗಳು ಇಪ್ಪತ್ತಾರು point ಒಂಬತ್ತರಲ್ಲಿ.",
        "ಆ point data ಇಂದ ಕೇವಲ ಎರಡು point ಒಂಬತ್ತು ತಿಂಗಳು ಆಚೆಗಿದೆ. ಅಂಚಿಗೆ ಹತ್ತಿರ, ಮತ್ತು line ಒಂದು ಊಹೆ: ಮುಂದಿನ tests ಅದನ್ನು ದೃಢೀಕರಿಸಬೇಕು.",
    ],
}

ANIM = {
    "hi": [
        "एक batch के पाँच assay results, एक साल में। यही पाँच numbers दो बार बनाए जाएँगे।",
        "Axis A पर, अट्ठानवे से सौ तक, line ऊपर से नीचे तक गिरती है। यह पतन जैसा दिखता है।",
        "Axis B पर, नब्बे से एक सौ दो तक, वही line लगभग सपाट है।",
        "फ़ैसला limit करती है। एक साल बाद batch अब भी पंचानवे से तीन point एक percent ऊपर है।",
        "फिर पूछिए कि pattern को और क्या समझा सकता है, और data आपको कितना पक्का होने देता है।",
    ],
    "kn": [
        "ಒಂದು batch ನ ಐದು assay results, ಒಂದು ವರ್ಷದಲ್ಲಿ. ಇದೇ ಐದು numbers ಅನ್ನು ಎರಡು ಸಲ ಬರೆಯಲಾಗುತ್ತೆ.",
        "Axis A ಮೇಲೆ, ತೊಂಬತ್ತೆಂಟರಿಂದ ನೂರರವರೆಗೆ, line ಮೇಲಿನಿಂದ ಕೆಳಗಿನವರೆಗೆ ಇಳಿಯುತ್ತೆ. ಕುಸಿತದಂತೆ ಕಾಣುತ್ತೆ.",
        "Axis B ಮೇಲೆ, ತೊಂಬತ್ತರಿಂದ ನೂರಾ ಎರಡರವರೆಗೆ, ಅದೇ line ಬಹುತೇಕ ಸಮತಟ್ಟು.",
        "ತೀರ್ಮಾನಿಸುವುದು limit. ಒಂದು ವರ್ಷದ ನಂತರವೂ batch ತೊಂಬತ್ತೈದಕ್ಕಿಂತ ಮೂರು point ಒಂದು percent ಮೇಲಿದೆ.",
        "ನಂತರ pattern ಅನ್ನು ಬೇರೆ ಏನು ವಿವರಿಸಬಹುದು, ಮತ್ತು data ನಿಮಗೆ ಎಷ್ಟು ಖಚಿತತೆ ಕೊಡುತ್ತೆ ಎಂದು ಕೇಳಿ.",
    ],
}

if __name__ == "__main__":
    build("5-7", "anim-readplot", T, NARR, ANIM)
