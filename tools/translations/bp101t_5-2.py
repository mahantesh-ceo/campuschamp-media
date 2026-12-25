"""Lesson 5.2 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en52", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_5-2_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

TABLE_HI = """| सवाल | Chart | Matplotlib |
|---|---|---|
| कोई value समय के साथ कैसे बदलती है? | Line plot | `plt.plot(x, y)` |
| एक measurement की values कैसे फैली हैं? | Histogram | `plt.hist(values, bins=...)` |
| क्या दो measurements साथ बदलती हैं? | Scatter plot | `plt.scatter(x, y)` |
| Groups की तुलना कैसी है, और क्या outliers हैं? | Box plot | `plt.boxplot([a, b], tick_labels=[...])` |"""

TABLE_KN = """| ಪ್ರಶ್ನೆ | Chart | Matplotlib |
|---|---|---|
| ಒಂದು value ಸಮಯದ ಜೊತೆ ಹೇಗೆ ಬದಲಾಗುತ್ತೆ? | Line plot | `plt.plot(x, y)` |
| ಒಂದು measurement ನ values ಹೇಗೆ ಹರಡಿವೆ? | Histogram | `plt.hist(values, bins=...)` |
| ಎರಡು measurements ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ? | Scatter plot | `plt.scatter(x, y)` |
| Groups ಹೇಗೆ ಹೋಲುತ್ತವೆ, outliers ಇವೆಯೇ? | Box plot | `plt.boxplot([a, b], tick_labels=[...])` |"""

T = {}

T["hi"] = {
    "hook": {
        "title": "बीस tablets, कोई timeline नहीं",
        "md": "Weight variation test 20 tablets को एक-एक करके तौलता है। कोई पहली या आखिरी tablet नहीं है, इसलिए उनका line plot एक बेमतलब zigzag होगा। सवाल अलग है: **weights कैसे फैले हैं?** Average के पास घने, या दूर-दूर बिखरे? कोई भटकी हुई?\n\nदूसरे QC सवालों का अपना आकार है। क्या ज़्यादा hard tablets को disintegrate होने में ज़्यादा समय लगता है — क्या दो measurements **साथ बदलती हैं**? क्या line B, line A से ज़्यादा variable tablets बनाती है — **groups की तुलना** कैसी है?\n\nहर तरह के सवाल का अपना chart है। **Histogram** फैलाव दिखाता है, **scatter plot** संबंध दिखाता है, और **box plot** groups की तुलना करता है और outliers पकड़ता है। यह lesson तीनों बनाता है, उसी `plt` से जो आपने 5.1 में use किया।",
    },
    "learn": [
        "एक measurement का फैलाव **histogram** से कैसे दिखाएँ: **plt.hist()** और उसके **bins**",
        "**Scatter plot** से कैसे देखें कि दो measurements साथ बदलती हैं: **plt.scatter()** और correlation",
        "**Box plots** से groups की तुलना कैसे करें: **plt.boxplot()**, median और quartiles",
        "Box plot **outliers** कैसे पकड़ता है, और कौन-सा chart किस सवाल का जवाब देता है",
    ],
    "explanation": [
        {
            "heading": "Values कैसे फैली हैं: plt.hist()",
            "md": "**Histogram** values की range को बराबर हिस्सों में काटता है, जिन्हें **bins** कहते हैं, हर bin की values गिनता है, और हर bin का एक bar बनाता है।\n\n" + E.C_HIST + "\n" + E.O_HIST + "\n" + E.img("s1", "20 tablet weights का histogram: 244 से 256 mg तक छह bars, सबसे ऊँचे 248 से 252 mg पर") + "\n\n`bins=range(244, 258, 2)` bin edges 244, 246, ... 256 देता है: छह bins, 2 mg चौड़े। पहला bar 244 से 246 mg तक की tablets गिनता है, और ऐसे ही आगे। `edgecolor=\"black\"` हर bar की outline बनाता है ताकि वे आपस में न मिलें।\n\nShape ही संदेश है: बीच में एक पहाड़ी, 248 से 252 mg पर, और दोनों तरफ़ कम tablets। ज़्यादातर tablets average के पास हैं, और सबसे हल्की और सबसे भारी दोनों तरफ़ सिर्फ़ लगभग 5 mg दूर हैं। यह अच्छी तरह controlled compression run है।\n\n`bins` एक number भी हो सकता है: `bins=6` सबसे छोटी और सबसे बड़ी value के बीच छह बराबर bins बनाता है। बहुत कम bins shape छुपाते हैं; बहुत ज़्यादा bins gaps छोड़ते हैं, क्योंकि हर bin में सिर्फ़ एक-दो values आती हैं। 20 से 50 values के लिए आम तौर पर 5 से 8 bins ठीक रहते हैं।",
            "callout": {"title": "Histogram", "md": "**Histogram** दिखाता है कि एक measurement की values कैसे फैली हैं। x axis measurement है, **bins** में कटी हुई; हर bar की ऊँचाई बताती है कि उस bin में कितनी values हैं। `plt.hist(values, bins=...)` इसे बनाता है।"},
        },
        {
            "heading": "क्या दो measurements साथ बदलती हैं? plt.scatter()",
            "md": "**Scatter plot** हर item का एक dot उसके x और y पर रखता है, और उन्हें **नहीं** जोड़ता। यहाँ हर dot एक batch है।\n\n" + E.C_SCAT + "\n" + E.O_SCAT + "\n" + E.img("s2", "Scatter plot: 12 points बाएँ से दाएँ ऊपर उठते हुए, ज़्यादा hard tablets को disintegrate होने में ज़्यादा समय") + "\n\nDots बाएँ से दाएँ ऊपर जाते हैं: tablets जितनी ज़ोर से press हुईं, उन्हें disintegrate होने में उतना ज़्यादा समय लगा। **Correlation**, pandas के `.corr()` से, इसे −1 से +1 के बीच एक number देता है। +1 के पास मतलब दोनों लगभग सीधी line में साथ बढ़ते हैं, −1 के पास मतलब एक बढ़े तो दूसरा घटे, और 0 के पास मतलब कोई सीधी-line संबंध नहीं।\n\n0.99 बहुत मज़बूत है। यह एक trade-off भी है जिसे formulator को संभालना होता है: ज़्यादा ज़ोर से press करने से tablets packing और transport झेल लेती हैं, पर यहाँ हर batch को uncoated tablets की 15-minute limit के अंदर disintegrate होना ही है।\n\nLine क्यों नहीं? ये 12 अलग batches हैं, समय के साथ measure हुई एक चीज़ नहीं। इन्हें जोड़ना एक ऐसा रास्ता गढ़ना होगा जो कभी हुआ ही नहीं।",
            "callout": {"title": "Correlation, cause नहीं है", "md": "Scatter plot दिखाता है कि दो चीज़ें साथ बदलती हैं, क्यों नहीं। यहाँ cause physical है और जाना-पहचाना है। पर अगर plot दिखाए कि Monday को बने batches का assay कम है, तो दिन खुद cause नहीं है; Monday को होने वाली कोई चीज़ है, और उसकी जाँच ज़रूरी है।"},
        },
        {
            "heading": "Groups की तुलना: plt.boxplot()",
            "md": "**Box plot** values के पूरे group को एक छोटी तस्वीर में समेटता है, ताकि कई groups साथ-साथ आ सकें।\n\n" + E.C_BOX + "\n" + E.O_BOX + "\n" + E.img("s3", "दो box plots साथ-साथ: Line A का box ऊँचा और पतला है; Line B का 70 पर एक अकेला point है") + "\n\n`plt.boxplot()` एक **lists की list** लेता है, हर group का एक box, और `tick_labels=` उन्हें नाम देता है। हर box को बीच से बाहर की ओर पढ़िए:\n\n- **Box के अंदर की orange line** **median** है, बीच की value। Python का built-in `statistics` module वही number देता है: `statistics.median()`।\n- **Box** पहले **quartile** (Q1) से तीसरे (Q3) तक जाता है, इसलिए इसमें बीच की आधी values होती हैं। ऊँचा box मतलब ज़्यादा फैलाव।\n- **Whiskers** उन सबसे छोटी और सबसे बड़ी values तक जाते हैं जो outliers नहीं हैं।\n- अकेला **circle** **outlier** है।\n\nLine A का median, 88.5%, line B के 82.5% से ज़्यादा है, और उसका box पतला है: line A ज़्यादा consistent tablets बनाती है। Line B की एक tablet बाकी से बहुत नीचे है, 70 पर।",
            "callout": {"title": "Median और quartiles", "md": "Values को sort कीजिए। **Median** बीच वाली है (आधी values उससे नीचे)। **Q1** के नीचे एक-चौथाई values हैं, **Q3** के नीचे तीन-चौथाई। **Interquartile range**, IQR = Q3 − Q1, box की चौड़ाई है: बीच की आधी values का फैलाव।"},
        },
        {
            "heading": "Box plot outliers कैसे ढूँढता है",
            "md": "Matplotlib अंदाज़ा नहीं लगाता कि कौन-से points outliers हैं। वह एक तय नियम use करता है, और आप उसे खुद निकाल सकते हैं।\n\n" + E.C_OUT + "\n" + E.O_OUT + "\n" + E.img("s4", "Line B का एक box plot, 70 वाला point निचले whisker के नीचे circle की तरह") + "\n\n`statistics.quantiles(line_b, n=4, method=\"inclusive\")` sorted values को चार हिस्सों में काटता है और तीन cut points लौटाता है: Q1, median और Q3। `method=\"inclusive\"` वही method है जो Matplotlib use करता है।\n\nBox 84.75 − 80.25 = 4.5 चौड़ा है। **Fences** box के हर सिरे से 1.5 box-चौड़ाई आगे हैं: 80.25 − 6.75 = 73.5 और 84.75 + 6.75 = 91.5। Fences से बाहर की हर value circle बनती है। 70, 73.5 से नीचे है, इसलिए outlier है; 79, अगली सबसे छोटी, अंदर है, इसलिए निचला whisker वहीं रुकता है।",
            "callout": {"title": "Outlier एक result है", "md": "Box plot किसी value को असामान्य बताता है; उसे गलत नहीं बनाता। QC में, जो tablet सिर्फ़ 70% dissolve हुई उसकी जाँच होती है: test की गलती थी, या असली defect? Chart बिगाड़ने की वजह से उसे कभी delete नहीं किया जाता, और batch को pass होने तक दोबारा test नहीं किया जाता। Results को तब तक फेंकना या दोबारा test करना जब तक वे अच्छे न दिखें, *testing into compliance* कहलाता है, और यह गंभीर GMP violation है।"},
        },
        {
            "heading": "किस सवाल के लिए कौन-सा chart",
            "md": "Chart आप जो सवाल पूछ रहे हैं उससे चुनिए, इससे नहीं कि क्या प्रभावशाली दिखता है।\n\n" + TABLE_HI + "\n\nChart सिर्फ़ उसी सवाल का जवाब दे सकता है जिसके लिए वह बना है। 20 tablet weights का line plot एक ऐसा क्रम गढ़ता है जो है ही नहीं। Stability study का histogram समय छुपा देता है। तीन groups का scatter plot उनका फैलाव box plots जितना साफ़ नहीं दिखा सकता।\n\nChamp Lab में हर run एक chart दिखाता है: आखिरी बना हुआ। हर chart अपने program में रखिए, या उन्हें एक-एक करके run कीजिए। (Lesson 5.3 दिखाता है कि एक figure में कई charts कैसे रखें।)",
            "callout": {"title": "पहले सवाल पूछिए", "md": "`plt.` लिखने से पहले सवाल शब्दों में कहिए: *weights कैसे फैले हैं?* — histogram। *क्या hardness disintegration पर असर डालती है?* — scatter। *क्या line B, line A से खराब है?* — box plots साथ-साथ।"},
        },
    ],
    "walkthrough": {
        "intro": "Pharmacopoeia का weight variation test, chart के रूप में। 250 mg या ज़्यादा की बीस tablets अपने average weight से ज़्यादा से ज़्यादा 5% अलग हो सकती हैं। यह program उनके weights को दोनों limits के साथ histogram में बनाता है, और उनसे बाहर की हर tablet गिनता है।",
        "plot": {"alt": "244 और 256 mg के बीच 20 tablet weights का histogram, लाल dashed limit lines दूर 237.7 और 262.7 mg पर"},
        "keyTerms": [
            {"meaning": "Histogram: हर bin की values गिनते bars।"},
            {"meaning": "Bin edges 244, 246 ... 256; bins=6 छह बराबर bins बनाता।"},
            {"meaning": "हर bar के चारों ओर outline।"},
            {"meaning": "x पर chart के आर-पार vertical line: एक limit।"},
            {"meaning": "हर item का एक अलग dot: क्या दो measurements साथ बदलती हैं?"},
            {"meaning": "हर group का एक box: median, quartiles, whiskers और outliers।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors इस बात के mismatch से आती हैं कि आप chart को क्या देते हैं और उसे क्या चाहिए।",
        "examples": [
            {"title": "Scatter plot में x और y का size अलग", "md": "चार hardness values पर तीन disintegration times: एक batch का y नहीं है। `plt.plot()` की तरह, `plt.scatter()` को हर x के लिए एक y चाहिए। दोनों lists को `len()` से गिनिए और छूटा result ढूँढिए।"},
            {"title": "Labels से ज़्यादा boxes", "md": "दो groups, तो दो boxes, पर label सिर्फ़ एक। `tick_labels=` को हर group का ठीक एक नाम चाहिए, उसी क्रम में: `tick_labels=[\"Line A\", \"Line B\"]`।"},
        ],
    },
    "mistakes": [
        {"mistake": "ऐसी measurements का line plot बनाना जिनका कोई क्रम नहीं", "see": "कोई error नहीं, पर tablet 1 को tablet 2 से tablet 3 से जोड़ता zigzag, जिसका कोई मतलब नहीं", "fix": "एक measurement के फैलाव के लिए `plt.hist()`; हर item की दो measurements के लिए `plt.scatter()`।"},
        {"mistake": "boxplot को दो अलग lists देना: `plt.boxplot(line_a, line_b)`", "see": "कोई error नहीं, पर सिर्फ़ एक box, line_a का, उसमें notch कटा हुआ: दूसरी list को group नहीं, setting (notch=) माना गया", "fix": "Groups को एक list में रखिए: `plt.boxplot([line_a, line_b], tick_labels=[\"A\", \"B\"])`।"},
        {"mistake": "Box की line को mean पढ़ना", "see": "कोई error नहीं, पर report में गलत number", "fix": "Line **median** है। उसे report करने के लिए `statistics.median()`, और mean चाहिए तो `sum()/len()`।"},
        {"mistake": "Chart साफ़ दिखने तक outlier को delete या दोबारा test करना", "see": "साफ़ box plot और falsified record: testing into compliance", "fix": "हर result रखिए। Outlier की जाँच कीजिए और जो मिला वह record कीजिए।"},
    ],
    "tasks": [
        {"title": "Capsule fill weights का फैलाव", "md": "`fill` का **histogram** बनाइए, **6 bins** और **black edges** के साथ। फिर सबसे हल्का और सबसे भारी fill weight print कीजिए। Chart आना चाहिए, और output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.hist(fill, bins=6, edgecolor=\"black\"), फिर plt.show()।", "min(fill) और max(fill) सबसे हल्का और सबसे भारी देते हैं।"],
         "solutionNote": "Fills 294.9 से 305.0 mg तक फैले हैं, लगभग 300 ± 5 mg। 300 mg या ज़्यादा के capsules के लिए pharmacopoeia average का ± 7.5% allow करता है, इसलिए यह batch आराम से अंदर है।"},
        {"title": "ज़्यादा hard tablets, कम friable?", "md": "Hardness (x) के सामने friability (y) का **scatter plot** axis labels के साथ बनाइए। फिर उनका **correlation**, 2 decimals तक round करके, print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.scatter(trials[\"hardness\"], trials[\"friability\"])", "round(trials[\"hardness\"].corr(trials[\"friability\"]), 2)"],
         "solutionNote": "−0.99 का correlation: hardness बढ़ने पर friability घटती है, लगभग सीधी line में। Friability की pharmacopoeia limit 1% है; आठों trials pass हैं, और सबसे soft वाली fail होने के सबसे पास है।"},
        {"title": "तीन API suppliers की तुलना", "md": "तीनों suppliers के **box plots** साथ-साथ बनाइए, labels `S1`, `S2` और `S3`। फिर हर एक का **median** print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.boxplot([s1, s2, s3], tick_labels=[\"S1\", \"S2\", \"S3\"])", "statistics.median(s1), और s2 और s3 के लिए भी ऐसे ही।"],
         "solutionNote": "Medians लगभग बराबर हैं, पर boxes नहीं: S2 का box कई गुना ऊँचा है। उसकी tablets 95.9 से 103.1% तक झूलती हैं। सब 95–105% के अंदर हैं, पर सवाल S2 से पूछना है। सिर्फ़ medians यह छुपा देते।"},
        {"title": "कम भरी bottle ढूँढिए", "md": "`statistics.quantiles()` से quartiles निकालिए, फिर **fences** (Q1 और Q3 से 1.5 × IQR आगे)। `vol` का **box plot** बनाइए, fences **2** decimals तक round करके print कीजिए, और हर **outlier** print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["q1, q2, q3 = statistics.quantiles(vol, n=4, method=\"inclusive\"); iqr = q3 - q1", "low = q1 - 1.5 * iqr और high = q3 + 1.5 * iqr; vol पर loop कीजिए और low से नीचे या high से ऊपर का हर v print कीजिए।"],
         "solutionNote": "97.1 mL बाकी से बहुत नीचे है। एक कम भरी bottle filling nozzle की ओर इशारा करती है; line check होती है और result record होता है, हटाया नहीं जाता।"},
    ],
    "quiz": [
        {"q": "आपने 20 tablets तौलीं और देखना चाहते हैं कि weights कैसे फैले हैं। कौन-सा chart?", "why": "Histogram गिनता है कि हर bin में कितनी values हैं, जो एक measurement का फैलाव दिखाता है।"},
        {"q": "Histogram में bar की ऊँचाई क्या दिखाती है?", "why": "हर bar अपने दो bin edges के बीच की values गिनता है।"},
        {"q": "Hardness और disintegration time के scatter plot का correlation 0.99 है। इसका क्या मतलब है?", "why": "+1 के पास मतलब मज़बूत positive सीधी-line संबंध। सिर्फ़ correlation cause साबित नहीं करता।"},
        {"q": "Box plot के box के अंदर की line क्या है?", "why": "बीच की line median है; box Q1 से Q3 तक जाता है।"},
        {"q": "Q1 = 80 और Q3 = 84। किस value के ऊपर point outlier है?", "why": "IQR = 4, इसलिए ऊपरी fence 84 + 1.5 × 4 = 90 है।"},
        {"q": "कौन-सा दो box plots साथ-साथ बनाता है?", "why": "boxplot groups वाली एक list लेता है; tick_labels हर box को नाम देता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 5.2 · Histograms, scatter और box plots",
        "children": [
            {"label": "Histogram", "children": [{"label": "plt.hist(values, bins)"}, {"label": "Bar = हर bin की गिनती"}, {"label": "फैलाव दिखाता है"}]},
            {"label": "Scatter", "children": [{"label": "plt.scatter(x, y)"}, {"label": "Dots, जुड़े नहीं"}, {"label": "Correlation −1 से +1"}]},
            {"label": "Box plot", "children": [{"label": "plt.boxplot([a, b], tick_labels)"}, {"label": "Box में median"}, {"label": "Box = Q1 से Q3"}]},
            {"label": "Outliers", "children": [{"label": "Fences: 1.5 × IQR"}, {"label": "statistics.quantiles()"}, {"label": "जाँचिए, delete मत कीजिए"}]},
            {"label": "कौन-सा chart?", "children": [{"label": "समय → line"}, {"label": "फैलाव → histogram"}, {"label": "Groups → box plot"}]},
        ],
    },
    "summary": [
        "**Histogram**, `plt.hist(values, bins=...)`, दिखाता है कि एक measurement कैसे फैली है: हर bar अपने bin की values गिनता है।",
        "**Scatter plot**, `plt.scatter(x, y)`, दिखाता है कि दो measurements साथ बदलती हैं या नहीं; `.corr()` correlation देता है, −1 से +1। Correlation, cause नहीं है।",
        "**Box plot**, `plt.boxplot([a, b], tick_labels=[...])`, groups की तुलना करता है: box में median, Q1 से Q3 तक box, सामान्य extreme values तक whiskers।",
        "Box से 1.5 × IQR से ज़्यादा दूर के points **outliers** बनते हैं। Outlier की जाँच होती है, उसे कभी delete या दोबारा test करके हटाया नहीं जाता।",
        "Chart सवाल से चुनिए: समय के साथ बदलाव → line, फैलाव → histogram, संबंध → scatter, groups → box plot।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ಇಪ್ಪತ್ತು tablets, timeline ಇಲ್ಲ",
        "md": "Weight variation test 20 tablets ಅನ್ನು ಒಂದೊಂದಾಗಿ ತೂಗುತ್ತೆ. ಮೊದಲ ಅಥವಾ ಕೊನೆಯ tablet ಇಲ್ಲ, ಹಾಗಾಗಿ ಅವುಗಳ line plot ಅರ್ಥವಿಲ್ಲದ zigzag. ಪ್ರಶ್ನೆ ಬೇರೆ: **weights ಹೇಗೆ ಹರಡಿವೆ?** Average ಹತ್ತಿರ ದಟ್ಟವಾಗಿ, ಅಥವಾ ದೂರ ದೂರ ಚದುರಿ? ದಾರಿ ತಪ್ಪಿದ್ದು ಯಾವುದಾದರೂ?\n\nಇತರ QC ಪ್ರಶ್ನೆಗಳಿಗೆ ತಮ್ಮದೇ ಆಕಾರ. ಹೆಚ್ಚು hard tablets disintegrate ಆಗಲು ಹೆಚ್ಚು ಸಮಯ ತೆಗೆದುಕೊಳ್ಳುತ್ತವೆಯೇ — ಎರಡು measurements **ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ**? Line B, line A ಗಿಂತ ಹೆಚ್ಚು variable tablets ಮಾಡುತ್ತದೆಯೇ — **groups ಹೇಗೆ ಹೋಲುತ್ತವೆ**?\n\nಪ್ರತಿ ತರಹದ ಪ್ರಶ್ನೆಗೆ ತನ್ನದೇ chart. **Histogram** ಹರಡುವಿಕೆ ತೋರಿಸುತ್ತೆ, **scatter plot** ಸಂಬಂಧ ತೋರಿಸುತ್ತೆ, ಮತ್ತು **box plot** groups ಹೋಲಿಸಿ outliers ಗುರುತಿಸುತ್ತೆ. ಈ lesson ಮೂರನ್ನೂ ಬರೆಯುತ್ತೆ, 5.1 ರಲ್ಲಿ ನೀವು ಬಳಸಿದ ಅದೇ `plt` ಇಂದ.",
    },
    "learn": [
        "ಒಂದು measurement ನ ಹರಡುವಿಕೆಯನ್ನು **histogram** ಇಂದ ತೋರಿಸುವುದು ಹೇಗೆ: **plt.hist()** ಮತ್ತು ಅದರ **bins**",
        "ಎರಡು measurements ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ ಎಂದು **scatter plot** ಇಂದ ನೋಡುವುದು ಹೇಗೆ: **plt.scatter()** ಮತ್ತು correlation",
        "**Box plots** ಇಂದ groups ಹೋಲಿಸುವುದು ಹೇಗೆ: **plt.boxplot()**, median ಮತ್ತು quartiles",
        "Box plot **outliers** ಅನ್ನು ಹೇಗೆ ಗುರುತಿಸುತ್ತೆ, ಮತ್ತು ಯಾವ chart ಯಾವ ಪ್ರಶ್ನೆಗೆ ಉತ್ತರ",
    ],
    "explanation": [
        {
            "heading": "Values ಹೇಗೆ ಹರಡಿವೆ: plt.hist()",
            "md": "**Histogram** values ನ range ಅನ್ನು **bins** ಎನ್ನುವ ಸಮ ಭಾಗಗಳಾಗಿ ಕತ್ತರಿಸಿ, ಪ್ರತಿ bin ನ values ಎಣಿಸಿ, ಪ್ರತಿ bin ಗೆ ಒಂದು bar ಬರೆಯುತ್ತೆ.\n\n" + E.C_HIST + "\n" + E.O_HIST + "\n" + E.img("s1", "20 tablet weights ನ histogram: 244 ಇಂದ 256 mg ವರೆಗೆ ಆರು bars, 248 ಇಂದ 252 mg ನಲ್ಲಿ ಅತ್ಯಂತ ಎತ್ತರ") + "\n\n`bins=range(244, 258, 2)` bin edges 244, 246, ... 256 ಕೊಡುತ್ತೆ: ಆರು bins, 2 mg ಅಗಲ. ಮೊದಲ bar 244 ಇಂದ 246 mg ವರೆಗಿನ tablets ಎಣಿಸುತ್ತೆ, ಹೀಗೆ ಮುಂದೆ. `edgecolor=\"black\"` ಪ್ರತಿ bar ಗೆ outline ಕೊಡುತ್ತೆ, ಅವು ಬೆರೆಯದಂತೆ.\n\nShape ಏ ಸಂದೇಶ: ಮಧ್ಯದಲ್ಲಿ ಒಂದು ದಿಬ್ಬ, 248 ಇಂದ 252 mg ನಲ್ಲಿ, ಎರಡೂ ಬದಿಗೆ ಕಡಿಮೆ tablets. ಹೆಚ್ಚಿನ tablets average ಹತ್ತಿರ, ಮತ್ತು ಅತ್ಯಂತ ಹಗುರ ಹಾಗೂ ಅತ್ಯಂತ ಭಾರ ಎರಡೂ ಬದಿಗೆ ಸುಮಾರು 5 mg ಮಾತ್ರ ದೂರ. ಇದು ಚೆನ್ನಾಗಿ controlled compression run.\n\n`bins` ಒಂದು number ಕೂಡ ಆಗಬಹುದು: `bins=6` ಅತ್ಯಂತ ಸಣ್ಣ ಮತ್ತು ದೊಡ್ಡ value ನಡುವೆ ಆರು ಸಮ bins ಮಾಡುತ್ತೆ. ತುಂಬಾ ಕಡಿಮೆ bins shape ಮರೆಮಾಡುತ್ತವೆ; ತುಂಬಾ ಹೆಚ್ಚು bins gaps ಬಿಡುತ್ತವೆ, ಯಾಕೆಂದರೆ ಪ್ರತಿ bin ಗೆ ಒಂದೆರಡು values ಮಾತ್ರ. 20 ಇಂದ 50 values ಗೆ ಸಾಮಾನ್ಯವಾಗಿ 5 ಇಂದ 8 bins ಸರಿ.",
            "callout": {"title": "Histogram", "md": "**Histogram** ಒಂದು measurement ನ values ಹೇಗೆ ಹರಡಿವೆ ಎಂದು ತೋರಿಸುತ್ತೆ. x axis measurement, **bins** ಆಗಿ ಕತ್ತರಿಸಿದ್ದು; ಪ್ರತಿ bar ನ ಎತ್ತರ ಆ bin ನಲ್ಲಿ ಎಷ್ಟು values ಇವೆ ಎಂದು. `plt.hist(values, bins=...)` ಇದನ್ನು ಬರೆಯುತ್ತೆ."},
        },
        {
            "heading": "ಎರಡು measurements ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ? plt.scatter()",
            "md": "**Scatter plot** ಪ್ರತಿ item ಗೆ ಅದರ x ಮತ್ತು y ನಲ್ಲಿ ಒಂದು dot ಇಡುತ್ತೆ, ಮತ್ತು ಅವನ್ನು ಜೋಡಿಸು**ವುದಿಲ್ಲ**. ಇಲ್ಲಿ ಪ್ರತಿ dot ಒಂದು batch.\n\n" + E.C_SCAT + "\n" + E.O_SCAT + "\n" + E.img("s2", "Scatter plot: 12 points ಎಡದಿಂದ ಬಲಕ್ಕೆ ಏರುತ್ತಾ, ಹೆಚ್ಚು hard tablets disintegrate ಆಗಲು ಹೆಚ್ಚು ಸಮಯ") + "\n\nDots ಎಡದಿಂದ ಬಲಕ್ಕೆ ಏರುತ್ತವೆ: tablets ಎಷ್ಟು ಜೋರಾಗಿ press ಆದವೋ, disintegrate ಆಗಲು ಅಷ್ಟು ಹೆಚ್ಚು ಸಮಯ. **Correlation**, pandas ನ `.corr()` ಇಂದ, ಇದಕ್ಕೆ −1 ಇಂದ +1 ರ number ಕೊಡುತ್ತೆ. +1 ಹತ್ತಿರ ಎಂದರೆ ಎರಡೂ ಬಹುತೇಕ ನೇರ line ನಲ್ಲಿ ಜೊತೆಯಾಗಿ ಏರುತ್ತವೆ, −1 ಹತ್ತಿರ ಎಂದರೆ ಒಂದು ಏರಿದಾಗ ಇನ್ನೊಂದು ಇಳಿಯುತ್ತೆ, 0 ಹತ್ತಿರ ಎಂದರೆ ನೇರ-line ಸಂಬಂಧ ಇಲ್ಲ.\n\n0.99 ತುಂಬಾ ಬಲವಾದದ್ದು. ಇದು formulator ನಿಭಾಯಿಸಬೇಕಾದ trade-off ಕೂಡ: ಜೋರಾಗಿ press ಮಾಡಿದರೆ tablets packing ಮತ್ತು transport ತಡೆಯುತ್ತವೆ, ಆದರೆ ಇಲ್ಲಿನ ಪ್ರತಿ batch uncoated tablets ನ 15-minute limit ಒಳಗೆ disintegrate ಆಗಲೇಬೇಕು.\n\nLine ಯಾಕಿಲ್ಲ? ಇವು 12 ಬೇರೆ ಬೇರೆ batches, ಸಮಯದ ಜೊತೆ measure ಆದ ಒಂದು ವಸ್ತು ಅಲ್ಲ. ಅವನ್ನು ಜೋಡಿಸಿದರೆ ಎಂದೂ ನಡೆಯದ ದಾರಿಯನ್ನು ಸೃಷ್ಟಿಸಿದಂತೆ.",
            "callout": {"title": "Correlation ಎಂದರೆ cause ಅಲ್ಲ", "md": "Scatter plot ಎರಡು ವಿಷಯಗಳು ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆ ಎಂದು ತೋರಿಸುತ್ತೆ, ಯಾಕೆ ಎಂದಲ್ಲ. ಇಲ್ಲಿ cause physical ಮತ್ತು ಗೊತ್ತಿರುವಂಥದ್ದು. ಆದರೆ Monday ಮಾಡಿದ batches ನ assay ಕಡಿಮೆ ಎಂದು plot ತೋರಿಸಿದರೆ, ದಿನವೇ cause ಅಲ್ಲ; Monday ನಡೆಯುವ ಏನೋ ಒಂದು, ಅದನ್ನು ತನಿಖೆ ಮಾಡಬೇಕು."},
        },
        {
            "heading": "Groups ಹೋಲಿಸುವುದು: plt.boxplot()",
            "md": "**Box plot** values ನ ಇಡೀ group ಅನ್ನು ಒಂದು ಸಣ್ಣ ಚಿತ್ರದಲ್ಲಿ ಸಂಕ್ಷೇಪಿಸುತ್ತೆ, ಹಾಗಾಗಿ ಹಲವು groups ಪಕ್ಕ ಪಕ್ಕ ಹಿಡಿಸುತ್ತವೆ.\n\n" + E.C_BOX + "\n" + E.O_BOX + "\n" + E.img("s3", "ಪಕ್ಕ ಪಕ್ಕ ಎರಡು box plots: Line A ನ box ಎತ್ತರದಲ್ಲಿ ಮತ್ತು ಕಿರಿದಾಗಿ; Line B ಗೆ 70 ರಲ್ಲಿ ಒಂಟಿ point") + "\n\n`plt.boxplot()` ಒಂದು **lists ನ list** ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ, ಪ್ರತಿ group ಗೆ ಒಂದು box, ಮತ್ತು `tick_labels=` ಅವಕ್ಕೆ ಹೆಸರು ಕೊಡುತ್ತೆ. ಪ್ರತಿ box ಅನ್ನು ಮಧ್ಯದಿಂದ ಹೊರಕ್ಕೆ ಓದಿ:\n\n- **Box ಒಳಗಿನ orange line** **median**, ಮಧ್ಯದ value. Python ನ built-in `statistics` module ಅದೇ number ಕೊಡುತ್ತೆ: `statistics.median()`.\n- **Box** ಮೊದಲ **quartile** (Q1) ಇಂದ ಮೂರನೆಯದು (Q3) ವರೆಗೆ, ಹಾಗಾಗಿ ಅದರಲ್ಲಿ ಮಧ್ಯದ ಅರ್ಧ values. ಎತ್ತರದ box ಎಂದರೆ ಹೆಚ್ಚು ಹರಡುವಿಕೆ.\n- **Whiskers** outliers ಅಲ್ಲದ ಅತ್ಯಂತ ಸಣ್ಣ ಮತ್ತು ದೊಡ್ಡ values ವರೆಗೆ ಚಾಚುತ್ತವೆ.\n- ಒಂಟಿ **circle** ಒಂದು **outlier**.\n\nLine A ನ median, 88.5%, line B ನ 82.5% ಗಿಂತ ಹೆಚ್ಚು, ಮತ್ತು ಅದರ box ಕಿರಿದು: line A ಹೆಚ್ಚು consistent tablets ಮಾಡುತ್ತೆ. Line B ಯ ಒಂದು tablet ಉಳಿದವುಗಳಿಗಿಂತ ತುಂಬಾ ಕೆಳಗೆ, 70 ರಲ್ಲಿ.",
            "callout": {"title": "Median ಮತ್ತು quartiles", "md": "Values sort ಮಾಡಿ. **Median** ಮಧ್ಯದ್ದು (ಅರ್ಧ values ಅದರ ಕೆಳಗೆ). **Q1** ಕೆಳಗೆ ಕಾಲು ಭಾಗ values, **Q3** ಕೆಳಗೆ ಮುಕ್ಕಾಲು. **Interquartile range**, IQR = Q3 − Q1, box ನ ಅಗಲ: ಮಧ್ಯದ ಅರ್ಧದ ಹರಡುವಿಕೆ."},
        },
        {
            "heading": "Box plot outliers ಅನ್ನು ಹೇಗೆ ಹುಡುಕುತ್ತೆ",
            "md": "ಯಾವ points outliers ಎಂದು Matplotlib ಊಹಿಸುವುದಿಲ್ಲ. ಅದು ನಿಗದಿತ ನಿಯಮ ಬಳಸುತ್ತೆ, ಮತ್ತು ನೀವೇ ಅದನ್ನು ಲೆಕ್ಕ ಹಾಕಬಹುದು.\n\n" + E.C_OUT + "\n" + E.O_OUT + "\n" + E.img("s4", "Line B ನ ಒಂದು box plot, 70 ರ point ಕೆಳಗಿನ whisker ಕೆಳಗೆ circle ಆಗಿ") + "\n\n`statistics.quantiles(line_b, n=4, method=\"inclusive\")` sorted values ಅನ್ನು ನಾಲ್ಕು ಭಾಗಗಳಾಗಿ ಕತ್ತರಿಸಿ ಮೂರು cut points ಕೊಡುತ್ತೆ: Q1, median ಮತ್ತು Q3. `method=\"inclusive\"` Matplotlib ಬಳಸುವ ಅದೇ method.\n\nBox 84.75 − 80.25 = 4.5 ಅಗಲ. **Fences** box ನ ಪ್ರತಿ ತುದಿಯಿಂದ 1.5 box-ಅಗಲ ಆಚೆ: 80.25 − 6.75 = 73.5 ಮತ್ತು 84.75 + 6.75 = 91.5. Fences ಹೊರಗಿನ ಯಾವುದೇ value circle ಆಗಿ ಬರೆಯಲ್ಪಡುತ್ತೆ. 70, 73.5 ಗಿಂತ ಕೆಳಗೆ, ಹಾಗಾಗಿ outlier; 79, ಮುಂದಿನ ಸಣ್ಣದು, ಒಳಗೆ, ಹಾಗಾಗಿ ಕೆಳಗಿನ whisker ಅಲ್ಲೇ ನಿಲ್ಲುತ್ತೆ.",
            "callout": {"title": "Outlier ಒಂದು result", "md": "Box plot ಒಂದು value ಅಸಾಮಾನ್ಯ ಎಂದು ಗುರುತಿಸುತ್ತೆ; ಅದನ್ನು ತಪ್ಪು ಮಾಡುವುದಿಲ್ಲ. QC ನಲ್ಲಿ, 70% ಮಾತ್ರ dissolve ಆದ tablet ಅನ್ನು ತನಿಖೆ ಮಾಡಲಾಗುತ್ತೆ: test ತಪ್ಪೇ, ಅಥವಾ ನಿಜವಾದ defect ಏ? Chart ಕೆಡಿಸುತ್ತೆ ಎಂದು ಅದನ್ನು ಎಂದೂ delete ಮಾಡುವುದಿಲ್ಲ, ಮತ್ತು batch pass ಆಗುವವರೆಗೆ ಮತ್ತೆ ಮತ್ತೆ test ಮಾಡುವುದಿಲ್ಲ. Results ಚೆನ್ನಾಗಿ ಕಾಣುವವರೆಗೆ ಅವನ್ನು ಎಸೆಯುವುದು ಅಥವಾ ಮತ್ತೆ test ಮಾಡುವುದನ್ನು *testing into compliance* ಎನ್ನುತ್ತಾರೆ, ಮತ್ತು ಅದು ಗಂಭೀರ GMP violation."},
        },
        {
            "heading": "ಯಾವ ಪ್ರಶ್ನೆಗೆ ಯಾವ chart",
            "md": "ನೀವು ಕೇಳುತ್ತಿರುವ ಪ್ರಶ್ನೆಯಿಂದ chart ಆರಿಸಿ, ಯಾವುದು ಆಕರ್ಷಕವಾಗಿ ಕಾಣುತ್ತೆ ಎಂಬುದರಿಂದ ಅಲ್ಲ.\n\n" + TABLE_KN + "\n\nChart ತಾನು ಮಾಡಿದ ಪ್ರಶ್ನೆಗೆ ಮಾತ್ರ ಉತ್ತರಿಸಬಲ್ಲದು. 20 tablet weights ನ line plot ಇಲ್ಲದ ಕ್ರಮವನ್ನು ಸೃಷ್ಟಿಸುತ್ತೆ. Stability study ಯ histogram ಸಮಯವನ್ನು ಮರೆಮಾಡುತ್ತೆ. ಮೂರು groups ನ scatter plot ಅವುಗಳ ಹರಡುವಿಕೆಯನ್ನು box plots ಅಷ್ಟು ಸ್ಪಷ್ಟವಾಗಿ ತೋರಿಸಲಾರದು.\n\nChamp Lab ನಲ್ಲಿ ಪ್ರತಿ run ಒಂದು chart ತೋರಿಸುತ್ತೆ: ಕೊನೆಯದಾಗಿ ಬರೆದದ್ದು. ಪ್ರತಿ chart ಅನ್ನು ತನ್ನದೇ program ನಲ್ಲಿ ಇಡಿ, ಅಥವಾ ಒಂದೊಂದಾಗಿ run ಮಾಡಿ. (ಒಂದು figure ನಲ್ಲಿ ಹಲವು charts ಇಡುವುದನ್ನು lesson 5.3 ತೋರಿಸುತ್ತೆ.)",
            "callout": {"title": "ಮೊದಲು ಪ್ರಶ್ನೆ ಕೇಳಿ", "md": "`plt.` ಬರೆಯುವ ಮೊದಲು ಪ್ರಶ್ನೆಯನ್ನು ಪದಗಳಲ್ಲಿ ಹೇಳಿ: *weights ಹೇಗೆ ಹರಡಿವೆ?* — histogram. *Hardness disintegration ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುತ್ತದೆಯೇ?* — scatter. *Line B, line A ಗಿಂತ ಕೆಟ್ಟದೇ?* — ಪಕ್ಕ ಪಕ್ಕ box plots."},
        },
    ],
    "walkthrough": {
        "intro": "Pharmacopoeia ದ weight variation test, chart ಆಗಿ. 250 mg ಅಥವಾ ಹೆಚ್ಚಿನ ಇಪ್ಪತ್ತು tablets ತಮ್ಮ average weight ಇಂದ ಗರಿಷ್ಠ 5% ಬೇರೆ ಇರಬಹುದು. ಈ program ಅವುಗಳ weights ಅನ್ನು ಎರಡೂ limits ಜೊತೆ histogram ಆಗಿ ಬರೆದು, ಅವುಗಳ ಹೊರಗಿನ ಪ್ರತಿ tablet ಎಣಿಸುತ್ತೆ.",
        "plot": {"alt": "244 ಮತ್ತು 256 mg ನಡುವೆ 20 tablet weights ನ histogram, ಕೆಂಪು dashed limit lines ದೂರದಲ್ಲಿ 237.7 ಮತ್ತು 262.7 mg ನಲ್ಲಿ"},
        "keyTerms": [
            {"meaning": "Histogram: ಪ್ರತಿ bin ನ values ಎಣಿಸುವ bars."},
            {"meaning": "Bin edges 244, 246 ... 256; bins=6 ಆರು ಸಮ bins ಮಾಡುತ್ತಿತ್ತು."},
            {"meaning": "ಪ್ರತಿ bar ಸುತ್ತ outline."},
            {"meaning": "x ನಲ್ಲಿ chart ಅಡ್ಡಲಾಗಿ vertical line: ಒಂದು limit."},
            {"meaning": "ಪ್ರತಿ item ಗೆ ಜೋಡಿಸದ ಒಂದು dot: ಎರಡು measurements ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ?"},
            {"meaning": "ಪ್ರತಿ group ಗೆ ಒಂದು box: median, quartiles, whiskers ಮತ್ತು outliers."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors ನೀವು chart ಗೆ ಕೊಡುವುದು ಮತ್ತು ಅದಕ್ಕೆ ಬೇಕಾದ್ದರ ನಡುವಿನ mismatch ಇಂದ ಬರುತ್ತವೆ.",
        "examples": [
            {"title": "Scatter plot ನಲ್ಲಿ x ಮತ್ತು y ನ size ಬೇರೆ", "md": "ನಾಲ್ಕು hardness values ಗೆ ಮೂರು disintegration times: ಒಂದು batch ಗೆ y ಇಲ್ಲ. `plt.plot()` ತರಹ, `plt.scatter()` ಗೆ ಪ್ರತಿ x ಗೆ ಒಂದು y ಬೇಕು. ಎರಡೂ lists ಅನ್ನು `len()` ಇಂದ ಎಣಿಸಿ ಕಾಣೆಯಾದ result ಹುಡುಕಿ."},
            {"title": "Labels ಗಿಂತ ಹೆಚ್ಚು boxes", "md": "ಎರಡು groups, ಹಾಗಾಗಿ ಎರಡು boxes, ಆದರೆ label ಒಂದೇ. `tick_labels=` ಗೆ ಪ್ರತಿ group ಗೆ ನಿಖರವಾಗಿ ಒಂದು ಹೆಸರು ಬೇಕು, ಅದೇ ಕ್ರಮದಲ್ಲಿ: `tick_labels=[\"Line A\", \"Line B\"]`."},
        ],
    },
    "mistakes": [
        {"mistake": "ಕ್ರಮವಿಲ್ಲದ measurements ನ line plot ಬರೆಯುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ tablet 1 ಅನ್ನು tablet 2 ಗೆ tablet 3 ಗೆ ಜೋಡಿಸುವ zigzag, ಅರ್ಥವಿಲ್ಲದ್ದು", "fix": "ಒಂದು measurement ನ ಹರಡುವಿಕೆಗೆ `plt.hist()`; ಪ್ರತಿ item ನ ಎರಡು measurements ಗೆ `plt.scatter()`."},
        {"mistake": "boxplot ಗೆ ಎರಡು ಬೇರೆ lists ಕೊಡುವುದು: `plt.boxplot(line_a, line_b)`", "see": "Error ಇಲ್ಲ, ಆದರೆ ಒಂದೇ box, line_a ದು, notch ಕತ್ತರಿಸಿದ್ದು: ಎರಡನೇ list ಅನ್ನು group ಅಲ್ಲ, setting (notch=) ಎಂದು ತೆಗೆದುಕೊಳ್ಳಲಾಯಿತು", "fix": "Groups ಅನ್ನು ಒಂದು list ನಲ್ಲಿ ಇಡಿ: `plt.boxplot([line_a, line_b], tick_labels=[\"A\", \"B\"])`."},
        {"mistake": "Box ನ line ಅನ್ನು mean ಎಂದು ಓದುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ report ನಲ್ಲಿ ತಪ್ಪು number", "fix": "Line **median**. ಅದನ್ನು report ಮಾಡಲು `statistics.median()`, mean ಬೇಕಾದರೆ `sum()/len()`."},
        {"mistake": "Chart ಅಚ್ಚುಕಟ್ಟಾಗಿ ಕಾಣುವವರೆಗೆ outlier ಅನ್ನು delete ಅಥವಾ ಮತ್ತೆ test ಮಾಡುವುದು", "see": "ಅಚ್ಚುಕಟ್ಟು box plot ಮತ್ತು falsified record: testing into compliance", "fix": "ಪ್ರತಿ result ಇಟ್ಟುಕೊಳ್ಳಿ. Outlier ತನಿಖೆ ಮಾಡಿ, ಸಿಕ್ಕಿದ್ದನ್ನು record ಮಾಡಿ."},
    ],
    "tasks": [
        {"title": "Capsule fill weights ನ ಹರಡುವಿಕೆ", "md": "`fill` ನ **histogram** ಅನ್ನು **6 bins** ಮತ್ತು **black edges** ಜೊತೆ ಬರೆಯಿರಿ. ನಂತರ ಅತ್ಯಂತ ಹಗುರ ಮತ್ತು ಅತ್ಯಂತ ಭಾರ fill weights print ಮಾಡಿ. Chart ಬರಬೇಕು, ಮತ್ತು output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.hist(fill, bins=6, edgecolor=\"black\"), ನಂತರ plt.show().", "min(fill) ಮತ್ತು max(fill) ಅತ್ಯಂತ ಹಗುರ ಮತ್ತು ಭಾರ ಕೊಡುತ್ತವೆ."],
         "solutionNote": "Fills 294.9 ಇಂದ 305.0 mg ವರೆಗೆ ಹರಡಿವೆ, ಸುಮಾರು 300 ± 5 mg. 300 mg ಅಥವಾ ಹೆಚ್ಚಿನ capsules ಗೆ pharmacopoeia average ನ ± 7.5% ಅನುಮತಿಸುತ್ತೆ, ಹಾಗಾಗಿ ಈ batch ಆರಾಮವಾಗಿ ಒಳಗಿದೆ."},
        {"title": "ಹೆಚ್ಚು hard tablets, ಕಡಿಮೆ friable?", "md": "Hardness (x) ಎದುರು friability (y) ನ **scatter plot** ಅನ್ನು axis labels ಜೊತೆ ಬರೆಯಿರಿ. ನಂತರ ಅವುಗಳ **correlation** ಅನ್ನು 2 decimals ಗೆ round ಮಾಡಿ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.scatter(trials[\"hardness\"], trials[\"friability\"])", "round(trials[\"hardness\"].corr(trials[\"friability\"]), 2)"],
         "solutionNote": "−0.99 correlation: hardness ಏರಿದಂತೆ friability ಇಳಿಯುತ್ತೆ, ಬಹುತೇಕ ನೇರ line ನಲ್ಲಿ. Friability ಗೆ pharmacopoeia limit 1%; ಎಂಟೂ trials pass, ಅತ್ಯಂತ soft ಆದದ್ದು fail ಗೆ ಅತ್ಯಂತ ಹತ್ತಿರ."},
        {"title": "ಮೂರು API suppliers ಹೋಲಿಕೆ", "md": "ಮೂರು suppliers ನ **box plots** ಅನ್ನು ಪಕ್ಕ ಪಕ್ಕ ಬರೆಯಿರಿ, labels `S1`, `S2` ಮತ್ತು `S3`. ನಂತರ ಪ್ರತಿಯೊಂದರ **median** print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.boxplot([s1, s2, s3], tick_labels=[\"S1\", \"S2\", \"S3\"])", "statistics.median(s1), s2 ಮತ್ತು s3 ಗೂ ಹಾಗೆಯೇ."],
         "solutionNote": "Medians ಬಹುತೇಕ ಒಂದೇ, ಆದರೆ boxes ಅಲ್ಲ: S2 ನ box ಹಲವು ಪಟ್ಟು ಎತ್ತರ. ಅದರ tablets 95.9 ಇಂದ 103.1% ವರೆಗೆ ತೂಗಾಡುತ್ತವೆ. ಎಲ್ಲವೂ 95–105% ಒಳಗೆ, ಆದರೆ ಪ್ರಶ್ನಿಸಬೇಕಾದ supplier S2. ಕೇವಲ medians ಇದನ್ನು ಮರೆಮಾಡುತ್ತಿದ್ದವು."},
        {"title": "ಕಡಿಮೆ ತುಂಬಿದ bottle ಹುಡುಕಿ", "md": "`statistics.quantiles()` ಇಂದ quartiles, ನಂತರ **fences** (Q1 ಮತ್ತು Q3 ಆಚೆ 1.5 × IQR) ಲೆಕ್ಕ ಹಾಕಿ. `vol` ನ **box plot** ಬರೆದು, fences ಅನ್ನು **2** decimals ಗೆ round ಮಾಡಿ print ಮಾಡಿ, ಮತ್ತು ಪ್ರತಿ **outlier** print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["q1, q2, q3 = statistics.quantiles(vol, n=4, method=\"inclusive\"); iqr = q3 - q1", "low = q1 - 1.5 * iqr ಮತ್ತು high = q3 + 1.5 * iqr; vol ಮೇಲೆ loop ಮಾಡಿ, low ಗಿಂತ ಕೆಳಗಿನ ಅಥವಾ high ಗಿಂತ ಮೇಲಿನ ಪ್ರತಿ v print ಮಾಡಿ."],
         "solutionNote": "97.1 mL ಉಳಿದವುಗಳಿಗಿಂತ ತುಂಬಾ ಕೆಳಗೆ. ಒಂದು ಕಡಿಮೆ ತುಂಬಿದ bottle filling nozzle ಕಡೆ ಬೆರಳು ತೋರಿಸುತ್ತೆ; line check ಆಗುತ್ತೆ ಮತ್ತು result record ಆಗುತ್ತೆ, ತೆಗೆದುಹಾಕುವುದಿಲ್ಲ."},
    ],
    "quiz": [
        {"q": "ನೀವು 20 tablets ತೂಗಿದ್ದೀರಿ ಮತ್ತು weights ಹೇಗೆ ಹರಡಿವೆ ಎಂದು ನೋಡಬೇಕು. ಯಾವ chart?", "why": "Histogram ಪ್ರತಿ bin ನಲ್ಲಿ ಎಷ್ಟು values ಎಂದು ಎಣಿಸುತ್ತೆ, ಅದು ಒಂದು measurement ನ ಹರಡುವಿಕೆ ತೋರಿಸುತ್ತೆ."},
        {"q": "Histogram ನಲ್ಲಿ bar ನ ಎತ್ತರ ಏನು ತೋರಿಸುತ್ತೆ?", "why": "ಪ್ರತಿ bar ತನ್ನ ಎರಡು bin edges ನಡುವಿನ values ಎಣಿಸುತ್ತೆ."},
        {"q": "Hardness ಮತ್ತು disintegration time ನ scatter plot ನ correlation 0.99. ಅದರ ಅರ್ಥ?", "why": "+1 ಹತ್ತಿರ ಎಂದರೆ ಬಲವಾದ positive ನೇರ-line ಸಂಬಂಧ. Correlation ಒಂದೇ cause ಸಾಬೀತು ಮಾಡುವುದಿಲ್ಲ."},
        {"q": "Box plot ನ box ಒಳಗಿನ line ಏನು?", "why": "ಮಧ್ಯದ line median; box Q1 ಇಂದ Q3 ವರೆಗೆ."},
        {"q": "Q1 = 80 ಮತ್ತು Q3 = 84. ಯಾವ value ಗಿಂತ ಮೇಲಿನ point outlier?", "why": "IQR = 4, ಹಾಗಾಗಿ ಮೇಲಿನ fence 84 + 1.5 × 4 = 90."},
        {"q": "ಯಾವುದು ಎರಡು box plots ಅನ್ನು ಪಕ್ಕ ಪಕ್ಕ ಬರೆಯುತ್ತೆ?", "why": "boxplot groups ಇರುವ ಒಂದು list ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ; tick_labels ಪ್ರತಿ box ಗೆ ಹೆಸರು ಕೊಡುತ್ತೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 5.2 · Histograms, scatter ಮತ್ತು box plots",
        "children": [
            {"label": "Histogram", "children": [{"label": "plt.hist(values, bins)"}, {"label": "Bar = ಪ್ರತಿ bin ನ ಎಣಿಕೆ"}, {"label": "ಹರಡುವಿಕೆ ತೋರಿಸುತ್ತೆ"}]},
            {"label": "Scatter", "children": [{"label": "plt.scatter(x, y)"}, {"label": "Dots, ಜೋಡಿಸಿಲ್ಲ"}, {"label": "Correlation −1 ಇಂದ +1"}]},
            {"label": "Box plot", "children": [{"label": "plt.boxplot([a, b], tick_labels)"}, {"label": "Box ನಲ್ಲಿ median"}, {"label": "Box = Q1 ಇಂದ Q3"}]},
            {"label": "Outliers", "children": [{"label": "Fences: 1.5 × IQR"}, {"label": "statistics.quantiles()"}, {"label": "ತನಿಖೆ ಮಾಡಿ, delete ಬೇಡ"}]},
            {"label": "ಯಾವ chart?", "children": [{"label": "ಸಮಯ → line"}, {"label": "ಹರಡುವಿಕೆ → histogram"}, {"label": "Groups → box plot"}]},
        ],
    },
    "summary": [
        "**Histogram**, `plt.hist(values, bins=...)`, ಒಂದು measurement ಹೇಗೆ ಹರಡಿದೆ ಎಂದು ತೋರಿಸುತ್ತೆ: ಪ್ರತಿ bar ತನ್ನ bin ನ values ಎಣಿಸುತ್ತೆ.",
        "**Scatter plot**, `plt.scatter(x, y)`, ಎರಡು measurements ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ ಎಂದು ತೋರಿಸುತ್ತೆ; `.corr()` correlation ಕೊಡುತ್ತೆ, −1 ಇಂದ +1. Correlation ಎಂದರೆ cause ಅಲ್ಲ.",
        "**Box plot**, `plt.boxplot([a, b], tick_labels=[...])`, groups ಹೋಲಿಸುತ್ತೆ: box ನಲ್ಲಿ median, Q1 ಇಂದ Q3 ವರೆಗೆ box, ಸಾಮಾನ್ಯ extreme values ವರೆಗೆ whiskers.",
        "Box ಇಂದ 1.5 × IQR ಗಿಂತ ಹೆಚ್ಚು ದೂರದ points **outliers** ಆಗಿ ಬರೆಯಲ್ಪಡುತ್ತವೆ. Outlier ತನಿಖೆ ಮಾಡಲಾಗುತ್ತೆ, ಎಂದೂ delete ಅಥವಾ ಮರು-test ಮಾಡಿ ತೆಗೆಯುವುದಿಲ್ಲ.",
        "ಪ್ರಶ್ನೆಯಿಂದ chart ಆರಿಸಿ: ಸಮಯದ ಜೊತೆ ಬದಲಾವಣೆ → line, ಹರಡುವಿಕೆ → histogram, ಸಂಬಂಧ → scatter, groups → box plot.",
    ],
}

NARR = {
    "hi": [
        "यह program बीस tablets पर weight variation test चलाता है और उसे chart पर बनाता है।",
        "बीस weights, milligram में, उसी क्रम में जिसमें तौली गईं। List अगली line में जारी है।",
        "Average weight: sum को गिनती से भाग। Nines की लंबी पूँछ computer के decimals रखने का तरीका है; print करते समय round उसे साफ़ कर देता है।",
        "Limits average से पाँच percent दोनों तरफ़ हैं: उसका पंचानवे और एक सौ पाँच percent।",
        "एक histogram, दो milligram चौड़े bins के साथ, दो सौ चौवालीस से दो सौ छप्पन तक, bars पर black edges के साथ।",
        "axvline vertical lines बनाता है: निचली और ऊपरी limit, लाल रंग में।",
        "Chart। हर bar दोनों लाल lines के काफ़ी अंदर है। फैलाव लगभग ग्यारह milligram है; limits पच्चीस allow करती हैं।",
        "Loop हर weight को दोनों limits से check करता है और बाहर वालों को गिनता है।",
        "Average, दो सौ पचास point दो milligram।",
        "Limits, दो सौ सैंतीस point सात से दो सौ बासठ point सात।",
        "बाहर कोई नहीं। Chart और गिनती एक बात कहते हैं: यह batch test का यह हिस्सा pass करता है।",
    ],
    "kn": [
        "ಈ program ಇಪ್ಪತ್ತು tablets ಮೇಲೆ weight variation test ನಡೆಸಿ ಅದನ್ನು chart ಮೇಲೆ ಬರೆಯುತ್ತೆ.",
        "ಇಪ್ಪತ್ತು weights, milligram ನಲ್ಲಿ, ತೂಗಿದ ಕ್ರಮದಲ್ಲಿ. List ಮುಂದಿನ line ನಲ್ಲಿ ಮುಂದುವರಿಯುತ್ತೆ.",
        "Average weight: sum ಅನ್ನು ಎಣಿಕೆಯಿಂದ ಭಾಗಿಸಿದ್ದು. Nines ನ ಉದ್ದ ಬಾಲ computer decimals ಇಡುವ ರೀತಿ; print ಮಾಡುವಾಗ round ಅದನ್ನು ಅಚ್ಚುಕಟ್ಟು ಮಾಡುತ್ತೆ.",
        "Limits average ಇಂದ ಐದು percent ಎರಡೂ ಬದಿಗೆ: ಅದರ ತೊಂಬತ್ತೈದು ಮತ್ತು ನೂರ ಐದು percent.",
        "ಒಂದು histogram, ಎರಡು milligram ಅಗಲದ bins ಜೊತೆ, ಇನ್ನೂರ ನಲವತ್ತನಾಲ್ಕರಿಂದ ಇನ್ನೂರ ಐವತ್ತಾರರವರೆಗೆ, bars ಮೇಲೆ black edges ಜೊತೆ.",
        "axvline vertical lines ಬರೆಯುತ್ತೆ: ಕೆಳಗಿನ ಮತ್ತು ಮೇಲಿನ limit, ಕೆಂಪು ಬಣ್ಣದಲ್ಲಿ.",
        "Chart. ಪ್ರತಿ bar ಎರಡೂ ಕೆಂಪು lines ನ ಚೆನ್ನಾಗಿ ಒಳಗಿದೆ. ಹರಡುವಿಕೆ ಸುಮಾರು ಹನ್ನೊಂದು milligram; limits ಇಪ್ಪತ್ತೈದು ಅನುಮತಿಸುತ್ತವೆ.",
        "Loop ಪ್ರತಿ weight ಅನ್ನು ಎರಡೂ limits ಎದುರು check ಮಾಡಿ ಹೊರಗಿನವನ್ನು ಎಣಿಸುತ್ತೆ.",
        "Average, ಇನ್ನೂರ ಐವತ್ತು point ಎರಡು milligram.",
        "Limits, ಇನ್ನೂರ ಮೂವತ್ತೇಳು point ಏಳು ಇಂದ ಇನ್ನೂರ ಅರವತ್ತೆರಡು point ಏಳು.",
        "ಹೊರಗೆ ಯಾವುದೂ ಇಲ್ಲ. Chart ಮತ್ತು ಎಣಿಕೆ ಒಂದೇ ಮಾತು ಹೇಳುತ್ತವೆ: ಈ batch test ನ ಈ ಭಾಗ pass ಮಾಡುತ್ತೆ.",
    ],
}

ANIM = {
    "hi": [
        "बीस tablet weights, दो सौ चौवालीस point आठ से दो सौ पचपन point चार milligram तक।",
        "पहला step। Range को दो milligram चौड़े बराबर हिस्सों में काटा जाता है। ये bins हैं।",
        "दूसरा step। हर weight अपने bin में डाला जाता है। दो सौ अड़तालीस point दो, दो सौ अड़तालीस से दो सौ पचास वाले bin में जाता है।",
        "तीसरा step। हर bin की गिनती उसके bar की ऊँचाई बनती है।",
        "बीच में ऊँचा, किनारों पर छोटा: ज़्यादातर tablets का weight average के पास है। Histogram इसी shape के लिए है।",
    ],
    "kn": [
        "ಇಪ್ಪತ್ತು tablet weights, ಇನ್ನೂರ ನಲವತ್ತನಾಲ್ಕು point ಎಂಟರಿಂದ ಇನ್ನೂರ ಐವತ್ತೈದು point ನಾಲ್ಕು milligram ವರೆಗೆ.",
        "ಮೊದಲ step. Range ಅನ್ನು ಎರಡು milligram ಅಗಲದ ಸಮ ಭಾಗಗಳಾಗಿ ಕತ್ತರಿಸಲಾಗುತ್ತೆ. ಇವು bins.",
        "ಎರಡನೇ step. ಪ್ರತಿ weight ತನ್ನ bin ಗೆ ಬೀಳುತ್ತೆ. ಇನ್ನೂರ ನಲವತ್ತೆಂಟು point ಎರಡು, ಇನ್ನೂರ ನಲವತ್ತೆಂಟರಿಂದ ಇನ್ನೂರ ಐವತ್ತರ bin ಗೆ ಹೋಗುತ್ತೆ.",
        "ಮೂರನೇ step. ಪ್ರತಿ bin ನ ಎಣಿಕೆ ಅದರ bar ನ ಎತ್ತರ ಆಗುತ್ತೆ.",
        "ಮಧ್ಯದಲ್ಲಿ ಎತ್ತರ, ಅಂಚುಗಳಲ್ಲಿ ಗಿಡ್ಡ: ಹೆಚ್ಚಿನ tablets ನ weight average ಹತ್ತಿರ. Histogram ಇರುವುದೇ ಈ shape ಗಾಗಿ.",
    ],
}

if __name__ == "__main__":
    build("5-2", "anim-hist", T, NARR, ANIM)
