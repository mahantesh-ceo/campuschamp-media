"""Lesson 5.5 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en55", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_5-5_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "ज़्यादा reports, ज़्यादा खतरा?",
        "md": "एक hospital का ADR monitoring centre अपना साल देखता है। Antibiotic A की 120 suspected **adverse drug reaction** reports हैं; Antibiotic B की 45। एक जल्दी का bar chart A को लगभग तीन गुना खतरनाक दिखाता है।\n\nफिर एक pharmacist एक सवाल पूछता है: हर drug कितने मरीज़ों ने ली? A 60,000 बार prescribe हुई, B सिर्फ़ 9,000 बार। हर 1000 prescriptions पर, A की 2 reports हैं और B की 5। Ranking उलट जाती है।\n\nयह सवाल — *कितने में से?* — **pharmacovigilance** का केंद्र है, दवाओं के मरीज़ों तक पहुँचने के बाद नुकसान पर नज़र रखने का काम। यह lesson **bar charts** सिखाता है, groups की तुलना का आम chart, और counts को **rates** में कैसे बदलें ताकि bars सच बताएँ।",
    },
    "learn": [
        "**plt.bar()** और **plt.barh()** से **bar charts** कैसे बनाएँ, sort करें, और **plt.bar_label()** से उन पर values लिखें",
        "**Reporting rate** (हर 1000 prescriptions पर reports) count से ज़्यादा उचित क्यों है, और इसे कैसे निकालें",
        "**Grouped bars** से दो groups की तुलना कैसे करें और **stacked bars** (**bottom=**) से पूरे के हिस्से कैसे दिखाएँ",
        "**ADR** क्या है, उसे **serious** क्या बनाता है, और भारत का **Pharmacovigilance Programme (PvPI)** reports कैसे इकट्ठा करता है",
    ],
    "explanation": [
        {
            "heading": "Bar charts: plt.bar()",
            "md": "Line plots (5.1) समय के साथ बदलाव दिखाते हैं। जब x axis अलग-अलग **categories** का set हो — reactions, drugs, wards — तो **bar chart** use कीजिए: हर category के लिए एक bar, उसकी ऊँचाई value।\n\n" + E.C_BAR + "\n" + E.O_BAR + "\n" + E.img("s1", "छह reaction types का bar chart; skin rash 46 पर सबसे ऊँचा, dizziness 9 पर सबसे छोटा") + "\n\n`plt.bar(reactions, counts)` category के नाम और ऊँचाइयाँ, एक ही क्रम में, लेता है। Matplotlib नामों को x axis पर बराबर दूरी पर रखता है। `sum(counts)` कुल है, और `counts.index(max(counts))` सबसे बड़े count की position ढूँढता है, जैसे 5.4 में।\n\nयहाँ सबसे ज़्यादा report हुई reaction skin rash है, 143 में से 46 reports।",
            "callout": {"title": "ADR और PvPI", "md": "**Adverse drug reaction (ADR)** सामान्य dose पर दवा की हानिकारक, अनचाही प्रतिक्रिया है। भारत में suspected ADRs **Pharmacovigilance Programme of India (PvPI)** को report होती हैं, जिसे Indian Pharmacopoeia Commission hospitals और medical colleges के ADR monitoring centres के ज़रिए चलाता है। Doctors, pharmacists, nurses और मरीज़ सभी report कर सकते हैं। Report एक **संदेह** है: यह बताती है कि reaction drug के बाद हुई, यह नहीं कि drug ने ही पक्का उसे पैदा किया।"},
        },
        {
            "heading": "Sorted, आड़ी bars, labels के साथ",
            "md": "बेतरतीब क्रम की bars reader को ढूँढने पर मजबूर करती हैं। उन्हें sort कीजिए, आड़ा कीजिए ताकि लंबे नाम आ जाएँ, और हर bar पर value लिखिए।\n\n" + E.C_SORT + "\n" + E.O_SORT + "\n" + E.img("s2", "आड़ी bars, नीचे dizziness 9 से ऊपर skin rash 46 तक sorted, हर एक के सिरे पर उसका count लिखा") + "\n\n- `sorted(data, key=data.get)` dictionary के नामों को उनकी values से sort करता है: `key=` `sorted()` को बताता है कि क्या compare करना है, और `data.get` हर नाम का count देखता है।\n- `[data[r] for r in order]` counts को उसी sorted क्रम में बनाता है।\n- `plt.barh()` **आड़ी** bars बनाता है: नाम y axis पर, values x के साथ। यह पहला नाम सबसे नीचे बनाता है, इसलिए smallest-first सबसे बड़ी bar को ऊपर रखता है।\n- `plt.bar()` और `plt.barh()` bars लौटाते हैं; `plt.bar_label(bars)` हर value को उसकी bar के सिरे पर लिखता है।",
            "callout": {"title": "Bars शून्य से शुरू होती हैं", "md": "Bar अपनी value अपनी **लंबाई** से दिखाती है, इसलिए axis 0 से शुरू होनी चाहिए। अगर bar axis 40 से शुरू हो, तो 46 का count 41 से आठ गुना लंबा दिखता है। Matplotlib bars को खुद 0 से शुरू करता है: इसे `plt.ylim()` या `plt.xlim()` से मत बदलिए।"},
        },
        {
            "heading": "Counts या rates?",
            "md": "जो drug ज़्यादा prescribe होती है उसकी reports ज़्यादा आएँगी, भले वह ज़्यादा हानिकारक न हो। उचित तुलना के लिए, उसके use से भाग दीजिए: **reporting rate**।\n\n*rate per 1000 = reports / prescriptions × 1000*\n\n" + E.C_RATE + "\n" + E.O_RATE + "\n" + E.img("s3", "दो bar charts: reports की संख्या से Antibiotic A सबसे ऊँचा; हर 1000 prescriptions पर reports से Antibiotic B सबसे ऊँचा") + "\n\nदोनों charts उलटी कहानियाँ बताते हैं। Count से Antibiotic A सबसे बुरा दिखता है। Rate से A सबसे कम है: हर 1000 prescriptions पर 2 reports, B के 5 के मुकाबले।\n\n`× 1000` एक छोटे अंश (0.005) को ऐसे number में बदलता है जो लोग पढ़ सकें (हर 1000 पर 5)। छोटे rates अक्सर हर 10,000 या हर 100,000 पर दिए जाते हैं; हमेशा बताइए कि किस पर।",
            "callout": {"title": "Reports, cases नहीं हैं", "md": "ज़्यादातर ADRs कभी report नहीं होतीं, इसलिए reporting rate नुकसान की असली दर नहीं है। Reporting तब भी बढ़ती है जब drug नई हो, खबरों में हो, या उस पर कड़ी नज़र हो। Rates pharmacovigilance team को **signal** — जाँच लायक संभावित संबंध — पहचानने में मदद करते हैं, पर अकेले reports का chart यह साबित नहीं कर सकता कि एक drug दूसरी से ज़्यादा खतरनाक है।"},
        },
        {
            "heading": "Grouped bars: दो साल साथ-साथ",
            "md": "हर category में दो groups की तुलना के लिए, उनकी bars साथ-साथ रखिए। हर जोड़ी x axis पर एक position साझा करती है, आधी bar बाएँ और दाएँ खिसकी हुई।\n\n" + E.C_GROUP + "\n" + E.O_GROUP + "\n" + E.img("s4", "हर quarter के लिए bars की जोड़ी, 2023 और 2024 साथ-साथ; 2024 की हर bar ऊँची") + "\n\n- `np.arange(len(quarters))` positions 0, 1, 2, 3 देता है, NumPy array (3.4) के रूप में, इसलिए `x - width / 2` हर position को एक साथ खिसकाता है।\n- `width=0.4` हर bar को 0.4 चौड़ा बनाता है; दो मिलकर जगह का 0.8 भरती हैं, quarters के बीच gap छोड़ते हुए।\n- `plt.xticks(x, quarters)` quarter के नाम जोड़ियों के नीचे रखता है।\n\n2024 में reports लगभग 30% बढ़ीं, हर quarter में।",
            "callout": {"title": "ज़्यादा reports अच्छी खबर हो सकती हैं", "md": "अगर hospital ने 2024 की शुरुआत में staff को ADRs report करने की training दी, तो reports में बढ़त का सबसे संभावित मतलब **बेहतर reporting** है, ज़्यादा नुकसान नहीं। Reports में बदलाव को safety में बदलाव मानने से पहले पूछिए कि लोगों के report करने के तरीके में क्या बदला।"},
        },
        {
            "heading": "Stacked bars: पूरे के हिस्से",
            "md": "सभी reactions एक जैसी नहीं होतीं। Stacked bar हर bar को हिस्सों में बाँटती है — यहाँ **serious** और **non-serious** reports — ताकि reader कुल और मिश्रण दोनों देखे।\n\n" + E.C_STACK + "\n" + E.O_STACK + "\n" + E.img("s5", "तीन antibiotics की stacked bars: बड़ा non-serious हिस्सा और ऊपर छोटा लाल serious हिस्सा; Antibiotic B का लाल हिस्सा सबसे बड़ा अंश") + "\n\nदूसरे `plt.bar()` में `bottom=non_serious` है: हर serious bar वहाँ से शुरू होती है जहाँ non-serious bar खत्म होती है, इसलिए दोनों मिलकर कुल तक पहुँचती हैं। अलग `color=` serious हिस्से को उभारता है।\n\nAntibiotic B की reports A से कम हैं, पर उनमें से पाँच में एक serious है, A के हिस्से का चार गुना। अपने ऊँचे rate (section 3) के साथ, B वह drug है जिसे centre सबसे पहले देखेगा।",
            "callout": {"title": "Serious ADR", "md": "ADR **serious** है अगर उससे मृत्यु हो, जान को खतरा हो, hospital में भर्ती या लंबा रुकना पड़े, स्थायी विकलांगता हो, या जन्म दोष हो। Serious reports जल्दी आगे भेजी जाती हैं और पहले review होती हैं। *Serious* परिणाम के बारे में है; *severe* सिर्फ़ तीव्रता बताता है: तेज़ सिरदर्द आमतौर पर serious नहीं होता।"},
        },
    ],
    "walkthrough": {
        "intro": "पाँच antibiotics की एक साल की ADR reports, pandas (Unit IV) से reporting rates में बदली गईं, sort की गईं, और overall rate mark करके labelled आड़ी bars के रूप में बनाई गईं।",
        "plot": {"alt": "हर 1000 prescriptions पर reports की आड़ी bars, नीचे Antibiotic D 1.5 से ऊपर Antibiotic B 5.0 तक sorted, हर एक labelled, सभी पाँच के लिए 2.6 पर लाल dashed line"},
        "keyTerms": [
            {"meaning": "Reporting rates का नया column, हर row के लिए एक साथ निकाला गया।"},
            {"meaning": "Rows rate से sorted, सबसे छोटी पहले।"},
            {"meaning": "आड़ी bars: नाम y axis पर, values x के साथ।"},
            {"meaning": "हर bar की value उसके सिरे पर लिखता है; fmt=\"%.1f\" 1 decimal दिखाता है।"},
            {"meaning": "Chart पर एक x value पर खड़ी line: यहाँ, overall rate।"},
            {"meaning": "DataFrame की आखिरी row: sorting के बाद, सबसे ऊँचा rate।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors bars के पीछे के numbers से आती हैं।",
        "examples": [
            {"title": "अलग-अलग लंबाई के नाम और values", "md": "चार नाम पर तीन values: Matplotlib उन्हें जोड़ नहीं सकता। *arg 0* पहला argument है, नाम (4 items); *arg 1* values (3)। हर category को ठीक एक value दीजिए।"},
            {"title": "शून्य prescriptions से भाग देना", "md": "Loop 2.0 और 5.0 print करता है, फिर रुक जाता है: तीसरी drug की 0 prescriptions दर्ज हैं, और 0 से कुछ भाग नहीं हो सकता। Reports हों पर prescriptions न हों तो data गायब है: records जाँचिए। Loop में उसे `if prescriptions[i] == 0: continue` से छोड़िए।"},
        ],
    },
    "mistakes": [
        {"mistake": "Drugs को ADR reports की संख्या से rank करना", "see": "सबसे ज़्यादा use होने वाली drug हमेशा सबसे खतरनाक दिखती है", "fix": "Use से भाग दीजिए: हर 1000 prescriptions या मरीज़ों पर reports, और बताइए किस पर।"},
        {"mistake": "Bar chart की axis शून्य से ऊपर शुरू करना", "see": "छोटे फ़र्क बहुत बड़े दिखते हैं, क्योंकि bar की लंबाई value से मेल नहीं खाती", "fix": "Bar axes 0 से शुरू रहने दीजिए। फ़र्क छोटे हों तो numbers से बताइए।"},
        {"mistake": "Grouped bars एक ही positions पर बनाना", "see": "Bars का दूसरा set पहले को छिपा देता है", "fix": "उन्हें खिसकाइए: `x - width / 2` और `x + width / 2`, दोनों पर `width=` के साथ, फिर `plt.xticks(x, names)`।"},
        {"mistake": "ADR report को सबूत मानना कि drug ने reaction पैदा की", "see": "गलत निष्कर्ष, और दवा के साथ अन्याय", "fix": "Report एक संदेह है। Rates signals की ओर इशारा करते हैं; कारण का फ़ैसला trained assessors हर case में करते हैं।"},
    ],
    "tasks": [
        {"title": "उम्र के हिसाब से reports", "md": "Age group के हिसाब से reports का **bar chart** बनाइए, axis labels के साथ। आखिरी lines bars गिनती हैं और सबसे बड़े group का नाम बताती हैं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.bar(ages, counts)", "plt.xlabel(\"Age group\") और plt.ylabel(\"Number of reports\"), chart वापस पढ़ने वाली lines से पहले।"]},
        {"title": "Count या rate?", "md": "हर ward की **हर 1000 मरीज़ों पर reports** निकालिए, 1 decimal तक round करके print कीजिए, और rates का **bar chart** बनाइए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["for i in range(len(wards)): rate = reports[i] / patients[i] * 1000", "print(wards[i] + \":\", round(rate, 1)), हर rate को list में जोड़िए, फिर plt.bar(wards, rates)।"],
         "solutionNote": "Paediatrics की reports सबसे कम हैं, 9, पर rate सबसे ऊँचा, हर 1000 मरीज़ों पर 15। बच्चे एक छोटा group हैं जो कई दवाओं पर अलग प्रतिक्रिया देते हैं, इसलिए वहाँ ऊँचा rate करीबी नज़र माँगता है, जिसे raw count छिपा देता।"},
        {"title": "दो hospitals, साथ-साथ", "md": "**Grouped bars** बनाइए: Hospital 1 आधी bar बाएँ, Hospital 2 आधी bar दाएँ, labels `Hospital 1` और `Hospital 2` के साथ, हर जोड़ी के नीचे reaction के नाम और एक **legend**। आखिरी lines chart वापस पढ़ती हैं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.bar(x - width / 2, hosp1, width=width, label=\"Hospital 1\"), और hosp2 के लिए + के साथ वही।", "plt.xticks(x, reactions), फिर plt.legend(), chart वापस पढ़ने वाली lines से पहले।"]},
        {"title": "कितनी serious हैं?", "md": "**Stacked bars** बनाइए: नीचे non-serious, उनके ऊपर serious। फिर हर drug की serious reports का percentage, 1 decimal तक round करके, print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.bar(drugs, non_serious), फिर plt.bar(drugs, serious, bottom=non_serious)।", "Loop में: total = serious[i] + non_serious[i]; print(drugs[i] + \":\", round(serious[i] / total * 100, 1), \"% serious\")"],
         "solutionNote": "Antibiotic E की reports भी ज़्यादा हैं और serious हिस्सा भी ऊँचा। कोई निष्कर्ष निकालने से पहले centre देखेगा कि हर drug की कितनी prescriptions थीं, और आठ serious reports को एक-एक करके review करेगा।"},
    ],
    "quiz": [
        {"q": "छह reaction types में से हर एक की ADR reports की संख्या के लिए कौन-सा chart ठीक है?", "why": "अलग categories की तुलना bars से होती है। Line plots समय के साथ बदलाव के लिए हैं; histograms एक measurement के फैलाव के लिए।"},
        {"q": "Drug X: 200 reports, 100,000 prescriptions। Drug Y: 60 reports, 10,000 prescriptions। किसका reporting rate ज़्यादा है?", "why": "X: 200 / 100,000 × 1000 = 2। Y: 60 / 10,000 × 1000 = 6। Y की reports कम हैं पर rate तीन गुना।"},
        {"q": "`plt.bar(drugs, serious, bottom=non_serious)` में `bottom=non_serious` क्या करता है?", "why": "bottom= तय करता है कि हर bar कहाँ से शुरू हो, इसलिए serious हिस्सा non-serious के ऊपर stack होता है।"},
        {"q": "Grouped bars `x - width / 2` और `x + width / 2` पर क्यों बनाई जाती हैं?", "why": "दोनों sets x की positions साझा करते हैं; आधी bar की width से दोनों ओर खिसकाने पर वे एक-दूसरे के बगल में आती हैं।"},
        {"q": "Reporting workshop के बाद एक hospital में ADR reports 30% बढ़ीं। सबसे संभावित कारण क्या है?", "why": "ज़्यादातर ADRs report नहीं होतीं। Training reporting बढ़ाती है; drugs नहीं बदलती।"},
        {"q": "इनमें से क्या ADR को **serious** बनाता है?", "why": "Serious का मतलब मृत्यु, जान को खतरा, hospital में भर्ती या लंबा रुकना, स्थायी विकलांगता, या जन्म दोष। सिर्फ़ तीव्रता severity है, seriousness नहीं।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 5.5 · ADR reporting rates",
        "children": [
            {"label": "Bar charts", "children": [{"label": "plt.bar() / plt.barh()"}, {"label": "plt.bar_label()"}, {"label": "0 से शुरू"}]},
            {"label": "Sorting", "children": [{"label": "sorted(d, key=d.get)"}, {"label": "df.sort_values()"}, {"label": "सबसे बड़ी ऊपर"}]},
            {"label": "Rates", "children": [{"label": "Reports / use × 1000"}, {"label": "उचित तुलना"}, {"label": "Denominator बताइए"}]},
            {"label": "Grouped और stacked", "children": [{"label": "x ± width / 2"}, {"label": "plt.xticks(x, names)"}, {"label": "bottom="}]},
            {"label": "Pharmacovigilance", "children": [{"label": "ADR · PvPI"}, {"label": "Serious ADR"}, {"label": "Signal, सबूत नहीं"}]},
        ],
    },
    "summary": [
        "**Bar chart**, `plt.bar()` या `plt.barh()`, अलग categories की तुलना करता है; bars sort कीजिए, `plt.bar_label()` से label कीजिए, और axis 0 से शुरू रखिए।",
        "**Reporting rate**, reports / prescriptions × 1000, हर drug के use को ध्यान में रखता है; अकेले counts सबसे ज़्यादा use होने वाली drug को सबसे बुरा दिखाते हैं।",
        "**Grouped bars** `x - width / 2` और `x + width / 2` पर साथ-साथ होती हैं, `plt.xticks(x, names)` के साथ; **stacked bars** कुल और उसके हिस्से दिखाने के लिए `bottom=` use करती हैं।",
        "**ADR** सामान्य dose पर दवा की हानिकारक, अनचाही प्रतिक्रिया है; यह **serious** है अगर मृत्यु हो, जान को खतरा हो, hospital care चाहिए हो, या विकलांगता या जन्म दोष हो।",
        "भारत में suspected ADRs **PvPI** को जाती हैं। Reports संदेह हैं और ज़्यादातर ADRs report नहीं होतीं, इसलिए ADR charts जाँच लायक **signals** दिखाते हैं, सबूत नहीं।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ಹೆಚ್ಚು reports, ಹೆಚ್ಚು ಅಪಾಯ?",
        "md": "ಒಂದು hospital ನ ADR monitoring centre ತನ್ನ ವರ್ಷ ನೋಡುತ್ತೆ. Antibiotic A ಗೆ 120 suspected **adverse drug reaction** reports; Antibiotic B ಗೆ 45. ಒಂದು ತ್ವರಿತ bar chart A ಅನ್ನು ಸುಮಾರು ಮೂರು ಪಟ್ಟು ಅಪಾಯಕಾರಿ ಎಂದು ತೋರಿಸುತ್ತೆ.\n\nನಂತರ ಒಬ್ಬ pharmacist ಒಂದು ಪ್ರಶ್ನೆ ಕೇಳುತ್ತಾರೆ: ಪ್ರತಿ drug ಅನ್ನು ಎಷ್ಟು ರೋಗಿಗಳು ತೆಗೆದುಕೊಂಡರು? A 60,000 ಸಲ prescribe ಆಯಿತು, B ಕೇವಲ 9,000. ಪ್ರತಿ 1000 prescriptions ಗೆ, A ಗೆ 2 reports ಮತ್ತು B ಗೆ 5. Ranking ತಿರುಗುತ್ತೆ.\n\nಆ ಪ್ರಶ್ನೆ — *ಎಷ್ಟರಲ್ಲಿ?* — **pharmacovigilance** ನ ಹೃದಯ, ಔಷಧಿಗಳು ರೋಗಿಗಳನ್ನು ತಲುಪಿದ ನಂತರ ಹಾನಿಯ ಮೇಲೆ ನಿಗಾ ಇಡುವ ಕೆಲಸ. ಈ lesson **bar charts** ಕಲಿಸುತ್ತೆ, groups ಹೋಲಿಸುವ ಸಾಮಾನ್ಯ chart, ಮತ್ತು counts ಅನ್ನು **rates** ಆಗಿ ಬದಲಿಸಿ bars ಸತ್ಯ ಹೇಳುವಂತೆ ಮಾಡುವುದು ಹೇಗೆ.",
    },
    "learn": [
        "**plt.bar()** ಮತ್ತು **plt.barh()** ಇಂದ **bar charts** ಬರೆದು, sort ಮಾಡಿ, **plt.bar_label()** ಇಂದ ಅವುಗಳ ಮೇಲೆ values ಬರೆಯುವುದು ಹೇಗೆ",
        "**Reporting rate** (ಪ್ರತಿ 1000 prescriptions ಗೆ reports) count ಗಿಂತ ಯಾಕೆ ನ್ಯಾಯಯುತ, ಮತ್ತು ಅದನ್ನು ಲೆಕ್ಕ ಹಾಕುವುದು ಹೇಗೆ",
        "**Grouped bars** ಇಂದ ಎರಡು groups ಹೋಲಿಸುವುದು ಮತ್ತು **stacked bars** (**bottom=**) ಇಂದ ಪೂರ್ಣದ ಭಾಗಗಳನ್ನು ತೋರಿಸುವುದು ಹೇಗೆ",
        "**ADR** ಎಂದರೇನು, ಅದನ್ನು **serious** ಮಾಡುವುದು ಯಾವುದು, ಮತ್ತು ಭಾರತದ **Pharmacovigilance Programme (PvPI)** reports ಹೇಗೆ ಸಂಗ್ರಹಿಸುತ್ತೆ",
    ],
    "explanation": [
        {
            "heading": "Bar charts: plt.bar()",
            "md": "Line plots (5.1) ಸಮಯದೊಂದಿಗೆ ಬದಲಾವಣೆ ತೋರಿಸುತ್ತವೆ. x axis ಬೇರೆ ಬೇರೆ **categories** ನ set ಆಗಿದ್ದಾಗ — reactions, drugs, wards — **bar chart** ಬಳಸಿ: ಪ್ರತಿ category ಗೆ ಒಂದು bar, ಅದರ ಎತ್ತರ value.\n\n" + E.C_BAR + "\n" + E.O_BAR + "\n" + E.img("s1", "ಆರು reaction types ನ bar chart; skin rash 46 ರಲ್ಲಿ ಅತಿ ಎತ್ತರ, dizziness 9 ರಲ್ಲಿ ಅತಿ ಚಿಕ್ಕದು") + "\n\n`plt.bar(reactions, counts)` category ಹೆಸರುಗಳು ಮತ್ತು ಎತ್ತರಗಳನ್ನು, ಒಂದೇ ಕ್ರಮದಲ್ಲಿ, ತೆಗೆದುಕೊಳ್ಳುತ್ತೆ. Matplotlib ಹೆಸರುಗಳನ್ನು x axis ಮೇಲೆ ಸಮ ಅಂತರದಲ್ಲಿ ಇಡುತ್ತೆ. `sum(counts)` ಒಟ್ಟು, ಮತ್ತು `counts.index(max(counts))` ಅತಿ ದೊಡ್ಡ count ನ position ಹುಡುಕುತ್ತೆ, 5.4 ರಂತೆ.\n\nಇಲ್ಲಿ ಅತಿ ಹೆಚ್ಚು report ಆದ reaction skin rash, 143 ರಲ್ಲಿ 46 reports.",
            "callout": {"title": "ADR ಮತ್ತು PvPI", "md": "**Adverse drug reaction (ADR)** ಸಾಮಾನ್ಯ dose ನಲ್ಲಿ ಔಷಧಿಯ ಹಾನಿಕಾರಕ, ಅನಪೇಕ್ಷಿತ ಪ್ರತಿಕ್ರಿಯೆ. ಭಾರತದಲ್ಲಿ suspected ADRs ಅನ್ನು **Pharmacovigilance Programme of India (PvPI)** ಗೆ report ಮಾಡಲಾಗುತ್ತೆ, ಇದನ್ನು Indian Pharmacopoeia Commission hospitals ಮತ್ತು medical colleges ನ ADR monitoring centres ಮೂಲಕ ನಡೆಸುತ್ತೆ. Doctors, pharmacists, nurses ಮತ್ತು ರೋಗಿಗಳು ಎಲ್ಲರೂ report ಮಾಡಬಹುದು. Report ಒಂದು **ಸಂಶಯ**: reaction drug ನಂತರ ಆಯಿತು ಎನ್ನುತ್ತೆ, drug ಖಚಿತವಾಗಿ ಅದನ್ನು ಉಂಟುಮಾಡಿತು ಎಂದಲ್ಲ."},
        },
        {
            "heading": "Sorted, ಅಡ್ಡ bars, labels ಜೊತೆ",
            "md": "ಅಸ್ತವ್ಯಸ್ತ ಕ್ರಮದ bars reader ಅನ್ನು ಹುಡುಕುವಂತೆ ಮಾಡುತ್ತವೆ. ಅವನ್ನು sort ಮಾಡಿ, ಉದ್ದ ಹೆಸರುಗಳು ಹಿಡಿಸುವಂತೆ ಅಡ್ಡ ಮಾಡಿ, ಮತ್ತು ಪ್ರತಿ bar ಮೇಲೆ value ಬರೆಯಿರಿ.\n\n" + E.C_SORT + "\n" + E.O_SORT + "\n" + E.img("s2", "ಅಡ್ಡ bars, ಕೆಳಗೆ dizziness 9 ಇಂದ ಮೇಲೆ skin rash 46 ವರೆಗೆ sorted, ಪ್ರತಿಯೊಂದರ ತುದಿಯಲ್ಲಿ ಅದರ count ಬರೆದಿದೆ") + "\n\n- `sorted(data, key=data.get)` dictionary ಯ ಹೆಸರುಗಳನ್ನು ಅವುಗಳ values ಪ್ರಕಾರ sort ಮಾಡುತ್ತೆ: `key=` `sorted()` ಗೆ ಏನನ್ನು ಹೋಲಿಸಬೇಕು ಎಂದು ಹೇಳುತ್ತೆ, ಮತ್ತು `data.get` ಪ್ರತಿ ಹೆಸರಿನ count ನೋಡುತ್ತೆ.\n- `[data[r] for r in order]` counts ಅನ್ನು ಅದೇ sorted ಕ್ರಮದಲ್ಲಿ ಕಟ್ಟುತ್ತೆ.\n- `plt.barh()` **ಅಡ್ಡ** bars ಬರೆಯುತ್ತೆ: ಹೆಸರುಗಳು y axis ಮೇಲೆ, values x ಉದ್ದಕ್ಕೂ. ಇದು ಮೊದಲ ಹೆಸರನ್ನು ಕೆಳಗೆ ಬರೆಯುತ್ತೆ, ಹಾಗಾಗಿ smallest-first ಅತಿ ದೊಡ್ಡ bar ಅನ್ನು ಮೇಲೆ ಇಡುತ್ತೆ.\n- `plt.bar()` ಮತ್ತು `plt.barh()` bars ಕೊಡುತ್ತವೆ; `plt.bar_label(bars)` ಪ್ರತಿ value ಅನ್ನು ಅದರ bar ನ ತುದಿಯಲ್ಲಿ ಬರೆಯುತ್ತೆ.",
            "callout": {"title": "Bars ಸೊನ್ನೆಯಿಂದ ಶುರು", "md": "Bar ತನ್ನ value ಅನ್ನು ತನ್ನ **ಉದ್ದದಿಂದ** ತೋರಿಸುತ್ತೆ, ಹಾಗಾಗಿ axis 0 ಇಂದ ಶುರುವಾಗಬೇಕು. Bar axis 40 ಇಂದ ಶುರುವಾದರೆ, 46 ರ count 41 ಗಿಂತ ಎಂಟು ಪಟ್ಟು ಉದ್ದ ಕಾಣುತ್ತೆ. Matplotlib bars ಅನ್ನು ತಾನೇ 0 ಇಂದ ಶುರು ಮಾಡುತ್ತೆ: ಅದನ್ನು `plt.ylim()` ಅಥವಾ `plt.xlim()` ಇಂದ ಬದಲಿಸಬೇಡಿ."},
        },
        {
            "heading": "Counts ಅಥವಾ rates?",
            "md": "ಹೆಚ್ಚು prescribe ಆಗುವ drug ಹೆಚ್ಚು ಹಾನಿಕಾರಕ ಅಲ್ಲದಿದ್ದರೂ ಹೆಚ್ಚು reports ಸಂಗ್ರಹಿಸುತ್ತೆ. ನ್ಯಾಯಯುತ ಹೋಲಿಕೆಗೆ, ಅದನ್ನು ಎಷ್ಟು ಸಲ ಬಳಸಲಾಯಿತು ಎಂಬುದರಿಂದ ಭಾಗಿಸಿ: **reporting rate**.\n\n*rate per 1000 = reports / prescriptions × 1000*\n\n" + E.C_RATE + "\n" + E.O_RATE + "\n" + E.img("s3", "ಎರಡು bar charts: reports ಸಂಖ್ಯೆಯಿಂದ Antibiotic A ಅತಿ ಎತ್ತರ; ಪ್ರತಿ 1000 prescriptions ಗೆ reports ಇಂದ Antibiotic B ಅತಿ ಎತ್ತರ") + "\n\nಎರಡು charts ವಿರುದ್ಧ ಕಥೆಗಳನ್ನು ಹೇಳುತ್ತವೆ. Count ಇಂದ Antibiotic A ಅತಿ ಕೆಟ್ಟದಾಗಿ ಕಾಣುತ್ತೆ. Rate ಇಂದ A ಅತಿ ಕಡಿಮೆ: ಪ್ರತಿ 1000 prescriptions ಗೆ 2 reports, B ಯ 5 ಕ್ಕೆ ಎದುರಾಗಿ.\n\n`× 1000` ಒಂದು ಸಣ್ಣ ಭಾಗವನ್ನು (0.005) ಜನರು ಓದಬಲ್ಲ number ಆಗಿ (ಪ್ರತಿ 1000 ಗೆ 5) ಬದಲಿಸುತ್ತೆ. ಸಣ್ಣ rates ಅನ್ನು ಹೆಚ್ಚಾಗಿ ಪ್ರತಿ 10,000 ಅಥವಾ ಪ್ರತಿ 100,000 ಗೆ ಕೊಡಲಾಗುತ್ತೆ; ಯಾವುದಕ್ಕೆ ಎಂದು ಯಾವಾಗಲೂ ಹೇಳಿ.",
            "callout": {"title": "Reports ಎಂದರೆ cases ಅಲ್ಲ", "md": "ಹೆಚ್ಚಿನ ADRs ಎಂದೂ report ಆಗುವುದಿಲ್ಲ, ಹಾಗಾಗಿ reporting rate ಹಾನಿಯ ನಿಜವಾದ ದರ ಅಲ್ಲ. Drug ಹೊಸದಾಗಿದ್ದಾಗ, ಸುದ್ದಿಯಲ್ಲಿದ್ದಾಗ, ಅಥವಾ ಹತ್ತಿರದಿಂದ ಗಮನಿಸಲ್ಪಟ್ಟಾಗಲೂ reporting ಏರುತ್ತೆ. Rates pharmacovigilance team ಗೆ **signal** — ತನಿಖೆಗೆ ಯೋಗ್ಯ ಸಂಭಾವ್ಯ ಸಂಬಂಧ — ಗುರುತಿಸಲು ಸಹಾಯ ಮಾಡುತ್ತವೆ, ಆದರೆ ಕೇವಲ reports ನ chart ಒಂದು drug ಇನ್ನೊಂದಕ್ಕಿಂತ ಹೆಚ್ಚು ಅಪಾಯಕಾರಿ ಎಂದು ಸಾಬೀತು ಮಾಡಲಾರದು."},
        },
        {
            "heading": "Grouped bars: ಎರಡು ವರ್ಷ ಪಕ್ಕ ಪಕ್ಕ",
            "md": "ಪ್ರತಿ category ಯಲ್ಲಿ ಎರಡು groups ಹೋಲಿಸಲು, ಅವುಗಳ bars ಪಕ್ಕ ಪಕ್ಕ ಇಡಿ. ಪ್ರತಿ ಜೋಡಿ x axis ಮೇಲೆ ಒಂದು position ಹಂಚಿಕೊಳ್ಳುತ್ತೆ, ಅರ್ಧ bar ಎಡಕ್ಕೆ ಮತ್ತು ಬಲಕ್ಕೆ ಸರಿಸಲಾಗಿದೆ.\n\n" + E.C_GROUP + "\n" + E.O_GROUP + "\n" + E.img("s4", "ಪ್ರತಿ quarter ಗೆ bars ಜೋಡಿ, 2023 ಮತ್ತು 2024 ಪಕ್ಕ ಪಕ್ಕ; 2024 ರ ಪ್ರತಿ bar ಎತ್ತರ") + "\n\n- `np.arange(len(quarters))` positions 0, 1, 2, 3 ಕೊಡುತ್ತೆ, NumPy array (3.4) ಆಗಿ, ಹಾಗಾಗಿ `x - width / 2` ಪ್ರತಿ position ಅನ್ನು ಒಟ್ಟಿಗೆ ಸರಿಸುತ್ತೆ.\n- `width=0.4` ಪ್ರತಿ bar ಅನ್ನು 0.4 ಅಗಲ ಮಾಡುತ್ತೆ; ಎರಡು ಸೇರಿ ಜಾಗದ 0.8 ತುಂಬುತ್ತವೆ, quarters ನಡುವೆ gap ಬಿಡುತ್ತಾ.\n- `plt.xticks(x, quarters)` quarter ಹೆಸರುಗಳನ್ನು ಜೋಡಿಗಳ ಕೆಳಗೆ ಇಡುತ್ತೆ.\n\n2024 ರಲ್ಲಿ reports ಸುಮಾರು 30% ಏರಿದವು, ಪ್ರತಿ quarter ನಲ್ಲೂ.",
            "callout": {"title": "ಹೆಚ್ಚು reports ಒಳ್ಳೆಯ ಸುದ್ದಿ ಆಗಬಹುದು", "md": "Hospital 2024 ರ ಶುರುವಿನಲ್ಲಿ staff ಗೆ ADRs report ಮಾಡುವ training ಕೊಟ್ಟಿದ್ದರೆ, reports ಏರಿಕೆಯ ಅತಿ ಸಂಭಾವ್ಯ ಅರ್ಥ **ಉತ್ತಮ reporting**, ಹೆಚ್ಚು ಹಾನಿ ಅಲ್ಲ. Reports ನ ಬದಲಾವಣೆಯನ್ನು safety ಬದಲಾವಣೆ ಎಂದು ಓದುವ ಮೊದಲು, ಜನರು report ಮಾಡುವ ರೀತಿಯಲ್ಲಿ ಏನು ಬದಲಾಯಿತು ಎಂದು ಕೇಳಿ."},
        },
        {
            "heading": "Stacked bars: ಪೂರ್ಣದ ಭಾಗಗಳು",
            "md": "ಎಲ್ಲ reactions ಸಮವಲ್ಲ. Stacked bar ಪ್ರತಿ bar ಅನ್ನು ಭಾಗಗಳಾಗಿ ವಿಭಜಿಸುತ್ತೆ — ಇಲ್ಲಿ **serious** ಮತ್ತು **non-serious** reports — ಹಾಗಾಗಿ reader ಒಟ್ಟು ಮತ್ತು ಮಿಶ್ರಣ ಎರಡನ್ನೂ ನೋಡುತ್ತಾರೆ.\n\n" + E.C_STACK + "\n" + E.O_STACK + "\n" + E.img("s5", "ಮೂರು antibiotics ನ stacked bars: ದೊಡ್ಡ non-serious ಭಾಗ ಮತ್ತು ಮೇಲೆ ಸಣ್ಣ ಕೆಂಪು serious ಭಾಗ; Antibiotic B ಯ ಕೆಂಪು ಭಾಗ ಅತಿ ದೊಡ್ಡ ಪಾಲು") + "\n\nಎರಡನೇ `plt.bar()` ನಲ್ಲಿ `bottom=non_serious` ಇದೆ: ಪ್ರತಿ serious bar non-serious bar ಮುಗಿಯುವಲ್ಲಿ ಶುರುವಾಗುತ್ತೆ, ಹಾಗಾಗಿ ಎರಡೂ ಸೇರಿ ಒಟ್ಟು ತಲುಪುತ್ತವೆ. ಬೇರೆ `color=` serious ಭಾಗವನ್ನು ಎದ್ದು ಕಾಣುವಂತೆ ಮಾಡುತ್ತೆ.\n\nAntibiotic B ಗೆ A ಗಿಂತ ಕಡಿಮೆ reports, ಆದರೆ ಅವುಗಳಲ್ಲಿ ಐದರಲ್ಲಿ ಒಂದು serious, A ಯ ಪಾಲಿನ ನಾಲ್ಕು ಪಟ್ಟು. ತನ್ನ ಹೆಚ್ಚಿನ rate (section 3) ಜೊತೆ, centre ಮೊದಲು ನೋಡುವ drug B.",
            "callout": {"title": "Serious ADR", "md": "ADR **serious** ಆಗುವುದು ಅದರಿಂದ ಸಾವು, ಜೀವಕ್ಕೆ ಅಪಾಯ, hospital ಗೆ ದಾಖಲಾಗುವುದು ಅಥವಾ ಹೆಚ್ಚು ದಿನ ಇರುವುದು, ಶಾಶ್ವತ ಅಂಗವೈಕಲ್ಯ, ಅಥವಾ ಜನ್ಮ ದೋಷ ಉಂಟಾದಾಗ. Serious reports ಬೇಗ ಮುಂದೆ ಕಳಿಸಲಾಗುತ್ತೆ ಮತ್ತು ಮೊದಲು review ಆಗುತ್ತವೆ. *Serious* ಫಲಿತಾಂಶದ ಬಗ್ಗೆ; *severe* ಕೇವಲ ತೀವ್ರತೆ ವಿವರಿಸುತ್ತೆ: ತೀವ್ರ ತಲೆನೋವು ಸಾಮಾನ್ಯವಾಗಿ serious ಅಲ್ಲ."},
        },
    ],
    "walkthrough": {
        "intro": "ಐದು antibiotics ನ ಒಂದು ವರ್ಷದ ADR reports, pandas (Unit IV) ಇಂದ reporting rates ಆಗಿ ಬದಲಿಸಿ, sort ಮಾಡಿ, overall rate ಗುರುತಿಸಿದ labelled ಅಡ್ಡ bars ಆಗಿ ಬರೆಯಲಾಗಿದೆ.",
        "plot": {"alt": "ಪ್ರತಿ 1000 prescriptions ಗೆ reports ನ ಅಡ್ಡ bars, ಕೆಳಗೆ Antibiotic D 1.5 ಇಂದ ಮೇಲೆ Antibiotic B 5.0 ವರೆಗೆ sorted, ಪ್ರತಿಯೊಂದು labelled, ಎಲ್ಲ ಐದಕ್ಕೆ 2.6 ರಲ್ಲಿ ಕೆಂಪು dashed line"},
        "keyTerms": [
            {"meaning": "Reporting rates ನ ಹೊಸ column, ಪ್ರತಿ row ಗೆ ಒಟ್ಟಿಗೆ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ."},
            {"meaning": "Rows rate ಪ್ರಕಾರ sorted, ಅತಿ ಚಿಕ್ಕದು ಮೊದಲು."},
            {"meaning": "ಅಡ್ಡ bars: ಹೆಸರುಗಳು y axis ಮೇಲೆ, values x ಉದ್ದಕ್ಕೂ."},
            {"meaning": "ಪ್ರತಿ bar ನ value ಅನ್ನು ಅದರ ತುದಿಯಲ್ಲಿ ಬರೆಯುತ್ತೆ; fmt=\"%.1f\" 1 decimal ತೋರಿಸುತ್ತೆ."},
            {"meaning": "Chart ಮೇಲೆ ಒಂದು x value ನಲ್ಲಿ ನಿಂತ line: ಇಲ್ಲಿ, overall rate."},
            {"meaning": "DataFrame ನ ಕೊನೆಯ row: sorting ನಂತರ, ಅತಿ ಹೆಚ್ಚು rate."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors bars ಹಿಂದಿನ numbers ಇಂದ ಬರುತ್ತವೆ.",
        "examples": [
            {"title": "ಬೇರೆ ಬೇರೆ ಉದ್ದದ ಹೆಸರುಗಳು ಮತ್ತು values", "md": "ನಾಲ್ಕು ಹೆಸರು ಆದರೆ ಮೂರು values: Matplotlib ಅವನ್ನು ಜೋಡಿಸಲಾರದು. *arg 0* ಮೊದಲ argument, ಹೆಸರುಗಳು (4 items); *arg 1* values (3). ಪ್ರತಿ category ಗೆ ನಿಖರವಾಗಿ ಒಂದು value ಕೊಡಿ."},
            {"title": "ಸೊನ್ನೆ prescriptions ಇಂದ ಭಾಗಿಸುವುದು", "md": "Loop 2.0 ಮತ್ತು 5.0 print ಮಾಡಿ ನಿಲ್ಲುತ್ತೆ: ಮೂರನೇ drug ಗೆ 0 prescriptions ದಾಖಲಾಗಿವೆ, ಮತ್ತು 0 ಇಂದ ಯಾವುದನ್ನೂ ಭಾಗಿಸಲಾಗದು. Reports ಇದ್ದು prescriptions ಇಲ್ಲದಿದ್ದರೆ data ಕಾಣೆಯಾಗಿದೆ: records ಪರೀಕ್ಷಿಸಿ. Loop ನಲ್ಲಿ ಅದನ್ನು `if prescriptions[i] == 0: continue` ಇಂದ ಬಿಡಿ."},
        ],
    },
    "mistakes": [
        {"mistake": "Drugs ಅನ್ನು ADR reports ಸಂಖ್ಯೆಯಿಂದ rank ಮಾಡುವುದು", "see": "ಅತಿ ಹೆಚ್ಚು ಬಳಸುವ drug ಯಾವಾಗಲೂ ಅತಿ ಅಪಾಯಕಾರಿಯಾಗಿ ಕಾಣುತ್ತೆ", "fix": "ಬಳಕೆಯಿಂದ ಭಾಗಿಸಿ: ಪ್ರತಿ 1000 prescriptions ಅಥವಾ ರೋಗಿಗಳಿಗೆ reports, ಮತ್ತು ಯಾವುದು ಎಂದು ಹೇಳಿ."},
        {"mistake": "Bar chart ನ axis ಅನ್ನು ಸೊನ್ನೆಗಿಂತ ಮೇಲೆ ಶುರು ಮಾಡುವುದು", "see": "ಸಣ್ಣ ವ್ಯತ್ಯಾಸಗಳು ದೊಡ್ಡದಾಗಿ ಕಾಣುತ್ತವೆ, ಏಕೆಂದರೆ bar ಉದ್ದಗಳು values ಗೆ ಹೊಂದುವುದಿಲ್ಲ", "fix": "Bar axes 0 ಇಂದ ಶುರುವಾಗಲಿ. ವ್ಯತ್ಯಾಸ ಸಣ್ಣದಿದ್ದರೆ numbers ಇಂದ ಹೇಳಿ."},
        {"mistake": "Grouped bars ಅನ್ನು ಒಂದೇ positions ನಲ್ಲಿ ಬರೆಯುವುದು", "see": "Bars ನ ಎರಡನೇ set ಮೊದಲನೆಯದನ್ನು ಮುಚ್ಚುತ್ತೆ", "fix": "ಅವನ್ನು ಸರಿಸಿ: `x - width / 2` ಮತ್ತು `x + width / 2`, ಎರಡರಲ್ಲೂ `width=` ಜೊತೆ, ನಂತರ `plt.xticks(x, names)`."},
        {"mistake": "ADR report ಅನ್ನು drug reaction ಉಂಟುಮಾಡಿತು ಎಂಬ ಪುರಾವೆ ಎಂದು ಓದುವುದು", "see": "ತಪ್ಪು ತೀರ್ಮಾನ, ಮತ್ತು ಔಷಧಿಗೆ ಅನ್ಯಾಯ", "fix": "Report ಒಂದು ಸಂಶಯ. Rates signals ಕಡೆ ತೋರಿಸುತ್ತವೆ; ಕಾರಣವನ್ನು trained assessors ಪ್ರತಿ case ನಲ್ಲಿ ನಿರ್ಣಯಿಸುತ್ತಾರೆ."},
    ],
    "tasks": [
        {"title": "ವಯಸ್ಸಿನ ಪ್ರಕಾರ reports", "md": "Age group ಪ್ರಕಾರ reports ನ **bar chart** ಬರೆಯಿರಿ, axis labels ಜೊತೆ. ಕೊನೆಯ lines bars ಎಣಿಸಿ ಅತಿ ದೊಡ್ಡ group ಹೆಸರಿಸುತ್ತವೆ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.bar(ages, counts)", "plt.xlabel(\"Age group\") ಮತ್ತು plt.ylabel(\"Number of reports\"), chart ಹಿಂದೆ ಓದುವ lines ಗಿಂತ ಮೊದಲು."]},
        {"title": "Count ಅಥವಾ rate?", "md": "ಪ್ರತಿ ward ನ **ಪ್ರತಿ 1000 ರೋಗಿಗಳಿಗೆ reports** ಲೆಕ್ಕ ಹಾಕಿ, 1 decimal ಗೆ round ಮಾಡಿ print ಮಾಡಿ, ಮತ್ತು rates ನ **bar chart** ಬರೆಯಿರಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["for i in range(len(wards)): rate = reports[i] / patients[i] * 1000", "print(wards[i] + \":\", round(rate, 1)), ಪ್ರತಿ rate ಅನ್ನು list ಗೆ ಸೇರಿಸಿ, ನಂತರ plt.bar(wards, rates)."],
         "solutionNote": "Paediatrics ಗೆ ಅತಿ ಕಡಿಮೆ reports, 9, ಆದರೆ ಅತಿ ಹೆಚ್ಚು rate, ಪ್ರತಿ 1000 ರೋಗಿಗಳಿಗೆ 15. ಮಕ್ಕಳು ಅನೇಕ ಔಷಧಿಗಳಿಗೆ ಬೇರೆ ರೀತಿ ಪ್ರತಿಕ್ರಿಯಿಸುವ ಸಣ್ಣ group, ಹಾಗಾಗಿ ಅಲ್ಲಿನ ಹೆಚ್ಚಿನ rate ಹತ್ತಿರದ ನೋಟಕ್ಕೆ ಯೋಗ್ಯ, ಇದನ್ನು raw count ಮುಚ್ಚಿಡುತ್ತಿತ್ತು."},
        {"title": "ಎರಡು hospitals, ಪಕ್ಕ ಪಕ್ಕ", "md": "**Grouped bars** ಬರೆಯಿರಿ: Hospital 1 ಅರ್ಧ bar ಎಡಕ್ಕೆ, Hospital 2 ಅರ್ಧ bar ಬಲಕ್ಕೆ, labels `Hospital 1` ಮತ್ತು `Hospital 2` ಜೊತೆ, ಪ್ರತಿ ಜೋಡಿಯ ಕೆಳಗೆ reaction ಹೆಸರುಗಳು ಮತ್ತು ಒಂದು **legend**. ಕೊನೆಯ lines chart ಹಿಂದೆ ಓದುತ್ತವೆ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.bar(x - width / 2, hosp1, width=width, label=\"Hospital 1\"), ಮತ್ತು hosp2 ಗೆ + ಜೊತೆ ಅದೇ.", "plt.xticks(x, reactions), ನಂತರ plt.legend(), chart ಹಿಂದೆ ಓದುವ lines ಗಿಂತ ಮೊದಲು."]},
        {"title": "ಎಷ್ಟು serious?", "md": "**Stacked bars** ಬರೆಯಿರಿ: ಕೆಳಗೆ non-serious, ಅವುಗಳ ಮೇಲೆ serious. ನಂತರ ಪ್ರತಿ drug ನ serious reports ಶೇಕಡಾವಾರು, 1 decimal ಗೆ round ಮಾಡಿ, print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.bar(drugs, non_serious), ನಂತರ plt.bar(drugs, serious, bottom=non_serious).", "Loop ನಲ್ಲಿ: total = serious[i] + non_serious[i]; print(drugs[i] + \":\", round(serious[i] / total * 100, 1), \"% serious\")"],
         "solutionNote": "Antibiotic E ಗೆ ಹೆಚ್ಚು reports ಮತ್ತು ಹೆಚ್ಚು serious ಪಾಲು ಎರಡೂ ಇವೆ. ಏನನ್ನಾದರೂ ತೀರ್ಮಾನಿಸುವ ಮೊದಲು, centre ಪ್ರತಿ drug ಗೆ ಎಷ್ಟು prescriptions ಇದ್ದವು ಎಂದು ನೋಡಿ, ಎಂಟು serious reports ಅನ್ನು ಒಂದೊಂದಾಗಿ review ಮಾಡುತ್ತೆ."},
    ],
    "quiz": [
        {"q": "ಆರು reaction types ಪ್ರತಿಯೊಂದರ ADR reports ಸಂಖ್ಯೆಗೆ ಯಾವ chart ಸರಿ?", "why": "ಬೇರೆ ಬೇರೆ categories ಅನ್ನು bars ಇಂದ ಹೋಲಿಸಲಾಗುತ್ತೆ. Line plots ಸಮಯದೊಂದಿಗೆ ಬದಲಾವಣೆಗೆ; histograms ಒಂದು measurement ನ ಹರಡುವಿಕೆಗೆ."},
        {"q": "Drug X: 200 reports, 100,000 prescriptions. Drug Y: 60 reports, 10,000 prescriptions. ಯಾವುದರ reporting rate ಹೆಚ್ಚು?", "why": "X: 200 / 100,000 × 1000 = 2. Y: 60 / 10,000 × 1000 = 6. Y ಗೆ ಕಡಿಮೆ reports ಆದರೆ ಮೂರು ಪಟ್ಟು rate."},
        {"q": "`plt.bar(drugs, serious, bottom=non_serious)` ನಲ್ಲಿ `bottom=non_serious` ಏನು ಮಾಡುತ್ತೆ?", "why": "bottom= ಪ್ರತಿ bar ಎಲ್ಲಿ ಶುರುವಾಗಬೇಕು ಎಂದು ನಿಗದಿ ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ serious ಭಾಗ non-serious ಮೇಲೆ stack ಆಗುತ್ತೆ."},
        {"q": "Grouped bars ಅನ್ನು `x - width / 2` ಮತ್ತು `x + width / 2` ನಲ್ಲಿ ಯಾಕೆ ಬರೆಯಲಾಗುತ್ತೆ?", "why": "ಎರಡೂ sets x ನ positions ಹಂಚಿಕೊಳ್ಳುತ್ತವೆ; ಅರ್ಧ bar width ಎರಡೂ ಕಡೆ ಸರಿಸಿದರೆ ಅವು ಒಂದರ ಪಕ್ಕ ಒಂದು ಬರುತ್ತವೆ."},
        {"q": "Reporting workshop ನಂತರ ಒಂದು hospital ನಲ್ಲಿ ADR reports 30% ಏರಿದವು. ಅತಿ ಸಂಭಾವ್ಯ ಕಾರಣ ಏನು?", "why": "ಹೆಚ್ಚಿನ ADRs report ಆಗುವುದಿಲ್ಲ. Training reporting ಹೆಚ್ಚಿಸುತ್ತೆ; drugs ಬದಲಿಸುವುದಿಲ್ಲ."},
        {"q": "ಇವುಗಳಲ್ಲಿ ಯಾವುದು ADR ಅನ್ನು **serious** ಮಾಡುತ್ತೆ?", "why": "Serious ಎಂದರೆ ಸಾವು, ಜೀವಕ್ಕೆ ಅಪಾಯ, hospital ಗೆ ದಾಖಲು ಅಥವಾ ಹೆಚ್ಚು ದಿನ, ಶಾಶ್ವತ ಅಂಗವೈಕಲ್ಯ, ಅಥವಾ ಜನ್ಮ ದೋಷ. ಕೇವಲ ತೀವ್ರತೆ severity, seriousness ಅಲ್ಲ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 5.5 · ADR reporting rates",
        "children": [
            {"label": "Bar charts", "children": [{"label": "plt.bar() / plt.barh()"}, {"label": "plt.bar_label()"}, {"label": "0 ಇಂದ ಶುರು"}]},
            {"label": "Sorting", "children": [{"label": "sorted(d, key=d.get)"}, {"label": "df.sort_values()"}, {"label": "ದೊಡ್ಡದು ಮೇಲೆ"}]},
            {"label": "Rates", "children": [{"label": "Reports / use × 1000"}, {"label": "ನ್ಯಾಯಯುತ ಹೋಲಿಕೆ"}, {"label": "Denominator ಹೇಳಿ"}]},
            {"label": "Grouped ಮತ್ತು stacked", "children": [{"label": "x ± width / 2"}, {"label": "plt.xticks(x, names)"}, {"label": "bottom="}]},
            {"label": "Pharmacovigilance", "children": [{"label": "ADR · PvPI"}, {"label": "Serious ADR"}, {"label": "Signal, ಪುರಾವೆ ಅಲ್ಲ"}]},
        ],
    },
    "summary": [
        "**Bar chart**, `plt.bar()` ಅಥವಾ `plt.barh()`, ಬೇರೆ ಬೇರೆ categories ಹೋಲಿಸುತ್ತೆ; bars sort ಮಾಡಿ, `plt.bar_label()` ಇಂದ label ಮಾಡಿ, ಮತ್ತು axis 0 ಇಂದ ಶುರುವಾಗಲಿ.",
        "**Reporting rate**, reports / prescriptions × 1000, ಪ್ರತಿ drug ಎಷ್ಟು ಬಳಕೆಯಾಯಿತು ಎಂಬುದನ್ನು ಪರಿಗಣಿಸುತ್ತೆ; ಕೇವಲ counts ಅತಿ ಹೆಚ್ಚು ಬಳಸುವ drug ಅನ್ನು ಅತಿ ಕೆಟ್ಟದಾಗಿ ತೋರಿಸುತ್ತವೆ.",
        "**Grouped bars** `x - width / 2` ಮತ್ತು `x + width / 2` ನಲ್ಲಿ ಪಕ್ಕ ಪಕ್ಕ, `plt.xticks(x, names)` ಜೊತೆ; **stacked bars** ಒಟ್ಟು ಮತ್ತು ಅದರ ಭಾಗಗಳನ್ನು ತೋರಿಸಲು `bottom=` ಬಳಸುತ್ತವೆ.",
        "**ADR** ಸಾಮಾನ್ಯ dose ನಲ್ಲಿ ಔಷಧಿಯ ಹಾನಿಕಾರಕ, ಅನಪೇಕ್ಷಿತ ಪ್ರತಿಕ್ರಿಯೆ; ಸಾವು, ಜೀವಕ್ಕೆ ಅಪಾಯ, hospital care, ಅಥವಾ ಅಂಗವೈಕಲ್ಯ ಅಥವಾ ಜನ್ಮ ದೋಷ ಉಂಟಾದರೆ ಅದು **serious**.",
        "ಭಾರತದಲ್ಲಿ suspected ADRs **PvPI** ಗೆ ಹೋಗುತ್ತವೆ. Reports ಸಂಶಯಗಳು ಮತ್ತು ಹೆಚ್ಚಿನ ADRs report ಆಗುವುದಿಲ್ಲ, ಹಾಗಾಗಿ ADR charts ತನಿಖೆಗೆ ಯೋಗ್ಯ **signals** ತೋರಿಸುತ್ತವೆ, ಪುರಾವೆ ಅಲ್ಲ.",
    ],
}

NARR = {
    "hi": [
        "यह program एक साल की ADR reports को rates में बदलता है, ताकि पाँचों antibiotics की उचित तुलना हो सके।",
        "एक DataFrame: हर antibiotic की एक row, उसकी reports और वह कितनी बार prescribe हुई।",
        "एक नया column: reports बटा prescriptions, गुणा एक हज़ार। Pandas इसे हर row के लिए एक साथ निकालता है।",
        "Rate से sorted, सबसे छोटा पहले, ताकि सबसे बड़ी bar ऊपर आए।",
        "पाँचों का मिलाकर overall rate: कुल reports बटा कुल prescriptions, गुणा एक हज़ार।",
        "आड़ी bars: drug के नाम y axis पर, rates x के साथ।",
        "हर rate उसकी bar के सिरे पर, एक decimal के साथ, और दाईं ओर जगह ताकि labels आ जाएँ।",
        "Overall rate पर लाल dashed खड़ी line, legend के लिए label के साथ।",
        "Title और x axis ठीक बताते हैं कि rate क्या है: हर हज़ार prescriptions पर reports।",
        "Legend, नीचे दाईं ओर, लंबी bars से दूर।",
        "Antibiotic B का rate सबसे ऊँचा है, हर हज़ार पर पाँच, जबकि उसकी reports सबसे कम में से थीं। तीन drugs लाल line से ऊपर हैं।",
        "Sorting के बाद आखिरी row: सबसे ऊँचे rate वाली drug।",
        "Antibiotic B, पाँच point शून्य।",
        "कुल मिलाकर, हर हज़ार prescriptions पर दो point छह reports।",
        "Overall rate से ऊपर की drugs: C, E और B। ये जाँच लायक signals हैं, यह सबूत नहीं कि वे कम सुरक्षित हैं।",
    ],
    "kn": [
        "ಈ program ಒಂದು ವರ್ಷದ ADR reports ಅನ್ನು rates ಆಗಿ ಬದಲಿಸುತ್ತೆ, ಐದು antibiotics ಅನ್ನು ನ್ಯಾಯಯುತವಾಗಿ ಹೋಲಿಸಲು.",
        "ಒಂದು DataFrame: ಪ್ರತಿ antibiotic ಗೆ ಒಂದು row, ಅದರ reports ಮತ್ತು ಅದು ಎಷ್ಟು ಸಲ prescribe ಆಯಿತು.",
        "ಹೊಸ column: reports ಭಾಗಿಸು prescriptions, ಗುಣಿಸು ಸಾವಿರ. Pandas ಇದನ್ನು ಪ್ರತಿ row ಗೆ ಒಟ್ಟಿಗೆ ಲೆಕ್ಕ ಹಾಕುತ್ತೆ.",
        "Rate ಪ್ರಕಾರ sorted, ಅತಿ ಚಿಕ್ಕದು ಮೊದಲು, ಹಾಗಾಗಿ ಅತಿ ದೊಡ್ಡ bar ಮೇಲೆ ಬರುತ್ತೆ.",
        "ಐದೂ ಸೇರಿ overall rate: ಒಟ್ಟು reports ಭಾಗಿಸು ಒಟ್ಟು prescriptions, ಗುಣಿಸು ಸಾವಿರ.",
        "ಅಡ್ಡ bars: drug ಹೆಸರುಗಳು y axis ಮೇಲೆ, rates x ಉದ್ದಕ್ಕೂ.",
        "ಪ್ರತಿ rate ಅದರ bar ನ ತುದಿಯಲ್ಲಿ, ಒಂದು decimal ಜೊತೆ, ಮತ್ತು labels ಹಿಡಿಸುವಂತೆ ಬಲಕ್ಕೆ ಜಾಗ.",
        "Overall rate ನಲ್ಲಿ ಕೆಂಪು dashed ನಿಂತ line, legend ಗಾಗಿ label ಜೊತೆ.",
        "Title ಮತ್ತು x axis rate ಏನು ಎಂದು ನಿಖರವಾಗಿ ಹೇಳುತ್ತವೆ: ಪ್ರತಿ ಸಾವಿರ prescriptions ಗೆ reports.",
        "Legend, ಕೆಳಗಿನ ಬಲದಲ್ಲಿ, ಉದ್ದ bars ಇಂದ ದೂರ.",
        "Antibiotic B ಗೆ ಅತಿ ಹೆಚ್ಚು rate, ಪ್ರತಿ ಸಾವಿರಕ್ಕೆ ಐದು, ಅದಕ್ಕೆ ಅತಿ ಕಡಿಮೆ reports ಗಳಲ್ಲಿ ಒಂದಿದ್ದರೂ. ಮೂರು drugs ಕೆಂಪು line ಗಿಂತ ಮೇಲಿವೆ.",
        "Sorting ನಂತರ ಕೊನೆಯ row: ಅತಿ ಹೆಚ್ಚು rate ಇರುವ drug.",
        "Antibiotic B, ಐದು point ಸೊನ್ನೆ.",
        "ಒಟ್ಟಾರೆ, ಪ್ರತಿ ಸಾವಿರ prescriptions ಗೆ ಎರಡು point ಆರು reports.",
        "Overall rate ಗಿಂತ ಮೇಲಿನ drugs: C, E ಮತ್ತು B. ಇವು ತನಿಖೆಗೆ ಯೋಗ್ಯ signals, ಅವು ಕಡಿಮೆ ಸುರಕ್ಷಿತ ಎಂಬ ಪುರಾವೆ ಅಲ್ಲ.",
    ],
}

ANIM = {
    "hi": [
        "Antibiotic A की एक सौ बीस ADR reports हैं। Antibiotic B की पैंतालीस। कौन-सी ज़्यादा खतरनाक लगती है?",
        "अब पूछिए: कितने में से? A साठ हज़ार बार prescribe हुई। B सिर्फ़ नौ हज़ार बार।",
        "Reports को prescriptions से भाग दीजिए, और हज़ार से गुणा। A की हर हज़ार prescriptions पर दो reports हैं।",
        "B की हर हज़ार पर पाँच। A के rate का ढाई गुना।",
        "Count से A बुरी लगी। Rate से B। तुलना से पहले हमेशा पूछिए, कितने में से।",
    ],
    "kn": [
        "Antibiotic A ಗೆ ನೂರ ಇಪ್ಪತ್ತು ADR reports. Antibiotic B ಗೆ ನಲವತ್ತೈದು. ಯಾವುದು ಹೆಚ್ಚು ಅಪಾಯಕಾರಿಯಾಗಿ ಕಾಣುತ್ತೆ?",
        "ಈಗ ಕೇಳಿ: ಎಷ್ಟರಲ್ಲಿ? A ಅರವತ್ತು ಸಾವಿರ ಸಲ prescribe ಆಯಿತು. B ಕೇವಲ ಒಂಬತ್ತು ಸಾವಿರ.",
        "Reports ಅನ್ನು prescriptions ಇಂದ ಭಾಗಿಸಿ, ಸಾವಿರದಿಂದ ಗುಣಿಸಿ. A ಗೆ ಪ್ರತಿ ಸಾವಿರ prescriptions ಗೆ ಎರಡು reports.",
        "B ಗೆ ಪ್ರತಿ ಸಾವಿರಕ್ಕೆ ಐದು. A ಯ rate ನ ಎರಡೂವರೆ ಪಟ್ಟು.",
        "Count ಇಂದ A ಕೆಟ್ಟದಾಗಿ ಕಂಡಿತು. Rate ಇಂದ B. ಹೋಲಿಸುವ ಮೊದಲು ಯಾವಾಗಲೂ ಕೇಳಿ, ಎಷ್ಟರಲ್ಲಿ.",
    ],
}

if __name__ == "__main__":
    build("5-5", "anim-rates", T, NARR, ANIM)
