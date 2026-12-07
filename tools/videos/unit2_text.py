"""Unit II lesson videos (2.1-2.6): narration and on-screen words per language.

Same episode shape as Unit I (tools/videos/unit1_text.py): the lesson's own animation and walkthrough
narration are reused, and each episode adds a hook (2 lines), three key ideas, two errors, a quiz and a recap.
"""

TITLE = {
    "2-2": {"en": "Nested conditions", "hi": "Nested conditions", "kn": "Nested conditions"},
    "2-3": {"en": "for loops", "hi": "for loops", "kn": "for loops"},
    "2-4": {"en": "while loops, break and continue", "hi": "while loops, break और continue", "kn": "while loops, break ಮತ್ತು continue"},
    "2-5": {"en": "Functions", "hi": "Functions", "kn": "Functions"},
    "2-6": {"en": "Project: Dosage and BMI calculators", "hi": "Project: Dosage और BMI calculators", "kn": "Project: Dosage ಮತ್ತು BMI calculators"},
    "3-1": {"en": "Lists, indexing and slicing", "hi": "Lists, indexing और slicing", "kn": "Lists, indexing ಮತ್ತು slicing"},
}

ICON = {"2-1": "🌡️", "2-2": "🧊", "2-3": "🔁", "2-4": "⏳", "2-5": "🧩", "2-6": "🩺"}

NEXT = {"2-1": "2-2", "2-2": "2-3", "2-3": "2-4", "2-4": "2-5", "2-5": "2-6", "2-6": "3-1"}

# concepts: (explanation index, code, output or None to run it, mode); quiz: (quiz index, option order)
EP = {
    "2-1": {
        "quiz": (2, [1, 0, 2]),
        "concepts": [
            (0, 'temp = 38.6\nif temp >= 38.0:\n    print("Fever")\nprint("Check done")', None, "code"),
            (2, 'stock = 12\nif stock < 20:\n    print("Reorder now")\nelse:\n    print("Stock OK")', None, "code"),
            (3, 'systolic = 134\nif systolic < 120:\n    print("Normal")\nelif systolic < 130:\n    print("Elevated")\nelse:\n    print("High")', None, "code"),
        ],
        "say": {
            "en": {
                "hook": ["A patient's temperature is thirty-eight point six. Is it a fever? You decide in a second, and now Python can too.",
                         "Today: if, if-else and if-elif-else, the way a program makes decisions."],
                "c": ["if runs its block only when the condition is True. Thirty-eight point six is at least thirty-eight, so Python prints Fever. The last line is not indented, so it runs either way.",
                      "if-else chooses between two paths, and exactly one of them runs. The stock is twelve, below twenty, so it prints Reorder now.",
                      "if-elif-else checks from top to bottom and runs only the first True condition. One thirty-four is not below one twenty or one thirty, so we reach else: High."],
                "e": ["Forget the colon at the end of the if line, and Python stops with a SyntaxError: expected a colon.",
                      "And the line under if must be indented by four spaces. Without it, you get an IndentationError."],
            },
            "hi": {
                "hook": ["मरीज़ का temperature अड़तीस point छह है। Fever है या नहीं? आप एक second में तय कर लेते हैं, और अब Python भी कर सकता है।",
                         "आज: if, if-else और if-elif-else, जिनसे program फैसले लेता है।"],
                "c": ["if अपना block तभी चलाता है जब condition True हो। अड़तीस point छह, अड़तीस से कम नहीं है, इसलिए Python Fever print करता है। आखिरी line indented नहीं है, इसलिए वो हर हाल में चलती है।",
                      "if-else दो रास्तों में से एक चुनता है, और ठीक एक ही block चलता है। Stock बारह है, बीस से कम, इसलिए Reorder now print होता है।",
                      "if-elif-else ऊपर से नीचे check करता है और सिर्फ पहली True condition चलाता है। एक सौ चौंतीस, एक सौ बीस या एक सौ तीस से कम नहीं है, इसलिए else तक पहुँचते हैं: High।"],
                "e": ["if line के आखिर में colon भूल गए, तो Python SyntaxError पर रुक जाता है: colon चाहिए।",
                      "और if के नीचे वाली line चार spaces अंदर होनी चाहिए। वरना IndentationError आता है।"],
            },
            "kn": {
                "hook": ["ರೋಗಿಯ temperature ಮೂವತ್ತೆಂಟು point ಆರು. Fever ಇದೆಯಾ? ನೀವು ಒಂದು second ನಲ್ಲಿ ತೀರ್ಮಾನಿಸ್ತೀರಿ, ಈಗ Python ಕೂಡ ಮಾಡಬಹುದು.",
                         "ಇವತ್ತು: if, if-else ಮತ್ತು if-elif-else, program ತೀರ್ಮಾನ ತೆಗೆದುಕೊಳ್ಳುವ ವಿಧಾನ."],
                "c": ["if ತನ್ನ block ಅನ್ನು condition True ಆದಾಗ ಮಾತ್ರ run ಮಾಡುತ್ತೆ. ಮೂವತ್ತೆಂಟು point ಆರು, ಮೂವತ್ತೆಂಟಕ್ಕಿಂತ ಕಡಿಮೆ ಇಲ್ಲ, ಅದಕ್ಕೇ Python Fever print ಮಾಡುತ್ತೆ. ಕೊನೆಯ line indent ಆಗಿಲ್ಲ, ಹಾಗಾಗಿ ಅದು ಯಾವಾಗಲೂ run ಆಗುತ್ತೆ.",
                      "if-else ಎರಡು ದಾರಿಗಳಲ್ಲಿ ಒಂದನ್ನು ಆರಿಸುತ್ತೆ, ಸರಿಯಾಗಿ ಒಂದೇ block run ಆಗುತ್ತೆ. Stock ಹನ್ನೆರಡು, ಇಪ್ಪತ್ತಕ್ಕಿಂತ ಕಡಿಮೆ, ಅದಕ್ಕೇ Reorder now print ಆಗುತ್ತೆ.",
                      "if-elif-else ಮೇಲಿಂದ ಕೆಳಗೆ check ಮಾಡಿ ಮೊದಲ True condition ಅನ್ನು ಮಾತ್ರ run ಮಾಡುತ್ತೆ. ನೂರ ಮೂವತ್ನಾಲ್ಕು, ನೂರ ಇಪ್ಪತ್ತು ಅಥವಾ ನೂರ ಮೂವತ್ತಕ್ಕಿಂತ ಕಡಿಮೆ ಇಲ್ಲ, ಅದಕ್ಕೇ else ಗೆ ಬರ್ತೀವಿ: High."],
                "e": ["if line ನ ಕೊನೆಯಲ್ಲಿ colon ಮರೆತರೆ, Python SyntaxError ಕೊಟ್ಟು ನಿಲ್ಲುತ್ತೆ: colon ಬೇಕು.",
                      "ಮತ್ತು if ಕೆಳಗಿನ line ನಾಲ್ಕು spaces ಒಳಗೆ ಇರಬೇಕು. ಇಲ್ಲದಿದ್ದರೆ IndentationError ಬರುತ್ತೆ."],
            },
        },
    },
    "2-2": {
        "quiz": (1, [0, 3, 1]),
        "concepts": [
            (0, 'needs_fridge = True\ntemp = 12\nif needs_fridge:\n    if temp <= 8:\n        print("Stored correctly")\n    else:\n        print("Too warm")', None, "code"),
            (2, 'age = 70\non_warfarin = True\nif age >= 65 and on_warfarin:\n    print("Check INR first")', None, "code"),
            (4, 'weight = 0\nif weight > 0:\n    print("Dose:", weight * 15, "mg")\nelse:\n    print("Check the weight")', None, "code"),
        ],
        "say": {
            "en": {
                "hook": ["Does this medicine need the fridge? And if it does, is the fridge cold enough? One question leads to the next.",
                         "Today: nested conditions, an if inside another if."],
                "c": ["The inner if is checked only when the outer one is True. The medicine needs the fridge, but twelve degrees is above eight, so it prints Too warm.",
                      "When there is no inner else, two nested ifs can become one if with and. Both must be True: seventy and on warfarin, so check the INR first.",
                      "Check a value before you use it. A weight of zero can't give a dose, so the program asks you to check the weight instead of printing a wrong dose."],
                "e": ["An else must line up exactly with its if. Put it at a different indentation, and Python gives an IndentationError.",
                      "And the line inside the inner if needs eight spaces, four more than the if above it. Otherwise, another IndentationError."],
            },
            "hi": {
                "hook": ["क्या इस दवा को fridge चाहिए? और अगर चाहिए, तो क्या fridge काफ़ी ठंडा है? एक सवाल से अगला सवाल निकलता है।",
                         "आज: nested conditions, यानी एक if के अंदर दूसरा if।"],
                "c": ["अंदर वाला if तभी check होता है जब बाहर वाला True हो। दवा को fridge चाहिए, पर बारह degree, आठ से ज़्यादा है, इसलिए Too warm print होता है।",
                      "जब अंदर else न हो, तो दो nested if को and वाले एक if में लिख सकते हैं। दोनों True होने चाहिए: सत्तर साल और warfarin पर, इसलिए पहले INR check कीजिए।",
                      "Value को use करने से पहले check कीजिए। शून्य weight से dose नहीं बन सकती, इसलिए program गलत dose print करने के बजाय weight check करने को कहता है।"],
                "e": ["else को अपने if के ठीक नीचे, उसी indentation पर होना चाहिए। अलग indentation पर रखा, तो Python IndentationError देता है।",
                      "और अंदर वाले if के नीचे की line को आठ spaces चाहिए, ऊपर वाले if से चार ज़्यादा। वरना फिर IndentationError।"],
            },
            "kn": {
                "hook": ["ಈ ಔಷಧಕ್ಕೆ fridge ಬೇಕಾ? ಬೇಕಾದರೆ, fridge ಸಾಕಷ್ಟು ತಣ್ಣಗಿದೆಯಾ? ಒಂದು ಪ್ರಶ್ನೆಯಿಂದ ಮುಂದಿನ ಪ್ರಶ್ನೆ ಬರುತ್ತೆ.",
                         "ಇವತ್ತು: nested conditions, ಅಂದರೆ ಒಂದು if ಒಳಗೆ ಇನ್ನೊಂದು if."],
                "c": ["ಒಳಗಿನ if, ಹೊರಗಿನದು True ಆದಾಗ ಮಾತ್ರ check ಆಗುತ್ತೆ. ಔಷಧಕ್ಕೆ fridge ಬೇಕು, ಆದರೆ ಹನ್ನೆರಡು degree, ಎಂಟಕ್ಕಿಂತ ಹೆಚ್ಚು, ಅದಕ್ಕೇ Too warm print ಆಗುತ್ತೆ.",
                      "ಒಳಗೆ else ಇಲ್ಲದಿದ್ದರೆ, ಎರಡು nested if ಅನ್ನು and ಇರುವ ಒಂದು if ಆಗಿ ಬರೆಯಬಹುದು. ಎರಡೂ True ಆಗಿರಬೇಕು: ಎಪ್ಪತ್ತು ವರ್ಷ ಮತ್ತು warfarin ಮೇಲೆ, ಅದಕ್ಕೇ ಮೊದಲು INR check ಮಾಡಿ.",
                      "Value ಬಳಸುವ ಮೊದಲು check ಮಾಡಿ. ಸೊನ್ನೆ weight ಇಂದ dose ಬರಲ್ಲ, ಅದಕ್ಕೇ program ತಪ್ಪು dose print ಮಾಡುವ ಬದಲು weight check ಮಾಡಿ ಅನ್ನುತ್ತೆ."],
                "e": ["else ತನ್ನ if ಜೊತೆ ಸರಿಯಾಗಿ ಒಂದೇ indentation ನಲ್ಲಿರಬೇಕು. ಬೇರೆ indentation ನಲ್ಲಿಟ್ಟರೆ Python IndentationError ಕೊಡುತ್ತೆ.",
                      "ಮತ್ತು ಒಳಗಿನ if ಕೆಳಗಿನ line ಗೆ ಎಂಟು spaces ಬೇಕು, ಮೇಲಿನ if ಗಿಂತ ನಾಲ್ಕು ಹೆಚ್ಚು. ಇಲ್ಲದಿದ್ದರೆ ಮತ್ತೆ IndentationError."],
            },
        },
    },
    "2-3": {
        "quiz": (0, [0, 1, 2]),
        "concepts": [
            (1, 'for day in range(1, 4):\n    print("Day", day)', None, "code"),
            (3, 'total = 0\nfor dose in [500, 500, 650]:\n    total += dose\nprint("Total:", total, "mg")', None, "code"),
            (4, 'temps = [37.2, 38.4, 39.1]\nfor t in temps:\n    if t >= 38.0:\n        print(t, "fever")', None, "code"),
        ],
        "say": {
            "en": {
                "hook": ["A patient takes one tablet a day for thirty days. Would you write the same line thirty times?",
                         "Today: the for loop, which repeats a block once for each value."],
                "c": ["range one to four gives one, two and three. The stop number is never included, so the loop runs three times.",
                      "To add up, start the total at zero before the loop, and add each dose inside it. The print is not indented, so it runs once at the end: sixteen fifty milligrams.",
                      "An if inside the loop picks out the values that matter. Only thirty-eight point four and thirty-nine point one are fevers."],
                "e": ["The for line needs a colon at the end, just like if. Without it, Python stops with a SyntaxError.",
                      "And range needs a number, not text. The text five gives a TypeError; convert it with int first."],
            },
            "hi": {
                "hook": ["मरीज़ तीस दिन तक रोज़ एक tablet लेता है। क्या आप एक ही line तीस बार लिखेंगे?",
                         "आज: for loop, जो हर value के लिए block एक बार चलाता है।"],
                "c": ["range एक से चार, देता है एक, दो और तीन। Stop वाला number कभी शामिल नहीं होता, इसलिए loop तीन बार चलता है।",
                      "जोड़ने के लिए total को loop से पहले शून्य रखिए, और loop के अंदर हर dose जोड़िए। print indented नहीं है, इसलिए आखिर में एक बार चलता है: सोलह सौ पचास milligram।",
                      "Loop के अंदर if, ज़रूरी values को चुनता है। सिर्फ अड़तीस point चार और उनतालीस point एक fever हैं।"],
                "e": ["for line के आखिर में भी colon चाहिए, if की तरह। वरना Python SyntaxError पर रुक जाता है।",
                      "और range को number चाहिए, text नहीं। Text पाँच से TypeError आता है; पहले int से बदलिए।"],
            },
            "kn": {
                "hook": ["ರೋಗಿ ಮೂವತ್ತು ದಿನ ದಿನಕ್ಕೊಂದು tablet ತಗೋತಾರೆ. ಒಂದೇ line ಅನ್ನು ಮೂವತ್ತು ಸಲ ಬರೀತೀರಾ?",
                         "ಇವತ್ತು: for loop, ಪ್ರತಿ value ಗೆ block ಅನ್ನು ಒಮ್ಮೆ run ಮಾಡುತ್ತೆ."],
                "c": ["range ಒಂದರಿಂದ ನಾಲ್ಕು, ಕೊಡೋದು ಒಂದು, ಎರಡು ಮತ್ತು ಮೂರು. Stop number ಯಾವತ್ತೂ ಸೇರಲ್ಲ, ಅದಕ್ಕೇ loop ಮೂರು ಸಲ run ಆಗುತ್ತೆ.",
                      "ಕೂಡಿಸಲು total ಅನ್ನು loop ಗಿಂತ ಮೊದಲು ಸೊನ್ನೆ ಮಾಡಿ, loop ಒಳಗೆ ಪ್ರತಿ dose ಸೇರಿಸಿ. print indent ಆಗಿಲ್ಲ, ಹಾಗಾಗಿ ಕೊನೆಗೆ ಒಮ್ಮೆ run ಆಗುತ್ತೆ: ಒಂದು ಸಾವಿರದ ಆರುನೂರ ಐವತ್ತು milligram.",
                      "Loop ಒಳಗಿನ if ಬೇಕಾದ values ಅನ್ನು ಆರಿಸುತ್ತೆ. ಮೂವತ್ತೆಂಟು point ನಾಲ್ಕು ಮತ್ತು ಮೂವತ್ತೊಂಬತ್ತು point ಒಂದು ಮಾತ್ರ fever."],
                "e": ["for line ನ ಕೊನೆಗೂ colon ಬೇಕು, if ತರಾನೇ. ಇಲ್ಲದಿದ್ದರೆ Python SyntaxError ಕೊಟ್ಟು ನಿಲ್ಲುತ್ತೆ.",
                      "ಮತ್ತು range ಗೆ number ಬೇಕು, text ಅಲ್ಲ. Text ಐದು TypeError ಕೊಡುತ್ತೆ; ಮೊದಲು int ಇಂದ ಬದಲಿಸಿ."],
            },
        },
    },
    "2-4": {
        "quiz": (2, [1, 0, 2]),
        "concepts": [
            (0, 'amount = 100\nhours = 0\nwhile amount > 25:\n    amount = amount / 2\n    hours += 4\nprint(hours, "hours")', None, "code"),
            (3, 'for year in [2027, 2024, 2028]:\n    if year < 2025:\n        print("Expired batch found")\n        break\n    print(year, "OK")', None, "code"),
            (4, 'for t in [37.2, 0, 38.5]:\n    if t == 0:\n        continue\n    print(t)', None, "code"),
        ],
        "say": {
            "en": {
                "hook": ["A drug halves every four hours. How long until only a quarter is left? You don't know how many rounds it takes, and that's the point.",
                         "Today: the while loop, and how break and continue control a loop."],
                "c": ["while repeats as long as its condition is True. A hundred halves to fifty, then twenty-five, and twenty-five is not more than twenty-five, so the loop stops: eight hours.",
                      "break leaves the loop at once. The second batch has expired, so the loop stops there, and twenty twenty-eight is never checked.",
                      "continue skips the rest of one round and moves to the next. The zero reading is skipped, and the other two are printed."],
                "e": ["A while loop often uses a counter. Use it before giving it a value, and Python stops with a NameError.",
                      "And break only works inside a loop. Put it in a plain if, and you get a SyntaxError: break outside loop."],
            },
            "hi": {
                "hook": ["एक दवा हर चार घंटे में आधी हो जाती है। सिर्फ चौथाई बचने में कितना समय लगेगा? कितने rounds लगेंगे, ये पहले से पता नहीं, और यही बात है।",
                         "आज: while loop, और break और continue से loop को control करना।"],
                "c": ["while तब तक दोहराता है जब तक condition True है। सौ आधा होकर पचास, फिर पच्चीस, और पच्चीस, पच्चीस से ज़्यादा नहीं, इसलिए loop रुकता है: आठ घंटे।",
                      "break loop से तुरंत बाहर निकलता है। दूसरा batch expire हो चुका है, इसलिए loop वहीं रुकता है, और दो हज़ार अट्ठाईस check ही नहीं होता।",
                      "continue एक round का बाकी हिस्सा छोड़कर अगले round पर जाता है। शून्य वाली reading छूट जाती है, और बाकी दो print होती हैं।"],
                "e": ["while loop में अक्सर counter होता है। उसे value दिए बिना use किया, तो Python NameError पर रुक जाता है।",
                      "और break सिर्फ loop के अंदर काम करता है। सादे if में रखा, तो SyntaxError आता है: break outside loop।"],
            },
            "kn": {
                "hook": ["ಒಂದು ಔಷಧ ಪ್ರತಿ ನಾಲ್ಕು ಗಂಟೆಗೆ ಅರ್ಧ ಆಗುತ್ತೆ. ಕಾಲು ಭಾಗ ಮಾತ್ರ ಉಳಿಯಲು ಎಷ್ಟು ಸಮಯ? ಎಷ್ಟು rounds ಬೇಕು ಅಂತ ಮೊದಲೇ ಗೊತ್ತಿಲ್ಲ, ಅದೇ ವಿಷಯ.",
                         "ಇವತ್ತು: while loop, ಮತ್ತು break, continue ಇಂದ loop ಅನ್ನು control ಮಾಡುವುದು."],
                "c": ["while, condition True ಇರುವವರೆಗೆ ಪುನರಾವರ್ತಿಸುತ್ತೆ. ನೂರು ಅರ್ಧ ಆಗಿ ಐವತ್ತು, ಆಮೇಲೆ ಇಪ್ಪತ್ತೈದು, ಇಪ್ಪತ್ತೈದು ಇಪ್ಪತ್ತೈದಕ್ಕಿಂತ ಹೆಚ್ಚಲ್ಲ, ಅದಕ್ಕೇ loop ನಿಲ್ಲುತ್ತೆ: ಎಂಟು ಗಂಟೆ.",
                      "break ತಕ್ಷಣ loop ಇಂದ ಹೊರಗೆ ಬರುತ್ತೆ. ಎರಡನೇ batch expire ಆಗಿದೆ, ಅದಕ್ಕೇ loop ಅಲ್ಲೇ ನಿಲ್ಲುತ್ತೆ, ಎರಡು ಸಾವಿರದ ಇಪ್ಪತ್ತೆಂಟು check ಆಗೋದೇ ಇಲ್ಲ.",
                      "continue ಒಂದು round ನ ಉಳಿದ ಭಾಗ ಬಿಟ್ಟು ಮುಂದಿನ round ಗೆ ಹೋಗುತ್ತೆ. ಸೊನ್ನೆ reading ಬಿಟ್ಟುಹೋಗುತ್ತೆ, ಉಳಿದ ಎರಡು print ಆಗುತ್ತವೆ."],
                "e": ["while loop ನಲ್ಲಿ ಸಾಮಾನ್ಯವಾಗಿ counter ಇರುತ್ತೆ. ಅದಕ್ಕೆ value ಕೊಡದೆ ಬಳಸಿದರೆ, Python NameError ಕೊಟ್ಟು ನಿಲ್ಲುತ್ತೆ.",
                      "ಮತ್ತು break loop ಒಳಗೆ ಮಾತ್ರ ಕೆಲಸ ಮಾಡುತ್ತೆ. ಸಾಮಾನ್ಯ if ನಲ್ಲಿಟ್ಟರೆ SyntaxError ಬರುತ್ತೆ: break outside loop."],
            },
        },
    },
    "2-5": {
        "quiz": (2, [0, 3, 2]),
        "concepts": [
            (0, 'def label():\n    print("Store below 25 °C")\n\nlabel()\nlabel()', None, "code"),
            (2, 'def mg_to_g(mg):\n    return mg / 1000\n\ngrams = mg_to_g(2500)\nprint(grams)', None, "code"),
            (3, 'def child_dose(weight, mg_per_kg=15):\n    return weight * mg_per_kg\n\nprint(child_dose(20))\nprint(child_dose(20, 10))', None, "code"),
        ],
        "say": {
            "en": {
                "hook": ["Converting milligrams to grams, ten times in one program. Write it once, give it a name, and use it everywhere.",
                         "Today: functions, with def, parameters and return."],
                "c": ["def creates a function, and its block runs only when you call it, with brackets. We call label twice, so the line is printed twice.",
                      "return sends a result back to the caller. mg to g of twenty-five hundred returns two point five, which we store in grams and print.",
                      "A parameter can have a default value. Leave it out, and fifteen milligrams per kilo is used: three hundred. Pass ten, and you get two hundred."],
                "e": ["Python reads from top to bottom, so call a function only after its def. Call it first, and you get a NameError.",
                      "And give every parameter that has no default. Leave one out, and Python gives a TypeError: missing a required argument."],
            },
            "hi": {
                "hook": ["एक ही program में दस बार milligram को gram में बदलना। एक बार लिखिए, नाम दीजिए, और हर जगह use कीजिए।",
                         "आज: functions, def, parameters और return के साथ।"],
                "c": ["def function बनाता है, और उसका block तभी चलता है जब आप उसे brackets के साथ call करें। हम label को दो बार call करते हैं, इसलिए line दो बार print होती है।",
                      "return result को call करने वाले तक वापस भेजता है। पच्चीस सौ का mg to g, दो point पाँच लौटाता है, जिसे हम grams में रखकर print करते हैं।",
                      "Parameter की default value हो सकती है। उसे छोड़ दिया, तो पंद्रह milligram per kilo लगता है: तीन सौ। दस दिया, तो दो सौ।"],
                "e": ["Python ऊपर से नीचे पढ़ता है, इसलिए function को उसके def के बाद ही call कीजिए। पहले call किया, तो NameError।",
                      "और बिना default वाले हर parameter की value दीजिए। एक छोड़ा, तो Python TypeError देता है: ज़रूरी argument missing है।"],
            },
            "kn": {
                "hook": ["ಒಂದೇ program ನಲ್ಲಿ ಹತ್ತು ಸಲ milligram ಅನ್ನು gram ಗೆ ಬದಲಿಸೋದು. ಒಮ್ಮೆ ಬರೆಯಿರಿ, ಹೆಸರು ಕೊಡಿ, ಎಲ್ಲೆಡೆ ಬಳಸಿ.",
                         "ಇವತ್ತು: functions, def, parameters ಮತ್ತು return ಜೊತೆ."],
                "c": ["def function ಮಾಡುತ್ತೆ, ಅದರ block ನೀವು brackets ಜೊತೆ call ಮಾಡಿದಾಗ ಮಾತ್ರ run ಆಗುತ್ತೆ. label ಅನ್ನು ಎರಡು ಸಲ call ಮಾಡ್ತೀವಿ, ಅದಕ್ಕೇ line ಎರಡು ಸಲ print ಆಗುತ್ತೆ.",
                      "return ಫಲಿತಾಂಶವನ್ನು call ಮಾಡಿದವರಿಗೆ ವಾಪಸ್ ಕಳಿಸುತ್ತೆ. ಎರಡು ಸಾವಿರದ ಐನೂರರ mg to g, ಎರಡು point ಐದು ಕೊಡುತ್ತೆ, ಅದನ್ನು grams ನಲ್ಲಿಟ್ಟು print ಮಾಡ್ತೀವಿ.",
                      "Parameter ಗೆ default value ಇರಬಹುದು. ಅದನ್ನು ಬಿಟ್ಟರೆ, ಕಿಲೋಗೆ ಹದಿನೈದು milligram ಬಳಕೆಯಾಗುತ್ತೆ: ಮುನ್ನೂರು. ಹತ್ತು ಕೊಟ್ಟರೆ ಇನ್ನೂರು."],
                "e": ["Python ಮೇಲಿಂದ ಕೆಳಗೆ ಓದುತ್ತೆ, ಹಾಗಾಗಿ function ಅನ್ನು ಅದರ def ನಂತರವೇ call ಮಾಡಿ. ಮೊದಲೇ call ಮಾಡಿದರೆ NameError.",
                      "ಮತ್ತು default ಇಲ್ಲದ ಪ್ರತಿ parameter ಗೆ value ಕೊಡಿ. ಒಂದನ್ನು ಬಿಟ್ಟರೆ Python TypeError ಕೊಡುತ್ತೆ: ಬೇಕಾದ argument ಇಲ್ಲ."],
            },
        },
    },
    "2-6": {
        "quiz": (1, [0, 1, 3]),
        "concepts": [
            (1, 'def bmi(weight_kg, height_m):\n    return weight_kg / height_m ** 2\n\nprint(round(bmi(72, 1.80), 1))', None, "code"),
            (2, 'def youngs_rule(age, adult_dose):\n    return age / (age + 12) * adult_dose\n\nprint(round(youngs_rule(6, 500)))', None, "code"),
            (3, 'def bmi(weight_kg, height_m):\n    if height_m <= 0:\n        return None\n    return weight_kg / height_m ** 2\n\nprint(bmi(68, 0))', None, "code"),
        ],
        "say": {
            "en": {
                "hook": ["Every pharmacy counter does these sums: a patient's BMI, and a safe dose for a child.",
                         "Today we build both calculators, one small function at a time."],
                "c": ["BMI is weight divided by height squared. Seventy-two kilos at one point eight metres gives twenty-two point two.",
                      "Young's rule: age, divided by age plus twelve, times the adult dose. A six-year-old's share of five hundred milligrams is one sixty-seven.",
                      "Put safety checks inside the function. A height of zero is impossible, so the function returns None early instead of crashing or giving a wrong answer."],
                "e": ["Without that check, a height of zero means dividing by zero, and Python stops with a ZeroDivisionError.",
                      "And input gives text. Pass the text sixty-eight to the formula, and you get a TypeError; convert it with float first."],
            },
            "hi": {
                "hook": ["हर pharmacy counter पर ये हिसाब होते हैं: मरीज़ का BMI, और बच्चे के लिए सुरक्षित dose।",
                         "आज हम दोनों calculators बनाएँगे, एक-एक छोटे function से।"],
                "c": ["BMI यानी weight को height के square से भाग। बहत्तर kilo और एक point आठ meter से बाईस point दो आता है।",
                      "Young's rule: age, भाग age जमा बारह, गुणा adult dose। छह साल के बच्चे के लिए पाँच सौ milligram का हिस्सा है एक सौ सड़सठ।",
                      "Safety checks function के अंदर रखिए। शून्य height असंभव है, इसलिए function crash होने या गलत answer देने के बजाय पहले ही None लौटा देता है।"],
                "e": ["उस check के बिना, शून्य height यानी शून्य से भाग, और Python ZeroDivisionError पर रुक जाता है।",
                      "और input text देता है। Text अड़सठ formula में दिया, तो TypeError आता है; पहले float से बदलिए।"],
            },
            "kn": {
                "hook": ["ಪ್ರತಿ pharmacy counter ನಲ್ಲಿ ಈ ಲೆಕ್ಕಗಳು ನಡೆಯುತ್ತವೆ: ರೋಗಿಯ BMI, ಮತ್ತು ಮಗುವಿಗೆ ಸುರಕ್ಷಿತ dose.",
                         "ಇವತ್ತು ಎರಡೂ calculators ಮಾಡೋಣ, ಒಂದೊಂದು ಚಿಕ್ಕ function ಇಂದ."],
                "c": ["BMI ಅಂದರೆ weight ಅನ್ನು height ನ square ಇಂದ ಭಾಗಿಸುವುದು. ಎಪ್ಪತ್ತೆರಡು kilo, ಒಂದು point ಎಂಟು meter ಅಂದರೆ ಇಪ್ಪತ್ತೆರಡು point ಎರಡು.",
                      "Young's rule: age, ಭಾಗಿಸು age ಕೂಡಿಸು ಹನ್ನೆರಡು, ಗುಣಿಸು adult dose. ಆರು ವರ್ಷದ ಮಗುವಿಗೆ ಐನೂರು milligram ನ ಪಾಲು ನೂರ ಅರವತ್ತೇಳು.",
                      "Safety checks ಅನ್ನು function ಒಳಗೆ ಇಡಿ. ಸೊನ್ನೆ height ಅಸಾಧ್ಯ, ಅದಕ್ಕೇ function crash ಆಗುವ ಅಥವಾ ತಪ್ಪು ಉತ್ತರ ಕೊಡುವ ಬದಲು ಮೊದಲೇ None ಕೊಡುತ್ತೆ."],
                "e": ["ಆ check ಇಲ್ಲದಿದ್ದರೆ, ಸೊನ್ನೆ height ಅಂದರೆ ಸೊನ್ನೆಯಿಂದ ಭಾಗ, Python ZeroDivisionError ಕೊಟ್ಟು ನಿಲ್ಲುತ್ತೆ.",
                      "ಮತ್ತು input text ಕೊಡುತ್ತೆ. Text ಅರವತ್ತೆಂಟನ್ನು formula ಗೆ ಕೊಟ್ಟರೆ TypeError ಬರುತ್ತೆ; ಮೊದಲು float ಇಂದ ಬದಲಿಸಿ."],
            },
        },
    },
}


# Lines taken from the lesson text that hold code or maths, said in words instead (the subtitle follows the voice;
# the recap card on screen keeps the written form)
SPEAK = {
    "2-3": {
        "en": {"q1": "Which numbers does range, one to four, give?",
               "r2": "range can take a stop; a start and a stop; or a start, a stop and a step. It makes a run of whole numbers, and the stop is never included.",
               "r4": "To add up, set total to zero before the loop, and add each value to it inside the loop."},
        "hi": {"q1": "range एक से चार, कौन-से numbers देता है?",
               "r2": "range को stop; या start और stop; या start, stop और step दे सकते हैं। ये पूरे numbers की लड़ी बनाता है, और stop कभी शामिल नहीं होता।",
               "r4": "जोड़ने के लिए loop से पहले total को शून्य रखिए, और loop के अंदर हर value उसमें जोड़िए।"},
        "kn": {"q1": "range ಒಂದರಿಂದ ನಾಲ್ಕು, ಯಾವ numbers ಕೊಡುತ್ತೆ?",
               "r2": "range ಗೆ stop; ಅಥವಾ start ಮತ್ತು stop; ಅಥವಾ start, stop ಮತ್ತು step ಕೊಡಬಹುದು. ಅದು ಪೂರ್ಣ numbers ನ ಸರಣಿ ಮಾಡುತ್ತೆ, stop ಯಾವತ್ತೂ ಸೇರಲ್ಲ.",
               "r4": "ಕೂಡಿಸಲು loop ಗೆ ಮುಂಚೆ total ಅನ್ನು ಸೊನ್ನೆ ಮಾಡಿ, loop ಒಳಗೆ ಪ್ರತಿ value ಅನ್ನು ಅದಕ್ಕೆ ಸೇರಿಸಿ."},
    },
    "2-5": {
        "en": {"r1": "A function is a named block of code. def defines it, and it runs only when you call it with brackets."},
        "hi": {"r1": "Function code का नाम वाला block है। def उसे define करता है, और वह तभी चलता है जब आप उसे brackets के साथ call करें।"},
        "kn": {"r1": "Function ಹೆಸರಿರುವ code block. def ಅದನ್ನು define ಮಾಡುತ್ತೆ, brackets ಜೊತೆ call ಮಾಡಿದಾಗ ಮಾತ್ರ run ಆಗುತ್ತೆ."},
    },
    "2-6": {
        "en": {"q2": "The answer is B. Young's rule uses the child's age: age, divided by age plus twelve, times the adult dose.",
               "r2": "BMI is weight in kilos divided by height in metres squared, and an if-elif-else function gives its category.",
               "r3": "Young's rule and Clark's rule each become a one-line function, and round tidies the result."},
        "hi": {"q2": "सही जवाब है B। Young's rule बच्चे की उम्र use करता है: age, भाग age जमा बारह, गुणा adult dose।",
               "r2": "BMI यानी kilo में weight, भाग meter में height का square; और एक if-elif-else function उसकी category बताता है।",
               "r3": "Young's rule और Clark's rule एक-एक line के functions बनते हैं, और round नतीजे को साफ़ करता है।"},
        "kn": {"q2": "ಸರಿಯಾದ ಉತ್ತರ B. Young's rule ಮಗುವಿನ ವಯಸ್ಸು ಬಳಸುತ್ತೆ: age, ಭಾಗಿಸು age ಕೂಡಿಸು ಹನ್ನೆರಡು, ಗುಣಿಸು adult dose.",
               "r2": "BMI ಅಂದರೆ kilo ನಲ್ಲಿ weight, ಭಾಗಿಸು meter ನಲ್ಲಿ height ನ square; ಒಂದು if-elif-else function ಅದರ category ಕೊಡುತ್ತೆ.",
               "r3": "Young's rule ಮತ್ತು Clark's rule ಒಂದೊಂದು line ನ functions ಆಗುತ್ತವೆ, round ಫಲಿತಾಂಶವನ್ನು ಅಚ್ಚುಕಟ್ಟು ಮಾಡುತ್ತೆ."},
    },
}
