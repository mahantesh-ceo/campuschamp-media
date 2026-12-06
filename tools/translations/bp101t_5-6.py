"""Lesson 5.6 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en56", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_5-6_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "Tablet असर करे, उससे पहले उसे घुलना होगा",
        "md": "Tablet तब तक कुछ नहीं करती जब तक उसकी drug पेट या आँत में घुल न जाए; सिर्फ़ घुली हुई drug absorb हो सकती है। इसलिए हर batch का **dissolution apparatus** में test होता है: छह tablets, हर एक गर्म liquid के vessel में, हिलाई जाती है, और तय समय पर sample ली जाती है।\n\nआप 3.7 में अकेला dissolution result देख चुके हैं (\"30 मिनट में कम से कम 80%\")। हर sample को समय के सामने plot कीजिए तो **dissolution profile** मिलता है: drug कितनी तेज़ी से निकलती है उसकी पूरी कहानी।\n\nProfiles तय करते हैं कि batch release होगा या नहीं, generic brand जैसा व्यवहार करता है या नहीं, और extended-release tablet इतनी धीरे निकलती है कि सुरक्षित रहे। इस lesson में आप उन्हें plot करेंगे, tablets के बीच का फैलाव **error bars** से दिखाएँगे, batch को उसकी specification से जाँचेंगे, और दो products की तुलना **similarity factor f2** से करेंगे।",
    },
    "learn": [
        "**Dissolution profile** कैसे plot करें और किसी level तक पहुँचने का समय कैसे पढ़ें",
        "**axis=0** और **ddof=1** से छह tablets का mean और **sample standard deviation** कैसे निकालें, और **plt.errorbar()** से कैसे दिखाएँ",
        "**Stage S1** rule से batch को उसके **Q** value से कैसे जाँचें, और हर result report करना क्यों ज़रूरी है",
        "**Similarity factor f2** से दो profiles की तुलना कैसे करें, और **plt.vlines()** से **extended-release** profile को उसकी limits से कैसे जाँचें",
    ],
    "explanation": [
        {
            "heading": "Dissolution profile",
            "md": "x axis पर समय, और y axis पर **labelled dose का निकला percentage**। Profile हमेशा 0 से शुरू होकर 100% की ओर बढ़ता है।\n\n" + E.C_PROFILE + "\n" + E.O_PROFILE + "\n" + E.img("s1", "Dissolution profile जो 20 मिनट पर 0 से 82% तक तेज़ी से बढ़ता है, फिर 60 मिनट तक 98% पर स्थिर होता है") + "\n\n- `plt.ylim(0, 105)` 0 से 100% तक पूरी range दिखाता है, ऊपर थोड़ी जगह के साथ।\n- `plt.xticks(times)` हर sampling समय पर tick रखता है, ताकि reader देख सके samples कब लिए गए।\n- `times.index(30)` 30 min की position ढूँढता है, और `released[...]` वहाँ की value देता है: 91%।\n\nयह **immediate-release** tablet है: ज़्यादातर drug पहले 20 मिनट में निकलती है, फिर curve स्थिर हो जाता है क्योंकि घुलने को कम बचता है।",
            "callout": {"title": "Dissolution test", "md": "हर tablet liquid के vessel (अक्सर 900 mL) में जाती है, जो 37 °C, लगभग शरीर के तापमान, पर रखा जाता है और paddle से हिलाया जाता है या घूमती basket में रखा जाता है। तय समय पर samples निकालकर drug के लिए analyse किए जाते हैं। Pharmacopoeia (IP, USP) apparatus तय करती है; हर product का monograph liquid, speed, समय और limits तय करता है।"},
        },
        {
            "heading": "छह tablets: error bars के साथ mean ± SD",
            "md": "एक curve छिपा देता है कि tablets कितनी अलग हैं। छहों को 2D NumPy array में रखिए, हर tablet की एक **row** और हर समय का एक **column**, और हर column को summarise कीजिए।\n\n" + E.C_SPREAD + "\n" + E.O_SPREAD + "\n" + E.img("s2", "वही profile, खड़ी error bars के साथ means के रूप में; bars 5 से 15 मिनट तक सबसे चौड़ी") + "\n\n- `ref.mean(axis=0)` हर column में **नीचे** की ओर काम करता है, हर time point का एक mean देते हुए। `axis=1` हर row में आड़ा काम करता: हर tablet का एक mean।\n- `ref.std(axis=0, ddof=1)` **sample standard deviation** है: यह n (6) की जगह n − 1 (5) से भाग देता है, जो सही है जब छह tablets पूरे batch का प्रतिनिधित्व करती हैं।\n- `plt.errorbar(times, mean, yerr=sd, capsize=4)` means बनाता है, हर point पर एक SD ऊपर और एक SD नीचे खड़ी bar के साथ; `capsize=` छोटे caps जोड़ता है।\n\nBars 5 से 15 मिनट तक सबसे चौड़ी हैं, जब tablets अभी टूट रही हैं, और ज़्यादातर drug घुलने के बाद पतली हो जाती हैं।",
            "callout": {"title": "Sample के लिए ddof=1", "md": "NumPy का `std()` n से भाग देता है जब तक बताया न जाए (`ddof=0`)। Pharmacopoeia और lab reports **sample** standard deviation use करते हैं, n − 1 से भाग देकर: `ddof=1` लिखिए। छह tablets के साथ फ़र्क लगभग 10% है, reported value बदलने के लिए काफ़ी।"},
        },
        {
            "heading": "क्या batch pass है? Q और stage S1",
            "md": "**30 मिनट पर Q = 80%** जैसी specification का मतलब है कि तब तक labelled dose का 80% घुल जाना चाहिए। Test stages में चलता है। **Stage S1** पर छह tablets test होती हैं और **हर एक** को कम से कम **Q + 5%**, यहाँ 85%, निकालना चाहिए।\n\n" + E.C_STAGE + "\n" + E.O_STAGE + "\n" + E.img("s3", "30 मिनट पर छह tablets की छह bars, 85 पर dashed line और 80 पर लाल line के साथ; V4, 83 पर, dashed line से नीचे है") + "\n\nTablet V4 ने 83% निकाला: Q से ऊपर, पर Q + 5 से नीचे। Batch fail नहीं हुआ; यह **stage S2** में जाता है, जहाँ छह और tablets test होती हैं और सभी बारह का औसत कम से कम Q होना चाहिए, कोई tablet Q − 15% से नीचे नहीं। दोनों limits वाला bar chart (5.5) फ़ैसले को एक नज़र में दिखाता है।",
            "callout": {"title": "हर tablet report कीजिए", "md": "V4 को \"खराब vessel\" कहना, हटाना, या pass होने तक दोबारा test करना लुभावना हो सकता है। यह **testing into compliance** है, और regulators इसे data falsify करना मानते हैं। कम result report किया जाता है, फिर lab की लिखित procedure के तहत जाँचा जाता है; stages इसी के लिए हैं। जो tablet बहुत कम निकालती है वह उसे लेने वाले मरीज़ पर असर न करे, ऐसा हो सकता है।"},
        },
        {
            "heading": "दो products की तुलना: similarity factor f2",
            "md": "Generic approve होने से पहले, या जब factory process बदलती है, उसके dissolution profile की तुलना reference से होती है। आम माप **similarity factor f2** है:\n\n*f2 = 50 × log₁₀(100 / √(1 + (R − T)² का mean))*\n\n" + E.C_F2 + "\n" + E.O_F2 + "\n" + E.img("s4", "दो dissolution profiles; test curve 30 मिनट तक reference से कुछ percent नीचे चलता है, फिर दोनों मिल जाते हैं") + "\n\n- `ref[1:6]` और `test[1:6]` 5 से 30 मिनट के points लेते हैं। 0 point छोड़ दिया जाता है, और वे points भी जब दोनों products 85% पार कर चुके हों: लगभग पूरी तरह घुलने के बाद वे वैसे भी मेल खाते हैं और किन्हीं भी दो products को एक जैसा दिखा देंगे।\n- Loop squared differences जोड़ता है; `math.sqrt()` और `math.log10()` formula पूरा करते हैं।\n- एक जैसे profiles f2 = 100 देते हैं। हर point पर 10% का औसत फ़र्क लगभग 50 देता है।\n\n**50 या ज़्यादा का f2** मतलब profiles similar हैं। यहाँ f2 62.3 है।",
            "callout": {"title": "Similarity factor (f2)", "md": "**f2** 0 से 100 का score है जो मापता है कि दो dissolution profiles कितने करीब हैं; 100 मतलब एक जैसे। भारत के CDSCO सहित regulators **f2 ≥ 50** को similar मानते हैं, tablets की संख्या (हर product की 12) और कौन-से time points use हों, इसके नियमों के साथ।"},
        },
        {
            "heading": "Extended release: कई समयों पर limits",
            "md": "**Extended-release** tablet अपनी drug धीरे-धीरे, 12 या 24 घंटों में, निकालने के लिए बनी होती है, ताकि दिन में एक या दो बार ली जा सके। इसकी specification में कई समयों पर limits होती हैं: शुरू में बहुत कम नहीं (वरना असर नहीं करेगी), शुरू में बहुत ज़्यादा नहीं (वरना असुरक्षित), और अंत तक लगभग सब।\n\n" + E.C_ER + "\n" + E.O_ER + "\n" + E.img("s5", "Extended-release profile जो 12 घंटों में धीरे बढ़ता है, 1, 4 और 12 घंटे पर limits दिखाने वाली हरी bars से गुज़रता है") + "\n\n- `limits` एक dictionary (3.2) है: हर समय सबसे कम और सबसे ज़्यादा allowed % के tuple से जुड़ा है।\n- `low, high = limits[h]` tuple को दो नामों में unpack करता है।\n- `plt.vlines(h, low, high, linewidth=10, alpha=0.3)` समय `h` पर `low` से `high` तक मोटी, पारदर्शी खड़ी bar बनाता है: allowed window। Profile को हर bar से गुज़रना चाहिए।\n\nतीनों points अपनी limits के अंदर हैं।",
            "callout": {"title": "Dose dumping", "md": "अगर extended-release tablet बहुत तेज़ी से निकले, तो मरीज़ को पूरे दिन की dose का बड़ा हिस्सा एक साथ मिल जाता है: **dose dumping**। तेज़ painkiller या दिल की दवा के लिए यह खतरनाक हो सकता है। इसीलिए शुरुआती limits की **सबसे ज़्यादा** value होती है, और कुछ products alcohol वाले liquid में भी test होते हैं।"},
        },
    ],
    "walkthrough": {
        "intro": "एक program में lab report: reference brand और एक generic batch की छह-छह tablets, test batch reference के सामने mean ± SD के रूप में, Q mark किया हुआ, और f2 निकाला हुआ।",
        "plot": {"alt": "Reference mean line और error bars वाले test means, 60 मिनट में 0 से लगभग 98% तक बढ़ते हुए; test 30 मिनट तक reference से थोड़ा नीचे; 80% पर लाल dashed line"},
        "keyTerms": [
            {"meaning": "2D array के हर column में नीचे की ओर mean: यहाँ, हर time point का एक mean।"},
            {"meaning": "हर column में नीचे की ओर sample standard deviation, n − 1 से भाग देकर।"},
            {"meaning": "Points, हर एक के ऊपर और नीचे एक SD की खड़ी bar के साथ, छोटे caps सहित।"},
            {"meaning": "Similarity factor का function: 50 × log₁₀(100 / √(1 + mean squared difference))।"},
            {"meaning": "Column 5 की हर row: 30 मिनट पर सभी छह tablets।"},
            {"meaning": "दो dissolution profiles को similar कहने का आम नियम।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors profiles के पीछे के गणित और indexing से आती हैं।",
        "examples": [
            {"title": "दो lists घटाना", "md": "Python lists item-दर-item घटाई नहीं जा सकतीं। या तो positions पर loop कीजिए, `ref[i] - test[i]`, जैसे f2 code करता है, या उन्हें NumPy arrays बनाइए: `np.array(ref) - np.array(test)` देता है `[6 8 6]`।"},
            {"title": "ऐसा column जो है ही नहीं", "md": "`test[:, 3]` में `:` मतलब हर row और `3` column है। *axis 1* columns है, और सिर्फ़ 3 हैं, 0 से 2 तक numbered। Columns 0 से गिनिए: तीसरा time point column 2 है।"},
        ],
    },
    "mistakes": [
        {"mistake": "छह tablets के लिए `ddof=1` के बिना `std()` use करना", "see": "लगभग 10% छोटा SD, जो lab की report से मेल नहीं खाता", "fix": "Sample standard deviation के लिए `arr.std(axis=0, ddof=1)` लिखिए।"},
        {"mistake": "सिर्फ़ mean profile plot करना", "see": "एक smooth curve जो एक धीमी tablet को छिपा देता है", "fix": "`plt.errorbar(..., yerr=sd)` से फैलाव दिखाइए, और mean के साथ सबसे कम tablet भी जाँचिए।"},
        {"mistake": "60 min तक के हर time point से f2 निकालना", "see": "असल से बेहतर दिखने वाला f2, क्योंकि पूरी तरह घुले points हमेशा मेल खाते हैं", "fix": "0 छोड़िए, और दोनों products के 85% पार करने के बाद ज़्यादा से ज़्यादा एक point use कीजिए।"},
        {"mistake": "कम tablet हटाना, या batch pass होने तक दोबारा test करना", "see": "Falsified data पर \"pass\" हुआ batch", "fix": "हर result report कीजिए। Method के अनुसार stage S2 पर जाइए, और कम tablet की जाँच लिखित procedure से कीजिए।"},
    ],
    "tasks": [
        {"title": "80% तक कब पहुँचता है?", "md": "Profile plot कीजिए, फिर वह **पहला समय** ढूँढिए जब 80% या ज़्यादा निकल जाता है, और print कीजिए। मिलते ही loop रोक दीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.plot(times, released, marker=\"o\"), axis labels और plt.show() के साथ।", "for i in range(len(times)): if released[i] >= 80: print(...) और फिर break।"]},
        {"title": "Mean और फैलाव", "md": "हर time point पर (हर column में नीचे) **mean** और **sample SD** निकालिए, उन्हें **plt.errorbar()** से बनाइए, और 10 min की values print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["mean = test.mean(axis=0) और sd = test.std(axis=0, ddof=1)", "plt.errorbar(times, mean, yerr=sd, capsize=4); 10 min position 2 है: mean[2] और round(sd[2], 1)।"]},
        {"title": "Stage S1", "md": "**Q + 5** पर dashed line बनाइए। फिर Q + 5 से कम निकालने वाली tablets गिनिए और **stage S1** result print कीजिए: कोई न हो तो `pass`, नहीं तो `fail`। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.axhline(Q + 5, linestyle=\"--\"), फिर plt.show()।", "below = 0; for v in at_30: if v < Q + 5: below = below + 1। फिर if below == 0: print(\"Stage S1: pass\") else ..."],
         "solutionNote": "Batch pass है, पर सबसे कम tablet, 86%, limit से सिर्फ़ 1% ऊपर है। Batches का limit की ओर खिसकता trend, किसी के fail होने से पहले, नज़र रखने लायक है।"},
        {"title": "Similar है या नहीं?", "md": "दोनों profiles का **f2** निकालिए, फिर उसे 1 decimal तक round करके print कीजिए और यह भी कि वह कम से कम 50 है या नहीं। Output बिल्कुल यह होना चाहिए:",
         "hints": ["total = 0; for i in range(len(ref)): total = total + (ref[i] - test[i]) ** 2", "f2 = 50 * math.log10(100 / math.sqrt(1 + total / len(ref)))"],
         "solutionNote": "Test product बहुत धीरे घुलता है: 10 मिनट पर 55% के मुकाबले 28%। 33 के f2 के साथ यह similar नहीं है, और interchangeable नहीं माना जा सकता। कारण, शायद ज़्यादा सख्त tablets या अलग granule size, ढूँढकर ठीक करना होगा।"},
    ],
    "quiz": [
        {"q": "Dissolution profile क्या plot करता है?", "why": "Dissolution vessel में मापा जाता है, शरीर में नहीं: हर समय पर dose का घुला %। खून के levels 5.4 का concentration–time curve हैं।"},
        {"q": "`arr` में 6 rows (tablets) और 8 columns (समय) हैं। `arr.mean(axis=0)` क्या देता है?", "why": "axis=0 rows में नीचे की ओर काम करता है, इसलिए हर column का औसत निकलता है: हर समय का एक mean।"},
        {"q": "30 min पर Q = 80%। Stage S1 पर छह में से हर tablet को कितना निकालना चाहिए?", "why": "Stage S1 में हर tablet Q + 5%, यहाँ 85%, पर चाहिए। नहीं तो test S2 पर जाता है।"},
        {"q": "दो profiles f2 = 72 देते हैं। इसका मतलब क्या है?", "why": "f2 0 से 100 तक चलता है; 50 या ज़्यादा similar माना जाता है।"},
        {"q": "`plt.errorbar(times, mean, yerr=sd)` क्या बनाता है?", "why": "yerr= तय करता है कि हर error bar अपने point के ऊपर और नीचे कितनी दूर जाए।"},
        {"q": "Stage S1 में एक tablet 79% निकालती है, और analyst को vessel पर शक है। सही क्या है?", "why": "Pass करने के लिए हटाना या दोबारा test करना testing into compliance है। हर result report होता है और जाँचा जाता है।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 5.6 · Dissolution profiles",
        "children": [
            {"label": "Profile", "children": [{"label": "समय के सामने निकला %"}, {"label": "plt.ylim(0, 105)"}, {"label": "Immediate release"}]},
            {"label": "छह tablets", "children": [{"label": "mean(axis=0)"}, {"label": "std(ddof=1)"}, {"label": "plt.errorbar()"}]},
            {"label": "Specification", "children": [{"label": "30 min पर Q"}, {"label": "S1: हर एक ≥ Q + 5"}, {"label": "हर tablet report"}]},
            {"label": "तुलना", "children": [{"label": "f2 formula"}, {"label": "f2 ≥ 50: similar"}, {"label": "85% तक के points"}]},
            {"label": "Extended release", "children": [{"label": "समयों पर limits"}, {"label": "plt.vlines()"}, {"label": "Dose dumping"}]},
        ],
    },
    "summary": [
        "**Dissolution profile** labelled dose का निकला % समय के सामने plot करता है; इसे 0 से 100% तक, हर sampling समय पर tick के साथ plot कीजिए।",
        "छह tablets को 2D array में रखिए; `mean(axis=0)` और `std(axis=0, ddof=1)` हर समय का mean और sample SD देते हैं, और `plt.errorbar()` उन्हें दिखाता है।",
        "Specification Q के साथ, **stage S1** में हर tablet Q + 5% या ज़्यादा पर चाहिए; नहीं तो test S2 पर जाता है। हर result report होता है: pass करने के लिए दोबारा test करना testing into compliance है।",
        "**Similarity factor f2** दो profiles की तुलना करता है; **f2 ≥ 50** मतलब similar। 0 छोड़िए और दोनों के 85% पार करने के बाद ज़्यादा से ज़्यादा एक point use कीजिए।",
        "**Extended-release** tablet की कई समयों पर limits होती हैं, `plt.vlines()` से बनाई जाती हैं; बहुत तेज़ निकलने से **dose dumping** का खतरा है।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "Tablet ಕೆಲಸ ಮಾಡುವ ಮೊದಲು ಅದು ಕರಗಬೇಕು",
        "md": "Tablet ನ drug ಹೊಟ್ಟೆ ಅಥವಾ ಕರುಳಿನಲ್ಲಿ ಕರಗುವವರೆಗೆ ಅದು ಏನೂ ಮಾಡುವುದಿಲ್ಲ; ಕರಗಿದ drug ಮಾತ್ರ absorb ಆಗಬಲ್ಲದು. ಹಾಗಾಗಿ ಪ್ರತಿ batch ಅನ್ನು **dissolution apparatus** ನಲ್ಲಿ test ಮಾಡಲಾಗುತ್ತೆ: ಆರು tablets, ಪ್ರತಿಯೊಂದೂ ಬೆಚ್ಚಗಿನ liquid ನ vessel ನಲ್ಲಿ, ಕಲಕಿ, ನಿಗದಿತ ಸಮಯಗಳಲ್ಲಿ sample ತೆಗೆಯಲಾಗುತ್ತೆ.\n\nನೀವು 3.7 ರಲ್ಲಿ ಒಂಟಿ dissolution result ನೋಡಿದ್ದೀರಿ (\"30 ನಿಮಿಷದಲ್ಲಿ ಕನಿಷ್ಠ 80%\"). ಪ್ರತಿ sample ಅನ್ನು ಸಮಯದ ಎದುರು plot ಮಾಡಿದರೆ **dissolution profile** ಸಿಗುತ್ತೆ: drug ಎಷ್ಟು ವೇಗವಾಗಿ ಹೊರಬರುತ್ತೆ ಎಂಬ ಇಡೀ ಕಥೆ.\n\nBatch release ಆಗುತ್ತಾ, generic brand ನಂತೆ ವರ್ತಿಸುತ್ತಾ, ಮತ್ತು extended-release tablet ಸುರಕ್ಷಿತವಾಗಿರುವಷ್ಟು ನಿಧಾನವಾಗಿ ಬಿಡುಗಡೆ ಮಾಡುತ್ತಾ ಎಂದು profiles ನಿರ್ಧರಿಸುತ್ತವೆ. ಈ lesson ನಲ್ಲಿ ನೀವು ಅವನ್ನು plot ಮಾಡಿ, tablets ನಡುವಿನ ಹರಡುವಿಕೆಯನ್ನು **error bars** ಇಂದ ತೋರಿಸಿ, batch ಅನ್ನು ಅದರ specification ಜೊತೆ ಪರೀಕ್ಷಿಸಿ, ಎರಡು products ಅನ್ನು **similarity factor f2** ಇಂದ ಹೋಲಿಸುತ್ತೀರಿ.",
    },
    "learn": [
        "**Dissolution profile** plot ಮಾಡಿ ಒಂದು level ತಲುಪುವ ಸಮಯ ಓದುವುದು ಹೇಗೆ",
        "**axis=0** ಮತ್ತು **ddof=1** ಇಂದ ಆರು tablets ನ mean ಮತ್ತು **sample standard deviation** ಲೆಕ್ಕ ಹಾಕಿ, **plt.errorbar()** ಇಂದ ತೋರಿಸುವುದು ಹೇಗೆ",
        "**Stage S1** rule ಇಂದ batch ಅನ್ನು ಅದರ **Q** value ಜೊತೆ ಪರೀಕ್ಷಿಸುವುದು ಹೇಗೆ, ಮತ್ತು ಪ್ರತಿ result report ಮಾಡುವುದು ಯಾಕೆ ಮುಖ್ಯ",
        "**Similarity factor f2** ಇಂದ ಎರಡು profiles ಹೋಲಿಸುವುದು, ಮತ್ತು **plt.vlines()** ಇಂದ **extended-release** profile ಅನ್ನು ಅದರ limits ಜೊತೆ ಪರೀಕ್ಷಿಸುವುದು ಹೇಗೆ",
    ],
    "explanation": [
        {
            "heading": "Dissolution profile",
            "md": "x axis ಮೇಲೆ ಸಮಯ, y axis ಮೇಲೆ **labelled dose ನ ಬಿಡುಗಡೆಯಾದ percentage**. Profile ಯಾವಾಗಲೂ 0 ಇಂದ ಶುರುವಾಗಿ 100% ಕಡೆ ಏರುತ್ತೆ.\n\n" + E.C_PROFILE + "\n" + E.O_PROFILE + "\n" + E.img("s1", "20 ನಿಮಿಷದಲ್ಲಿ 0 ಇಂದ 82% ಗೆ ವೇಗವಾಗಿ ಏರಿ, 60 ನಿಮಿಷಕ್ಕೆ 98% ನಲ್ಲಿ ಸ್ಥಿರವಾಗುವ dissolution profile") + "\n\n- `plt.ylim(0, 105)` 0 ಇಂದ 100% ವರೆಗಿನ ಇಡೀ range ತೋರಿಸುತ್ತೆ, ಮೇಲೆ ಸ್ವಲ್ಪ ಜಾಗದೊಂದಿಗೆ.\n- `plt.xticks(times)` ಪ್ರತಿ sampling ಸಮಯಕ್ಕೆ tick ಇಡುತ್ತೆ, samples ಯಾವಾಗ ತೆಗೆದರು ಎಂದು reader ನೋಡಲು.\n- `times.index(30)` 30 min ನ position ಹುಡುಕುತ್ತೆ, ಮತ್ತು `released[...]` ಅಲ್ಲಿನ value ಕೊಡುತ್ತೆ: 91%.\n\nಇದು **immediate-release** tablet: ಹೆಚ್ಚಿನ drug ಮೊದಲ 20 ನಿಮಿಷದಲ್ಲಿ ಹೊರಬರುತ್ತೆ, ನಂತರ ಕರಗಲು ಕಡಿಮೆ ಉಳಿದಿರುವುದರಿಂದ curve ಸ್ಥಿರವಾಗುತ್ತೆ.",
            "callout": {"title": "Dissolution test", "md": "ಪ್ರತಿ tablet liquid ನ vessel ಗೆ (ಹೆಚ್ಚಾಗಿ 900 mL) ಹೋಗುತ್ತೆ, ಅದನ್ನು 37 °C, ಸುಮಾರು ದೇಹದ ತಾಪಮಾನದಲ್ಲಿ ಇಟ್ಟು, paddle ಇಂದ ಕಲಕಲಾಗುತ್ತೆ ಅಥವಾ ತಿರುಗುವ basket ನಲ್ಲಿ ಇಡಲಾಗುತ್ತೆ. ನಿಗದಿತ ಸಮಯಗಳಲ್ಲಿ samples ತೆಗೆದು drug ಗಾಗಿ analyse ಮಾಡಲಾಗುತ್ತೆ. Pharmacopoeia (IP, USP) apparatus ನಿಗದಿ ಮಾಡುತ್ತೆ; ಪ್ರತಿ product ನ monograph liquid, speed, ಸಮಯಗಳು ಮತ್ತು limits ನಿಗದಿ ಮಾಡುತ್ತೆ."},
        },
        {
            "heading": "ಆರು tablets: error bars ಜೊತೆ mean ± SD",
            "md": "ಒಂದು curve tablets ಎಷ್ಟು ಭಿನ್ನ ಎಂಬುದನ್ನು ಮುಚ್ಚುತ್ತೆ. ಆರನ್ನೂ 2D NumPy array ಆಗಿ ಇಡಿ, ಪ್ರತಿ tablet ಗೆ ಒಂದು **row** ಮತ್ತು ಪ್ರತಿ ಸಮಯಕ್ಕೆ ಒಂದು **column**, ಮತ್ತು ಪ್ರತಿ column ಅನ್ನು ಸಂಕ್ಷೇಪಿಸಿ.\n\n" + E.C_SPREAD + "\n" + E.O_SPREAD + "\n" + E.img("s2", "ಅದೇ profile, ನಿಂತ error bars ಜೊತೆ means ಆಗಿ; bars 5 ಇಂದ 15 ನಿಮಿಷದವರೆಗೆ ಅತಿ ಅಗಲ") + "\n\n- `ref.mean(axis=0)` ಪ್ರತಿ column ನಲ್ಲಿ **ಕೆಳಗೆ** ಕೆಲಸ ಮಾಡುತ್ತೆ, ಪ್ರತಿ time point ಗೆ ಒಂದು mean ಕೊಡುತ್ತಾ. `axis=1` ಪ್ರತಿ row ನಲ್ಲಿ ಅಡ್ಡವಾಗಿ ಕೆಲಸ ಮಾಡುತ್ತಿತ್ತು: ಪ್ರತಿ tablet ಗೆ ಒಂದು mean.\n- `ref.std(axis=0, ddof=1)` **sample standard deviation**: ಇದು n (6) ಬದಲು n − 1 (5) ಇಂದ ಭಾಗಿಸುತ್ತೆ, ಆರು tablets ಇಡೀ batch ಅನ್ನು ಪ್ರತಿನಿಧಿಸುವಾಗ ಇದು ಸರಿ.\n- `plt.errorbar(times, mean, yerr=sd, capsize=4)` means ಬರೆಯುತ್ತೆ, ಪ್ರತಿ point ನಲ್ಲಿ ಒಂದು SD ಮೇಲೆ ಮತ್ತು ಒಂದು SD ಕೆಳಗೆ ನಿಂತ bar ಜೊತೆ; `capsize=` ಸಣ್ಣ caps ಸೇರಿಸುತ್ತೆ.\n\nTablets ಇನ್ನೂ ಒಡೆಯುತ್ತಿರುವಾಗ, 5 ಇಂದ 15 ನಿಮಿಷದವರೆಗೆ bars ಅತಿ ಅಗಲ, ಮತ್ತು ಹೆಚ್ಚಿನ drug ಕರಗಿದ ನಂತರ ಕಿರಿದಾಗುತ್ತವೆ.",
            "callout": {"title": "Sample ಗೆ ddof=1", "md": "NumPy ಯ `std()` ಹೇಳದಿದ್ದರೆ n ಇಂದ ಭಾಗಿಸುತ್ತೆ (`ddof=0`). Pharmacopoeia ಮತ್ತು lab reports **sample** standard deviation ಬಳಸುತ್ತವೆ, n − 1 ಇಂದ ಭಾಗಿಸಿ: `ddof=1` ಬರೆಯಿರಿ. ಆರು tablets ಜೊತೆ ವ್ಯತ್ಯಾಸ ಸುಮಾರು 10%, report ಮಾಡಿದ value ಬದಲಿಸಲು ಸಾಕು."},
        },
        {
            "heading": "Batch pass ಆಗುತ್ತಾ? Q ಮತ್ತು stage S1",
            "md": "**30 ನಿಮಿಷದಲ್ಲಿ Q = 80%** ತರಹದ specification ಎಂದರೆ ಆ ಹೊತ್ತಿಗೆ labelled dose ನ 80% ಕರಗಿರಬೇಕು. Test stages ನಲ್ಲಿ ನಡೆಯುತ್ತೆ. **Stage S1** ನಲ್ಲಿ ಆರು tablets test ಆಗುತ್ತವೆ ಮತ್ತು **ಪ್ರತಿಯೊಂದೂ** ಕನಿಷ್ಠ **Q + 5%**, ಇಲ್ಲಿ 85%, ಬಿಡುಗಡೆ ಮಾಡಬೇಕು.\n\n" + E.C_STAGE + "\n" + E.O_STAGE + "\n" + E.img("s3", "30 ನಿಮಿಷದಲ್ಲಿ ಆರು tablets ನ ಆರು bars, 85 ರಲ್ಲಿ dashed line ಮತ್ತು 80 ರಲ್ಲಿ ಕೆಂಪು line ಜೊತೆ; V4, 83 ರಲ್ಲಿ, dashed line ಗಿಂತ ಕೆಳಗಿದೆ") + "\n\nTablet V4 83% ಬಿಡುಗಡೆ ಮಾಡಿತು: Q ಗಿಂತ ಮೇಲೆ, ಆದರೆ Q + 5 ಗಿಂತ ಕೆಳಗೆ. Batch fail ಆಗಿಲ್ಲ; ಇದು **stage S2** ಗೆ ಹೋಗುತ್ತೆ, ಅಲ್ಲಿ ಇನ್ನೂ ಆರು tablets test ಆಗಿ ಎಲ್ಲ ಹನ್ನೆರಡರ ಸರಾಸರಿ ಕನಿಷ್ಠ Q ಇರಬೇಕು, ಯಾವ tablet ಕೂಡ Q − 15% ಗಿಂತ ಕೆಳಗಿರಬಾರದು. ಎರಡು limits ಬರೆದ bar chart (5.5) ತೀರ್ಮಾನವನ್ನು ಒಂದೇ ನೋಟದಲ್ಲಿ ತೋರಿಸುತ್ತೆ.",
            "callout": {"title": "ಪ್ರತಿ tablet report ಮಾಡಿ", "md": "V4 ಅನ್ನು \"ಕೆಟ್ಟ vessel\" ಎನ್ನುವುದು, ತೆಗೆಯುವುದು, ಅಥವಾ pass ಆಗುವವರೆಗೆ ಮತ್ತೆ test ಮಾಡುವುದು ಆಕರ್ಷಕವಾಗಿ ಕಾಣಬಹುದು. ಅದು **testing into compliance**, ಮತ್ತು regulators ಇದನ್ನು data ಸುಳ್ಳು ಮಾಡುವುದು ಎಂದು ಪರಿಗಣಿಸುತ್ತಾರೆ. ಕಡಿಮೆ result report ಆಗಿ, lab ನ ಲಿಖಿತ procedure ಅಡಿ ತನಿಖೆ ಆಗುತ್ತೆ; stages ಇರುವುದೇ ಅದಕ್ಕೆ. ತುಂಬಾ ಕಡಿಮೆ ಬಿಡುಗಡೆ ಮಾಡುವ tablet ಅದನ್ನು ತೆಗೆದುಕೊಳ್ಳುವ ರೋಗಿಗೆ ಕೆಲಸ ಮಾಡದಿರಬಹುದು."},
        },
        {
            "heading": "ಎರಡು products ಹೋಲಿಕೆ: similarity factor f2",
            "md": "Generic approve ಆಗುವ ಮೊದಲು, ಅಥವಾ factory process ಬದಲಿಸಿದಾಗ, ಅದರ dissolution profile ಅನ್ನು reference ಜೊತೆ ಹೋಲಿಸಲಾಗುತ್ತೆ. ಸಾಮಾನ್ಯ ಅಳತೆ **similarity factor f2**:\n\n*f2 = 50 × log₁₀(100 / √(1 + (R − T)² ನ mean))*\n\n" + E.C_F2 + "\n" + E.O_F2 + "\n" + E.img("s4", "ಎರಡು dissolution profiles; test curve 30 ನಿಮಿಷದವರೆಗೆ reference ಗಿಂತ ಕೆಲವು percent ಕೆಳಗೆ ಓಡಿ, ನಂತರ ಎರಡೂ ಸೇರುತ್ತವೆ") + "\n\n- `ref[1:6]` ಮತ್ತು `test[1:6]` 5 ಇಂದ 30 ನಿಮಿಷದ points ತೆಗೆದುಕೊಳ್ಳುತ್ತವೆ. 0 point ಬಿಡಲಾಗುತ್ತೆ, ಮತ್ತು ಎರಡೂ products 85% ದಾಟಿದ ನಂತರದ points ಕೂಡ: ಬಹುತೇಕ ಪೂರ್ತಿ ಕರಗಿದ ಮೇಲೆ ಅವು ಹೇಗಿದ್ದರೂ ಹೊಂದುತ್ತವೆ ಮತ್ತು ಯಾವುದೇ ಎರಡು products ಅನ್ನು ಒಂದೇ ತರಹ ತೋರಿಸುತ್ತವೆ.\n- Loop squared differences ಕೂಡಿಸುತ್ತೆ; `math.sqrt()` ಮತ್ತು `math.log10()` formula ಮುಗಿಸುತ್ತವೆ.\n- ಒಂದೇ ತರಹದ profiles f2 = 100 ಕೊಡುತ್ತವೆ. ಪ್ರತಿ point ನಲ್ಲಿ 10% ಸರಾಸರಿ ವ್ಯತ್ಯಾಸ ಸುಮಾರು 50 ಕೊಡುತ್ತೆ.\n\n**50 ಅಥವಾ ಹೆಚ್ಚಿನ f2** ಎಂದರೆ profiles similar. ಇಲ್ಲಿ f2 62.3.",
            "callout": {"title": "Similarity factor (f2)", "md": "**f2** ಎರಡು dissolution profiles ಎಷ್ಟು ಹತ್ತಿರ ಎಂದು ಅಳೆಯುವ 0 ಇಂದ 100 ರ score; 100 ಎಂದರೆ ಒಂದೇ. ಭಾರತದ CDSCO ಸೇರಿ regulators **f2 ≥ 50** ಅನ್ನು similar ಎಂದು ಒಪ್ಪುತ್ತಾರೆ, tablets ಸಂಖ್ಯೆ (ಪ್ರತಿ product ಗೆ 12) ಮತ್ತು ಯಾವ time points ಬಳಸಬೇಕು ಎಂಬ ನಿಯಮಗಳ ಜೊತೆ."},
        },
        {
            "heading": "Extended release: ಹಲವು ಸಮಯಗಳಲ್ಲಿ limits",
            "md": "**Extended-release** tablet ತನ್ನ drug ಅನ್ನು ನಿಧಾನವಾಗಿ, 12 ಅಥವಾ 24 ಗಂಟೆಗಳಲ್ಲಿ, ಬಿಡುಗಡೆ ಮಾಡಲು ತಯಾರಾಗಿದೆ, ದಿನಕ್ಕೆ ಒಂದು ಅಥವಾ ಎರಡು ಸಲ ತೆಗೆದುಕೊಳ್ಳಲು. ಇದರ specification ಗೆ ಹಲವು ಸಮಯಗಳಲ್ಲಿ limits: ಶುರುವಿನಲ್ಲಿ ತುಂಬಾ ಕಡಿಮೆ ಅಲ್ಲ (ಇಲ್ಲದಿದ್ದರೆ ಕೆಲಸ ಮಾಡಲ್ಲ), ಶುರುವಿನಲ್ಲಿ ತುಂಬಾ ಹೆಚ್ಚು ಅಲ್ಲ (ಇಲ್ಲದಿದ್ದರೆ ಅಸುರಕ್ಷಿತ), ಮತ್ತು ಕೊನೆಗೆ ಬಹುತೇಕ ಎಲ್ಲವೂ.\n\n" + E.C_ER + "\n" + E.O_ER + "\n" + E.img("s5", "12 ಗಂಟೆಗಳಲ್ಲಿ ನಿಧಾನವಾಗಿ ಏರುವ extended-release profile, 1, 4 ಮತ್ತು 12 ಗಂಟೆಯ limits ಗುರುತಿಸುವ ಹಸಿರು bars ಮೂಲಕ ಹಾದುಹೋಗುತ್ತೆ") + "\n\n- `limits` ಒಂದು dictionary (3.2): ಪ್ರತಿ ಸಮಯ ಕನಿಷ್ಠ ಮತ್ತು ಗರಿಷ್ಠ allowed % ನ tuple ಗೆ ಜೋಡಣೆ.\n- `low, high = limits[h]` tuple ಅನ್ನು ಎರಡು ಹೆಸರುಗಳಿಗೆ unpack ಮಾಡುತ್ತೆ.\n- `plt.vlines(h, low, high, linewidth=10, alpha=0.3)` ಸಮಯ `h` ನಲ್ಲಿ `low` ಇಂದ `high` ವರೆಗೆ ದಪ್ಪ, ಪಾರದರ್ಶಕ ನಿಂತ bar ಬರೆಯುತ್ತೆ: allowed window. Profile ಪ್ರತಿ bar ಮೂಲಕ ಹಾದುಹೋಗಬೇಕು.\n\nಮೂರೂ points ತಮ್ಮ limits ಒಳಗಿವೆ.",
            "callout": {"title": "Dose dumping", "md": "Extended-release tablet ತುಂಬಾ ವೇಗವಾಗಿ ಬಿಡುಗಡೆ ಮಾಡಿದರೆ, ರೋಗಿಗೆ ಇಡೀ ದಿನದ dose ನ ದೊಡ್ಡ ಭಾಗ ಒಂದೇ ಸಲ ಸಿಗುತ್ತೆ: **dose dumping**. ಬಲವಾದ painkiller ಅಥವಾ ಹೃದಯದ ಔಷಧಿಗೆ ಇದು ಅಪಾಯಕಾರಿ ಆಗಬಹುದು. ಅದಕ್ಕೇ ಶುರುವಿನ limits ಗೆ **ಗರಿಷ್ಠ** value ಇರುತ್ತೆ, ಮತ್ತು ಕೆಲವು products ಅನ್ನು alcohol ಇರುವ liquid ನಲ್ಲೂ test ಮಾಡಲಾಗುತ್ತೆ."},
        },
    ],
    "walkthrough": {
        "intro": "ಒಂದು program ನಲ್ಲಿ lab report: reference brand ಮತ್ತು ಒಂದು generic batch ನ ಆರಾರು tablets, test batch ಅನ್ನು reference ಎದುರು mean ± SD ಆಗಿ, Q ಗುರುತಿಸಿ, ಮತ್ತು f2 ಲೆಕ್ಕ ಹಾಕಿ.",
        "plot": {"alt": "Reference mean line ಮತ್ತು error bars ಇರುವ test means, 60 ನಿಮಿಷದಲ್ಲಿ 0 ಇಂದ ಸುಮಾರು 98% ವರೆಗೆ ಏರುತ್ತವೆ; test 30 ನಿಮಿಷದವರೆಗೆ reference ಗಿಂತ ಸ್ವಲ್ಪ ಕೆಳಗೆ; 80% ನಲ್ಲಿ ಕೆಂಪು dashed line"},
        "keyTerms": [
            {"meaning": "2D array ಯ ಪ್ರತಿ column ನಲ್ಲಿ ಕೆಳಗೆ mean: ಇಲ್ಲಿ, ಪ್ರತಿ time point ಗೆ ಒಂದು mean."},
            {"meaning": "ಪ್ರತಿ column ನಲ್ಲಿ ಕೆಳಗೆ sample standard deviation, n − 1 ಇಂದ ಭಾಗಿಸಿ."},
            {"meaning": "Points, ಪ್ರತಿಯೊಂದರ ಮೇಲೆ ಮತ್ತು ಕೆಳಗೆ ಒಂದು SD ನ ನಿಂತ bar ಜೊತೆ, ಸಣ್ಣ caps ಸಹಿತ."},
            {"meaning": "Similarity factor ನ function: 50 × log₁₀(100 / √(1 + mean squared difference))."},
            {"meaning": "Column 5 ನ ಪ್ರತಿ row: 30 ನಿಮಿಷದಲ್ಲಿ ಎಲ್ಲ ಆರು tablets."},
            {"meaning": "ಎರಡು dissolution profiles ಅನ್ನು similar ಎನ್ನುವ ಸಾಮಾನ್ಯ ನಿಯಮ."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors profiles ಹಿಂದಿನ ಗಣಿತ ಮತ್ತು indexing ಇಂದ ಬರುತ್ತವೆ.",
        "examples": [
            {"title": "ಎರಡು lists ಕಳೆಯುವುದು", "md": "Python lists ಅನ್ನು item ಇಂದ item ಕಳೆಯಲಾಗದು. Positions ಮೇಲೆ loop ಮಾಡಿ, `ref[i] - test[i]`, f2 code ಮಾಡುವಂತೆ, ಅಥವಾ ಅವನ್ನು NumPy arrays ಮಾಡಿ: `np.array(ref) - np.array(test)` `[6 8 6]` ಕೊಡುತ್ತೆ."},
            {"title": "ಇಲ್ಲದ column", "md": "`test[:, 3]` ನಲ್ಲಿ `:` ಎಂದರೆ ಪ್ರತಿ row ಮತ್ತು `3` column. *axis 1* columns, ಮತ್ತು ಕೇವಲ 3 ಇವೆ, 0 ಇಂದ 2 ವರೆಗೆ numbered. Columns ಅನ್ನು 0 ಇಂದ ಎಣಿಸಿ: ಮೂರನೇ time point column 2."},
        ],
    },
    "mistakes": [
        {"mistake": "ಆರು tablets ಗೆ `ddof=1` ಇಲ್ಲದೆ `std()` ಬಳಸುವುದು", "see": "ಸುಮಾರು 10% ಚಿಕ್ಕ SD, lab ನ report ಗೆ ಹೊಂದುವುದಿಲ್ಲ", "fix": "Sample standard deviation ಗೆ `arr.std(axis=0, ddof=1)` ಬರೆಯಿರಿ."},
        {"mistake": "ಕೇವಲ mean profile plot ಮಾಡುವುದು", "see": "ಒಂದು ನಿಧಾನ tablet ಅನ್ನು ಮುಚ್ಚುವ smooth curve", "fix": "`plt.errorbar(..., yerr=sd)` ಇಂದ ಹರಡುವಿಕೆ ತೋರಿಸಿ, ಮತ್ತು mean ಜೊತೆ ಅತಿ ಕಡಿಮೆ tablet ಕೂಡ ಪರೀಕ್ಷಿಸಿ."},
        {"mistake": "60 min ವರೆಗಿನ ಪ್ರತಿ time point ಇಂದ f2 ಲೆಕ್ಕ ಹಾಕುವುದು", "see": "ನಿಜಕ್ಕಿಂತ ಉತ್ತಮವಾಗಿ ಕಾಣುವ f2, ಏಕೆಂದರೆ ಪೂರ್ತಿ ಕರಗಿದ points ಯಾವಾಗಲೂ ಒಪ್ಪುತ್ತವೆ", "fix": "0 ಬಿಡಿ, ಮತ್ತು ಎರಡೂ products 85% ದಾಟಿದ ನಂತರ ಗರಿಷ್ಠ ಒಂದು point ಬಳಸಿ."},
        {"mistake": "ಕಡಿಮೆ tablet ತೆಗೆಯುವುದು, ಅಥವಾ batch pass ಆಗುವವರೆಗೆ ಮತ್ತೆ test ಮಾಡುವುದು", "see": "ಸುಳ್ಳು data ಮೇಲೆ \"pass\" ಆದ batch", "fix": "ಪ್ರತಿ result report ಮಾಡಿ. Method ಹೇಳುವಂತೆ stage S2 ಗೆ ಹೋಗಿ, ಮತ್ತು ಕಡಿಮೆ tablet ಅನ್ನು ಲಿಖಿತ procedure ಅಡಿ ತನಿಖೆ ಮಾಡಿ."},
    ],
    "tasks": [
        {"title": "80% ಯಾವಾಗ ತಲುಪುತ್ತೆ?", "md": "Profile plot ಮಾಡಿ, ನಂತರ 80% ಅಥವಾ ಹೆಚ್ಚು ಬಿಡುಗಡೆಯಾಗುವ **ಮೊದಲ ಸಮಯ** ಹುಡುಕಿ print ಮಾಡಿ. ಸಿಕ್ಕ ತಕ್ಷಣ loop ನಿಲ್ಲಿಸಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.plot(times, released, marker=\"o\"), axis labels ಮತ್ತು plt.show() ಜೊತೆ.", "for i in range(len(times)): if released[i] >= 80: print(...) ನಂತರ break."]},
        {"title": "Mean ಮತ್ತು ಹರಡುವಿಕೆ", "md": "ಪ್ರತಿ time point ನಲ್ಲಿ (ಪ್ರತಿ column ನಲ್ಲಿ ಕೆಳಗೆ) **mean** ಮತ್ತು **sample SD** ಲೆಕ್ಕ ಹಾಕಿ, ಅವನ್ನು **plt.errorbar()** ಇಂದ ಬರೆಯಿರಿ, ಮತ್ತು 10 min ನ values print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["mean = test.mean(axis=0) ಮತ್ತು sd = test.std(axis=0, ddof=1)", "plt.errorbar(times, mean, yerr=sd, capsize=4); 10 min position 2: mean[2] ಮತ್ತು round(sd[2], 1)."]},
        {"title": "Stage S1", "md": "**Q + 5** ನಲ್ಲಿ dashed line ಬರೆಯಿರಿ. ನಂತರ Q + 5 ಗಿಂತ ಕಡಿಮೆ ಬಿಡುಗಡೆ ಮಾಡಿದ tablets ಎಣಿಸಿ **stage S1** result print ಮಾಡಿ: ಯಾವುದೂ ಇಲ್ಲದಿದ್ದರೆ `pass`, ಇಲ್ಲದಿದ್ದರೆ `fail`. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.axhline(Q + 5, linestyle=\"--\"), ನಂತರ plt.show().", "below = 0; for v in at_30: if v < Q + 5: below = below + 1. ನಂತರ if below == 0: print(\"Stage S1: pass\") else ..."],
         "solutionNote": "Batch pass ಆಗುತ್ತೆ, ಆದರೆ ಅತಿ ಕಡಿಮೆ tablet, 86%, limit ಗಿಂತ ಕೇವಲ 1% ಮೇಲಿದೆ. Batches limit ಕಡೆ ಜಾರುತ್ತಿರುವ trend, ಒಂದು fail ಆಗುವ ಮೊದಲೇ, ಗಮನಿಸಲು ಯೋಗ್ಯ."},
        {"title": "Similar ಆ ಇಲ್ಲವಾ?", "md": "ಎರಡು profiles ನ **f2** ಲೆಕ್ಕ ಹಾಕಿ, ನಂತರ ಅದನ್ನು 1 decimal ಗೆ round ಮಾಡಿ print ಮಾಡಿ ಮತ್ತು ಅದು ಕನಿಷ್ಠ 50 ಆ ಎಂದು ಹೇಳಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["total = 0; for i in range(len(ref)): total = total + (ref[i] - test[i]) ** 2", "f2 = 50 * math.log10(100 / math.sqrt(1 + total / len(ref)))"],
         "solutionNote": "Test product ತುಂಬಾ ನಿಧಾನವಾಗಿ ಕರಗುತ್ತೆ: 10 ನಿಮಿಷದಲ್ಲಿ 55% ಎದುರು 28%. 33 ರ f2 ಜೊತೆ ಇದು similar ಅಲ್ಲ, ಮತ್ತು interchangeable ಎಂದು ಪರಿಗಣಿಸಲಾಗದು. ಕಾರಣ, ಬಹುಶಃ ಗಟ್ಟಿಯಾದ tablets ಅಥವಾ ಬೇರೆ granule size, ಕಂಡುಹಿಡಿದು ಸರಿಪಡಿಸಬೇಕು."},
    ],
    "quiz": [
        {"q": "Dissolution profile ಏನನ್ನು plot ಮಾಡುತ್ತೆ?", "why": "Dissolution ಅನ್ನು vessel ನಲ್ಲಿ ಅಳೆಯಲಾಗುತ್ತೆ, ದೇಹದಲ್ಲಿ ಅಲ್ಲ: ಪ್ರತಿ ಸಮಯದಲ್ಲಿ dose ನ ಕರಗಿದ %. ರಕ್ತದ levels 5.4 ರ concentration–time curve."},
        {"q": "`arr` ನಲ್ಲಿ 6 rows (tablets) ಮತ್ತು 8 columns (ಸಮಯಗಳು). `arr.mean(axis=0)` ಏನು ಕೊಡುತ್ತೆ?", "why": "axis=0 rows ನಲ್ಲಿ ಕೆಳಗೆ ಕೆಲಸ ಮಾಡುತ್ತೆ, ಹಾಗಾಗಿ ಪ್ರತಿ column ನ ಸರಾಸರಿ: ಪ್ರತಿ ಸಮಯಕ್ಕೆ ಒಂದು mean."},
        {"q": "30 min ನಲ್ಲಿ Q = 80%. Stage S1 ನಲ್ಲಿ ಆರು tablets ಪ್ರತಿಯೊಂದೂ ಎಷ್ಟು ಬಿಡುಗಡೆ ಮಾಡಬೇಕು?", "why": "Stage S1 ಗೆ ಪ್ರತಿ tablet Q + 5%, ಇಲ್ಲಿ 85%, ಬೇಕು. ಇಲ್ಲದಿದ್ದರೆ test S2 ಗೆ ಹೋಗುತ್ತೆ."},
        {"q": "ಎರಡು profiles f2 = 72 ಕೊಡುತ್ತವೆ. ಅದರ ಅರ್ಥವೇನು?", "why": "f2 0 ಇಂದ 100 ವರೆಗೆ; 50 ಅಥವಾ ಹೆಚ್ಚು similar ಎಂದು ಪರಿಗಣನೆ."},
        {"q": "`plt.errorbar(times, mean, yerr=sd)` ಏನು ಬರೆಯುತ್ತೆ?", "why": "yerr= ಪ್ರತಿ error bar ತನ್ನ point ನ ಮೇಲೆ ಮತ್ತು ಕೆಳಗೆ ಎಷ್ಟು ದೂರ ಹೋಗಬೇಕು ಎಂದು ನಿಗದಿ ಮಾಡುತ್ತೆ."},
        {"q": "Stage S1 ನಲ್ಲಿ ಒಂದು tablet 79% ಬಿಡುಗಡೆ ಮಾಡುತ್ತೆ, ಮತ್ತು analyst ಗೆ vessel ಮೇಲೆ ಸಂಶಯ. ಸರಿ ಯಾವುದು?", "why": "Pass ಮಾಡಲು ತೆಗೆಯುವುದು ಅಥವಾ ಮತ್ತೆ test ಮಾಡುವುದು testing into compliance. ಪ್ರತಿ result report ಆಗಿ ತನಿಖೆ ಆಗುತ್ತೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 5.6 · Dissolution profiles",
        "children": [
            {"label": "Profile", "children": [{"label": "ಸಮಯದ ಎದುರು ಬಿಡುಗಡೆಯಾದ %"}, {"label": "plt.ylim(0, 105)"}, {"label": "Immediate release"}]},
            {"label": "ಆರು tablets", "children": [{"label": "mean(axis=0)"}, {"label": "std(ddof=1)"}, {"label": "plt.errorbar()"}]},
            {"label": "Specification", "children": [{"label": "30 min ನಲ್ಲಿ Q"}, {"label": "S1: ಪ್ರತಿಯೊಂದೂ ≥ Q + 5"}, {"label": "ಪ್ರತಿ tablet report"}]},
            {"label": "ಹೋಲಿಕೆ", "children": [{"label": "f2 formula"}, {"label": "f2 ≥ 50: similar"}, {"label": "85% ವರೆಗಿನ points"}]},
            {"label": "Extended release", "children": [{"label": "ಸಮಯಗಳಲ್ಲಿ limits"}, {"label": "plt.vlines()"}, {"label": "Dose dumping"}]},
        ],
    },
    "summary": [
        "**Dissolution profile** labelled dose ನ ಬಿಡುಗಡೆಯಾದ % ಅನ್ನು ಸಮಯದ ಎದುರು plot ಮಾಡುತ್ತೆ; ಅದನ್ನು 0 ಇಂದ 100% ವರೆಗೆ, ಪ್ರತಿ sampling ಸಮಯಕ್ಕೆ tick ಜೊತೆ plot ಮಾಡಿ.",
        "ಆರು tablets ಅನ್ನು 2D array ಆಗಿ ಇಡಿ; `mean(axis=0)` ಮತ್ತು `std(axis=0, ddof=1)` ಪ್ರತಿ ಸಮಯದ mean ಮತ್ತು sample SD ಕೊಡುತ್ತವೆ, ಮತ್ತು `plt.errorbar()` ಅವನ್ನು ತೋರಿಸುತ್ತೆ.",
        "Specification Q ಜೊತೆ, **stage S1** ಗೆ ಪ್ರತಿ tablet Q + 5% ಅಥವಾ ಹೆಚ್ಚು ಬೇಕು; ಇಲ್ಲದಿದ್ದರೆ test S2 ಗೆ ಹೋಗುತ್ತೆ. ಪ್ರತಿ result report ಆಗುತ್ತೆ: pass ಮಾಡಲು ಮತ್ತೆ test ಮಾಡುವುದು testing into compliance.",
        "**Similarity factor f2** ಎರಡು profiles ಹೋಲಿಸುತ್ತೆ; **f2 ≥ 50** ಎಂದರೆ similar. 0 ಬಿಡಿ ಮತ್ತು ಎರಡೂ 85% ದಾಟಿದ ನಂತರ ಗರಿಷ್ಠ ಒಂದು point ಬಳಸಿ.",
        "**Extended-release** tablet ಗೆ ಹಲವು ಸಮಯಗಳಲ್ಲಿ limits, `plt.vlines()` ಇಂದ ಬರೆಯಲಾಗುತ್ತೆ; ತುಂಬಾ ವೇಗದ ಬಿಡುಗಡೆ **dose dumping** ಅಪಾಯ ತರುತ್ತೆ.",
    ],
}

NARR = {
    "hi": [
        "यह program एक generic batch की तुलना reference brand से करता है, दोनों की छह-छह tablets से, जैसे lab report करती है।",
        "Sampling के समय, मिनटों में, NumPy array के रूप में।",
        "Reference के results: एक table जिसमें हर tablet की एक row और हर समय का एक column है।",
        "Test batch, उसी तरह रखा हुआ।",
        "Similarity factor, f two, का function।",
        "यह दोनों profiles के बीच के squared differences, point-दर-point, जोड़ता है।",
        "फिर औसत फ़र्क को score में बदलता है: profiles एक जैसे हों तो सौ, दूर होते जाएँ तो कम।",
        "हर time point पर mean, axis बराबर शून्य के साथ हर column में नीचे की ओर निकाला गया।",
        "Test batch का हर समय पर standard deviation, छह tablets के sample के लिए ddof बराबर एक के साथ।",
        "Reference mean, markers वाली line के रूप में।",
        "Test mean, error bars के साथ, एक standard deviation ऊपर और नीचे, सिरों पर छोटे caps।",
        "Q, अस्सी percent, पर लाल dashed line।",
        "Legend नीचे दाईं ओर, बढ़ते curve का खाली कोना।",
        "Test batch शुरू में थोड़ा धीरे घुलता है, फिर तीस मिनट से reference से मेल खाता है।",
        "पाँच से तीस मिनट के points से f two, positions एक से पाँच।",
        "f two बासठ point तीन है।",
        "पचास या ज़्यादा similar माना जाता है, इसलिए profiles similar हैं।",
        "सबसे धीमी test tablet ने तीस मिनट पर छियासी percent निकाला। हर tablet report होती है, सबसे कम वाली भी।",
    ],
    "kn": [
        "ಈ program ಒಂದು generic batch ಅನ್ನು reference brand ಜೊತೆ ಹೋಲಿಸುತ್ತೆ, ಎರಡರ ಆರಾರು tablets ಇಂದ, lab report ಮಾಡುವಂತೆ.",
        "Sampling ಸಮಯಗಳು, ನಿಮಿಷಗಳಲ್ಲಿ, NumPy array ಆಗಿ.",
        "Reference ನ results: ಪ್ರತಿ tablet ಗೆ ಒಂದು row ಮತ್ತು ಪ್ರತಿ ಸಮಯಕ್ಕೆ ಒಂದು column ಇರುವ table.",
        "Test batch, ಅದೇ ರೀತಿ ಇಡಲಾಗಿದೆ.",
        "Similarity factor, f two, ನ function.",
        "ಇದು ಎರಡು profiles ನಡುವಿನ squared differences ಅನ್ನು point ಇಂದ point ಕೂಡಿಸುತ್ತೆ.",
        "ನಂತರ ಸರಾಸರಿ ವ್ಯತ್ಯಾಸವನ್ನು score ಆಗಿ ಬದಲಿಸುತ್ತೆ: profiles ಒಂದೇ ಆಗಿದ್ದರೆ ನೂರು, ದೂರವಾದಂತೆ ಕಡಿಮೆ.",
        "ಪ್ರತಿ time point ನಲ್ಲಿ mean, axis ಸಮ ಸೊನ್ನೆ ಜೊತೆ ಪ್ರತಿ column ನಲ್ಲಿ ಕೆಳಗೆ ಲೆಕ್ಕ ಹಾಕಲಾಗಿದೆ.",
        "Test batch ನ ಪ್ರತಿ ಸಮಯದ standard deviation, ಆರು tablets ನ sample ಗೆ ddof ಸಮ ಒಂದು ಜೊತೆ.",
        "Reference mean, markers ಇರುವ line ಆಗಿ.",
        "Test mean, error bars ಜೊತೆ, ಒಂದು standard deviation ಮೇಲೆ ಮತ್ತು ಕೆಳಗೆ, ತುದಿಗಳಲ್ಲಿ ಸಣ್ಣ caps.",
        "Q, ಎಂಬತ್ತು percent, ನಲ್ಲಿ ಕೆಂಪು dashed line.",
        "Legend ಕೆಳಗಿನ ಬಲದಲ್ಲಿ, ಏರುವ curve ನ ಖಾಲಿ ಮೂಲೆ.",
        "Test batch ಶುರುವಿನಲ್ಲಿ ಸ್ವಲ್ಪ ನಿಧಾನವಾಗಿ ಕರಗುತ್ತೆ, ನಂತರ ಮೂವತ್ತು ನಿಮಿಷದಿಂದ reference ಗೆ ಹೊಂದುತ್ತೆ.",
        "ಐದರಿಂದ ಮೂವತ್ತು ನಿಮಿಷದ points ಇಂದ f two, positions ಒಂದರಿಂದ ಐದು.",
        "f two ಅರವತ್ತೆರಡು point ಮೂರು.",
        "ಐವತ್ತು ಅಥವಾ ಹೆಚ್ಚು similar ಎಂದು ಪರಿಗಣನೆ, ಹಾಗಾಗಿ profiles similar.",
        "ಅತಿ ನಿಧಾನ test tablet ಮೂವತ್ತು ನಿಮಿಷದಲ್ಲಿ ಎಂಬತ್ತಾರು percent ಬಿಡುಗಡೆ ಮಾಡಿತು. ಪ್ರತಿ tablet report ಆಗುತ್ತೆ, ಅತಿ ಕಡಿಮೆಯದೂ.",
    ],
}

ANIM = {
    "hi": [
        "छह tablets गर्म liquid के छह vessels में, शरीर के तापमान पर, गिरती हैं, और paddles घूमने लगते हैं।",
        "पाँच मिनट पर हर vessel से sample। कुछ tablets दूसरों से तेज़ टूटती हैं: चौबीस से छत्तीस percent।",
        "पंद्रह मिनट तक drug तेज़ी से निकल रही है। Tablets अभी भी कुछ percent अलग हैं।",
        "हर time point एक mean और एक standard deviation बनता है, और means से profile बनता है।",
        "फिर profile को परखा जाता है: specification Q के सामने, और reference product के सामने।",
    ],
    "kn": [
        "ಆರು tablets ಬೆಚ್ಚಗಿನ liquid ನ ಆರು vessels ಗೆ, ದೇಹದ ತಾಪಮಾನದಲ್ಲಿ, ಬೀಳುತ್ತವೆ, ಮತ್ತು paddles ತಿರುಗಲು ಶುರುವಾಗುತ್ತವೆ.",
        "ಐದು ನಿಮಿಷದಲ್ಲಿ ಪ್ರತಿ vessel ಇಂದ sample. ಕೆಲವು tablets ಇತರಕ್ಕಿಂತ ವೇಗವಾಗಿ ಒಡೆಯುತ್ತವೆ: ಇಪ್ಪತ್ನಾಲ್ಕರಿಂದ ಮೂವತ್ತಾರು percent.",
        "ಹದಿನೈದು ನಿಮಿಷದ ಹೊತ್ತಿಗೆ drug ವೇಗವಾಗಿ ಹೊರಬರುತ್ತಿದೆ. Tablets ಇನ್ನೂ ಕೆಲವು percent ಅಂತರದಲ್ಲಿವೆ.",
        "ಪ್ರತಿ time point ಒಂದು mean ಮತ್ತು ಒಂದು standard deviation ಆಗುತ್ತೆ, ಮತ್ತು means ಇಂದ profile ಆಗುತ್ತೆ.",
        "ನಂತರ profile ಅನ್ನು ನಿರ್ಣಯಿಸಲಾಗುತ್ತೆ: specification Q ಎದುರು, ಮತ್ತು reference product ಎದುರು.",
    ],
}

if __name__ == "__main__":
    build("5-6", "anim-dissolution", T, NARR, ANIM)
