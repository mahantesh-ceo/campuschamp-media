"""Lesson 5.4 translations (Hindi, Kannada) and voice scripts."""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import build  # noqa: E402

_spec = importlib.util.spec_from_file_location("en54", os.path.join(os.path.dirname(__file__), "..", "lessons", "bp101t_5-4_en.py"))
E = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(E)

T = {}

T["hi"] = {
    "hook": {
        "title": "एक curve, एक dose की पूरी कहानी",
        "md": "एक volunteer सुबह 8 बजे 500 mg की tablet निगलता है। अगले 24 घंटों तक nurse तय समय पर खून के छोटे samples लेती है, और lab हर sample में drug की मात्रा मापती है।\n\nसमय के सामने plot करने पर ये readings एक **concentration–time curve** बनाती हैं। Tablet absorb होने पर यह बढ़ता है, peak पर पहुँचता है, फिर शरीर drug निकालता है तो गिरता है। इसी एक curve से pharmacist पढ़ता है कि drug कितना ऊँचा जाता है (**Cmax**), कब (**Tmax**), कितनी देर उपयोगी range में रहता है, कुल exposure (**AUC**), और शरीर से कितनी जल्दी निकलता है (**half-life**)।\n\nयही numbers तय करते हैं कि दवा कितनी बार ली जाए, और क्या कोई generic original brand के बराबर मानकर approve हो। इस lesson में आप Python से curve बनाएँगे और हर number उससे पढ़ेंगे।",
    },
    "learn": [
        "**Concentration–time curve** कैसे plot करें और उसका उठना, peak और गिरना कैसे पढ़ें",
        "**max()** और **list.index()** से **Cmax** और **Tmax** कैसे निकालें, और peak को mark करें",
        "**plt.axhspan()** से **therapeutic window** कैसे दिखाएँ और drug उसमें कितनी देर रहता है",
        "**Trapezoidal rule** से **AUC** कैसे निकालें, **plt.fill_between()** से shade करें, और **log scale** plot से **half-life** कैसे निकालें",
    ],
    "explanation": [
        {
            "heading": "Concentration–time curve",
            "md": "x axis पर समय, और y axis पर drug की **plasma concentration** (खून के तरल हिस्से में मात्रा)। Samples को line से जोड़िए और हर एक को mark कीजिए।\n\n" + E.C_CURVE + "\n" + E.O_CURVE + "\n" + E.img("s1", "Concentration-time curve जो 0 से 1.5 घंटे पर 7.2 के peak तक उठता है, फिर 24 घंटे तक 0.2 पर गिरता है") + "\n\nCurve के तीन हिस्से हैं:\n\n- **उठना**, 0 से 1.5 h: tablet घुलती है और drug, शरीर के निकालने से तेज़ absorb होता है।\n- **Peak**, 1.5 h पर: एक पल के लिए absorption और निकलना बराबर होते हैं।\n- **गिरना**, 1.5 h के बाद: absorption लगभग खत्म, और liver और kidneys drug निकालते हैं।\n\nशुरू में samples पास-पास हैं (हर 30 मिनट) और बाद में दूर (हर 4 से 12 घंटे)। Peak के पास curve तेज़ी से बदलता है, इसलिए वहीं samples चाहिए। दो samples के बीच की हर line सीधी-line का अनुमान है; असली curve smooth है।",
            "callout": {"title": "Volunteers, data points नहीं", "md": "हर point एक इंसान का blood sample है। भारत में ऐसी studies को New Drugs and Clinical Trials Rules, 2019 के तहत ethics committee और drug regulator की मंज़ूरी, और हर volunteer की लिखित informed consent चाहिए। Volunteer को code से बताया जाता है, *V-03*, और samples उतने ही लिए जाते हैं जितने study को चाहिए।"},
        },
        {
            "heading": "Cmax और Tmax",
            "md": "**Cmax** मापी गई सबसे ऊँची concentration है; **Tmax** वह समय जब वह पहुँची। `max()` सबसे ऊँची value ढूँढता है, और `list.index()` उसकी position देता है, जो matching समय तक ले जाती है।\n\n" + E.C_PEAK + "\n" + E.O_PEAK + "\n" + E.img("s2", "वही curve, Cmax 7.2 वाले note से 1.5 घंटे के peak की ओर arrow") + "\n\n`conc.index(7.2)` 3 है, और `times[3]` 1.5: दोनों lists position-दर-position मेल खाती हैं। `str(cmax)` number को text बनाता है ताकि note के लिए `\"Cmax \"` से जुड़ सके।\n\nCmax safety के लिए ज़रूरी है, क्योंकि side effects अक्सर peak के साथ आते हैं। Tmax बताता है drug कितनी जल्दी असर करता है: 30 मिनट Tmax वाली painkiller 3 घंटे Tmax वाली से पहले काम करती है।",
            "callout": {"title": "सबसे ऊँचा sample, असली peak नहीं", "md": "Cmax सबसे ऊँची **मापी गई** value है। असली peak दो samples के बीच, 1.3 h या 1.8 h पर, हो सकता है। इसीलिए studies अपेक्षित Tmax के आसपास बार-बार samples लेती हैं, और Cmax measured value के रूप में बताया जाता है, आँख से खींची smooth line से कभी नहीं।"},
        },
        {
            "heading": "Therapeutic window",
            "md": "Drug अपनी **minimum effective concentration (MEC)** से ऊपर ही असर करता है, और **minimum toxic concentration (MTC)** से ऊपर toxic हो सकता है। इनके बीच का band **therapeutic window** है। `plt.axhspan()` (5.3 से) उसे shade करता है।\n\n" + E.C_WINDOW + "\n" + E.O_WINDOW + "\n" + E.img("s3", "2 से 10 तक हरे band के साथ curve; curve 0.5 से 8 घंटे तक band के अंदर है") + "\n\nLoop हर उस sample का समय रखता है जो MEC या उससे ऊपर है। `above[0]` पहला है, `above[-1]` आखिरी। Drug लगभग 0.5 h से 8 h तक window में है, और peak, 7.2, toxic level से नीचे रहता है।\n\nDosing interval के पीछे यही idea है: लगभग 8 घंटे बाद यह dose उपयोगी level से नीचे गिर जाता है, इसलिए ऐसी drug हर 8 घंटे, दिन में तीन बार, ली जाएगी। यहाँ MEC और MTC illustrative हैं; हर असली drug के अपने होते हैं।",
            "callout": {"title": "पतली windows को monitoring चाहिए", "md": "कुछ drugs की window पतली होती है: toxic level effective level से ज़्यादा ऊपर नहीं। Digoxin, lithium, phenytoin और theophylline उदाहरण हैं। Hospitals मरीज़ों के खून में इनका level मापते हैं और dose adjust करते हैं, जिसे **therapeutic drug monitoring** कहते हैं। Window shade किया ऐसा chart ही results पढ़ने का तरीका है।"},
        },
        {
            "heading": "AUC: curve के नीचे का क्षेत्रफल",
            "md": "**AUC** (area under the curve) समय के साथ शरीर पर drug का कुल exposure मापता है। इसकी unit concentration × time है: µg·h/mL।\n\nSamples से इसे निकालने का आम तरीका **trapezoidal rule** है। पड़ोसी samples की हर जोड़ी को सीधी line से जोड़िए, तो उसके नीचे की strip एक trapezium है: उसका क्षेत्रफल *width × (बायीं ऊँचाई + दायीं ऊँचाई) / 2* है। सारी strips जोड़िए।\n\n" + E.C_AUC + "\n" + E.O_AUC + "\n" + E.img("s4", "Curve, उसके नीचे 0 से 24 घंटे तक का क्षेत्र नीले रंग से shade") + "\n\n- `range(len(times) - 1)` 0 से 9 देता है: ग्यारह samples के बीच दस strips।\n- `width` दो samples के बीच का समय है। यह बदलता है, शुरू में 0.5 h और अंत में 12 h, इसलिए हर strip अपनी width लेती है।\n- `plt.fill_between(times, conc, alpha=0.3)` curve और 0 के बीच का क्षेत्र shade करता है: दिखने वाला AUC।\n- NumPy का `np.trapezoid(conc, times)` एक line में वही जोड़ करता है, और सहमत है: 61.1।",
            "callout": {"title": "Generics इन्हीं numbers पर approve होते हैं", "md": "Generic को original brand के बराबर मुख्यतः **bioequivalence** study से approve किया जाता है: volunteers दोनों products लेते हैं, और उनके AUC और Cmax की तुलना होती है। ये numbers regulator के पास जाते हैं, इसलिए ठीक वही होने चाहिए जो मापा गया। अटपटे sample को हटाना, या products को मिलाने के लिए value बदलना, data fabrication है: इससे असुरक्षित दवा market में आ सकती है, और पता चलने पर regulators studies और products को reject करते हैं।"},
        },
        {
            "heading": "Log scale पर half-life",
            "md": "**Half-life** (t½) वह समय है जिसमें concentration आधी हो जाती है। सामान्य axis पर गिरता हिस्सा curve है। **Log scale** पर, जहाँ axis पर बराबर दूरी का मतलब बराबर अनुपात है (1 से 2 उतना ही दूर जितना 2 से 4), वह सीधी line बन जाता है, और half-life उसके slope से पढ़ी जा सकती है।\n\n" + E.C_HALF + "\n" + E.O_HALF + "\n" + E.img("s5", "दो charts: बाएँ सामान्य axis पर curve; दाएँ log axis पर, जहाँ गिरता हिस्सा सीधी line है") + "\n\n- `ax2.set_yscale(\"log\")` y axis को logarithmic बनाता है। एक chart के साथ यह `plt.yscale(\"log\")` है। `set_yticks()` और `set_yticklabels()` उस पर 10 की powers की जगह सादे numbers रखते हैं।\n- `times[1:]` और `conc[1:]` 0 h का sample छोड़ते हैं: 0 का log नहीं होता, इसलिए log axis उसे नहीं दिखा सकती।\n- `math.log()` natural logarithm (ln) है। Elimination rate constant *k = (ln C₁ − ln C₂) / (t₂ − t₁)* है, सीधे हिस्से के दो samples से।\n- Half-life *ln 2 / k* है, लगभग *0.693 / k*: 0.693 / 0.173 = 4.0 h।\n\nData पर जाँचिए: 4 h पर 6.0, 8 h पर 3.0, 12 h पर 1.5। हर 4 घंटे में आधा। लगभग पाँच half-lives, यहाँ 20 h, बाद लगभग सारी drug निकल चुकी होती है।",
            "callout": {"title": "Half-life", "md": "**Half-life** (t½) plasma concentration के आधा गिरने का समय है। ज़्यादातर drugs के लिए यह हर concentration पर एक-सा होता है, इसीलिए गिरता हिस्सा log scale पर सीधी line है। इसे *t½ = 0.693 / k* से निकालिए, जहाँ *k* elimination rate constant है।"},
        },
    ],
    "walkthrough": {
        "intro": "एक volunteer ने original brand (reference) और, दूसरे दिन, एक generic (test) लिया। यह program दोनों curves plot करता है और उनके Cmax और AUC की तुलना करता है, वे दो numbers जिन पर bioequivalence study परखी जाती है।",
        "plot": {"alt": "दो concentration-time curves: reference 1.5 घंटे पर 7.2 के peak पर; test धीरे उठकर 2 घंटे पर 6.9 तक; 3 घंटे से दोनों मेल खाते हैं; लाल dashed line 2 पर MEC दिखाती है"},
        "keyTerms": [
            {"meaning": "सबसे ऊँची concentration, और list में उसकी position, जिससे Tmax मिलता है।"},
            {"meaning": "Trapezoidal rule का function, दोनों products के लिए एक ही तरह से।"},
            {"meaning": "एक level पर dashed horizontal line: यहाँ, MEC।"},
            {"meaning": "Test product का Cmax, reference product के Cmax के percentage में।"},
            {"meaning": "Test product का AUC, reference product के AUC के percentage में।"},
            {"meaning": "वह range जिसके अंदर bioequivalence study का result आना चाहिए, सभी volunteers पर परखा गया।"},
        ],
    },
    "errors": {
        "intro": "दोनों errors curve के पीछे की calculations से आती हैं, chart से नहीं।",
        "examples": [
            {"title": "NumPy array पर .index() call करना", "md": "`index()` lists का है। NumPy array अपनी सबसे बड़ी value की position `np.argmax(conc)` से ढूँढता है, जो यहाँ 3 देता है। या data को list में रखिए और `conc.index(max(conc))` use कीजिए।"},
            {"title": "0 का log लेना", "md": "0 h का sample 0 है, और 0 का log नहीं होता। *k* को peak के बाद, गिरते हिस्से के दो samples से निकालिए: `math.log(conc[1])` और `math.log(conc[2])`।"},
        ],
    },
    "mistakes": [
        {"mistake": "Log scale पर 0 h का sample plot करना", "see": "कोई error नहीं, पर पहला point चुपचाप chart से गायब हो जाता है", "fix": "0 से ऊपर के पहले sample से plot कीजिए, `times[1:]` और `conc[1:]`, और यह बताइए।"},
        {"mistake": "एक dataset में ng/mL और µg/mL मिलाना", "see": "Numbers 1000 गुना बड़े या छोटे, और गलत Cmax और AUC", "fix": "Plot से पहले हर value को एक unit में बदलिए (1 µg/mL = 1000 ng/mL), और unit axis label में रखिए।"},
        {"mistake": "AUC को `sum(conc) * 0.5` से निकालना", "see": "गलत AUC: samples बराबर दूरी पर नहीं हैं", "fix": "Trapezoidal rule use कीजिए, हर strip की अपनी width के साथ: `times[i + 1] - times[i]`।"},
        {"mistake": "एक volunteer के T/R ratio को \"bioequivalent\" कहना", "see": "ऐसा दावा जिसे data support नहीं करता", "fix": "Bioequivalence study को कई volunteers और उन सब पर statistical test चाहिए। एक volunteer का ratio उदाहरण है, सबूत नहीं।"},
    ],
    "tasks": [
        {"title": "Peak ढूँढिए", "md": "इस capsule का **Cmax** और **Tmax** निकालिए और units के साथ print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["cmax = max(conc)", "conc.index(cmax) position देता है; उस position पर times[...] Tmax है। print(\"Cmax:\", cmax, \"µg/mL\")"]},
        {"title": "Window के अंदर?", "md": "`plt.axhspan()` से MEC से MTC तक **therapeutic window** shade कीजिए। फिर window के **अंदर** के samples (MEC से MTC, दोनों शामिल) और **MTC से ऊपर** के samples गिनिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.axhspan(MEC, MTC, color=\"green\", alpha=0.15), plt.show() से पहले।", "दो counters 0 पर, फिर for c in conc: if MEC <= c <= MTC तो एक में 1 जोड़िए; elif c > MTC तो दूसरे में।"],
         "solutionNote": "दो samples, 1.5 h और 2 h पर, toxic level से ऊपर हैं। इस window के लिए यह dose बहुत ऊँचा peak बनाता है: छोटा dose ज़्यादा बार, या peak को चपटा करने वाली slow-release form, मरीज़ को window के अंदर रखेगी।"},
        {"title": "Curve के नीचे का क्षेत्रफल", "md": "`plt.fill_between()` से curve के नीचे का क्षेत्र shade कीजिए। फिर loop में **trapezoidal rule** से **AUC** निकालिए, और 1 decimal तक round करके print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["plt.fill_between(times, conc, alpha=0.3), plt.show() से पहले।", "auc = 0, फिर for i in range(len(times) - 1): auc = auc + (times[i + 1] - times[i]) * (conc[i] + conc[i + 1]) / 2"]},
        {"title": "यह कितनी देर चलता है?", "md": "y axis को **log scale** बनाइए। फिर 4 h और 16 h के samples से **half-life** निकालिए, और 1 decimal तक round करके print कीजिए। Output बिल्कुल यह होना चाहिए:",
         "hints": ["Plot के बाद plt.yscale(\"log\"), फिर plt.show()।", "k = (math.log(conc[2]) - math.log(conc[5])) / (times[5] - times[2]); half-life math.log(2) / k है।"],
         "solutionNote": "4 h पर 8.0 से 16 h पर 2.0 तक 12 घंटों में दो बार आधा होना है: 6 घंटे की half-life। आखिरी dose के पाँच half-lives, 30 घंटे, बाद लगभग सारी drug निकल चुकी होती है, जो तब ज़रूरी है जब मरीज़ दूसरी दवा पर जाता है।"},
    ],
    "quiz": [
        {"q": "Concentration–time curve पर **Tmax** क्या है?", "why": "Cmax सबसे ऊँची concentration है; Tmax वह समय जब वह पहुँची।"},
        {"q": "`times = [0, 1, 2, 4]` और `conc = [0.0, 5.1, 6.3, 4.0]`। `times[conc.index(max(conc))]` क्या देता है?", "why": "max(conc) 6.3 है, position 2 पर; times[2] 2 है, इसलिए Tmax 2 h है।"},
        {"q": "Concentration–time curve का **AUC** क्या मापता है?", "why": "AUC समय के साथ concentration जोड़ता है, इसलिए कुल exposure मापता है, µg·h/mL जैसी units में।"},
        {"q": "दो samples: 2 h पर 8.0 µg/mL और 10 h पर 2.0 µg/mL, दोनों गिरते हिस्से पर। Half-life क्या है?", "why": "8 → 4 → 2 आठ घंटों में दो बार आधा होना है, तो हर बार 4 घंटे।"},
        {"q": "Curve के गिरते हिस्से को log scale पर क्यों plot करें?", "why": "ज़्यादातर drugs हर घंटे एक-सा अंश खोती हैं, जो log axis पर सीधी line है। Log axis 0 नहीं दिखा सकती।"},
        {"q": "Bioequivalence study में एक volunteer का sample generic को बुरा दिखाता है। Analyst को क्या करना चाहिए?", "why": "Regulators generics इन्हीं numbers पर approve करते हैं। Data हटाना या बदलना fabrication है; असामान्य results की जाँच होती है और वे report किए जाते हैं।"},
    ],
    "exam": {"note": "Practice के लिए important questions। University के असली questions अलग हो सकते हैं।"},
    "mindmap": {
        "label": "Lesson 5.4 · Concentration–time curves",
        "children": [
            {"label": "Curve", "children": [{"label": "उठना: absorption"}, {"label": "Peak"}, {"label": "गिरना: elimination"}]},
            {"label": "Peak", "children": [{"label": "Cmax = max(conc)"}, {"label": "Tmax = times[index]"}, {"label": "plt.annotate()"}]},
            {"label": "Window", "children": [{"label": "MEC और MTC"}, {"label": "plt.axhspan()"}, {"label": "Dosing interval"}]},
            {"label": "AUC", "children": [{"label": "Trapezoidal rule"}, {"label": "np.trapezoid()"}, {"label": "plt.fill_between()"}]},
            {"label": "Half-life", "children": [{"label": "plt.yscale(\"log\")"}, {"label": "math.log() से k"}, {"label": "t½ = 0.693 / k"}]},
        ],
    },
    "summary": [
        "**Concentration–time curve** dose के बाद समय के सामने plasma concentration plot करता है: absorption में उठता है, peak पर पहुँचता है, फिर elimination में गिरता है।",
        "**Cmax** `max(conc)` है और **Tmax** `times[conc.index(cmax)]`; Cmax सबसे ऊँची मापी गई value है, samples के बीच का अनुमान नहीं।",
        "MEC से MTC तक की **therapeutic window** `plt.axhspan()` से shade होती है; curve MEC से ऊपर जितनी देर रहता है वह dosing interval तय करने में मदद करता है।",
        "**AUC**, कुल exposure, **trapezoidal rule** (या `np.trapezoid()`) से निकलता है और `plt.fill_between()` से shade होता है।",
        "**Log scale** पर गिरता हिस्सा सीधी line है; *k* दो points से `math.log()` से आता है, और **t½ = 0.693 / k**। Bioequivalence AUC और Cmax की तुलना करती है, और उसका data ठीक वैसा ही report होना चाहिए जैसा मापा गया।",
    ],
}

T["kn"] = {
    "hook": {
        "title": "ಒಂದು curve, ಒಂದು dose ನ ಇಡೀ ಕಥೆ",
        "md": "ಒಬ್ಬ volunteer ಬೆಳಿಗ್ಗೆ 8 ಕ್ಕೆ 500 mg tablet ನುಂಗುತ್ತಾರೆ. ಮುಂದಿನ 24 ಗಂಟೆ nurse ನಿಗದಿತ ಸಮಯಗಳಲ್ಲಿ ರಕ್ತದ ಸಣ್ಣ samples ತೆಗೆಯುತ್ತಾರೆ, ಮತ್ತು lab ಪ್ರತಿ sample ನಲ್ಲಿ ಎಷ್ಟು drug ಇದೆ ಎಂದು ಅಳೆಯುತ್ತೆ.\n\nಸಮಯದ ಎದುರು plot ಮಾಡಿದಾಗ ಈ readings ಒಂದು **concentration–time curve** ಆಗುತ್ತವೆ. Tablet absorb ಆಗುವಾಗ ಏರುತ್ತೆ, peak ತಲುಪುತ್ತೆ, ನಂತರ ದೇಹ drug ತೆಗೆಯುವಾಗ ಇಳಿಯುತ್ತೆ. ಈ ಒಂದೇ curve ಇಂದ pharmacist ಓದುತ್ತಾರೆ: drug ಎಷ್ಟು ಎತ್ತರ ಹೋಗುತ್ತೆ (**Cmax**), ಯಾವಾಗ (**Tmax**), ಉಪಯುಕ್ತ range ನಲ್ಲಿ ಎಷ್ಟು ಹೊತ್ತು ಇರುತ್ತೆ, ಒಟ್ಟು exposure (**AUC**), ಮತ್ತು ದೇಹದಿಂದ ಎಷ್ಟು ಬೇಗ ಹೋಗುತ್ತೆ (**half-life**).\n\nಈ numbers ಔಷಧಿಯನ್ನು ಎಷ್ಟು ಸಲ ತೆಗೆದುಕೊಳ್ಳಬೇಕು, ಮತ್ತು ಒಂದು generic original brand ಗೆ ಸಮ ಎಂದು approve ಆಗುತ್ತಾ ಎಂದು ನಿರ್ಧರಿಸುತ್ತವೆ. ಈ lesson ನಲ್ಲಿ ನೀವು Python ಇಂದ curve ಬರೆದು ಪ್ರತಿ number ಅನ್ನು ಅದರಿಂದ ಓದುತ್ತೀರಿ.",
    },
    "learn": [
        "**Concentration–time curve** plot ಮಾಡಿ ಅದರ ಏರಿಕೆ, peak ಮತ್ತು ಇಳಿಕೆ ಓದುವುದು ಹೇಗೆ",
        "**max()** ಮತ್ತು **list.index()** ಇಂದ **Cmax** ಮತ್ತು **Tmax** ಕಂಡುಹಿಡಿದು peak ಗುರುತಿಸುವುದು ಹೇಗೆ",
        "**plt.axhspan()** ಇಂದ **therapeutic window** ತೋರಿಸಿ, drug ಅದರಲ್ಲಿ ಎಷ್ಟು ಹೊತ್ತು ಇರುತ್ತೆ ಎಂದು ಕಂಡುಹಿಡಿಯುವುದು ಹೇಗೆ",
        "**Trapezoidal rule** ಇಂದ **AUC** ಲೆಕ್ಕ ಹಾಕಿ, **plt.fill_between()** ಇಂದ shade ಮಾಡಿ, **log scale** plot ಇಂದ **half-life** ಕಂಡುಹಿಡಿಯುವುದು ಹೇಗೆ",
    ],
    "explanation": [
        {
            "heading": "Concentration–time curve",
            "md": "x axis ಮೇಲೆ ಸಮಯ, y axis ಮೇಲೆ drug ನ **plasma concentration** (ರಕ್ತದ ದ್ರವ ಭಾಗದಲ್ಲಿರುವ ಪ್ರಮಾಣ). Samples ಅನ್ನು line ಇಂದ ಜೋಡಿಸಿ, ಪ್ರತಿಯೊಂದನ್ನು mark ಮಾಡಿ.\n\n" + E.C_CURVE + "\n" + E.O_CURVE + "\n" + E.img("s1", "0 ಇಂದ 1.5 ಗಂಟೆಯಲ್ಲಿ 7.2 ರ peak ಗೆ ಏರಿ, 24 ಗಂಟೆಗೆ 0.2 ಕ್ಕೆ ಇಳಿಯುವ concentration-time curve") + "\n\nCurve ಗೆ ಮೂರು ಭಾಗ:\n\n- **ಏರಿಕೆ**, 0 ಇಂದ 1.5 h: tablet ಕರಗುತ್ತೆ ಮತ್ತು drug, ದೇಹ ತೆಗೆಯುವುದಕ್ಕಿಂತ ವೇಗವಾಗಿ absorb ಆಗುತ್ತೆ.\n- **Peak**, 1.5 h ರಲ್ಲಿ: ಒಂದು ಕ್ಷಣ absorption ಮತ್ತು ತೆಗೆಯುವಿಕೆ ಸಮ.\n- **ಇಳಿಕೆ**, 1.5 h ನಂತರ: absorption ಬಹುತೇಕ ಮುಗಿದಿದೆ, ಮತ್ತು liver ಹಾಗೂ kidneys drug ತೆಗೆಯುತ್ತವೆ.\n\nಶುರುವಿನಲ್ಲಿ samples ಹತ್ತಿರ ಹತ್ತಿರ (ಪ್ರತಿ 30 ನಿಮಿಷ), ನಂತರ ದೂರ ದೂರ (ಪ್ರತಿ 4 ರಿಂದ 12 ಗಂಟೆ). Peak ಹತ್ತಿರ curve ವೇಗವಾಗಿ ಬದಲಾಗುತ್ತೆ, ಹಾಗಾಗಿ ಅಲ್ಲೇ samples ಬೇಕು. ಎರಡು samples ನಡುವಿನ ಪ್ರತಿ line ನೇರ-line ಅಂದಾಜು; ನಿಜವಾದ curve smooth.",
            "callout": {"title": "Volunteers, data points ಅಲ್ಲ", "md": "ಪ್ರತಿ point ಒಬ್ಬ ವ್ಯಕ್ತಿಯ blood sample. ಭಾರತದಲ್ಲಿ ಇಂತಹ studies ಗೆ New Drugs and Clinical Trials Rules, 2019 ರ ಅಡಿ ethics committee ಮತ್ತು drug regulator ಅನುಮತಿ, ಮತ್ತು ಪ್ರತಿ volunteer ನ ಲಿಖಿತ informed consent ಬೇಕು. Volunteer ಅನ್ನು code ಇಂದ ಹೇಳಲಾಗುತ್ತೆ, *V-03*, ಮತ್ತು study ಗೆ ಬೇಕಾದಷ್ಟೇ samples ತೆಗೆಯಲಾಗುತ್ತೆ."},
        },
        {
            "heading": "Cmax ಮತ್ತು Tmax",
            "md": "**Cmax** ಅಳೆದ ಅತಿ ಹೆಚ್ಚು concentration; **Tmax** ಅದು ತಲುಪಿದ ಸಮಯ. `max()` ಅತಿ ಹೆಚ್ಚು value ಹುಡುಕುತ್ತೆ, ಮತ್ತು `list.index()` ಅದರ position ಕೊಡುತ್ತೆ, ಅದು ಹೊಂದುವ ಸಮಯಕ್ಕೆ ಕರೆದೊಯ್ಯುತ್ತೆ.\n\n" + E.C_PEAK + "\n" + E.O_PEAK + "\n" + E.img("s2", "ಅದೇ curve, Cmax 7.2 ಎಂಬ note ಇಂದ 1.5 ಗಂಟೆಯ peak ಗೆ arrow") + "\n\n`conc.index(7.2)` 3, ಮತ್ತು `times[3]` 1.5: ಎರಡು lists position-position ಹೊಂದುತ್ತವೆ. `str(cmax)` number ಅನ್ನು text ಮಾಡುತ್ತೆ, note ಗಾಗಿ `\"Cmax \"` ಜೊತೆ ಜೋಡಿಸಲು.\n\nSafety ಗೆ Cmax ಮುಖ್ಯ, ಏಕೆಂದರೆ side effects ಹೆಚ್ಚಾಗಿ peak ಜೊತೆ ಬರುತ್ತವೆ. Drug ಎಷ್ಟು ಬೇಗ ಕೆಲಸ ಮಾಡುತ್ತೆ ಎಂದು Tmax ಹೇಳುತ್ತೆ: 30 ನಿಮಿಷ Tmax ಇರುವ painkiller 3 ಗಂಟೆ Tmax ಇರುವುದಕ್ಕಿಂತ ಬೇಗ ಕೆಲಸ ಮಾಡುತ್ತೆ.",
            "callout": {"title": "ಅತಿ ಎತ್ತರದ sample, ನಿಜವಾದ peak ಅಲ್ಲ", "md": "Cmax ಅತಿ ಹೆಚ್ಚು **ಅಳೆದ** value. ನಿಜವಾದ peak ಎರಡು samples ನಡುವೆ, 1.3 h ಅಥವಾ 1.8 h ರಲ್ಲಿ ಇರಬಹುದು. ಅದಕ್ಕೇ studies ನಿರೀಕ್ಷಿತ Tmax ಸುತ್ತ ಆಗಾಗ samples ತೆಗೆಯುತ್ತವೆ, ಮತ್ತು Cmax ಅನ್ನು ಅಳೆದಂತೆಯೇ ಹೇಳಲಾಗುತ್ತೆ, ಕಣ್ಣಿನಿಂದ ಬರೆದ smooth line ಇಂದ ಎಂದೂ ಅಲ್ಲ."},
        },
        {
            "heading": "Therapeutic window",
            "md": "Drug ತನ್ನ **minimum effective concentration (MEC)** ಗಿಂತ ಮೇಲೆ ಮಾತ್ರ ಕೆಲಸ ಮಾಡುತ್ತೆ, ಮತ್ತು **minimum toxic concentration (MTC)** ಗಿಂತ ಮೇಲೆ toxic ಆಗಬಹುದು. ಇವುಗಳ ನಡುವಿನ band **therapeutic window**. `plt.axhspan()` (5.3 ಇಂದ) ಅದನ್ನು shade ಮಾಡುತ್ತೆ.\n\n" + E.C_WINDOW + "\n" + E.O_WINDOW + "\n" + E.img("s3", "2 ಇಂದ 10 ರ ಹಸಿರು band ಜೊತೆ curve; curve 0.5 ಇಂದ 8 ಗಂಟೆವರೆಗೆ band ಒಳಗಿದೆ") + "\n\nLoop MEC ಅಥವಾ ಅದಕ್ಕಿಂತ ಮೇಲಿರುವ ಪ್ರತಿ sample ನ ಸಮಯ ಇಟ್ಟುಕೊಳ್ಳುತ್ತೆ. `above[0]` ಮೊದಲನೆಯದು, `above[-1]` ಕೊನೆಯದು. Drug ಸುಮಾರು 0.5 h ಇಂದ 8 h ವರೆಗೆ window ನಲ್ಲಿದೆ, ಮತ್ತು peak, 7.2, toxic level ಗಿಂತ ಕೆಳಗಿದೆ.\n\nDosing interval ಹಿಂದಿನ idea ಇದೇ: ಸುಮಾರು 8 ಗಂಟೆ ನಂತರ ಈ dose ಉಪಯುಕ್ತ level ಗಿಂತ ಕೆಳಗೆ ಇಳಿಯುತ್ತೆ, ಹಾಗಾಗಿ ಇಂತಹ drug ಪ್ರತಿ 8 ಗಂಟೆಗೆ, ದಿನಕ್ಕೆ ಮೂರು ಸಲ, ತೆಗೆದುಕೊಳ್ಳಲಾಗುತ್ತೆ. ಇಲ್ಲಿ MEC ಮತ್ತು MTC illustrative; ಪ್ರತಿ ನಿಜವಾದ drug ಗೆ ತನ್ನದೇ ಇರುತ್ತೆ.",
            "callout": {"title": "ಕಿರಿದಾದ windows ಗೆ monitoring ಬೇಕು", "md": "ಕೆಲವು drugs ಗೆ window ಕಿರಿದು: toxic level effective level ಗಿಂತ ಹೆಚ್ಚು ಮೇಲಿಲ್ಲ. Digoxin, lithium, phenytoin ಮತ್ತು theophylline ಉದಾಹರಣೆಗಳು. Hospitals ರೋಗಿಗಳ ರಕ್ತದಲ್ಲಿ ಇವುಗಳ level ಅಳೆದು dose ಹೊಂದಿಸುತ್ತವೆ, ಇದನ್ನು **therapeutic drug monitoring** ಎನ್ನುತ್ತಾರೆ. Window shade ಮಾಡಿದ ಇಂತಹ chart ಇಂದಲೇ results ಓದಲಾಗುತ್ತೆ."},
        },
        {
            "heading": "AUC: curve ಕೆಳಗಿನ ವಿಸ್ತೀರ್ಣ",
            "md": "**AUC** (area under the curve) ಸಮಯದುದ್ದಕ್ಕೂ ದೇಹಕ್ಕೆ drug ನ ಒಟ್ಟು exposure ಅಳೆಯುತ್ತೆ. ಇದರ unit concentration × time: µg·h/mL.\n\nSamples ಇಂದ ಇದನ್ನು ಲೆಕ್ಕ ಹಾಕುವ ಸಾಮಾನ್ಯ ವಿಧಾನ **trapezoidal rule**. ಪಕ್ಕದ samples ನ ಪ್ರತಿ ಜೋಡಿಯನ್ನು ನೇರ line ಇಂದ ಜೋಡಿಸಿ, ಅದರ ಕೆಳಗಿನ strip ಒಂದು trapezium: ಅದರ ವಿಸ್ತೀರ್ಣ *width × (ಎಡ ಎತ್ತರ + ಬಲ ಎತ್ತರ) / 2*. ಎಲ್ಲ strips ಕೂಡಿಸಿ.\n\n" + E.C_AUC + "\n" + E.O_AUC + "\n" + E.img("s4", "Curve, ಅದರ ಕೆಳಗೆ 0 ಇಂದ 24 ಗಂಟೆವರೆಗಿನ ಪ್ರದೇಶ ನೀಲಿ ಬಣ್ಣದಲ್ಲಿ shade") + "\n\n- `range(len(times) - 1)` 0 ಇಂದ 9 ಕೊಡುತ್ತೆ: ಹನ್ನೊಂದು samples ನಡುವೆ ಹತ್ತು strips.\n- `width` ಎರಡು samples ನಡುವಿನ ಸಮಯ. ಇದು ಬದಲಾಗುತ್ತೆ, ಶುರುವಿನಲ್ಲಿ 0.5 h ಮತ್ತು ಕೊನೆಯಲ್ಲಿ 12 h, ಹಾಗಾಗಿ ಪ್ರತಿ strip ತನ್ನದೇ width ಬಳಸುತ್ತೆ.\n- `plt.fill_between(times, conc, alpha=0.3)` curve ಮತ್ತು 0 ನಡುವಿನ ಪ್ರದೇಶ shade ಮಾಡುತ್ತೆ: ಕಣ್ಣಿಗೆ ಕಾಣುವ AUC.\n- NumPy ಯ `np.trapezoid(conc, times)` ಒಂದೇ line ನಲ್ಲಿ ಅದೇ ಮೊತ್ತ ಮಾಡುತ್ತೆ, ಮತ್ತು ಒಪ್ಪುತ್ತೆ: 61.1.",
            "callout": {"title": "Generics ಈ numbers ಮೇಲೆ approve ಆಗುತ್ತವೆ", "md": "Generic ಅನ್ನು original brand ಗೆ ಸಮ ಎಂದು ಮುಖ್ಯವಾಗಿ **bioequivalence** study ಇಂದ approve ಮಾಡಲಾಗುತ್ತೆ: volunteers ಎರಡೂ products ತೆಗೆದುಕೊಳ್ಳುತ್ತಾರೆ, ಮತ್ತು ಅವರ AUC ಹಾಗೂ Cmax ಹೋಲಿಸಲಾಗುತ್ತೆ. ಈ numbers regulator ಗೆ ಹೋಗುತ್ತವೆ, ಹಾಗಾಗಿ ಅಳೆದದ್ದೇ ಆಗಿರಬೇಕು. ಅಸಹಜ sample ತೆಗೆದುಹಾಕುವುದು, ಅಥವಾ products ಹೊಂದುವಂತೆ value ಬದಲಿಸುವುದು data fabrication: ಇದು ಅಸುರಕ್ಷಿತ ಔಷಧಿಯನ್ನು market ಗೆ ತರಬಹುದು, ಮತ್ತು ಕಂಡುಹಿಡಿದಾಗ regulators studies ಮತ್ತು products ತಿರಸ್ಕರಿಸುತ್ತಾರೆ."},
        },
        {
            "heading": "Log scale ಮೇಲೆ half-life",
            "md": "**Half-life** (t½) concentration ಅರ್ಧಕ್ಕೆ ಇಳಿಯುವ ಸಮಯ. ಸಾಮಾನ್ಯ axis ಮೇಲೆ ಇಳಿಯುವ ಭಾಗ curve. **Log scale** ಮೇಲೆ, ಅಲ್ಲಿ axis ಮೇಲಿನ ಸಮ ದೂರ ಎಂದರೆ ಸಮ ಅನುಪಾತ (1 ಇಂದ 2 ಎಷ್ಟು ದೂರವೋ 2 ಇಂದ 4 ಅಷ್ಟೇ), ಅದು ನೇರ line ಆಗುತ್ತೆ, ಮತ್ತು half-life ಅನ್ನು ಅದರ slope ಇಂದ ಓದಬಹುದು.\n\n" + E.C_HALF + "\n" + E.O_HALF + "\n" + E.img("s5", "ಎರಡು charts: ಎಡಕ್ಕೆ ಸಾಮಾನ್ಯ axis ಮೇಲೆ curve; ಬಲಕ್ಕೆ log axis ಮೇಲೆ, ಅಲ್ಲಿ ಇಳಿಯುವ ಭಾಗ ನೇರ line") + "\n\n- `ax2.set_yscale(\"log\")` y axis ಅನ್ನು logarithmic ಮಾಡುತ್ತೆ. ಒಂದು chart ಜೊತೆ ಇದು `plt.yscale(\"log\")`. `set_yticks()` ಮತ್ತು `set_yticklabels()` ಅದರ ಮೇಲೆ 10 ರ powers ಬದಲು ಸಾದಾ numbers ಇಡುತ್ತವೆ.\n- `times[1:]` ಮತ್ತು `conc[1:]` 0 h sample ಬಿಡುತ್ತವೆ: 0 ಗೆ log ಇಲ್ಲ, ಹಾಗಾಗಿ log axis ಅದನ್ನು ತೋರಿಸಲಾರದು.\n- `math.log()` natural logarithm (ln). Elimination rate constant *k = (ln C₁ − ln C₂) / (t₂ − t₁)*, ನೇರ ಭಾಗದ ಎರಡು samples ಇಂದ.\n- Half-life *ln 2 / k*, ಸುಮಾರು *0.693 / k*: 0.693 / 0.173 = 4.0 h.\n\nData ಮೇಲೆ ಪರೀಕ್ಷಿಸಿ: 4 h ರಲ್ಲಿ 6.0, 8 h ರಲ್ಲಿ 3.0, 12 h ರಲ್ಲಿ 1.5. ಪ್ರತಿ 4 ಗಂಟೆಗೆ ಅರ್ಧ. ಸುಮಾರು ಐದು half-lives, ಇಲ್ಲಿ 20 h, ನಂತರ ಬಹುತೇಕ ಎಲ್ಲ drug ಹೋಗಿರುತ್ತೆ.",
            "callout": {"title": "Half-life", "md": "**Half-life** (t½) plasma concentration ಅರ್ಧಕ್ಕೆ ಇಳಿಯುವ ಸಮಯ. ಹೆಚ್ಚಿನ drugs ಗೆ ಇದು ಯಾವ concentration ನಲ್ಲೂ ಒಂದೇ, ಅದಕ್ಕೇ ಇಳಿಯುವ ಭಾಗ log scale ಮೇಲೆ ನೇರ line. ಇದನ್ನು *t½ = 0.693 / k* ಇಂದ ಲೆಕ್ಕ ಹಾಕಿ, ಇಲ್ಲಿ *k* elimination rate constant."},
        },
    ],
    "walkthrough": {
        "intro": "ಒಬ್ಬ volunteer original brand (reference) ಮತ್ತು, ಬೇರೆ ದಿನ, ಒಂದು generic (test) ತೆಗೆದುಕೊಂಡರು. ಈ program ಎರಡೂ curves plot ಮಾಡಿ ಅವುಗಳ Cmax ಮತ್ತು AUC ಹೋಲಿಸುತ್ತೆ, bioequivalence study ಯನ್ನು ನಿರ್ಣಯಿಸುವ ಎರಡು numbers.",
        "plot": {"alt": "ಎರಡು concentration-time curves: reference 1.5 ಗಂಟೆಯಲ್ಲಿ 7.2 ರ peak; test ನಿಧಾನವಾಗಿ ಏರಿ 2 ಗಂಟೆಯಲ್ಲಿ 6.9; 3 ಗಂಟೆಯಿಂದ ಎರಡೂ ಹೊಂದುತ್ತವೆ; ಕೆಂಪು dashed line 2 ರಲ್ಲಿ MEC ಗುರುತಿಸುತ್ತೆ"},
        "keyTerms": [
            {"meaning": "ಅತಿ ಹೆಚ್ಚು concentration, ಮತ್ತು list ನಲ್ಲಿ ಅದರ position, ಅದರಿಂದ Tmax ಸಿಗುತ್ತೆ."},
            {"meaning": "Trapezoidal rule ನ function, ಎರಡೂ products ಗೆ ಒಂದೇ ರೀತಿ ಬಳಸಲು."},
            {"meaning": "ಒಂದು level ನಲ್ಲಿ dashed horizontal line: ಇಲ್ಲಿ, MEC."},
            {"meaning": "Test product ನ Cmax, reference product ನ Cmax ನ percentage ಆಗಿ."},
            {"meaning": "Test product ನ AUC, reference product ನ AUC ನ percentage ಆಗಿ."},
            {"meaning": "Bioequivalence study ಯ result ಒಳಗೆ ಬರಬೇಕಾದ range, ಎಲ್ಲ volunteers ಮೇಲೆ ನಿರ್ಣಯಿಸಲಾಗುತ್ತೆ."},
        ],
    },
    "errors": {
        "intro": "ಎರಡೂ errors curve ಹಿಂದಿನ ಲೆಕ್ಕಾಚಾರಗಳಿಂದ ಬರುತ್ತವೆ, chart ಇಂದ ಅಲ್ಲ.",
        "examples": [
            {"title": "NumPy array ಮೇಲೆ .index() ಕರೆಯುವುದು", "md": "`index()` lists ಗೆ ಸೇರಿದ್ದು. NumPy array ತನ್ನ ಅತಿ ದೊಡ್ಡ value ನ position ಅನ್ನು `np.argmax(conc)` ಇಂದ ಹುಡುಕುತ್ತೆ, ಇಲ್ಲಿ ಅದು 3 ಕೊಡುತ್ತೆ. ಅಥವಾ data ಅನ್ನು list ನಲ್ಲಿ ಇಟ್ಟು `conc.index(max(conc))` ಬಳಸಿ."},
            {"title": "0 ನ log ತೆಗೆದುಕೊಳ್ಳುವುದು", "md": "0 h sample 0, ಮತ್ತು 0 ಗೆ log ಇಲ್ಲ. *k* ಅನ್ನು peak ನಂತರ, ಇಳಿಯುವ ಭಾಗದ ಎರಡು samples ಇಂದ ಲೆಕ್ಕ ಹಾಕಿ: `math.log(conc[1])` ಮತ್ತು `math.log(conc[2])`."},
        ],
    },
    "mistakes": [
        {"mistake": "Log scale ಮೇಲೆ 0 h sample plot ಮಾಡುವುದು", "see": "Error ಇಲ್ಲ, ಆದರೆ ಮೊದಲ point ಸದ್ದಿಲ್ಲದೆ chart ಇಂದ ಮಾಯವಾಗುತ್ತೆ", "fix": "0 ಗಿಂತ ಮೇಲಿನ ಮೊದಲ sample ಇಂದ plot ಮಾಡಿ, `times[1:]` ಮತ್ತು `conc[1:]`, ಮತ್ತು ಅದನ್ನು ಹೇಳಿ."},
        {"mistake": "ಒಂದು dataset ನಲ್ಲಿ ng/mL ಮತ್ತು µg/mL ಬೆರೆಸುವುದು", "see": "Numbers 1000 ಪಟ್ಟು ದೊಡ್ಡ ಅಥವಾ ಸಣ್ಣ, ಮತ್ತು ತಪ್ಪು Cmax ಹಾಗೂ AUC", "fix": "Plot ಮಾಡುವ ಮೊದಲು ಪ್ರತಿ value ಅನ್ನು ಒಂದೇ unit ಗೆ ಬದಲಿಸಿ (1 µg/mL = 1000 ng/mL), ಮತ್ತು unit ಅನ್ನು axis label ನಲ್ಲಿ ಇಡಿ."},
        {"mistake": "AUC ಅನ್ನು `sum(conc) * 0.5` ಇಂದ ಲೆಕ್ಕ ಹಾಕುವುದು", "see": "ತಪ್ಪು AUC: samples ಸಮ ಅಂತರದಲ್ಲಿಲ್ಲ", "fix": "Trapezoidal rule ಬಳಸಿ, ಪ್ರತಿ strip ನ ತನ್ನದೇ width ಜೊತೆ: `times[i + 1] - times[i]`."},
        {"mistake": "ಒಬ್ಬ volunteer ನ T/R ratio ಅನ್ನು \"bioequivalent\" ಎನ್ನುವುದು", "see": "Data ಬೆಂಬಲಿಸದ claim", "fix": "Bioequivalence study ಗೆ ಹಲವು volunteers ಮತ್ತು ಅವರೆಲ್ಲರ ಮೇಲೆ statistical test ಬೇಕು. ಒಬ್ಬ volunteer ನ ratio ಉದಾಹರಣೆ, ಪುರಾವೆ ಅಲ್ಲ."},
    ],
    "tasks": [
        {"title": "Peak ಹುಡುಕಿ", "md": "ಈ capsule ನ **Cmax** ಮತ್ತು **Tmax** ಕಂಡುಹಿಡಿದು units ಜೊತೆ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["cmax = max(conc)", "conc.index(cmax) position ಕೊಡುತ್ತೆ; ಆ position ನ times[...] Tmax. print(\"Cmax:\", cmax, \"µg/mL\")"]},
        {"title": "Window ಒಳಗಾ?", "md": "`plt.axhspan()` ಇಂದ MEC ಇಂದ MTC ವರೆಗೆ **therapeutic window** shade ಮಾಡಿ. ನಂತರ window **ಒಳಗಿನ** samples (MEC ಇಂದ MTC, ಎರಡೂ ಸೇರಿ) ಮತ್ತು **MTC ಗಿಂತ ಮೇಲಿನ** samples ಎಣಿಸಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.axhspan(MEC, MTC, color=\"green\", alpha=0.15), plt.show() ಗಿಂತ ಮೊದಲು.", "ಎರಡು counters 0 ಕ್ಕೆ, ನಂತರ for c in conc: if MEC <= c <= MTC ಆದರೆ ಒಂದಕ್ಕೆ 1 ಸೇರಿಸಿ; elif c > MTC ಆದರೆ ಇನ್ನೊಂದಕ್ಕೆ."],
         "solutionNote": "ಎರಡು samples, 1.5 h ಮತ್ತು 2 h ನಲ್ಲಿ, toxic level ಗಿಂತ ಮೇಲಿವೆ. ಈ window ಗೆ ಈ dose ತುಂಬಾ ಎತ್ತರದ peak ಮಾಡುತ್ತೆ: ಸಣ್ಣ dose ಹೆಚ್ಚು ಸಲ, ಅಥವಾ peak ಅನ್ನು ಚಪ್ಪಟೆ ಮಾಡುವ slow-release form, ರೋಗಿಯನ್ನು window ಒಳಗೆ ಇಡುತ್ತೆ."},
        {"title": "Curve ಕೆಳಗಿನ ವಿಸ್ತೀರ್ಣ", "md": "`plt.fill_between()` ಇಂದ curve ಕೆಳಗಿನ ಪ್ರದೇಶ shade ಮಾಡಿ. ನಂತರ loop ನಲ್ಲಿ **trapezoidal rule** ಇಂದ **AUC** ಲೆಕ್ಕ ಹಾಕಿ, 1 decimal ಗೆ round ಮಾಡಿ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["plt.fill_between(times, conc, alpha=0.3), plt.show() ಗಿಂತ ಮೊದಲು.", "auc = 0, ನಂತರ for i in range(len(times) - 1): auc = auc + (times[i + 1] - times[i]) * (conc[i] + conc[i + 1]) / 2"]},
        {"title": "ಇದು ಎಷ್ಟು ಹೊತ್ತು ಇರುತ್ತೆ?", "md": "y axis ಅನ್ನು **log scale** ಮಾಡಿ. ನಂತರ 4 h ಮತ್ತು 16 h samples ಇಂದ **half-life** ಲೆಕ್ಕ ಹಾಕಿ, 1 decimal ಗೆ round ಮಾಡಿ print ಮಾಡಿ. Output ನಿಖರವಾಗಿ ಹೀಗಿರಬೇಕು:",
         "hints": ["Plot ನಂತರ plt.yscale(\"log\"), ನಂತರ plt.show().", "k = (math.log(conc[2]) - math.log(conc[5])) / (times[5] - times[2]); half-life math.log(2) / k."],
         "solutionNote": "4 h ರಲ್ಲಿ 8.0 ಇಂದ 16 h ರಲ್ಲಿ 2.0 ಎಂದರೆ 12 ಗಂಟೆಯಲ್ಲಿ ಎರಡು ಸಲ ಅರ್ಧ: 6 ಗಂಟೆ half-life. ಕೊನೆಯ dose ನ ಐದು half-lives, 30 ಗಂಟೆ, ನಂತರ ಬಹುತೇಕ ಎಲ್ಲ drug ಹೋಗಿರುತ್ತೆ, ರೋಗಿ ಬೇರೆ ಔಷಧಿಗೆ ಬದಲಾದಾಗ ಇದು ಮುಖ್ಯ."},
    ],
    "quiz": [
        {"q": "Concentration–time curve ಮೇಲೆ **Tmax** ಎಂದರೇನು?", "why": "Cmax ಅತಿ ಹೆಚ್ಚು concentration; Tmax ಅದು ತಲುಪಿದ ಸಮಯ."},
        {"q": "`times = [0, 1, 2, 4]` ಮತ್ತು `conc = [0.0, 5.1, 6.3, 4.0]`. `times[conc.index(max(conc))]` ಏನು ಕೊಡುತ್ತೆ?", "why": "max(conc) 6.3, position 2 ರಲ್ಲಿ; times[2] 2, ಹಾಗಾಗಿ Tmax 2 h."},
        {"q": "Concentration–time curve ನ **AUC** ಏನನ್ನು ಅಳೆಯುತ್ತೆ?", "why": "AUC ಸಮಯದುದ್ದಕ್ಕೂ concentration ಕೂಡಿಸುತ್ತೆ, ಹಾಗಾಗಿ ಒಟ್ಟು exposure ಅಳೆಯುತ್ತೆ, µg·h/mL ತರಹದ units ನಲ್ಲಿ."},
        {"q": "ಎರಡು samples: 2 h ರಲ್ಲಿ 8.0 µg/mL ಮತ್ತು 10 h ರಲ್ಲಿ 2.0 µg/mL, ಎರಡೂ ಇಳಿಯುವ ಭಾಗದಲ್ಲಿ. Half-life ಎಷ್ಟು?", "why": "8 → 4 → 2 ಎಂಟು ಗಂಟೆಯಲ್ಲಿ ಎರಡು ಸಲ ಅರ್ಧ, ಹಾಗಾಗಿ ಪ್ರತಿ ಸಲ 4 ಗಂಟೆ."},
        {"q": "Curve ನ ಇಳಿಯುವ ಭಾಗವನ್ನು log scale ಮೇಲೆ ಯಾಕೆ plot ಮಾಡಬೇಕು?", "why": "ಹೆಚ್ಚಿನ drugs ಪ್ರತಿ ಗಂಟೆ ಒಂದೇ ಭಾಗ ಕಳೆದುಕೊಳ್ಳುತ್ತವೆ, ಅದು log axis ಮೇಲೆ ನೇರ line. Log axis 0 ತೋರಿಸಲಾರದು."},
        {"q": "Bioequivalence study ಯಲ್ಲಿ ಒಬ್ಬ volunteer ನ sample generic ಅನ್ನು ಕೆಟ್ಟದಾಗಿ ತೋರಿಸುತ್ತೆ. Analyst ಏನು ಮಾಡಬೇಕು?", "why": "Regulators ಈ numbers ಮೇಲೆ generics approve ಮಾಡುತ್ತಾರೆ. Data ತೆಗೆಯುವುದು ಅಥವಾ ಬದಲಿಸುವುದು fabrication; ಅಸಹಜ results ತನಿಖೆ ಮಾಡಿ report ಮಾಡಲಾಗುತ್ತೆ."},
    ],
    "exam": {"note": "Practice ಗಾಗಿ important questions. University ಯ ನಿಜವಾದ questions ಬೇರೆ ಇರಬಹುದು."},
    "mindmap": {
        "label": "Lesson 5.4 · Concentration–time curves",
        "children": [
            {"label": "Curve", "children": [{"label": "ಏರಿಕೆ: absorption"}, {"label": "Peak"}, {"label": "ಇಳಿಕೆ: elimination"}]},
            {"label": "Peak", "children": [{"label": "Cmax = max(conc)"}, {"label": "Tmax = times[index]"}, {"label": "plt.annotate()"}]},
            {"label": "Window", "children": [{"label": "MEC ಮತ್ತು MTC"}, {"label": "plt.axhspan()"}, {"label": "Dosing interval"}]},
            {"label": "AUC", "children": [{"label": "Trapezoidal rule"}, {"label": "np.trapezoid()"}, {"label": "plt.fill_between()"}]},
            {"label": "Half-life", "children": [{"label": "plt.yscale(\"log\")"}, {"label": "math.log() ಇಂದ k"}, {"label": "t½ = 0.693 / k"}]},
        ],
    },
    "summary": [
        "**Concentration–time curve** dose ನಂತರ ಸಮಯದ ಎದುರು plasma concentration plot ಮಾಡುತ್ತೆ: absorption ನಲ್ಲಿ ಏರುತ್ತೆ, peak ತಲುಪುತ್ತೆ, ನಂತರ elimination ನಲ್ಲಿ ಇಳಿಯುತ್ತೆ.",
        "**Cmax** `max(conc)` ಮತ್ತು **Tmax** `times[conc.index(cmax)]`; Cmax ಅತಿ ಹೆಚ್ಚು ಅಳೆದ value, samples ನಡುವಿನ ಅಂದಾಜು ಅಲ್ಲ.",
        "MEC ಇಂದ MTC ವರೆಗಿನ **therapeutic window** `plt.axhspan()` ಇಂದ shade ಆಗುತ್ತೆ; curve MEC ಗಿಂತ ಮೇಲೆ ಇರುವ ಸಮಯ dosing interval ಗೆ ದಾರಿ ತೋರಿಸುತ್ತೆ.",
        "**AUC**, ಒಟ್ಟು exposure, **trapezoidal rule** (ಅಥವಾ `np.trapezoid()`) ಇಂದ ಲೆಕ್ಕವಾಗಿ `plt.fill_between()` ಇಂದ shade ಆಗುತ್ತೆ.",
        "**Log scale** ಮೇಲೆ ಇಳಿಯುವ ಭಾಗ ನೇರ line; *k* ಎರಡು points ಇಂದ `math.log()` ಮೂಲಕ, ಮತ್ತು **t½ = 0.693 / k**. Bioequivalence AUC ಮತ್ತು Cmax ಹೋಲಿಸುತ್ತೆ, ಮತ್ತು ಅದರ data ಅಳೆದಂತೆಯೇ report ಆಗಬೇಕು.",
    ],
}

NARR = {
    "hi": [
        "यह program एक volunteer के blood samples से generic tablet की तुलना original brand से करता है।",
        "घंटों में sampling के समय: शुरू में हर आधे घंटे, फिर दूर-दूर।",
        "Reference product और test product की concentrations, sample-दर-sample।",
        "Curve के नीचे के क्षेत्रफल का function, ताकि दोनों products के लिए एक ही rule use हो।",
        "Trapezoidal rule: हर strip की width गुणा उसकी दो ऊँचाइयों का औसत, सब जोड़कर।",
        "दोनों curves, हर एक अपने marker और label के साथ।",
        "दो microgram per millilitre पर लाल dashed line, minimum effective concentration।",
        "Title, volunteer के code के साथ, और दोनों axes units के साथ।",
        "Legend तीनों lines के नाम बताता है।",
        "Chart। Test product धीरे उठता है और थोड़ा नीचे और देर से, दो घंटे पर, peak करता है। तीन घंटे से दोनों curves लगभग मेल खाते हैं।",
        "Test Cmax, reference Cmax के percentage में: छह point नौ बटा सात point दो।",
        "AUC के लिए भी वही, दोनों products के लिए function से।",
        "Cmax ratio, पंचानवे point आठ percent।",
        "AUC ratio, पंचानवे point नौ percent।",
        "दोनों ratios अस्सी से एक सौ पच्चीस percent के अंदर हैं। यह एक volunteer है: असली study को कई चाहिए, और उन सब पर एक statistical test।",
    ],
    "kn": [
        "ಈ program ಒಬ್ಬ volunteer ನ blood samples ಇಂದ generic tablet ಅನ್ನು original brand ಜೊತೆ ಹೋಲಿಸುತ್ತೆ.",
        "ಗಂಟೆಗಳಲ್ಲಿ sampling ಸಮಯಗಳು: ಶುರುವಿನಲ್ಲಿ ಪ್ರತಿ ಅರ್ಧ ಗಂಟೆ, ನಂತರ ದೂರ ದೂರ.",
        "Reference product ಮತ್ತು test product ನ concentrations, sample ಇಂದ sample.",
        "Curve ಕೆಳಗಿನ ವಿಸ್ತೀರ್ಣದ function, ಎರಡೂ products ಗೆ ಒಂದೇ rule ಬಳಸಲು.",
        "Trapezoidal rule: ಪ್ರತಿ strip ನ width ಗುಣಿಸು ಅದರ ಎರಡು ಎತ್ತರಗಳ ಸರಾಸರಿ, ಎಲ್ಲವನ್ನೂ ಕೂಡಿಸಿ.",
        "ಎರಡೂ curves, ಪ್ರತಿಯೊಂದಕ್ಕೂ ತನ್ನದೇ marker ಮತ್ತು label.",
        "ಎರಡು microgram per millilitre ನಲ್ಲಿ ಕೆಂಪು dashed line, minimum effective concentration.",
        "Title, volunteer ನ code ಜೊತೆ, ಮತ್ತು ಎರಡೂ axes units ಜೊತೆ.",
        "Legend ಮೂರು lines ನ ಹೆಸರು ಹೇಳುತ್ತೆ.",
        "Chart. Test product ನಿಧಾನವಾಗಿ ಏರಿ ಸ್ವಲ್ಪ ಕೆಳಗೆ ಮತ್ತು ತಡವಾಗಿ, ಎರಡು ಗಂಟೆಯಲ್ಲಿ, peak ಆಗುತ್ತೆ. ಮೂರು ಗಂಟೆಯಿಂದ ಎರಡೂ curves ಬಹುತೇಕ ಹೊಂದುತ್ತವೆ.",
        "Test Cmax, reference Cmax ನ percentage ಆಗಿ: ಆರು point ಒಂಬತ್ತು ಭಾಗಿಸು ಏಳು point ಎರಡು.",
        "AUC ಗೂ ಅದೇ, ಎರಡೂ products ಗೆ function ಬಳಸಿ.",
        "Cmax ratio, ತೊಂಬತ್ತೈದು point ಎಂಟು percent.",
        "AUC ratio, ತೊಂಬತ್ತೈದು point ಒಂಬತ್ತು percent.",
        "ಎರಡೂ ratios ಎಂಬತ್ತರಿಂದ ನೂರ ಇಪ್ಪತ್ತೈದು percent ಒಳಗಿವೆ. ಇದು ಒಬ್ಬ volunteer: ನಿಜವಾದ study ಗೆ ಹಲವರು ಬೇಕು, ಮತ್ತು ಅವರೆಲ್ಲರ ಮೇಲೆ ಒಂದು statistical test.",
    ],
}

ANIM = {
    "hi": [
        "एक volunteer tablet निगलता है। शुरू में खून में बिल्कुल drug नहीं होती।",
        "Tablet घुलती है, और drug शरीर के निकालने से तेज़ खून में आती है। Curve उठता है।",
        "एक पल के लिए अंदर आती और बाहर जाती drug बराबर होती है। यही peak है: Cmax, सात point दो, Tmax पर, डेढ़ घंटे।",
        "फिर शरीर जीतता है। Concentration गिरती है, और हर चार घंटे में आधी होती है: चार घंटे पर छह, आठ पर तीन।",
        "Curve के नीचे का पूरा क्षेत्रफल जोड़िए, और आपके पास AUC है: drug का कुल exposure।",
    ],
    "kn": [
        "ಒಬ್ಬ volunteer tablet ನುಂಗುತ್ತಾರೆ. ಮೊದಲು ರಕ್ತದಲ್ಲಿ drug ಇಲ್ಲವೇ ಇಲ್ಲ.",
        "Tablet ಕರಗುತ್ತೆ, ಮತ್ತು drug ದೇಹ ತೆಗೆಯುವುದಕ್ಕಿಂತ ವೇಗವಾಗಿ ರಕ್ತಕ್ಕೆ ಬರುತ್ತೆ. Curve ಏರುತ್ತೆ.",
        "ಒಂದು ಕ್ಷಣ ಒಳಗೆ ಬರುವ ಮತ್ತು ಹೊರಗೆ ಹೋಗುವ drug ಸಮ. ಅದೇ peak: Cmax, ಏಳು point ಎರಡು, Tmax ನಲ್ಲಿ, ಒಂದೂವರೆ ಗಂಟೆ.",
        "ನಂತರ ದೇಹ ಗೆಲ್ಲುತ್ತೆ. Concentration ಇಳಿಯುತ್ತೆ, ಮತ್ತು ಪ್ರತಿ ನಾಲ್ಕು ಗಂಟೆಗೆ ಅರ್ಧವಾಗುತ್ತೆ: ನಾಲ್ಕು ಗಂಟೆಗೆ ಆರು, ಎಂಟಕ್ಕೆ ಮೂರು.",
        "Curve ಕೆಳಗಿನ ಇಡೀ ವಿಸ್ತೀರ್ಣ ಕೂಡಿಸಿ, ಆಗ ನಿಮ್ಮ ಬಳಿ AUC: drug ನ ಒಟ್ಟು exposure.",
    ],
}

if __name__ == "__main__":
    build("5-4", "anim-ctcurve", T, NARR, ANIM)
