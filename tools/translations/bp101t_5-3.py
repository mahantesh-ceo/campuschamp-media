"""Lesson 5.3 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en53", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_5-3_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "Chart को अपने दम पर खड़ा होना चाहिए",
        "md": "एक clinical pharmacist doctor को patient के blood glucose का chart भेजता है। दो lines नीचे जाती हैं। Doctor पूछते हैं: कौन-सी line fasting है? Units क्या हैं? Target band 80–130 है या 70–180? Dose कब बदला?\n\nअगर chart खुद इन सवालों का जवाब नहीं दे सकता, तो वह fail हुआ — और healthcare में गलत पढ़ा गया chart गलत dose बन सकता है। जो chart record, report या meeting में जाता है उसमें reader की ज़रूरत की हर चीज़ होनी चाहिए: **title**, **units के साथ axis labels**, हर line के लिए **legend**, ईमानदार **axis range**, और ज़रूरी घटनाओं के **notes**।\n\nयह lesson ये सब जोड़ता है, और अंत में **एक figure में कई charts** रखता है — ज़्यादातर असली reports का layout।",
    },
    "learn": [
        "Chart और उसकी axes को units के साथ नाम कैसे दें: **plt.title()**, **plt.xlabel()**, **plt.ylabel()** और **fontsize**",
        "**plt.legend(loc=...)** से **legend** कहाँ रखें",
        "**plt.ylim()** से ईमानदार axis range, **plt.xticks()** से ticks, और **grid** कैसे जोड़ें",
        "**plt.annotate()**, **plt.text()** और **plt.axhspan()** से घटनाएँ और targets कैसे mark करें, और **plt.subplots()** से एक figure में कई charts कैसे रखें",
    ],
    "explanation": [
        {
            "heading": "Title और axis labels",
            "md": "Record के हर chart को तीन नाम चाहिए: chart क्या है, और हर axis क्या measure करती है, **उसकी unit के साथ**।\n\n" + E.C_TITLE + "\n" + E.O_TITLE + "\n" + E.img("s1", "14 दिनों में 182 से 127 तक गिरते fasting glucose का line plot, बड़े title और labelled axes के साथ") + "\n\n`plt.title()` chart के ऊपर नाम रखता है। `fontsize=14` उसे बड़ा करता है; default 12 है। `plt.xlabel()` और `plt.ylabel()` axes को नाम देते हैं। *Glucose (mg/dL)* ज़रूरी है: mmol/L में report करने वाली lab का reader वरना हर number को 18 गुना गलत पढ़ेगा।\n\n`fasting[:7]` पहला हफ़्ता है और `fasting[7:]` दूसरा, list slices। Mean 171.6 से 138.0 mg/dL तक गिरा।",
            "callout": {"title": "Patient privacy", "md": "Title patient को code से बताता है, *P-017*, नाम से नहीं। जो chart ward से बाहर जाता है — report, presentation या project में — उससे patient की पहचान नहीं होनी चाहिए। Codes को नामों से जोड़ने वाली key सिर्फ़ hospital के records में रखिए।"},
        },
        {
            "heading": "Legends: label= और loc=",
            "md": "दो lines को legend चाहिए। `label=` और `plt.legend()` आप 5.1 में मिल चुके हैं; `loc=` box की जगह चुनता है।\n\n" + E.C_LEGEND + "\n" + E.O_LEGEND + "\n" + E.img("s2", "दो lines, fasting और meal के 2 घंटे बाद, ऊपर दाईं ओर उनके नाम वाला legend box") + "\n\nदोनों lines बाईं ओर ऊँची शुरू होकर दाईं ओर गिरती हैं, इसलिए **ऊपर दायाँ** कोना खाली है: legend वहाँ जाता है और कोई data नहीं ढकता। दूसरी जगहें: `\"upper left\"`, `\"lower left\"`, `\"lower right\"`, `\"center\"`, और `\"best\"`, जिससे Matplotlib सबसे खाली कोना खुद ढूँढता है।\n\nLabel वह है जो reader देखता है, इसलिए reader के लिए लिखिए: *2 h after a meal*, *pp* या *line2* नहीं। चौदह में से ग्यारह post-meal readings 180 mg/dL से ऊपर हैं, इसलिए meals के बाद patient के control पर अभी काम चाहिए।",
            "callout": {"title": "Legend आखिर में", "md": "`plt.legend()` सारी `plt.plot()` lines के बाद call कीजिए। यह उन labels को इकट्ठा करता है जो उसके चलने के समय मौजूद हैं; उसके बाद plot हुई line legend से छूट जाती है।"},
        },
        {
            "heading": "ईमानदार axes: ylim, xticks और grid",
            "md": "Matplotlib y axis को data पर zoom करता है (5.1 में देखा)। इससे छोटा बदलाव बहुत बड़ा दिख सकता है। `plt.ylim()` से range खुद तय कीजिए।\n\n" + E.C_RANGE + "\n" + E.O_RANGE + "\n" + E.img("s3", "0 से 200 वाली y axis पर fasting line, x axis पर हर दिन mark, और हल्का grid") + "\n\n- `plt.ylim(0, 200)` y axis को 0 से 200 तक चलाता है, ताकि गिरावट अपने असली आकार में दिखे: 55 mg/dL, लगभग 30%। असली और ज़रूरी सुधार, पर वह गोता नहीं जो zoomed axis दिखाती।\n- `plt.xticks(days)` हर दिन, 1 से 14, पर tick रखता है, Matplotlib के हर दूसरे दिन वाले चुनाव की जगह।\n- `plt.grid(True, alpha=0.3)` हल्की grid lines जोड़ता है ताकि values पढ़ी जा सकें; `alpha` बताता है वे कितनी पारदर्शी हैं, 0 (अदृश्य) से 1 तक।\n\n`plt.xlim()` x axis के लिए `ylim` जैसा ही करता है।",
            "callout": {"title": "गुमराह करने वाले charts", "md": "y axis को data के ठीक नीचे से शुरू करने से कोई drug placebo से दोगुना अच्छा दिख सकता है जबकि फ़र्क कुछ percent का हो। भारत में drug promotion एक marketing code (UCPMP) से चलता है जो कहता है कि claims सही हों और गुमराह न करें, और chart भी एक claim है। वह axis range चुनिए जो effect का असली आकार दिखाए, और उसे बताइए।"},
        },
        {
            "heading": "Chart पर notes: annotate, text और axhspan",
            "md": "इस chart का सबसे ज़रूरी तथ्य कोई number नहीं: day 8 पर dose दोगुना हुआ। उसे chart पर रखिए।\n\n" + E.C_NOTE + "\n" + E.O_NOTE + "\n" + E.img("s4", "Fasting line, 80 से 130 तक हरा band, band का नाम बताता note, और day 8 पर Dose 1000 mg वाला arrow") + "\n\n- `plt.axhspan(80, 130, ...)` 80 से 130 तक एक horizontal **band** shade करता है: fasting target। `alpha=0.15` उसे हल्का रखता है, line के पीछे।\n- `plt.text(1, 85, \"...\")` text लिखता है, उसका बायाँ सिरा x = 1, y = 85 पर।\n- `plt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 175), arrowprops=...)` note को `xytext` पर लिखता है और point `xy` तक arrow बनाता है। `arrowprops` arrow settings की dictionary है; `{\"arrowstyle\": \"->\"}` सादा arrow है।\n\nअब कहानी सीधे chart से पढ़ी जाती है: readings धीरे गिर रही थीं, day 8 पर dose बढ़ा, और days 13 और 14 तक fasting glucose target के अंदर है।",
            "callout": {"title": "Annotation", "md": "**Annotation** chart पर एक note है जो एक जगह की ओर इशारा करता है: `plt.annotate(text, xy=(x, y), xytext=(tx, ty), arrowprops={\"arrowstyle\": \"->\"})`। इसे उन घटनाओं के लिए use कीजिए — dose change, process change, excursion — जो data को समझाती हैं।"},
        },
        {
            "heading": "एक figure में कई charts: plt.subplots()",
            "md": "Report अक्सर दो views साथ-साथ रखती है। `plt.subplots()` एक **figure** बनाता है जिसमें कई **axes** होते हैं — हर chart का एक।\n\n" + E.C_SUB + "\n" + E.O_SUB + "\n" + E.img("s5", "दो charts वाला एक figure: बाईं ओर दिन-ब-दिन line, दाईं ओर week 1 और week 2 के box plots") + "\n\n`plt.subplots(1, 2, figsize=(10, 4))` 2 charts की 1 row बनाता है, 10 by 4 inch के figure में। यह figure और axes लौटाता है, जो `fig`, `ax1` और `ax2` में unpack होते हैं।\n\nहर axes object के अपने methods हैं। ज़्यादातर `plt` functions ही हैं, आगे `set_` के साथ: `ax1.set_title()`, `ax1.set_xlabel()`, `ax1.set_ylabel()`, `ax1.set_ylim()`। Drawing वाले अपने नाम रखते हैं: `ax1.plot()`, `ax2.hist()`, `ax2.boxplot()`, `ax2.legend()`।\n\n`plt.tight_layout()` charts के बीच जगह बनाता है ताकि उनके labels न टकराएँ। बायाँ chart रोज़ का trend दिखाता है; दायाँ हफ़्तों की तुलना करता है।\n\nअकेले chart में भी एक axes होता है: `plt.gca()`, *get current axes*, उसे लौटाता है। Tasks इसी से आपके labels वापस पढ़ते हैं: `plt.gca().get_title()`।",
            "callout": {"title": "Figure और axes", "md": "**Figure** पूरी तस्वीर है; हर **axes** उसके अंदर एक chart है, अपनी x और y axis के साथ। `fig, (ax1, ax2) = plt.subplots(1, 2)` दो axes साथ-साथ वाला figure बनाता है; `plt.subplots(2, 1)` उन्हें ऊपर-नीचे रखता है।"},
        },
    ],
    "walkthrough": {
        "intro": "सब कुछ एक chart में: patient के दो हफ़्ते के glucose readings, title, labelled axes, legend, ईमानदार range, target band और dose change के mark के साथ।",
        "plot": {"alt": "0 से 260 axis पर 14 दिनों में गिरती दो glucose lines, 80 से 130 तक हरा target band, day 8 पर Dose 1000 mg वाला arrow, title, labelled axes, grid और नीचे बाईं ओर legend"},
        "keyTerms": [
            {"meaning": "Chart का नाम, उसके ऊपर, चुने हुए size में।"},
            {"meaning": "Legend, आपके चुने कोने में (\"best\" से Matplotlib चुनता है)।"},
            {"meaning": "y axis की range, और x axis के ticks कहाँ हों।"},
            {"meaning": "Values पढ़ने के लिए हल्की grid lines।"},
            {"meaning": "एक जगह की ओर इशारा करता arrow वाला note।"},
            {"meaning": "Shaded horizontal band: एक target range।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors axes objects से आती हैं, plt.subplots() से बने figure के अंदर के charts।",
        "examples": [
            {"title": "ax.set_title() की जगह ax.title() call करना", "md": "Axes पर `title` function नहीं है: यह title का text object है, इसलिए उसे call करना fail होता है। Function `ax.set_title(\"Fasting glucose\")` है। `ax.set_xlabel()`, `ax.set_ylabel()` और `ax.set_ylim()` के साथ भी यही।"},
            {"title": "जितने charts बनाए उससे ज़्यादा unpack करना", "md": "`plt.subplots(1, 2)` 2 charts बनाता है, पर brackets 3 नाम माँगते हैं। मिलाइए: `fig, (ax1, ax2) = plt.subplots(1, 2)`, या `plt.subplots(1, 3)` माँगिए।"},
        ],
    },
    "mistakes": [
        {"mistake": "Units के बिना axis labels: `plt.ylabel(\"Glucose\")`", "see": "कोई error नहीं, पर reader mg/dL और mmol/L में फ़र्क नहीं कर सकता", "fix": "Unit brackets में रखिए: `plt.ylabel(\"Glucose (mg/dL)\")`।"},
        {"mistake": "Subplots के साथ `plt.title()` use करना", "see": "कोई error नहीं, पर title सिर्फ़ आखिरी chart को मिलता है", "fix": "Subplots में हर chart को उसके axes पर नाम दीजिए: `ax1.set_title(...)`, `ax2.set_title(...)`।"},
        {"mistake": "Lines plot होने से पहले `plt.legend()` call करना", "see": "खाली legend, या कोई legend नहीं", "fix": "पहले हर line को उसके `label=` के साथ plot कीजिए, फिर `plt.legend()`।"},
        {"mistake": "छोटे effect को बड़ा दिखाने के लिए y axis काटना", "see": "नाटकीय chart जो गुमराह करता है। Promotional material में यह marketing code तोड़ता है", "fix": "`plt.ylim()` से वह range चुनिए जो बदलाव का असली आकार दिखाए, और numbers में बताइए कि वह कितना है।"},
    ],
    "tasks": [
        {"title": "Chart को नाम दीजिए", "md": "Title `Stability at 25 °C` और axis labels `Month` और `Assay (%)` जोड़िए। Program की आखिरी lines उन्हें chart से वापस पढ़ती हैं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.title(\"Stability at 25 °C\")", "plt.xlabel(\"Month\") और plt.ylabel(\"Assay (%)\"), उन्हें वापस पढ़ने वाली lines से पहले।"]},
        {"title": "कौन-सा room कौन-सा?", "md": "दोनों lines को labels `Room 1` और `Room 2` दीजिए, और **legend** जोड़िए। आखिरी lines chart की हर line का नाम print करती हैं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["पहले plt.plot() के अंदर label=\"Room 1\" जोड़िए, और दूसरे में label=\"Room 2\"।", "फिर plt.legend()। Labels के बिना Matplotlib lines को _child0 और _child1 नाम देता है।"],
         "solutionNote": "Room 2, Room 1 से लगभग 1.5 °C गर्म चलता है और hour 12 पर 6.9 °C तक पहुँचता है। दोनों 2–8 °C के अंदर हैं, पर Room 2 के पास margin कम है: उसका door seal और cooling unit check करने लायक।"},
        {"title": "ईमानदार y axis", "md": "y axis को **0 से 300** तक चलाइए, और **grid** जोड़िए। आखिरी line y axis की range print करती है। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.ylim(0, 300)", "plt.grid(True)। दोनों range वापस पढ़ने वाली line से पहले।"]},
        {"title": "Trend और spread, साथ-साथ", "md": "`plt.subplots(1, 2)` से **दो charts वाला एक figure** बनाइए। बायाँ: sample के सामने hardness का line plot, title `Trend`। दायाँ: hardness का **4 bins** वाला histogram, title `Spread`। फिर दोनों titles उनके बीच ` | ` के साथ print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["fig, (ax1, ax2) = plt.subplots(1, 2), फिर ax1.plot(...) और ax2.hist(hardness, bins=4)।", "ax1.set_title(\"Trend\"), ax2.set_title(\"Spread\"); print(ax1.get_title(), \"|\", ax2.get_title())"],
         "solutionNote": "दोनों views अलग सवालों के जवाब देते हैं: trend दिखाता है कि run के दौरान hardness नीचे खिसक रही है; histogram दिखाता है कि फैलाव कितना चौड़ा है। Report को आम तौर पर दोनों चाहिए।"},
    ],
    "quiz": [
        {"q": "कौन-सी line y axis को *Glucose (mg/dL)* नाम देती है?", "why": "ylabel y axis को नाम देता है; title पूरे chart को।"},
        {"q": "`plt.legend()` में `loc=\"upper right\"` क्या तय करता है?", "why": "loc legend की जगह तय करता है; \"best\" से Matplotlib सबसे खाली जगह चुनता है।"},
        {"q": "182 से 127 तक की गिरावट वाले chart पर `plt.ylim(0, 200)` क्यों?", "why": "Automatic zoom बदलाव को बढ़ा-चढ़ाकर दिखा सकता है। 0 से शुरू करने पर उसका असली आकार दिखता है।"},
        {"q": "`plt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 175), arrowprops={\"arrowstyle\": \"->\"})` क्या बनाता है?", "why": "xytext वह जगह है जहाँ note जाता है; xy वह point है जिसकी ओर arrow इशारा करता है।"},
        {"q": "`fig, (ax1, ax2) = plt.subplots(1, 2)` के बाद बाएँ chart को title कैसे दें?", "why": "Axes methods आगे set_ लगाते हैं: set_title, set_xlabel, set_ylabel। ax1.title(...) TypeError देता है।"},
        {"q": "Patient की readings का chart college project में जा रहा है। उस पर patient का नाम कैसे हो?", "why": "Care के बाहर use होने वाला patient data patient की पहचान नहीं बताना चाहिए। Code chart को उपयोगी और private दोनों रखता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 5.3 · Labels, titles और legends",
        "children": [
            {"label": "नाम", "children": [{"label": "plt.title(fontsize=)"}, {"label": "xlabel / ylabel"}, {"label": "Brackets में units"}]},
            {"label": "Legend", "children": [{"label": "label=\"...\""}, {"label": "plt.legend(loc=)"}, {"label": "Plots के बाद"}]},
            {"label": "Axes", "children": [{"label": "plt.ylim() / xlim()"}, {"label": "plt.xticks()"}, {"label": "plt.grid()"}]},
            {"label": "Notes", "children": [{"label": "plt.annotate()"}, {"label": "plt.text()"}, {"label": "plt.axhspan()"}]},
            {"label": "Subplots", "children": [{"label": "fig, (ax1, ax2)"}, {"label": "ax.set_title()"}, {"label": "plt.tight_layout()"}]},
        ],
    },
    "summary": [
        "`plt.title()`, `plt.xlabel()` और `plt.ylabel()` chart और उसकी axes को नाम देते हैं; हर axis label में उसकी unit होती है।",
        "हर line को `label=` दीजिए, फिर plots के बाद `plt.legend(loc=...)`; legend वहाँ रखिए जहाँ कोई data न ढके।",
        "`plt.ylim()` ईमानदार range तय करता है, `plt.xticks()` ticks रखता है और `plt.grid()` values पढ़ने में मदद करता है। Chart को effect बढ़ा-चढ़ाकर नहीं दिखाना चाहिए।",
        "`plt.annotate()` घटनाओं की ओर इशारा करता है, `plt.text()` notes लिखता है और `plt.axhspan()` target band shade करता है।",
        "`fig, (ax1, ax2) = plt.subplots(1, 2)` एक figure में दो charts रखता है; हर एक को `ax.set_title()`, `ax.set_xlabel()` से label कीजिए, और `plt.tight_layout()` से खत्म कीजिए।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "Chart ತಾನೇ ನಿಲ್ಲಬೇಕು",
        "md": "ಒಬ್ಬ clinical pharmacist doctor ಗೆ patient ನ blood glucose chart ಕಳಿಸುತ್ತಾರೆ. ಎರಡು lines ಕೆಳಗೆ ಇಳಿಯುತ್ತವೆ. Doctor ಕೇಳುತ್ತಾರೆ: ಯಾವ line fasting? Units ಏನು? Target band 80–130 ಆ, 70–180 ಆ? Dose ಯಾವಾಗ ಬದಲಾಯಿತು?\n\nChart ತಾನೇ ಈ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸದಿದ್ದರೆ, ಅದು ಸೋತಿದೆ — ಮತ್ತು healthcare ನಲ್ಲಿ ತಪ್ಪಾಗಿ ಓದಿದ chart ತಪ್ಪು dose ಆಗಬಹುದು. Record, report ಅಥವಾ meeting ಗೆ ಹೋಗುವ chart ನಲ್ಲಿ reader ಗೆ ಬೇಕಾದ ಎಲ್ಲವೂ ಇರಬೇಕು: **title**, **units ಜೊತೆ axis labels**, ಪ್ರತಿ line ಗೆ **legend**, ಪ್ರಾಮಾಣಿಕ **axis range**, ಮತ್ತು ಮುಖ್ಯ ಘಟನೆಗಳ **notes**.\n\nಈ lesson ಇವೆಲ್ಲವನ್ನೂ ಸೇರಿಸುತ್ತೆ, ಮತ್ತು ಕೊನೆಯಲ್ಲಿ **ಒಂದು figure ನಲ್ಲಿ ಹಲವು charts** ಇಡುತ್ತೆ — ಹೆಚ್ಚಿನ ನಿಜವಾದ reports ನ layout.",
    },
    "learn": [
        "Chart ಮತ್ತು ಅದರ axes ಗೆ units ಜೊತೆ ಹೆಸರು ಕೊಡುವುದು ಹೇಗೆ: **plt.title()**, **plt.xlabel()**, **plt.ylabel()** ಮತ್ತು **fontsize**",
        "**plt.legend(loc=...)** ಇಂದ **legend** ಎಲ್ಲಿಡುವುದು",
        "**plt.ylim()** ಇಂದ ಪ್ರಾಮಾಣಿಕ axis range, **plt.xticks()** ಇಂದ ticks, ಮತ್ತು **grid** ಸೇರಿಸುವುದು ಹೇಗೆ",
        "**plt.annotate()**, **plt.text()** ಮತ್ತು **plt.axhspan()** ಇಂದ ಘಟನೆಗಳು ಮತ್ತು targets ಗುರುತಿಸುವುದು, ಮತ್ತು **plt.subplots()** ಇಂದ ಒಂದು figure ನಲ್ಲಿ ಹಲವು charts ಇಡುವುದು ಹೇಗೆ",
    ],
    "explanation": [
        {
            "heading": "Title ಮತ್ತು axis labels",
            "md": "Record ನ ಪ್ರತಿ chart ಗೆ ಮೂರು ಹೆಸರು ಬೇಕು: chart ಏನು, ಮತ್ತು ಪ್ರತಿ axis ಏನನ್ನು measure ಮಾಡುತ್ತೆ, **ಅದರ unit ಜೊತೆ**.\n\n" + E.C_TITLE + "\n" + E.O_TITLE + "\n" + E.img("s1", "14 ದಿನಗಳಲ್ಲಿ 182 ಇಂದ 127 ಕ್ಕೆ ಇಳಿಯುವ fasting glucose ನ line plot, ದೊಡ್ಡ title ಮತ್ತು labelled axes ಜೊತೆ") + "\n\n`plt.title()` chart ಮೇಲೆ ಹೆಸರು ಇಡುತ್ತೆ. `fontsize=14` ಅದನ್ನು ದೊಡ್ಡದು ಮಾಡುತ್ತೆ; default 12. `plt.xlabel()` ಮತ್ತು `plt.ylabel()` axes ಗೆ ಹೆಸರು ಕೊಡುತ್ತವೆ. *Glucose (mg/dL)* ಮುಖ್ಯ: mmol/L ನಲ್ಲಿ report ಮಾಡುವ lab ನ reader ಇಲ್ಲದಿದ್ದರೆ ಪ್ರತಿ number ಅನ್ನು 18 ಪಟ್ಟು ತಪ್ಪಾಗಿ ಓದುತ್ತಾರೆ.\n\n`fasting[:7]` ಮೊದಲ ವಾರ ಮತ್ತು `fasting[7:]` ಎರಡನೆಯದು, list slices. Mean 171.6 ಇಂದ 138.0 mg/dL ಗೆ ಇಳಿಯಿತು.",
            "callout": {"title": "Patient privacy", "md": "Title patient ಅನ್ನು code ಇಂದ ಹೇಳುತ್ತೆ, *P-017*, ಹೆಸರಿನಿಂದ ಅಲ್ಲ. Ward ಇಂದ ಹೊರಗೆ ಹೋಗುವ chart — report, presentation ಅಥವಾ project ನಲ್ಲಿ — patient ಅನ್ನು ಗುರುತಿಸಬಾರದು. Codes ಅನ್ನು ಹೆಸರುಗಳಿಗೆ ಜೋಡಿಸುವ key ಅನ್ನು hospital records ನಲ್ಲಿ ಮಾತ್ರ ಇಡಿ."},
        },
        {
            "heading": "Legends: label= ಮತ್ತು loc=",
            "md": "ಎರಡು lines ಗೆ legend ಬೇಕು. `label=` ಮತ್ತು `plt.legend()` ಅನ್ನು 5.1 ರಲ್ಲಿ ನೋಡಿದ್ದೀರಿ; `loc=` box ಎಲ್ಲಿ ಹೋಗಬೇಕು ಎಂದು ಆರಿಸುತ್ತೆ.\n\n" + E.C_LEGEND + "\n" + E.O_LEGEND + "\n" + E.img("s2", "ಎರಡು lines, fasting ಮತ್ತು meal ಆದ 2 ಗಂಟೆ ನಂತರ, ಮೇಲೆ ಬಲಭಾಗದಲ್ಲಿ ಅವುಗಳ ಹೆಸರಿನ legend box") + "\n\nಎರಡೂ lines ಎಡದಲ್ಲಿ ಎತ್ತರದಲ್ಲಿ ಶುರುವಾಗಿ ಬಲಕ್ಕೆ ಇಳಿಯುತ್ತವೆ, ಹಾಗಾಗಿ **ಮೇಲಿನ ಬಲ** ಮೂಲೆ ಖಾಲಿ: legend ಅಲ್ಲಿ ಹೋಗುತ್ತೆ ಮತ್ತು ಯಾವ data ವನ್ನೂ ಮುಚ್ಚುವುದಿಲ್ಲ. ಇತರ ಜಾಗಗಳು: `\"upper left\"`, `\"lower left\"`, `\"lower right\"`, `\"center\"`, ಮತ್ತು `\"best\"`, ಇದರಿಂದ Matplotlib ಅತ್ಯಂತ ಖಾಲಿ ಮೂಲೆ ಹುಡುಕುತ್ತೆ.\n\nLabel ಅನ್ನು reader ನೋಡುತ್ತಾರೆ, ಹಾಗಾಗಿ reader ಗಾಗಿ ಬರೆಯಿರಿ: *2 h after a meal*, *pp* ಅಥವಾ *line2* ಅಲ್ಲ. ಹದಿನಾಲ್ಕರಲ್ಲಿ ಹನ್ನೊಂದು post-meal readings 180 mg/dL ಗಿಂತ ಮೇಲಿವೆ, ಹಾಗಾಗಿ meals ನಂತರದ patient ನ control ಗೆ ಇನ್ನೂ ಕೆಲಸ ಬೇಕು.",
            "callout": {"title": "Legend ಕೊನೆಯಲ್ಲಿ", "md": "ಎಲ್ಲ `plt.plot()` lines ನಂತರ `plt.legend()` ಕರೆಯಿರಿ. ಅದು ಓಡುವ ಸಮಯದಲ್ಲಿ ಇರುವ labels ಅನ್ನು ಒಟ್ಟುಗೂಡಿಸುತ್ತೆ; ಅದರ ನಂತರ plot ಆದ line legend ಇಂದ ಬಿಟ್ಟುಹೋಗುತ್ತೆ."},
        },
        {
            "heading": "ಪ್ರಾಮಾಣಿಕ axes: ylim, xticks ಮತ್ತು grid",
            "md": "Matplotlib y axis ಅನ್ನು data ಮೇಲೆ zoom ಮಾಡುತ್ತೆ (5.1 ರಲ್ಲಿ ನೋಡಿದ್ದು). ಇದರಿಂದ ಸಣ್ಣ ಬದಲಾವಣೆ ದೊಡ್ಡದಾಗಿ ಕಾಣಬಹುದು. `plt.ylim()` ಇಂದ range ನೀವೇ ನಿಗದಿ ಮಾಡಿ.\n\n" + E.C_RANGE + "\n" + E.O_RANGE + "\n" + E.img("s3", "0 ಇಂದ 200 ರ y axis ಮೇಲೆ fasting line, x axis ಮೇಲೆ ಪ್ರತಿ ದಿನ ಗುರುತು, ಮತ್ತು ತಿಳಿ grid") + "\n\n- `plt.ylim(0, 200)` y axis ಅನ್ನು 0 ಇಂದ 200 ವರೆಗೆ ಓಡಿಸುತ್ತೆ, ಹಾಗಾಗಿ ಇಳಿತ ತನ್ನ ನಿಜವಾದ ಗಾತ್ರದಲ್ಲಿ ಕಾಣುತ್ತೆ: 55 mg/dL, ಸುಮಾರು 30%. ನಿಜವಾದ ಮತ್ತು ಮುಖ್ಯ ಸುಧಾರಣೆ, ಆದರೆ zoomed axis ತೋರಿಸುತ್ತಿದ್ದ ಧುಮುಕುವಿಕೆ ಅಲ್ಲ.\n- `plt.xticks(days)` ಪ್ರತಿ ದಿನ, 1 ಇಂದ 14, ಕ್ಕೆ tick ಇಡುತ್ತೆ, Matplotlib ನ ಪ್ರತಿ ಎರಡನೇ ದಿನದ ಆಯ್ಕೆಯ ಬದಲು.\n- `plt.grid(True, alpha=0.3)` values ಓದಲು ತಿಳಿ grid lines ಸೇರಿಸುತ್ತೆ; `alpha` ಅವು ಎಷ್ಟು ಪಾರದರ್ಶಕ ಎಂದು ಹೇಳುತ್ತೆ, 0 (ಕಾಣದು) ಇಂದ 1 ವರೆಗೆ.\n\n`plt.xlim()` x axis ಗೆ `ylim` ತರಹವೇ ಮಾಡುತ್ತೆ.",
            "callout": {"title": "ದಾರಿ ತಪ್ಪಿಸುವ charts", "md": "y axis ಅನ್ನು data ಕೆಳಗೆ ಸ್ವಲ್ಪವೇ ಶುರು ಮಾಡಿದರೆ, ವ್ಯತ್ಯಾಸ ಕೆಲವೇ percent ಇದ್ದರೂ ಒಂದು drug placebo ಗಿಂತ ಎರಡು ಪಟ್ಟು ಉತ್ತಮ ಕಾಣಬಹುದು. ಭಾರತದಲ್ಲಿ drug promotion ಒಂದು marketing code (UCPMP) ಇಂದ ನಡೆಯುತ್ತೆ, ಅದು claims ನಿಖರ ಮತ್ತು ದಾರಿ ತಪ್ಪಿಸದಂತೆ ಇರಬೇಕು ಎನ್ನುತ್ತೆ, ಮತ್ತು chart ಕೂಡ ಒಂದು claim. Effect ನ ನಿಜವಾದ ಗಾತ್ರ ತೋರಿಸುವ axis range ಆರಿಸಿ, ಮತ್ತು ಅದನ್ನು ಹೇಳಿ."},
        },
        {
            "heading": "Chart ಮೇಲೆ notes: annotate, text ಮತ್ತು axhspan",
            "md": "ಈ chart ನ ಅತ್ಯಂತ ಮುಖ್ಯ ಸಂಗತಿ ಒಂದು number ಅಲ್ಲ: day 8 ರಂದು dose ದುಪ್ಪಟ್ಟಾಯಿತು. ಅದನ್ನು chart ಮೇಲೆ ಇಡಿ.\n\n" + E.C_NOTE + "\n" + E.O_NOTE + "\n" + E.img("s4", "Fasting line, 80 ಇಂದ 130 ವರೆಗೆ ಹಸಿರು band, band ಹೆಸರಿಸುವ note, ಮತ್ತು day 8 ರಲ್ಲಿ Dose 1000 mg ಎಂಬ arrow") + "\n\n- `plt.axhspan(80, 130, ...)` 80 ಇಂದ 130 ವರೆಗೆ horizontal **band** shade ಮಾಡುತ್ತೆ: fasting target. `alpha=0.15` ಅದನ್ನು ತಿಳಿಯಾಗಿ, line ಹಿಂದೆ ಇಡುತ್ತೆ.\n- `plt.text(1, 85, \"...\")` text ಬರೆಯುತ್ತೆ, ಅದರ ಎಡ ತುದಿ x = 1, y = 85 ರಲ್ಲಿ.\n- `plt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 175), arrowprops=...)` note ಅನ್ನು `xytext` ನಲ್ಲಿ ಬರೆದು point `xy` ಗೆ arrow ಬರೆಯುತ್ತೆ. `arrowprops` arrow settings ನ dictionary; `{\"arrowstyle\": \"->\"}` ಸಾದಾ arrow.\n\nಈಗ ಕಥೆ ನೇರವಾಗಿ chart ಇಂದ ಓದಲ್ಪಡುತ್ತೆ: readings ನಿಧಾನವಾಗಿ ಇಳಿಯುತ್ತಿದ್ದವು, day 8 ರಂದು dose ಏರಿತು, ಮತ್ತು days 13 ಮತ್ತು 14 ರ ಹೊತ್ತಿಗೆ fasting glucose target ಒಳಗಿದೆ.",
            "callout": {"title": "Annotation", "md": "**Annotation** chart ಮೇಲೆ ಒಂದು ಜಾಗವನ್ನು ತೋರಿಸುವ note: `plt.annotate(text, xy=(x, y), xytext=(tx, ty), arrowprops={\"arrowstyle\": \"->\"})`. Data ವನ್ನು ವಿವರಿಸುವ ಘಟನೆಗಳಿಗೆ ಬಳಸಿ — dose change, process change, excursion."},
        },
        {
            "heading": "ಒಂದು figure ನಲ್ಲಿ ಹಲವು charts: plt.subplots()",
            "md": "Report ಸಾಮಾನ್ಯವಾಗಿ ಎರಡು views ಅನ್ನು ಪಕ್ಕ ಪಕ್ಕ ಇಡುತ್ತೆ. `plt.subplots()` ಹಲವು **axes** ಇರುವ ಒಂದು **figure** ಮಾಡುತ್ತೆ — ಪ್ರತಿ chart ಗೆ ಒಂದು.\n\n" + E.C_SUB + "\n" + E.O_SUB + "\n" + E.img("s5", "ಎರಡು charts ಇರುವ ಒಂದು figure: ಎಡಕ್ಕೆ ದಿನ-ದಿನದ line, ಬಲಕ್ಕೆ week 1 ಮತ್ತು week 2 ನ box plots") + "\n\n`plt.subplots(1, 2, figsize=(10, 4))` 2 charts ನ 1 row ಮಾಡುತ್ತೆ, 10 by 4 inch figure ನಲ್ಲಿ. ಅದು figure ಮತ್ತು axes ಕೊಡುತ್ತೆ, ಅವು `fig`, `ax1` ಮತ್ತು `ax2` ಗೆ unpack ಆಗುತ್ತವೆ.\n\nಪ್ರತಿ axes object ಗೆ ತನ್ನದೇ methods. ಹೆಚ್ಚಿನವು `plt` functions ಏ, ಮುಂದೆ `set_` ಜೊತೆ: `ax1.set_title()`, `ax1.set_xlabel()`, `ax1.set_ylabel()`, `ax1.set_ylim()`. Drawing ನವು ತಮ್ಮ ಹೆಸರು ಉಳಿಸಿಕೊಳ್ಳುತ್ತವೆ: `ax1.plot()`, `ax2.hist()`, `ax2.boxplot()`, `ax2.legend()`.\n\n`plt.tight_layout()` charts ನಡುವೆ ಜಾಗ ಬಿಡುತ್ತೆ, ಅವುಗಳ labels ಒಂದರ ಮೇಲೊಂದು ಬೀಳದಂತೆ. ಎಡದ chart ದಿನದ trend ತೋರಿಸುತ್ತೆ; ಬಲದ್ದು ವಾರಗಳನ್ನು ಹೋಲಿಸುತ್ತೆ.\n\nಒಂಟಿ chart ಗೂ ಒಂದು axes ಇದೆ: `plt.gca()`, *get current axes*, ಅದನ್ನು ಕೊಡುತ್ತೆ. Tasks ನಿಮ್ಮ labels ಅನ್ನು ಇದರಿಂದ ಹಿಂದೆ ಓದುತ್ತವೆ: `plt.gca().get_title()`.",
            "callout": {"title": "Figure ಮತ್ತು axes", "md": "**Figure** ಇಡೀ ಚಿತ್ರ; ಪ್ರತಿ **axes** ಅದರೊಳಗಿನ ಒಂದು chart, ತನ್ನದೇ x ಮತ್ತು y axis ಜೊತೆ. `fig, (ax1, ax2) = plt.subplots(1, 2)` ಪಕ್ಕ ಪಕ್ಕ ಎರಡು axes ಇರುವ figure ಮಾಡುತ್ತೆ; `plt.subplots(2, 1)` ಅವನ್ನು ಮೇಲೆ-ಕೆಳಗೆ ಇಡುತ್ತೆ."},
        },
    ],
    "walkthrough": {
        "intro": "ಎಲ್ಲವೂ ಒಂದು chart ನಲ್ಲಿ: patient ನ ಎರಡು ವಾರದ glucose readings, title, labelled axes, legend, ಪ್ರಾಮಾಣಿಕ range, target band ಮತ್ತು dose change ಗುರುತಿನ ಜೊತೆ.",
        "plot": {"alt": "0 ಇಂದ 260 axis ಮೇಲೆ 14 ದಿನಗಳಲ್ಲಿ ಇಳಿಯುವ ಎರಡು glucose lines, 80 ಇಂದ 130 ವರೆಗೆ ಹಸಿರು target band, day 8 ರಲ್ಲಿ Dose 1000 mg arrow, title, labelled axes, grid ಮತ್ತು ಕೆಳಗಿನ ಎಡದಲ್ಲಿ legend"},
        "keyTerms": [
            {"meaning": "Chart ನ ಹೆಸರು, ಅದರ ಮೇಲೆ, ಆರಿಸಿದ size ನಲ್ಲಿ."},
            {"meaning": "Legend, ನೀವು ಆರಿಸಿದ ಮೂಲೆಯಲ್ಲಿ (\"best\" ಇಂದ Matplotlib ಆರಿಸುತ್ತೆ)."},
            {"meaning": "y axis ನ range, ಮತ್ತು x axis ticks ಎಲ್ಲಿರಬೇಕು."},
            {"meaning": "Values ಓದಲು ತಿಳಿ grid lines."},
            {"meaning": "ಒಂದು ಜಾಗವನ್ನು ತೋರಿಸುವ arrow ಇರುವ note."},
            {"meaning": "Shade ಮಾಡಿದ horizontal band: ಒಂದು target range."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors axes objects ಇಂದ ಬರುತ್ತವೆ, plt.subplots() ಇಂದ ಮಾಡಿದ figure ಒಳಗಿನ charts.",
        "examples": [
            {"title": "ax.set_title() ಬದಲು ax.title() ಕರೆಯುವುದು", "md": "Axes ಮೇಲೆ `title` function ಅಲ್ಲ: ಅದು title ನ text object, ಹಾಗಾಗಿ ಅದನ್ನು ಕರೆದರೆ fail ಆಗುತ್ತೆ. Function `ax.set_title(\"Fasting glucose\")`. `ax.set_xlabel()`, `ax.set_ylabel()` ಮತ್ತು `ax.set_ylim()` ಗೂ ಇದೇ."},
            {"title": "ಮಾಡಿದ್ದಕ್ಕಿಂತ ಹೆಚ್ಚು charts unpack ಮಾಡುವುದು", "md": "`plt.subplots(1, 2)` 2 charts ಮಾಡುತ್ತೆ, ಆದರೆ brackets 3 ಹೆಸರು ಕೇಳುತ್ತವೆ. ಹೊಂದಿಸಿ: `fig, (ax1, ax2) = plt.subplots(1, 2)`, ಅಥವಾ `plt.subplots(1, 3)` ಕೇಳಿ."},
        ],
    },
    "mistakes": [
        {"mistake": "Units ಇಲ್ಲದ axis labels: `plt.ylabel(\"Glucose\")`", "see": "Error ಇಲ್ಲ, ಆದರೆ reader ಗೆ mg/dL ಮತ್ತು mmol/L ವ್ಯತ್ಯಾಸ ತಿಳಿಯುವುದಿಲ್ಲ", "fix": "Unit ಅನ್ನು brackets ನಲ್ಲಿ ಇಡಿ: `plt.ylabel(\"Glucose (mg/dL)\")`."},
        {"mistake": "Subplots ಜೊತೆ `plt.title()` ಬಳಸುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ title ಕೊನೆಯ chart ಗೆ ಮಾತ್ರ", "fix": "Subplots ನಲ್ಲಿ ಪ್ರತಿ chart ಗೆ ಅದರ axes ಮೇಲೆ ಹೆಸರು ಕೊಡಿ: `ax1.set_title(...)`, `ax2.set_title(...)`."},
        {"mistake": "Lines plot ಆಗುವ ಮೊದಲೇ `plt.legend()` ಕರೆಯುವುದು", "see": "ಖಾಲಿ legend, ಅಥವಾ legend ಇಲ್ಲವೇ ಇಲ್ಲ", "fix": "ಮೊದಲು ಪ್ರತಿ line ಅನ್ನು ಅದರ `label=` ಜೊತೆ plot ಮಾಡಿ, ನಂತರ `plt.legend()`."},
        {"mistake": "ಸಣ್ಣ effect ದೊಡ್ಡದಾಗಿ ಕಾಣಲು y axis ಕತ್ತರಿಸುವುದು", "see": "ದಾರಿ ತಪ್ಪಿಸುವ ನಾಟಕೀಯ chart. Promotional material ನಲ್ಲಿ ಇದು marketing code ಮುರಿಯುತ್ತೆ", "fix": "`plt.ylim()` ಇಂದ ಬದಲಾವಣೆಯ ನಿಜವಾದ ಗಾತ್ರ ತೋರಿಸುವ range ಆರಿಸಿ, ಮತ್ತು ಅದು ಎಷ್ಟು ಎಂದು numbers ನಲ್ಲಿ ಹೇಳಿ."},
    ],
    "tasks": [
        {"title": "Chart ಗೆ ಹೆಸರು ಕೊಡಿ", "md": "Title `Stability at 25 °C` ಮತ್ತು axis labels `Month` ಹಾಗೂ `Assay (%)` ಸೇರಿಸಿ. Program ನ ಕೊನೆಯ lines ಅವನ್ನು chart ಇಂದ ಹಿಂದೆ ಓದುತ್ತವೆ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.title(\"Stability at 25 °C\")", "plt.xlabel(\"Month\") ಮತ್ತು plt.ylabel(\"Assay (%)\"), ಅವನ್ನು ಹಿಂದೆ ಓದುವ lines ಗಿಂತ ಮೊದಲು."]},
        {"title": "ಯಾವ room ಯಾವುದು?", "md": "ಎರಡು lines ಗೆ labels `Room 1` ಮತ್ತು `Room 2` ಕೊಟ್ಟು, **legend** ಸೇರಿಸಿ. ಕೊನೆಯ lines chart ನ ಪ್ರತಿ line ನ ಹೆಸರು print ಮಾಡುತ್ತವೆ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["ಮೊದಲ plt.plot() ಒಳಗೆ label=\"Room 1\", ಎರಡನೆಯದರಲ್ಲಿ label=\"Room 2\" ಸೇರಿಸಿ.", "ನಂತರ plt.legend(). Labels ಇಲ್ಲದಿದ್ದರೆ Matplotlib lines ಗೆ _child0 ಮತ್ತು _child1 ಎಂದು ಹೆಸರಿಡುತ್ತೆ."],
         "solutionNote": "Room 2, Room 1 ಗಿಂತ ಸುಮಾರು 1.5 °C ಬಿಸಿಯಾಗಿ ಓಡುತ್ತೆ ಮತ್ತು hour 12 ರಲ್ಲಿ 6.9 °C ತಲುಪುತ್ತೆ. ಎರಡೂ 2–8 °C ಒಳಗೆ, ಆದರೆ Room 2 ಗೆ margin ಕಡಿಮೆ: ಅದರ door seal ಮತ್ತು cooling unit check ಮಾಡಬೇಕಾದ್ದು."},
        {"title": "ಪ್ರಾಮಾಣಿಕ y axis", "md": "y axis ಅನ್ನು **0 ಇಂದ 300** ವರೆಗೆ ಓಡಿಸಿ, ಮತ್ತು **grid** ಸೇರಿಸಿ. ಕೊನೆಯ line y axis ನ range print ಮಾಡುತ್ತೆ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.ylim(0, 300)", "plt.grid(True). ಎರಡೂ range ಹಿಂದೆ ಓದುವ line ಗಿಂತ ಮೊದಲು."]},
        {"title": "Trend ಮತ್ತು spread, ಪಕ್ಕ ಪಕ್ಕ", "md": "`plt.subplots(1, 2)` ಇಂದ **ಎರಡು charts ಇರುವ ಒಂದು figure** ಮಾಡಿ. ಎಡ: sample ಎದುರು hardness ನ line plot, title `Trend`. ಬಲ: hardness ನ **4 bins** histogram, title `Spread`. ನಂತರ ಎರಡು titles ಅನ್ನು ನಡುವೆ ` | ` ಜೊತೆ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["fig, (ax1, ax2) = plt.subplots(1, 2), ನಂತರ ax1.plot(...) ಮತ್ತು ax2.hist(hardness, bins=4).", "ax1.set_title(\"Trend\"), ax2.set_title(\"Spread\"); print(ax1.get_title(), \"|\", ax2.get_title())"],
         "solutionNote": "ಎರಡು views ಬೇರೆ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತವೆ: trend run ಉದ್ದಕ್ಕೂ hardness ಕೆಳಗೆ ಜಾರುತ್ತಿದೆ ಎಂದು ತೋರಿಸುತ್ತೆ; histogram ಹರಡುವಿಕೆ ಎಷ್ಟು ಅಗಲ ಎಂದು ತೋರಿಸುತ್ತೆ. Report ಗೆ ಸಾಮಾನ್ಯವಾಗಿ ಎರಡೂ ಬೇಕು."},
    ],
    "quiz": [
        {"q": "ಯಾವ line y axis ಗೆ *Glucose (mg/dL)* ಎಂದು ಹೆಸರು ಕೊಡುತ್ತೆ?", "why": "ylabel y axis ಗೆ ಹೆಸರು ಕೊಡುತ್ತೆ; title ಇಡೀ chart ಗೆ."},
        {"q": "`plt.legend()` ನಲ್ಲಿ `loc=\"upper right\"` ಏನು ನಿಗದಿ ಮಾಡುತ್ತೆ?", "why": "loc legend ನ ಜಾಗ ನಿಗದಿ ಮಾಡುತ್ತೆ; \"best\" ಇಂದ Matplotlib ಅತ್ಯಂತ ಖಾಲಿ ಜಾಗ ಆರಿಸುತ್ತೆ."},
        {"q": "182 ಇಂದ 127 ರ ಇಳಿತದ chart ಮೇಲೆ `plt.ylim(0, 200)` ಯಾಕೆ?", "why": "Automatic zoom ಬದಲಾವಣೆಯನ್ನು ಉತ್ಪ್ರೇಕ್ಷಿಸಬಹುದು. 0 ಇಂದ ಶುರು ಮಾಡಿದರೆ ಅದರ ನಿಜವಾದ ಗಾತ್ರ ಕಾಣುತ್ತೆ."},
        {"q": "`plt.annotate(\"Dose 1000 mg\", xy=(8, 152), xytext=(9, 175), arrowprops={\"arrowstyle\": \"->\"})` ಏನು ಬರೆಯುತ್ತೆ?", "why": "xytext note ಹೋಗುವ ಜಾಗ; xy arrow ತೋರಿಸುವ point."},
        {"q": "`fig, (ax1, ax2) = plt.subplots(1, 2)` ನಂತರ ಎಡದ chart ಗೆ title ಹೇಗೆ?", "why": "Axes methods ಮುಂದೆ set_ ಹಾಕುತ್ತವೆ: set_title, set_xlabel, set_ylabel. ax1.title(...) TypeError ಕೊಡುತ್ತೆ."},
        {"q": "Patient readings ನ chart college project ಗೆ ಹೋಗುತ್ತಿದೆ. ಅದರ ಮೇಲೆ patient ಅನ್ನು ಹೇಗೆ ಹೆಸರಿಸಬೇಕು?", "why": "Care ಹೊರಗೆ ಬಳಸುವ patient data patient ಅನ್ನು ಗುರುತಿಸಬಾರದು. Code chart ಅನ್ನು ಉಪಯುಕ್ತ ಮತ್ತು private ಆಗಿ ಇಡುತ್ತೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 5.3 · Labels, titles ಮತ್ತು legends",
        "children": [
            {"label": "ಹೆಸರುಗಳು", "children": [{"label": "plt.title(fontsize=)"}, {"label": "xlabel / ylabel"}, {"label": "Brackets ನಲ್ಲಿ units"}]},
            {"label": "Legend", "children": [{"label": "label=\"...\""}, {"label": "plt.legend(loc=)"}, {"label": "Plots ನಂತರ"}]},
            {"label": "Axes", "children": [{"label": "plt.ylim() / xlim()"}, {"label": "plt.xticks()"}, {"label": "plt.grid()"}]},
            {"label": "Notes", "children": [{"label": "plt.annotate()"}, {"label": "plt.text()"}, {"label": "plt.axhspan()"}]},
            {"label": "Subplots", "children": [{"label": "fig, (ax1, ax2)"}, {"label": "ax.set_title()"}, {"label": "plt.tight_layout()"}]},
        ],
    },
    "summary": [
        "`plt.title()`, `plt.xlabel()` ಮತ್ತು `plt.ylabel()` chart ಮತ್ತು ಅದರ axes ಗೆ ಹೆಸರು ಕೊಡುತ್ತವೆ; ಪ್ರತಿ axis label ನಲ್ಲಿ ಅದರ unit ಇರುತ್ತೆ.",
        "ಪ್ರತಿ line ಗೆ `label=` ಕೊಡಿ, ನಂತರ plots ಆದ ಮೇಲೆ `plt.legend(loc=...)`; legend ಅನ್ನು data ಮುಚ್ಚದ ಜಾಗದಲ್ಲಿ ಇಡಿ.",
        "`plt.ylim()` ಪ್ರಾಮಾಣಿಕ range ನಿಗದಿ ಮಾಡುತ್ತೆ, `plt.xticks()` ticks ಇಡುತ್ತೆ ಮತ್ತು `plt.grid()` values ಓದಲು ಸಹಾಯ ಮಾಡುತ್ತೆ. Chart effect ಅನ್ನು ಉತ್ಪ್ರೇಕ್ಷಿಸಬಾರದು.",
        "`plt.annotate()` ಘಟನೆಗಳನ್ನು ತೋರಿಸುತ್ತೆ, `plt.text()` notes ಬರೆಯುತ್ತೆ ಮತ್ತು `plt.axhspan()` target band shade ಮಾಡುತ್ತೆ.",
        "`fig, (ax1, ax2) = plt.subplots(1, 2)` ಒಂದು figure ನಲ್ಲಿ ಎರಡು charts ಇಡುತ್ತೆ; ಪ್ರತಿಯೊಂದನ್ನು `ax.set_title()`, `ax.set_xlabel()` ಇಂದ label ಮಾಡಿ, `plt.tight_layout()` ಇಂದ ಮುಗಿಸಿ.",
    ],
}

NARR = {
    "hi": [
        "यह program patient के दो हफ़्ते के glucose readings को ऐसा chart बनाता है जिसे doctor अपने आप पढ़ सकें।",
        "Data: दिन एक से चौदह, fasting readings, और meal के दो घंटे बाद की readings। Patient एक code है, P शून्य एक सात।",
        "दो lines, हर एक का अपना marker और legend के लिए label।",
        "अस्सी से एक सौ तीस तक हल्का हरा band: fasting target। इसका भी label है, इसलिए यह legend में आता है।",
        "Day आठ की ओर इशारा करता arrow, note के साथ: dose एक हज़ार milligram। Statement अगली line में जारी है।",
        "Title, और दोनों axes units के साथ नामित।",
        "y axis शून्य से, ताकि गिरावट अपने असली आकार में दिखे, और हर दिन का एक tick।",
        "हल्का grid, और legend खाली नीचे बाएँ कोने में।",
        "Legend में तीन entries: दो lines और target band।",
        "Chart। Dose change के बाद दोनों lines गिरती हैं, और आखिरी दो दिनों तक fasting line हरे band के अंदर है।",
        "हर हफ़्ते की mean fasting reading, slices से: पहले सात दिन और आखिरी सात।",
        "पहला हफ़्ता, एक सौ इकहत्तर point छह।",
        "दूसरा हफ़्ता, एक सौ अड़तीस।",
        "तैंतीस point छह milligram per decilitre की गिरावट। Chart बताता है कब हुई; numbers बताते हैं कितनी।",
    ],
    "kn": [
        "ಈ program patient ನ ಎರಡು ವಾರದ glucose readings ಅನ್ನು doctor ತಾನೇ ಓದಬಲ್ಲ chart ಆಗಿ ಮಾಡುತ್ತೆ.",
        "Data: ದಿನ ಒಂದರಿಂದ ಹದಿನಾಲ್ಕು, fasting readings, ಮತ್ತು meal ಆದ ಎರಡು ಗಂಟೆ ನಂತರದ readings. Patient ಒಂದು code, P ಸೊನ್ನೆ ಒಂದು ಏಳು.",
        "ಎರಡು lines, ಪ್ರತಿಯೊಂದಕ್ಕೂ ತನ್ನದೇ marker ಮತ್ತು legend ಗಾಗಿ label.",
        "ಎಂಬತ್ತರಿಂದ ನೂರ ಮೂವತ್ತರವರೆಗೆ ತಿಳಿ ಹಸಿರು band: fasting target. ಇದಕ್ಕೂ label ಇದೆ, ಹಾಗಾಗಿ ಇದು legend ನಲ್ಲಿ ಬರುತ್ತೆ.",
        "Day ಎಂಟನ್ನು ತೋರಿಸುವ arrow, note ಜೊತೆ: dose ಸಾವಿರ milligram. Statement ಮುಂದಿನ line ನಲ್ಲಿ ಮುಂದುವರಿಯುತ್ತೆ.",
        "Title, ಮತ್ತು ಎರಡೂ axes units ಜೊತೆ ಹೆಸರಿಸಲಾಗಿದೆ.",
        "y axis ಸೊನ್ನೆಯಿಂದ, ಇಳಿತ ತನ್ನ ನಿಜವಾದ ಗಾತ್ರದಲ್ಲಿ ಕಾಣುವಂತೆ, ಮತ್ತು ಪ್ರತಿ ದಿನಕ್ಕೆ ಒಂದು tick.",
        "ತಿಳಿ grid, ಮತ್ತು legend ಖಾಲಿ ಕೆಳಗಿನ ಎಡ ಮೂಲೆಯಲ್ಲಿ.",
        "Legend ನಲ್ಲಿ ಮೂರು entries: ಎರಡು lines ಮತ್ತು target band.",
        "Chart. Dose change ನಂತರ ಎರಡೂ lines ಇಳಿಯುತ್ತವೆ, ಮತ್ತು ಕೊನೆಯ ಎರಡು ದಿನಗಳ ಹೊತ್ತಿಗೆ fasting line ಹಸಿರು band ಒಳಗಿದೆ.",
        "ಪ್ರತಿ ವಾರದ mean fasting reading, slices ಇಂದ: ಮೊದಲ ಏಳು ದಿನ ಮತ್ತು ಕೊನೆಯ ಏಳು.",
        "ಮೊದಲ ವಾರ, ನೂರ ಎಪ್ಪತ್ತೊಂದು point ಆರು.",
        "ಎರಡನೇ ವಾರ, ನೂರ ಮೂವತ್ತೆಂಟು.",
        "ಮೂವತ್ತಮೂರು point ಆರು milligram per decilitre ಇಳಿತ. ಯಾವಾಗ ಆಯಿತು ಎಂದು chart ಹೇಳುತ್ತೆ; ಎಷ್ಟು ಎಂದು numbers ಹೇಳುತ್ತವೆ.",
    ],
}

ANIM = {
    "hi": [
        "Doctor को सिर्फ़ दो lines वाला chart मिलता है। उसे अपने आप पढ़ने के लिए क्या चाहिए?",
        "पहले, नाम। Title बताता है chart क्या है। Axis labels बताते हैं क्या measure हुआ, units के साथ।",
        "दूसरा, key। हर line को label मिलता है, और legend दिखाता है कौन-सा रंग कौन-सा है।",
        "तीसरा, कहानी। Shaded band target दिखाता है, और arrow उस दिन को mark करता है जब dose बदला।",
        "नाम, key और कहानी। अब chart doctor के सवालों का जवाब देता है, बिना किसी के पास खड़े हुए।",
    ],
    "kn": [
        "Doctor ಗೆ ಕೇವಲ ಎರಡು lines ಇರುವ chart ಸಿಗುತ್ತೆ. ಅದನ್ನು ತಾವೇ ಓದಲು ಅವರಿಗೆ ಏನು ಬೇಕು?",
        "ಮೊದಲು, ಹೆಸರುಗಳು. Title chart ಏನು ಎಂದು ಹೇಳುತ್ತೆ. Axis labels ಏನು measure ಆಯಿತು ಎಂದು, units ಜೊತೆ, ಹೇಳುತ್ತವೆ.",
        "ಎರಡನೆಯದು, key. ಪ್ರತಿ line ಗೆ label ಸಿಗುತ್ತೆ, ಮತ್ತು legend ಯಾವ ಬಣ್ಣ ಯಾವುದು ಎಂದು ತೋರಿಸುತ್ತೆ.",
        "ಮೂರನೆಯದು, ಕಥೆ. Shade ಮಾಡಿದ band target ತೋರಿಸುತ್ತೆ, ಮತ್ತು arrow dose ಬದಲಾದ ದಿನ ಗುರುತಿಸುತ್ತೆ.",
        "ಹೆಸರುಗಳು, key ಮತ್ತು ಕಥೆ. ಈಗ chart ಯಾರೂ ಪಕ್ಕದಲ್ಲಿ ನಿಲ್ಲದೆ doctor ನ ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸುತ್ತೆ.",
    ],
}

if __name__ == "__main__":
    build("5-3", "anim-anatomy", T, NARR, ANIM)
