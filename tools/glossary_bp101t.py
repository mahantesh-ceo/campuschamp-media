"""'Words to know' for BP101T lessons, in English, Hindi and Kannada.

Each entry: (term, {lang: meaning}). Terms stay in English everywhere (students write the
exam in English); only the meaning is translated. Run this file to write the glossary into
content/bp101t/<lesson>/{en,hi,kn}.json, then run tools/check_terms.py.
"""
import json
import os

ROOT = os.path.join(os.path.dirname(__file__), "..")

G = {
    "1-1": [
        ("Program", {
            "en": "A set of instructions the computer follows in order, like a prescription written for a computer.",
            "hi": "निर्देशों का एक set जिसे computer क्रम से follow करता है, जैसे computer के लिए लिखा गया prescription।",
            "kn": "Computer ಕ್ರಮವಾಗಿ ಪಾಲಿಸುವ ಸೂಚನೆಗಳ set, computer ಗಾಗಿ ಬರೆದ prescription ತರಹ."}),
        ("Code", {
            "en": "The instructions we type in a programming language. \"Writing code\" means writing these instructions.",
            "hi": "Programming language में type किए गए निर्देश। \"Code लिखना\" मतलब ये निर्देश लिखना।",
            "kn": "Programming language ನಲ್ಲಿ type ಮಾಡುವ ಸೂಚನೆಗಳು. \"Code ಬರೆಯೋದು\" ಅಂದ್ರೆ ಈ ಸೂಚನೆಗಳನ್ನು ಬರೆಯೋದು."}),
        ("Programming language", {
            "en": "A language that both humans and computers understand, used to write programs. Python is one.",
            "hi": "एक भाषा जिसे इंसान और computer दोनों समझते हैं, programs लिखने के लिए। Python उनमें से एक है।",
            "kn": "ಮನುಷ್ಯರು ಮತ್ತು computer ಇಬ್ಬರಿಗೂ ಅರ್ಥ ಆಗುವ, programs ಬರೆಯಲು ಬಳಸುವ ಭಾಷೆ. Python ಅದರಲ್ಲಿ ಒಂದು."}),
        ("Run", {
            "en": "To make the computer carry out your program. Also called \"execute\".",
            "hi": "Computer से आपका program पूरा करवाना। इसे \"execute\" करना भी कहते हैं।",
            "kn": "ನಿಮ್ಮ program ಅನ್ನು computer ಇಂದ ಮಾಡಿಸೋದು. ಇದನ್ನು \"execute\" ಮಾಡೋದು ಅಂತಲೂ ಕರೆಯುತ್ತಾರೆ."}),
        ("Interpreter", {
            "en": "The part of Python that reads your code and carries it out, one line at a time, like a pharmacist reading a prescription.",
            "hi": "Python का वह हिस्सा जो आपका code पढ़कर उसे एक-एक line करके पूरा करता है, जैसे pharmacist prescription पढ़ता है।",
            "kn": "ನಿಮ್ಮ code ಓದಿ, ಒಂದೊಂದೇ line ಆಗಿ ಮಾಡಿ ಮುಗಿಸುವ Python ನ ಭಾಗ, pharmacist prescription ಓದುವ ತರಹ."}),
        ("Library", {
            "en": "Ready-made code you can add to Python for extra abilities, such as drawing graphs. You'll learn more in Lesson 1.7.",
            "hi": "Ready-made code जिसे Python में जोड़कर नई क्षमताएँ मिलती हैं, जैसे graphs बनाना। ज़्यादा Lesson 1.7 में।",
            "kn": "Python ಗೆ ಸೇರಿಸಿದರೆ ಹೊಸ ಸಾಮರ್ಥ್ಯ ಕೊಡುವ ready-made code, ಉದಾ: graphs ಬರೆಯೋದು. ಹೆಚ್ಚಿನದು Lesson 1.7 ನಲ್ಲಿ."}),
        ("print()", {
            "en": "The Python instruction that shows text or numbers on the screen.",
            "hi": "Python का वह instruction जो text या numbers को screen पर दिखाता है।",
            "kn": "Text ಅಥವಾ numbers ಅನ್ನು screen ಮೇಲೆ ತೋರಿಸುವ Python instruction."}),
        ("Output", {
            "en": "Whatever your program shows on the screen when it runs.",
            "hi": "Program चलने पर screen पर जो कुछ दिखता है।",
            "kn": "Program run ಆದಾಗ screen ಮೇಲೆ ಕಾಣುವುದೆಲ್ಲಾ."}),
        ("String", {
            "en": "Text inside quotes, such as \"Paracetamol\". Python shows it exactly as written.",
            "hi": "Quotes के अंदर का text, जैसे \"Paracetamol\"। Python इसे बिल्कुल वैसा ही दिखाता है जैसा लिखा है।",
            "kn": "Quotes ಒಳಗಿನ text, ಉದಾ: \"Paracetamol\". Python ಅದನ್ನು ಬರೆದ ಹಾಗೆಯೇ ತೋರಿಸುತ್ತೆ."}),
        ("Comment", {
            "en": "A note for humans that starts with #. Python skips it.",
            "hi": "# से शुरू होने वाला, इंसानों के लिए एक note। Python इसे छोड़ देता है।",
            "kn": "# ಇಂದ ಶುರುವಾಗುವ, ಮನುಷ್ಯರಿಗಾಗಿ ಬರೆದ note. Python ಅದನ್ನು skip ಮಾಡುತ್ತೆ."}),
        ("Error", {
            "en": "A message from Python saying it couldn't understand or finish something. It tells you the line and the reason.",
            "hi": "Python का message कि वह कुछ समझ या पूरा नहीं कर पाया। यह line और कारण दोनों बताता है।",
            "kn": "ಏನನ್ನೋ ಅರ್ಥ ಮಾಡಿಕೊಳ್ಳಲು ಅಥವಾ ಮುಗಿಸಲು ಆಗಲಿಲ್ಲ ಅನ್ನುವ Python ನ message. ಅದು line ಮತ್ತು ಕಾರಣ ಎರಡನ್ನೂ ಹೇಳುತ್ತೆ."}),
        ("Syntax", {
            "en": "The grammar rules of a programming language: where brackets, quotes and commas go.",
            "hi": "Programming language के grammar के नियम: brackets, quotes और commas कहाँ लगते हैं।",
            "kn": "Programming language ನ grammar ನಿಯಮಗಳು: brackets, quotes ಮತ್ತು commas ಎಲ್ಲಿ ಬರಬೇಕು ಅನ್ನೋದು."}),
        ("Syntax error", {
            "en": "A writing mistake that breaks those rules, like a missing bracket. Python won't start until you fix it.",
            "hi": "इन नियमों को तोड़ने वाली लिखने की गलती, जैसे missing bracket। इसे ठीक किए बिना Python शुरू नहीं होता।",
            "kn": "ಈ ನಿಯಮ ಮುರಿಯುವ ಬರವಣಿಗೆಯ ತಪ್ಪು, ಉದಾ: missing bracket. ಅದನ್ನು ಸರಿ ಮಾಡುವವರೆಗೆ Python ಶುರುವೇ ಆಗಲ್ಲ."}),
        ("Bug", {
            "en": "A mistake in your code that makes it stop or give the wrong result.",
            "hi": "Code की वह गलती जिससे program रुक जाए या गलत result दे।",
            "kn": "Program ನಿಲ್ಲುವ ಅಥವಾ ತಪ್ಪು result ಕೊಡುವ ಹಾಗೆ ಮಾಡುವ code ನ ತಪ್ಪು."}),
        ("Debugging", {
            "en": "Finding and fixing bugs. Like checking a prescription line by line to find the error.",
            "hi": "Bugs ढूँढना और ठीक करना। जैसे गलती ढूँढने के लिए prescription को line by line check करना।",
            "kn": "Bugs ಹುಡುಕಿ ಸರಿ ಮಾಡೋದು. ತಪ್ಪು ಹುಡುಕಲು prescription ಅನ್ನು line by line check ಮಾಡುವ ತರಹ."}),
        ("Case-sensitive", {
            "en": "Capital and small letters count as different. In Python, print works but Print doesn't.",
            "hi": "Capital और small letters अलग माने जाते हैं। Python में print चलता है, लेकिन Print नहीं।",
            "kn": "Capital ಮತ್ತು small letters ಬೇರೆ ಬೇರೆ ಅಂತ ಪರಿಗಣಿಸಲಾಗುತ್ತೆ. Python ನಲ್ಲಿ print ಕೆಲಸ ಮಾಡುತ್ತೆ, Print ಮಾಡಲ್ಲ."}),
    ],
    "1-2": [
        ("Text editor", {
            "en": "A simple program for typing plain text, such as Notepad. It can't run code.",
            "hi": "Plain text type करने का एक simple program, जैसे Notepad। यह code नहीं चला सकता।",
            "kn": "Plain text type ಮಾಡುವ ಒಂದು simple program, ಉದಾ: Notepad. ಇದು code run ಮಾಡಲ್ಲ."}),
        ("IDE", {
            "en": "Integrated Development Environment: one app where you write, run and fix code.",
            "hi": "Integrated Development Environment: एक app जिसमें code लिखना, चलाना और ठीक करना सब होता है।",
            "kn": "Integrated Development Environment: code ಬರೆಯೋದು, run ಮಾಡೋದು, ಸರಿ ಮಾಡೋದು ಎಲ್ಲಾ ಒಂದೇ app ನಲ್ಲಿ."}),
        ("Command Prompt / Terminal", {
            "en": "A window where you type instructions to the computer instead of clicking. Windows calls it Command Prompt; Mac calls it Terminal.",
            "hi": "एक window जिसमें click करने के बजाय computer को निर्देश type करते हैं। Windows में Command Prompt, Mac में Terminal।",
            "kn": "Click ಮಾಡುವ ಬದಲು computer ಗೆ ಸೂಚನೆಗಳನ್ನು type ಮಾಡುವ window. Windows ನಲ್ಲಿ Command Prompt, Mac ನಲ್ಲಿ Terminal."}),
        ("Command", {
            "en": "An instruction typed into the terminal, such as python --version.",
            "hi": "Terminal में type किया गया एक instruction, जैसे python --version।",
            "kn": "Terminal ನಲ್ಲಿ type ಮಾಡುವ ಒಂದು instruction, ಉದಾ: python --version."}),
        ("PATH", {
            "en": "The list of folders Windows searches when you type a command. Adding Python to PATH lets you type python from anywhere.",
            "hi": "Folders की वह list जिसमें Windows command ढूँढता है। Python को PATH में जोड़ने से python कहीं से भी type कर सकते हैं।",
            "kn": "Command type ಮಾಡಿದಾಗ Windows ಹುಡುಕುವ folders ನ list. Python ಅನ್ನು PATH ಗೆ ಸೇರಿಸಿದರೆ python ಅನ್ನು ಎಲ್ಲಿಂದ ಬೇಕಾದರೂ type ಮಾಡಬಹುದು."}),
        ("Python prompt (>>>)", {
            "en": "Where Python waits for one line of code after you type python in the terminal. Type exit() to leave.",
            "hi": "Terminal में python type करने के बाद, जहाँ Python एक line के code का इंतज़ार करता है। बाहर निकलने के लिए exit() type करें।",
            "kn": "Terminal ನಲ್ಲಿ python type ಮಾಡಿದ ಮೇಲೆ, Python ಒಂದು line code ಗಾಗಿ ಕಾಯುವ ಜಾಗ. ಹೊರಬರಲು exit() type ಮಾಡಿ."}),
        ("File extension (.py)", {
            "en": "The letters after the dot in a file name. Python files end in .py.",
            "hi": "File के नाम में dot के बाद के letters। Python files .py पर खत्म होती हैं।",
            "kn": "File ಹೆಸರಿನಲ್ಲಿ dot ನಂತರದ letters. Python files .py ಇಂದ ಕೊನೆಯಾಗುತ್ತವೆ."}),
        ("Cell", {
            "en": "A small box of code in Jupyter that runs on its own and shows its result just below it.",
            "hi": "Jupyter में code का एक छोटा box, जो अलग से चलता है और result ठीक नीचे दिखाता है।",
            "kn": "Jupyter ನಲ್ಲಿ ತಾನೇ run ಆಗಿ, result ಅನ್ನು ಕೆಳಗೇ ತೋರಿಸುವ code ನ ಚಿಕ್ಕ box."}),
        ("Anaconda", {
            "en": "A free bundle that installs Python, Jupyter Notebook and science libraries together.",
            "hi": "एक free bundle जो Python, Jupyter Notebook और science libraries एक साथ install करता है।",
            "kn": "Python, Jupyter Notebook ಮತ್ತು science libraries ಅನ್ನು ಒಟ್ಟಿಗೆ install ಮಾಡುವ free bundle."}),
        ("Extension (add-on)", {
            "en": "An add-on that gives an app new features, like the Python extension for VS Code.",
            "hi": "एक add-on जो app को नए features देता है, जैसे VS Code का Python extension।",
            "kn": "App ಗೆ ಹೊಸ features ಕೊಡುವ add-on, ಉದಾ: VS Code ನ Python extension."}),
        ("Syntax highlighting", {
            "en": "Showing different parts of code in different colours, so it's easier to read.",
            "hi": "Code के अलग-अलग हिस्सों को अलग रंगों में दिखाना, ताकि पढ़ना आसान हो।",
            "kn": "Code ನ ಬೇರೆ ಬೇರೆ ಭಾಗಗಳನ್ನು ಬೇರೆ ಬಣ್ಣಗಳಲ್ಲಿ ತೋರಿಸೋದು, ಓದೋಕೆ ಸುಲಭ ಆಗಲಿ ಅಂತ."}),
        ("Auto-completion", {
            "en": "The editor suggests the rest of a word while you type, like phone keyboard suggestions.",
            "hi": "Type करते समय editor बाकी शब्द suggest करता है, जैसे phone keyboard के suggestions।",
            "kn": "Type ಮಾಡುವಾಗ editor ಉಳಿದ ಪದವನ್ನು suggest ಮಾಡುತ್ತೆ, phone keyboard suggestions ತರಹ."}),
        ("Module", {
            "en": "A file of ready-made Python code you can import. For now, think of it as the same as a library.",
            "hi": "Ready-made Python code की एक file जिसे import कर सकते हैं। अभी के लिए इसे library जैसा ही समझिए।",
            "kn": "Import ಮಾಡಬಹುದಾದ ready-made Python code ನ file. ಸದ್ಯಕ್ಕೆ ಇದನ್ನು library ತರಹವೇ ಅಂದುಕೊಳ್ಳಿ."}),
        ("pip", {
            "en": "Python's tool for installing libraries, used from the terminal. You'll use it in Lesson 1.7.",
            "hi": "Libraries install करने का Python का tool, जो terminal से चलता है। इसे Lesson 1.7 में use करेंगे।",
            "kn": "Libraries install ಮಾಡುವ Python ನ tool, terminal ಇಂದ use ಮಾಡ್ತಾರೆ. ಇದನ್ನು Lesson 1.7 ನಲ್ಲಿ use ಮಾಡ್ತೀರಿ."}),
    ],
    "1-3": [
        ("Variable", {
            "en": "A named box in the computer's memory that stores a value, like a labelled box on a pharmacy shelf.",
            "hi": "Computer की memory में एक नाम वाला box जो एक value रखता है, जैसे pharmacy की shelf पर label लगा box।",
            "kn": "ಒಂದು value ಅನ್ನು ಇಡುವ, computer memory ಯಲ್ಲಿನ ಹೆಸರಿರುವ box, pharmacy shelf ಮೇಲಿನ label ಇರುವ box ತರಹ."}),
        ("Value", {
            "en": "What is stored inside a variable, such as 500 or \"Paracetamol\".",
            "hi": "Variable के अंदर रखी चीज़, जैसे 500 या \"Paracetamol\"।",
            "kn": "Variable ಒಳಗೆ ಇಟ್ಟಿರುವುದು, ಉದಾ: 500 ಅಥವಾ \"Paracetamol\"."}),
        ("Assignment (=)", {
            "en": "Storing a value in a variable. In Python, = means \"store\", not \"equals\".",
            "hi": "Variable में value रखना। Python में = का मतलब \"रखो\" है, \"बराबर\" नहीं।",
            "kn": "Variable ನಲ್ಲಿ value ಇಡೋದು. Python ನಲ್ಲಿ = ಅಂದ್ರೆ \"ಇಡು\", \"ಸಮ\" ಅಲ್ಲ."}),
        ("Keyword", {
            "en": "A word Python keeps for itself, like True, if or for. You can't use it as a variable name.",
            "hi": "Python का अपना खास शब्द, जैसे True, if या for। इसे variable का नाम नहीं बना सकते।",
            "kn": "Python ತನಗಾಗಿ ಇಟ್ಟುಕೊಂಡಿರುವ ಪದ, ಉದಾ: True, if, for. ಇದನ್ನು variable ಹೆಸರಾಗಿ use ಮಾಡಲು ಆಗಲ್ಲ."}),
        ("Data type", {
            "en": "The kind of value something is: a whole number, a decimal number, text, or True/False.",
            "hi": "Value किस तरह की है: पूरी संख्या, दशमलव वाली संख्या, text, या True/False।",
            "kn": "Value ಯಾವ ರೀತಿಯದು: ಪೂರ್ಣ ಸಂಖ್ಯೆ, ದಶಮಾಂಶ ಸಂಖ್ಯೆ, text, ಅಥವಾ True/False."}),
        ("Integer (int)", {
            "en": "A whole number with no decimal point, like 30 tablets.",
            "hi": "बिना दशमलव वाली पूरी संख्या, जैसे 30 tablets।",
            "kn": "ದಶಮಾಂಶ ಇಲ್ಲದ ಪೂರ್ಣ ಸಂಖ್ಯೆ, ಉದಾ: 30 tablets."}),
        ("Float", {
            "en": "A number with a decimal point, like a weight of 52.5 kg.",
            "hi": "दशमलव वाली संख्या, जैसे 52.5 kg वज़न।",
            "kn": "ದಶಮಾಂಶ ಇರುವ ಸಂಖ್ಯೆ, ಉದಾ: 52.5 kg ತೂಕ."}),
        ("Boolean (bool)", {
            "en": "A value that is only True or False, like whether a medicine is in stock.",
            "hi": "ऐसी value जो सिर्फ True या False हो, जैसे दवा stock में है या नहीं।",
            "kn": "True ಅಥವಾ False ಮಾತ್ರ ಆಗಿರುವ value, ಉದಾ: ಔಷಧಿ stock ನಲ್ಲಿ ಇದೆಯಾ ಇಲ್ವಾ."}),
        ("type()", {
            "en": "Shows the data type of a value. type(52.5) gives <class 'float'>.",
            "hi": "किसी value का data type दिखाता है। type(52.5) देता है <class 'float'>।",
            "kn": "ಒಂದು value ನ data type ತೋರಿಸುತ್ತೆ. type(52.5) ಕೊಡೋದು <class 'float'>."}),
        ("TypeError", {
            "en": "An error that means you used a value of the wrong data type, such as adding text and a number.",
            "hi": "Error जिसका मतलब है गलत data type की value use की गई, जैसे text और number जोड़ना।",
            "kn": "ತಪ್ಪು data type ನ value use ಮಾಡಿದ್ದೀರಿ ಅನ್ನುವ error, ಉದಾ: text ಮತ್ತು number ಕೂಡಿಸೋದು."}),
    ],
    "1-4": [
        ("Type casting", {
            "en": "Converting a value from one data type to another, like turning the text \"500\" into the number 500.",
            "hi": "किसी value को एक data type से दूसरे में बदलना, जैसे text \"500\" को number 500 बनाना।",
            "kn": "ಒಂದು value ಅನ್ನು ಒಂದು data type ಇಂದ ಇನ್ನೊಂದಕ್ಕೆ ಬದಲಾಯಿಸೋದು, ಉದಾ: text \"500\" ಅನ್ನು number 500 ಮಾಡೋದು."}),
        ("int(), float(), str()", {
            "en": "Convert a value to an integer, a float or a string. int(\"500\") gives 500; str(500) gives \"500\".",
            "hi": "Value को integer, float या string में बदलते हैं। int(\"500\") देता है 500; str(500) देता है \"500\"।",
            "kn": "Value ಅನ್ನು integer, float ಅಥವಾ string ಆಗಿ ಬದಲಾಯಿಸುತ್ತವೆ. int(\"500\") ಕೊಡೋದು 500; str(500) ಕೊಡೋದು \"500\"."}),
        ("Implicit conversion", {
            "en": "When Python converts a type by itself, e.g. 10 + 2.5 gives the float 12.5. Converting with int(), float() or str() yourself is explicit conversion.",
            "hi": "जब Python खुद type बदल देता है, जैसे 10 + 2.5 का answer float 12.5। int(), float() या str() से खुद बदलना explicit conversion है।",
            "kn": "Python ತಾನೇ type ಬದಲಾಯಿಸಿದಾಗ, ಉದಾ: 10 + 2.5 ಉತ್ತರ float 12.5. int(), float() ಅಥವಾ str() ಇಂದ ನಾವೇ ಬದಲಾಯಿಸೋದು explicit conversion."}),
        ("Operator", {
            "en": "A symbol that does something with values, such as + (add) or > (greater than).",
            "hi": "एक symbol जो values के साथ कुछ करता है, जैसे + (जोड़ना) या > (बड़ा है)।",
            "kn": "Values ಜೊತೆ ಏನಾದರೂ ಮಾಡುವ symbol, ಉದಾ: + (ಕೂಡಿಸು) ಅಥವಾ > (ದೊಡ್ಡದು)."}),
        ("Arithmetic operator", {
            "en": "An operator for calculations: + - * / // % **.",
            "hi": "Calculation करने वाले operators: + - * / // % **।",
            "kn": "ಲೆಕ್ಕ ಮಾಡುವ operators: + - * / // % **."}),
        ("Floor division (//)", {
            "en": "Divides and keeps only the whole number. 42 // 10 gives 4, like counting full strips.",
            "hi": "भाग देकर सिर्फ पूरी संख्या रखता है। 42 // 10 देता है 4, जैसे पूरी strips गिनना।",
            "kn": "ಭಾಗಿಸಿ ಪೂರ್ಣ ಸಂಖ್ಯೆಯನ್ನು ಮಾತ್ರ ಇಡುತ್ತೆ. 42 // 10 ಕೊಡೋದು 4, ಪೂರ್ತಿ strips ಎಣಿಸಿದ ಹಾಗೆ."}),
        ("Modulus (%)", {
            "en": "Gives the remainder after dividing. 42 % 10 gives 2, like counting loose tablets.",
            "hi": "भाग देने के बाद बचा हुआ (शेषफल) देता है। 42 % 10 देता है 2, जैसे खुली tablets गिनना।",
            "kn": "ಭಾಗಿಸಿದ ನಂತರ ಉಳಿದದ್ದು (ಶೇಷ) ಕೊಡುತ್ತೆ. 42 % 10 ಕೊಡೋದು 2, ಬಿಡಿ tablets ಎಣಿಸಿದ ಹಾಗೆ."}),
        ("Comparison operator", {
            "en": "Compares two values and gives True or False: == != > < >= <=.",
            "hi": "दो values की तुलना करके True या False देता है: == != > < >= <=।",
            "kn": "ಎರಡು values ಹೋಲಿಸಿ True ಅಥವಾ False ಕೊಡುತ್ತೆ: == != > < >= <=."}),
        ("Logical operator", {
            "en": "Combines True/False answers: and (both True), or (at least one True), not (flips the answer).",
            "hi": "True/False answers को जोड़ता है: and (दोनों True), or (कम से कम एक True), not (answer उलट देता है)।",
            "kn": "True/False ಉತ್ತರಗಳನ್ನು ಜೋಡಿಸುತ್ತೆ: and (ಎರಡೂ True), or (ಕನಿಷ್ಠ ಒಂದು True), not (ಉತ್ತರ ತಿರುಗಿಸುತ್ತೆ)."}),
        ("Shortcut operator (+=, -=)", {
            "en": "Changes a variable using its own value. stock -= 30 means stock = stock - 30.",
            "hi": "Variable को उसकी अपनी value से बदलता है। stock -= 30 मतलब stock = stock - 30।",
            "kn": "Variable ಅನ್ನು ಅದರದೇ value ಬಳಸಿ ಬದಲಾಯಿಸುತ್ತೆ. stock -= 30 ಅಂದ್ರೆ stock = stock - 30."}),
        ("ValueError", {
            "en": "An error that means the value can't be used that way, like int(\"52.5\").",
            "hi": "Error जिसका मतलब है कि value को इस तरह use नहीं किया जा सकता, जैसे int(\"52.5\")।",
            "kn": "Value ಅನ್ನು ಆ ರೀತಿ use ಮಾಡಲು ಆಗಲ್ಲ ಅನ್ನುವ error, ಉದಾ: int(\"52.5\")."}),
        ("ZeroDivisionError", {
            "en": "The error Python shows when you divide by zero.",
            "hi": "शून्य से भाग देने पर Python यह error दिखाता है।",
            "kn": "ಸೊನ್ನೆಯಿಂದ ಭಾಗಿಸಿದಾಗ Python ತೋರಿಸುವ error."}),
    ],
    "1-5": [
        ("Function", {
            "en": "A named instruction that does a job when you add brackets after it, like print() or input(). You've been using functions since Lesson 1.1.",
            "hi": "एक नाम वाला निर्देश जो brackets लगाने पर अपना काम करता है, जैसे print() या input()। आप Lesson 1.1 से functions use कर रहे हैं।",
            "kn": "Brackets ಹಾಕಿದಾಗ ತನ್ನ ಕೆಲಸ ಮಾಡುವ ಹೆಸರಿರುವ ಸೂಚನೆ, ಉದಾ: print() ಅಥವಾ input(). Lesson 1.1 ಇಂದ ನೀವು functions use ಮಾಡುತ್ತಿದ್ದೀರಿ."}),
        ("input()", {
            "en": "Shows a question and waits for the user to type an answer and press Enter. The answer is always text.",
            "hi": "एक सवाल दिखाता है और user के answer type करके Enter दबाने का इंतज़ार करता है। Answer हमेशा text होता है।",
            "kn": "ಒಂದು ಪ್ರಶ್ನೆ ತೋರಿಸಿ, user answer type ಮಾಡಿ Enter ಒತ್ತುವವರೆಗೆ ಕಾಯುತ್ತೆ. Answer ಯಾವಾಗಲೂ text."}),
        ("User", {
            "en": "The person using your program, such as a pharmacist typing a patient's weight.",
            "hi": "जो इंसान आपका program use कर रहा है, जैसे patient का वज़न type करने वाला pharmacist।",
            "kn": "ನಿಮ್ಮ program use ಮಾಡುವ ವ್ಯಕ್ತಿ, ಉದಾ: patient ನ ತೂಕ type ಮಾಡುವ pharmacist."}),
        ("Prompt", {
            "en": "The question input() shows on screen, like \"Weight (kg): \".",
            "hi": "वह सवाल जो input() screen पर दिखाता है, जैसे \"Weight (kg): \"।",
            "kn": "input() screen ಮೇಲೆ ತೋರಿಸುವ ಪ್ರಶ್ನೆ, ಉದಾ: \"Weight (kg): \"."}),
        ("sep and end", {
            "en": "Settings for print(): sep goes between the items, end goes at the end of the line.",
            "hi": "print() की settings: sep items के बीच आता है, end line के आखिर में।",
            "kn": "print() ನ settings: sep items ನಡುವೆ ಬರುತ್ತೆ, end line ಕೊನೆಯಲ್ಲಿ."}),
        ("f-string", {
            "en": "Text with f before the quotes, where {name} is replaced by the value of name.",
            "hi": "Quotes से पहले f वाला text, जिसमें {name} की जगह name की value आ जाती है।",
            "kn": "Quotes ಮುಂದೆ f ಇರುವ text, ಅದರಲ್ಲಿ {name} ಜಾಗಕ್ಕೆ name ನ value ಬರುತ್ತೆ."}),
        ("Decimal places (:.1f, :.2f)", {
            "en": "Added inside { } in an f-string to show one or two digits after the decimal point.",
            "hi": "f-string में { } के अंदर लगाते हैं, ताकि दशमलव के बाद एक या दो अंक दिखें।",
            "kn": "f-string ನಲ್ಲಿ { } ಒಳಗೆ ಹಾಕುತ್ತೇವೆ, ದಶಮಾಂಶದ ನಂತರ ಒಂದು ಅಥವಾ ಎರಡು ಅಂಕೆ ತೋರಿಸಲು."}),
    ],
    "1-6": [
        ("Index", {
            "en": "The position number of a character in a string. Counting starts at 0, so text[0] is the first character.",
            "hi": "String में किसी character का position number। गिनती 0 से शुरू होती है, इसलिए text[0] पहला character है।",
            "kn": "String ನಲ್ಲಿ ಒಂದು character ನ position number. ಎಣಿಕೆ 0 ಇಂದ ಶುರು, ಅದಕ್ಕೇ text[0] ಮೊದಲ character."}),
        ("Slice", {
            "en": "A piece of a string, written text[start:end]. It stops just before the end index.",
            "hi": "String का एक हिस्सा, text[start:end] लिखकर। यह end index से ठीक पहले रुकता है।",
            "kn": "String ನ ಒಂದು ಭಾಗ, text[start:end] ಅಂತ ಬರೆಯುತ್ತೇವೆ. ಇದು end index ಗೆ ಸ್ವಲ್ಪ ಮುಂಚೆ ನಿಲ್ಲುತ್ತೆ."}),
        ("Method", {
            "en": "A function that belongs to a value, called with a dot after it, like drug.upper().",
            "hi": "किसी value का अपना function, जिसे value के बाद dot लगाकर call करते हैं, जैसे drug.upper()।",
            "kn": "ಒಂದು value ಗೆ ಸೇರಿದ function, value ನಂತರ dot ಹಾಕಿ call ಮಾಡುತ್ತೇವೆ, ಉದಾ: drug.upper()."}),
        ("len()", {
            "en": "Counts the characters in a string, spaces included.",
            "hi": "String के characters गिनता है, spaces भी।",
            "kn": "String ನಲ್ಲಿರುವ characters ಎಣಿಸುತ್ತೆ, spaces ಕೂಡ."}),
        ("strip()", {
            "en": "Removes spaces from both ends of a string.",
            "hi": "String के दोनों सिरों से spaces हटाता है।",
            "kn": "String ನ ಎರಡೂ ತುದಿಗಳಿಂದ spaces ತೆಗೆಯುತ್ತೆ."}),
        ("replace()", {
            "en": "Gives a new string with one piece of text swapped for another: text.replace(old, new).",
            "hi": "एक text की जगह दूसरा text रखकर नई string देता है: text.replace(old, new)।",
            "kn": "ಒಂದು text ಬದಲು ಇನ್ನೊಂದು text ಹಾಕಿ ಹೊಸ string ಕೊಡುತ್ತೆ: text.replace(old, new)."}),
        ("split()", {
            "en": "Breaks a string into parts wherever a separator appears, such as a comma.",
            "hi": "जहाँ-जहाँ separator आए, जैसे comma, वहाँ string को हिस्सों में तोड़ता है।",
            "kn": "Separator ಬಂದಲ್ಲೆಲ್ಲಾ, ಉದಾ: comma, string ಅನ್ನು ಭಾಗಗಳಾಗಿ ಒಡೆಯುತ್ತೆ."}),
    ],
    "1-7": [
        ("Module", {
            "en": "A Python file of ready-made code, such as functions and values, that you can import.",
            "hi": "Ready-made code वाली एक Python file, जैसे functions और values, जिसे आप import कर सकते हैं।",
            "kn": "Ready-made code ಇರುವ ಒಂದು Python file, ಉದಾ: functions ಮತ್ತು values, ಇದನ್ನು import ಮಾಡಬಹುದು."}),
        ("Standard library", {
            "en": "The libraries that come with Python, such as math and datetime. Nothing to install.",
            "hi": "Python के साथ आने वाली libraries, जैसे math और datetime। कुछ install नहीं करना पड़ता।",
            "kn": "Python ಜೊತೆಗೇ ಬರುವ libraries, ಉದಾ: math ಮತ್ತು datetime. ಏನೂ install ಮಾಡಬೇಕಿಲ್ಲ."}),
        ("Third-party library", {
            "en": "A library made outside the Python team, such as NumPy, installed separately with pip.",
            "hi": "Python team के बाहर बनी library, जैसे NumPy, जिसे pip से अलग से install करते हैं।",
            "kn": "Python team ಹೊರಗೆ ಮಾಡಿದ library, ಉದಾ: NumPy, ಇದನ್ನು pip ಇಂದ ಬೇರೆಯಾಗಿ install ಮಾಡುತ್ತೇವೆ."}),
        ("PyPI", {
            "en": "The Python Package Index: the free online store of third-party libraries that pip downloads from.",
            "hi": "Python Package Index: third-party libraries का free online store, जहाँ से pip download करता है।",
            "kn": "Python Package Index: third-party libraries ನ free online store, pip ಇಲ್ಲಿಂದ download ಮಾಡುತ್ತೆ."}),
        ("pip", {
            "en": "Python's installer. Typed in the terminal: pip install to add a library, pip uninstall to remove it.",
            "hi": "Python का installer। Terminal में type करते हैं: library जोड़ने के लिए pip install, हटाने के लिए pip uninstall।",
            "kn": "Python ನ installer. Terminal ನಲ್ಲಿ type ಮಾಡುತ್ತೇವೆ: library ಸೇರಿಸಲು pip install, ತೆಗೆಯಲು pip uninstall."}),
        ("import", {
            "en": "Brings a module or library into your program so you can use its tools, e.g. import math.",
            "hi": "Module या library को आपके program में लाता है, ताकि उसके tools use कर सकें, जैसे import math।",
            "kn": "Module ಅಥವಾ library ಅನ್ನು ನಿಮ್ಮ program ಗೆ ತರುತ್ತೆ, ಅದರ tools ಬಳಸಲು, ಉದಾ: import math."}),
        ("Alias (as)", {
            "en": "A short name for a library, given with as, like import numpy as np.",
            "hi": "Library का छोटा नाम, as से दिया जाता है, जैसे import numpy as np।",
            "kn": "Library ಗೆ ಕೊಡುವ ಚಿಕ್ಕ ಹೆಸರು, as ಇಂದ, ಉದಾ: import numpy as np."}),
    ],
    "2-1": [
        ("Condition", {
            "en": "An expression that is either True or False, like temp >= 38.0. It decides whether a block runs.",
            "hi": "ऐसा expression जो True या False हो, जैसे temp >= 38.0। यही तय करता है कि block चलेगा या नहीं।",
            "kn": "True ಅಥವಾ False ಆಗುವ expression, ಉದಾ. temp >= 38.0. Block run ಆಗಬೇಕಾ ಬೇಡವಾ ಅಂತ ಇದೇ ತೀರ್ಮಾನಿಸುತ್ತೆ."}),
        ("if statement", {
            "en": "Runs its block only when its condition is True; otherwise Python skips the block.",
            "hi": "अपना block तभी चलाता है जब उसकी condition True हो; वरना Python block छोड़ देता है।",
            "kn": "ತನ್ನ condition True ಆದಾಗ ಮಾತ್ರ block run ಮಾಡುತ್ತೆ; ಇಲ್ಲದಿದ್ದರೆ Python block ಬಿಟ್ಟುಬಿಡುತ್ತೆ."}),
        ("else", {
            "en": "The block that runs when none of the conditions above it were True. It has no condition of its own.",
            "hi": "वह block जो तब चलता है जब ऊपर की कोई condition True न हो। इसकी अपनी कोई condition नहीं होती।",
            "kn": "ಮೇಲಿನ ಯಾವ condition ಕೂಡ True ಆಗದಿದ್ದಾಗ run ಆಗುವ block. ಇದಕ್ಕೆ ತನ್ನದೇ condition ಇಲ್ಲ."}),
        ("elif", {
            "en": "Short for \"else if\": checks another condition when the conditions above were False.",
            "hi": "\"Else if\" का छोटा रूप: ऊपर की conditions False हों तो एक और condition जाँचता है।",
            "kn": "\"Else if\" ನ ಚಿಕ್ಕ ರೂಪ: ಮೇಲಿನ conditions False ಆದರೆ ಇನ್ನೊಂದು condition check ಮಾಡುತ್ತೆ."}),
        ("Block", {
            "en": "A group of indented lines that belong together, such as the lines under an if.",
            "hi": "Indent की हुई lines का group जो साथ में आती हैं, जैसे if के नीचे की lines।",
            "kn": "ಒಟ್ಟಿಗೆ ಸೇರುವ indent ಮಾಡಿದ lines ನ ಗುಂಪು, ಉದಾ. if ಕೆಳಗಿನ lines."}),
        ("Indentation", {
            "en": "The spaces at the start of a line. Python uses 4 spaces to show which lines belong to a block.",
            "hi": "Line की शुरुआत के spaces। कौन-सी lines block में हैं, यह दिखाने के लिए Python 4 spaces use करता है।",
            "kn": "Line ಶುರುವಿನ spaces. ಯಾವ lines block ಗೆ ಸೇರಿವೆ ಅಂತ ತೋರಿಸಲು Python 4 spaces ಬಳಸುತ್ತೆ."}),
        ("IndentationError", {
            "en": "The error Python gives when the indentation is missing or uneven, for example no indented line after a colon.",
            "hi": "Indentation न हो या ऊँची-नीची हो तो Python यह error देता है, जैसे colon के बाद indent की हुई line न हो।",
            "kn": "Indentation ಇಲ್ಲದಿದ್ದಾಗ ಅಥವಾ ಸರಿಯಾಗಿ ಸಾಲಿನಲ್ಲಿ ಇಲ್ಲದಿದ್ದಾಗ Python ಕೊಡುವ error, ಉದಾ. colon ಆದಮೇಲೆ indent ಮಾಡಿದ line ಇಲ್ಲದಿದ್ದಾಗ."}),
    ],
    "2-2": [
        ("Nested if", {
            "en": "An if statement written inside the block of another if or else. Its condition is checked only when Python reaches it.",
            "hi": "किसी दूसरे if या else के block के अंदर लिखा if statement। इसकी condition तभी जाँची जाती है जब Python वहाँ पहुँचे।",
            "kn": "ಇನ್ನೊಂದು if ಅಥವಾ else ನ block ಒಳಗೆ ಬರೆದ if statement. Python ಅಲ್ಲಿಗೆ ತಲುಪಿದಾಗ ಮಾತ್ರ ಇದರ condition check ಆಗುತ್ತೆ."}),
        ("Outer and inner if", {
            "en": "In nested code, the outer if is asked first; the inner if sits inside its block, 4 spaces further in.",
            "hi": "Nested code में बाहर वाला if पहले पूछा जाता है; अंदर वाला if उसके block में, 4 spaces और अंदर होता है।",
            "kn": "Nested code ನಲ್ಲಿ ಹೊರಗಿನ if ಮೊದಲು ಕೇಳಲಾಗುತ್ತೆ; ಒಳಗಿನ if ಅದರ block ಒಳಗೆ, ಇನ್ನೂ 4 spaces ಒಳಗೆ ಇರುತ್ತೆ."}),
        ("Input check (validation)", {
            "en": "Checking that a value makes sense, such as weight > 0, before the program uses it.",
            "hi": "Program किसी value को use करे, उससे पहले जाँचना कि उसका मतलब बनता है, जैसे weight > 0।",
            "kn": "Program ಒಂದು value ಬಳಸುವ ಮುಂಚೆ ಅದು ಅರ್ಥಪೂರ್ಣವಾಗಿದೆಯಾ ಅಂತ check ಮಾಡುವುದು, ಉದಾ. weight > 0."}),
        ("NameError", {
            "en": "The error Python gives when you use a name that has no value yet, for example a variable created only in a branch that didn't run.",
            "hi": "जब आप ऐसा नाम use करें जिसकी अभी कोई value नहीं, तब Python यह error देता है, जैसे ऐसी branch में बना variable जो चली ही नहीं।",
            "kn": "ಇನ್ನೂ value ಇಲ್ಲದ ಹೆಸರನ್ನು ಬಳಸಿದಾಗ Python ಕೊಡುವ error, ಉದಾ. run ಆಗದ branch ನಲ್ಲಿ ಮಾತ್ರ ಮಾಡಿದ variable."}),
    ],
    "2-3": [
        ("Loop", {
            "en": "A block of code that runs again and again, so you don't have to copy the same lines.",
            "hi": "Code का ऐसा block जो बार-बार चलता है, ताकि वही lines copy न करनी पड़ें।",
            "kn": "ಮತ್ತೆ ಮತ್ತೆ run ಆಗುವ code block, ಅದೇ lines ಅನ್ನು copy ಮಾಡಬೇಕಿಲ್ಲ."}),
        ("for loop", {
            "en": "A loop that runs its block once for each value in a sequence, such as range(), a string or a list.",
            "hi": "ऐसा loop जो sequence की हर value के लिए अपना block एक बार चलाता है, जैसे range(), string या list।",
            "kn": "Sequence ನ ಪ್ರತಿ value ಗೆ ತನ್ನ block ಅನ್ನು ಒಂದು ಸಲ run ಮಾಡುವ loop, ಉದಾ. range(), string ಅಥವಾ list."}),
        ("Loop variable", {
            "en": "The name after for, like day in for day in range(1, 4). It holds the current value on each iteration.",
            "hi": "for के बाद वाला नाम, जैसे for day in range(1, 4) में day। हर iteration में इसमें मौजूदा value रहती है।",
            "kn": "for ನಂತರದ ಹೆಸರು, ಉದಾ. for day in range(1, 4) ನಲ್ಲಿ day. ಪ್ರತಿ iteration ನಲ್ಲಿ ಇದರಲ್ಲಿ ಈಗಿನ value ಇರುತ್ತೆ."}),
        ("Iteration", {
            "en": "One run of a loop's block. A loop over range(3) has three iterations.",
            "hi": "Loop के block का एक बार चलना। range(3) वाले loop में तीन iterations होती हैं।",
            "kn": "Loop ನ block ಒಂದು ಸಲ run ಆಗುವುದು. range(3) ಮೇಲಿನ loop ಗೆ ಮೂರು iterations."}),
        ("range()", {
            "en": "Makes a run of whole numbers: range(start, stop, step). The stop number is not included.",
            "hi": "पूरे numbers की लड़ी बनाता है: range(start, stop, step)। Stop number शामिल नहीं होता।",
            "kn": "ಪೂರ್ಣ numbers ನ ಸರಣಿ ಮಾಡುತ್ತೆ: range(start, stop, step). Stop number ಸೇರಲ್ಲ."}),
        ("List", {
            "en": "Several values kept together inside square brackets, separated by commas, like [500, 650]. More in Unit III.",
            "hi": "Square brackets के अंदर commas से अलग कई values एक साथ, जैसे [500, 650]। ज़्यादा Unit III में।",
            "kn": "Square brackets ಒಳಗೆ commas ಇಂದ ಬೇರ್ಪಡಿಸಿದ ಹಲವು values ಒಟ್ಟಿಗೆ, ಉದಾ. [500, 650]. ಹೆಚ್ಚು Unit III ನಲ್ಲಿ."}),
        ("Accumulator", {
            "en": "A variable that collects a result across a loop, such as a total that starts at 0 and grows with +=.",
            "hi": "ऐसा variable जो loop में नतीजा जमा करता है, जैसे 0 से शुरू होकर += से बढ़ने वाला total।",
            "kn": "Loop ಉದ್ದಕ್ಕೂ ಫಲಿತಾಂಶ ಸಂಗ್ರಹಿಸುವ variable, ಉದಾ. 0 ಇಂದ ಶುರುವಾಗಿ += ಇಂದ ಬೆಳೆಯುವ total."}),
    ],
    "2-4": [
        ("while loop", {
            "en": "A loop that repeats its block as long as its condition is True, checking the condition before every round.",
            "hi": "ऐसा loop जो तब तक अपना block दोहराता है जब तक condition True है, हर round से पहले condition जाँचते हुए।",
            "kn": "Condition True ಆಗಿರುವವರೆಗೆ ತನ್ನ block ಪುನರಾವರ್ತಿಸುವ loop, ಪ್ರತಿ ಸುತ್ತಿಗೆ ಮುಂಚೆ condition check ಮಾಡುತ್ತೆ."}),
        ("Infinite loop", {
            "en": "A loop whose condition never becomes False, so it never stops. Press Stop or Ctrl + C to end it.",
            "hi": "ऐसा loop जिसकी condition कभी False नहीं होती, इसलिए वह कभी नहीं रुकता। रोकने के लिए Stop या Ctrl + C दबाइए।",
            "kn": "Condition ಯಾವತ್ತೂ False ಆಗದ loop, ಅದಕ್ಕೇ ಅದು ನಿಲ್ಲಲ್ಲ. ನಿಲ್ಲಿಸಲು Stop ಅಥವಾ Ctrl + C ಒತ್ತಿ."}),
        ("break", {
            "en": "Ends a loop immediately; the line after the loop runs next.",
            "hi": "Loop को तुरंत खत्म करता है; loop के बाद वाली line आगे चलती है।",
            "kn": "Loop ಅನ್ನು ತಕ್ಷಣ ಮುಗಿಸುತ್ತೆ; loop ನಂತರದ line ಮುಂದೆ run ಆಗುತ್ತೆ."}),
        ("continue", {
            "en": "Skips the rest of the block for this round only, and moves on to the next round.",
            "hi": "सिर्फ़ इस round के लिए block का बाकी हिस्सा छोड़ता है, और अगले round पर जाता है।",
            "kn": "ಈ ಸುತ್ತಿಗೆ ಮಾತ್ರ block ನ ಉಳಿದ ಭಾಗ ಬಿಟ್ಟು, ಮುಂದಿನ ಸುತ್ತಿಗೆ ಹೋಗುತ್ತೆ."}),
        ("Half-life", {
            "en": "The time it takes for the amount of a drug in the body to fall to half.",
            "hi": "शरीर में किसी दवा की मात्रा को आधा होने में लगने वाला समय।",
            "kn": "ದೇಹದಲ್ಲಿ ಔಷಧದ ಪ್ರಮಾಣ ಅರ್ಧಕ್ಕೆ ಇಳಿಯಲು ಬೇಕಾಗುವ ಸಮಯ."}),
    ],
    "2-5": [
        ("def", {
            "en": "The keyword that defines a new function: def name(parameters): followed by an indented body.",
            "hi": "नया function define करने वाला keyword: def name(parameters): और उसके नीचे indent की हुई body।",
            "kn": "ಹೊಸ function define ಮಾಡುವ keyword: def name(parameters): ಮತ್ತು ಅದರ ಕೆಳಗೆ indent ಮಾಡಿದ body."}),
        ("Call (a function)", {
            "en": "To run a function by writing its name with brackets, like label() or mg_to_g(500).",
            "hi": "Function का नाम brackets के साथ लिखकर उसे चलाना, जैसे label() या mg_to_g(500)।",
            "kn": "Function ನ ಹೆಸರನ್ನು brackets ಜೊತೆ ಬರೆದು ಅದನ್ನು run ಮಾಡುವುದು, ಉದಾ. label() ಅಥವಾ mg_to_g(500)."}),
        ("Parameter", {
            "en": "A name inside the brackets of def. It receives a value each time the function is called.",
            "hi": "def के brackets के अंदर का नाम। हर बार function call होने पर इसे एक value मिलती है।",
            "kn": "def ನ brackets ಒಳಗಿನ ಹೆಸರು. Function call ಆದ ಪ್ರತಿ ಸಲ ಇದಕ್ಕೆ ಒಂದು value ಸಿಗುತ್ತೆ."}),
        ("Argument", {
            "en": "The actual value passed to a function in a call, like 500 in mg_to_g(500).",
            "hi": "Call में function को दी गई असली value, जैसे mg_to_g(500) में 500।",
            "kn": "Call ನಲ್ಲಿ function ಗೆ ಕೊಡುವ ನಿಜವಾದ value, ಉದಾ. mg_to_g(500) ನಲ್ಲಿ 500."}),
        ("return", {
            "en": "Sends a result back to where the function was called, and ends the function.",
            "hi": "नतीजा वहाँ वापस भेजता है जहाँ function call हुआ था, और function खत्म करता है।",
            "kn": "Function call ಆದ ಜಾಗಕ್ಕೆ ಫಲಿತಾಂಶ ಹಿಂದೆ ಕಳಿಸಿ, function ಮುಗಿಸುತ್ತೆ."}),
        ("None", {
            "en": "Python's value for \"nothing\". A function without return gives back None.",
            "hi": "Python में \"कुछ नहीं\" की value। बिना return का function None वापस देता है।",
            "kn": "Python ನಲ್ಲಿ \"ಏನೂ ಇಲ್ಲ\" ಅನ್ನುವ value. return ಇಲ್ಲದ function None ಕೊಡುತ್ತೆ."}),
        ("Default value", {
            "en": "A value given to a parameter in def, like unit=\"mg\". It is used when the call leaves that argument out.",
            "hi": "def में parameter को दी गई value, जैसे unit=\"mg\"। Call में वह argument न हो तो यही use होती है।",
            "kn": "def ನಲ್ಲಿ parameter ಗೆ ಕೊಟ್ಟ value, ಉದಾ. unit=\"mg\". Call ನಲ್ಲಿ ಆ argument ಇಲ್ಲದಿದ್ದಾಗ ಇದು ಬಳಕೆಯಾಗುತ್ತೆ."}),
        ("Local variable", {
            "en": "A variable created inside a function. It exists only while the function runs.",
            "hi": "Function के अंदर बना variable। यह सिर्फ़ function चलने तक रहता है।",
            "kn": "Function ಒಳಗೆ ಮಾಡಿದ variable. Function run ಆಗುವವರೆಗೆ ಮಾತ್ರ ಇರುತ್ತೆ."}),
    ],
    "2-6": [
        ("BMI (Body Mass Index)", {
            "en": "Weight in kg divided by the square of height in metres. It is used to screen whether body weight is healthy for a person's height.",
            "hi": "kg में weight भाग metres में height का square। यह जाँचने के लिए use होता है कि height के हिसाब से weight ठीक है या नहीं।",
            "kn": "kg ನ weight ಭಾಗಿಸು metres ನ height ನ square. Height ಗೆ ತಕ್ಕಂತೆ weight ಆರೋಗ್ಯಕರವಾಗಿದೆಯಾ ಅಂತ ನೋಡಲು ಬಳಸುತ್ತಾರೆ."}),
        ("Young's rule", {
            "en": "Child dose = age ÷ (age + 12) × adult dose, for children aged 1 to 12.",
            "hi": "Child dose = age ÷ (age + 12) × adult dose, 1 से 12 साल के बच्चों के लिए।",
            "kn": "Child dose = age ÷ (age + 12) × adult dose, 1 ರಿಂದ 12 ವರ್ಷದ ಮಕ್ಕಳಿಗೆ."}),
        ("Clark's rule", {
            "en": "Child dose = weight in kg ÷ 70 × adult dose (or weight in pounds ÷ 150 × adult dose).",
            "hi": "Child dose = kg में weight ÷ 70 × adult dose (या pounds में weight ÷ 150 × adult dose)।",
            "kn": "Child dose = kg ನಲ್ಲಿ weight ÷ 70 × adult dose (ಅಥವಾ pounds ನಲ್ಲಿ weight ÷ 150 × adult dose)."}),
        ("round()", {
            "en": "Rounds a number to the nearest whole number, or to a number of decimal places: round(142.86) is 143.",
            "hi": "Number को सबसे पास के पूरे number पर, या कुछ decimal places तक round करता है: round(142.86) है 143।",
            "kn": "Number ಅನ್ನು ಹತ್ತಿರದ ಪೂರ್ಣ number ಗೆ, ಅಥವಾ ಕೆಲವು decimal places ಗೆ round ಮಾಡುತ್ತೆ: round(142.86) ಅಂದರೆ 143."}),
        ("Menu-driven program", {
            "en": "A program that shows a list of choices in a loop, runs the one the user picks, and repeats until the user chooses to exit.",
            "hi": "ऐसा program जो loop में choices की list दिखाता है, user की चुनी हुई चलाता है, और exit चुनने तक दोहराता है।",
            "kn": "Loop ನಲ್ಲಿ choices ನ list ತೋರಿಸಿ, user ಆರಿಸಿದ್ದನ್ನು run ಮಾಡಿ, user exit ಆರಿಸುವವರೆಗೆ ಪುನರಾವರ್ತಿಸುವ program."}),
    ],
    "3-1": [
        ("Dataset", {
            "en": "A collection of related data, like a week of readings or a register of patients, used for analysis.",
            "hi": "Analysis के लिए जुड़े हुए data का collection, जैसे हफ़्ते भर की readings या patients का register।",
            "kn": "Analysis ಗಾಗಿ ಸಂಬಂಧಿತ data ಸಂಗ್ರಹ, ಒಂದು ವಾರದ readings ಅಥವಾ patients register ತರಹ."}),
        ("List", {
            "en": "An ordered collection of items in square brackets, held in one variable: [\"Aspirin\", \"Insulin\"].",
            "hi": "Square brackets में items का क्रम वाला collection, एक variable में: [\"Aspirin\", \"Insulin\"]।",
            "kn": "Square brackets ಒಳಗಿನ items ನ ಕ್ರಮದ collection, ಒಂದೇ variable ನಲ್ಲಿ: [\"Aspirin\", \"Insulin\"]."}),
        ("Index", {
            "en": "The position number of an item in a list. Counting starts at 0, so the first item is list[0].",
            "hi": "List में किसी item का position number। गिनती 0 से शुरू होती है, इसलिए पहला item list[0] है।",
            "kn": "List ನಲ್ಲಿ ಒಂದು item ನ position number. ಎಣಿಕೆ 0 ಇಂದ ಶುರು, ಹಾಗಾಗಿ ಮೊದಲ item list[0]."}),
        ("Negative index", {
            "en": "An index counted from the end: list[-1] is the last item, list[-2] the one before it.",
            "hi": "आखिर से गिना गया index: list[-1] आखिरी item है, list[-2] उससे पहले वाला।",
            "kn": "ಕೊನೆಯಿಂದ ಎಣಿಸಿದ index: list[-1] ಕೊನೆಯ item, list[-2] ಅದರ ಹಿಂದಿನದು."}),
        ("Slice", {
            "en": "A part of a list, list[start:stop], from start up to but not including stop. It makes a new list.",
            "hi": "List का एक हिस्सा, list[start:stop], start से stop तक पर stop शामिल नहीं। यह नई list बनाता है।",
            "kn": "List ನ ಒಂದು ಭಾಗ, list[start:stop], start ಇಂದ stop ವರೆಗೆ ಆದರೆ stop ಸೇರಲ್ಲ. ಇದು ಹೊಸ list ಮಾಡುತ್ತೆ."}),
        ("Mutable", {
            "en": "Can be changed after it is made. Lists are mutable (stock[1] = 60 works); strings are not.",
            "hi": "बनने के बाद बदला जा सकता है। Lists mutable हैं (stock[1] = 60 चलता है); strings नहीं।",
            "kn": "ಮಾಡಿದ ನಂತರ ಬದಲಾಯಿಸಬಹುದು. Lists mutable (stock[1] = 60 ಕೆಲಸ ಮಾಡುತ್ತೆ); strings ಅಲ್ಲ."}),
        ("IndexError", {
            "en": "The error when you ask for an index the list doesn't have, like [3] in a list of 3 items.",
            "hi": "जब list में न होने वाला index माँगें तब आने वाली error, जैसे 3 items वाली list में [3]।",
            "kn": "List ನಲ್ಲಿ ಇಲ್ಲದ index ಕೇಳಿದಾಗ ಬರುವ error, 3 items ಇರುವ list ನಲ್ಲಿ [3] ತರಹ."}),
    ],
    "3-2": [
        ("Tuple", {
            "en": "An ordered collection in round brackets, like (128, 84). It can be read like a list but never changed.",
            "hi": "Round brackets में क्रम वाला collection, जैसे (128, 84)। इसे list की तरह पढ़ सकते हैं पर कभी बदल नहीं सकते।",
            "kn": "Round brackets ಒಳಗಿನ ಕ್ರಮದ collection, (128, 84) ತರಹ. List ತರಹ ಓದಬಹುದು ಆದರೆ ಯಾವತ್ತೂ ಬದಲಾಯಿಸಲು ಆಗಲ್ಲ."}),
        ("Immutable", {
            "en": "Cannot be changed after it is made. Tuples and strings are immutable.",
            "hi": "बनने के बाद बदला नहीं जा सकता। Tuples और strings immutable हैं।",
            "kn": "ಮಾಡಿದ ನಂತರ ಬದಲಾಯಿಸಲು ಆಗಲ್ಲ. Tuples ಮತ್ತು strings immutable."}),
        ("Unpacking", {
            "en": "Splitting a tuple into separate variables in one line: name, strength = (\"Amoxicillin\", 500).",
            "hi": "एक line में tuple को अलग variables में बाँटना: name, strength = (\"Amoxicillin\", 500)।",
            "kn": "ಒಂದೇ line ನಲ್ಲಿ tuple ಅನ್ನು ಬೇರೆ variables ಆಗಿ ಒಡೆಯುವುದು: name, strength = (\"Amoxicillin\", 500)."}),
        ("Dictionary", {
            "en": "A collection of key: value pairs in curly braces. You find a value by its key, not by position.",
            "hi": "Curly braces में key: value pairs का collection। Value को position से नहीं, उसकी key से ढूँढते हैं।",
            "kn": "Curly braces ಒಳಗಿನ key: value pairs ನ collection. Value ಅನ್ನು position ಇಂದ ಅಲ್ಲ, ಅದರ key ಇಂದ ಹುಡುಕುತ್ತೀರಿ."}),
        ("Key", {
            "en": "The name you look a value up by, like \"Ibuprofen\" in a dose dictionary. Each key appears only once.",
            "hi": "वह नाम जिससे value ढूँढते हैं, जैसे dose dictionary में \"Ibuprofen\"। हर key सिर्फ़ एक बार आती है।",
            "kn": "Value ಹುಡುಕುವ ಹೆಸರು, dose dictionary ನಲ್ಲಿ \"Ibuprofen\" ತರಹ. ಪ್ರತಿ key ಒಂದೇ ಸಲ ಬರುತ್ತೆ."}),
        ("Value", {
            "en": "What is stored under a key: the 400 in \"Ibuprofen\": 400. It can be any type.",
            "hi": "Key के नीचे जो रखा है: \"Ibuprofen\": 400 में 400। यह किसी भी type का हो सकता है।",
            "kn": "Key ಕೆಳಗೆ ಇಟ್ಟಿರುವುದು: \"Ibuprofen\": 400 ನಲ್ಲಿ 400. ಇದು ಯಾವ type ಆದರೂ ಆಗಬಹುದು."}),
        ("KeyError", {
            "en": "The error when you look up a key the dictionary doesn't have.",
            "hi": "जब dictionary में न होने वाली key ढूँढें तब आने वाली error।",
            "kn": "Dictionary ನಲ್ಲಿ ಇಲ್ಲದ key ಹುಡುಕಿದಾಗ ಬರುವ error."}),
        ("get()", {
            "en": "Looks up a key safely: d.get(key, default) returns the default instead of a KeyError.",
            "hi": "Key को सुरक्षित ढूँढता है: d.get(key, default) KeyError की जगह default देता है।",
            "kn": "Key ಅನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಹುಡುಕುತ್ತೆ: d.get(key, default) KeyError ಬದಲು default ಕೊಡುತ್ತೆ."}),
    ],
    "3-3": [
        ("Method", {
            "en": "A function that belongs to a value, written after a dot: queue.append(\"Anil\").",
            "hi": "किसी value का अपना function, dot के बाद लिखा जाता है: queue.append(\"Anil\")।",
            "kn": "ಒಂದು value ಗೆ ಸೇರಿದ function, dot ನಂತರ ಬರೆಯುತ್ತಾರೆ: queue.append(\"Anil\")."}),
        ("append()", {
            "en": "Adds one item at the end of a list.",
            "hi": "List के आखिर में एक item जोड़ता है।",
            "kn": "List ನ ಕೊನೆಗೆ ಒಂದು item ಸೇರಿಸುತ್ತೆ."}),
        ("remove()", {
            "en": "Deletes the first item with a given value. ValueError if the value isn't there.",
            "hi": "दी गई value वाला पहला item हटाता है। Value न हो तो ValueError।",
            "kn": "ಕೊಟ್ಟ value ಇರುವ ಮೊದಲ item ತೆಗೆಯುತ್ತೆ. Value ಇಲ್ಲದಿದ್ದರೆ ValueError."}),
        ("pop()", {
            "en": "Removes an item and gives it back: the last one by default, or pop(i) for index i.",
            "hi": "Item हटाकर वापस देता है: default में आखिरी, या index i के लिए pop(i)।",
            "kn": "Item ತೆಗೆದು ಹಿಂದೆ ಕೊಡುತ್ತೆ: default ಆಗಿ ಕೊನೆಯದು, ಅಥವಾ index i ಗೆ pop(i)."}),
        ("sort()", {
            "en": "Sorts a list in place and returns None.",
            "hi": "List को उसी में sort करता है और None लौटाता है।",
            "kn": "List ಅನ್ನು ಅದರಲ್ಲೇ sort ಮಾಡಿ None ಕೊಡುತ್ತೆ."}),
        ("sorted()", {
            "en": "Returns a new sorted list and leaves the original unchanged.",
            "hi": "नई sorted list लौटाता है और original को वैसा ही छोड़ता है।",
            "kn": "ಹೊಸ sorted list ಕೊಡುತ್ತೆ, original ಅನ್ನು ಹಾಗೇ ಬಿಡುತ್ತೆ."}),
    ],
    "3-4": [
        ("NumPy", {
            "en": "Numerical Python: the library for fast maths on arrays. Loaded with import numpy as np.",
            "hi": "Numerical Python: arrays पर तेज़ maths की library। import numpy as np से load होती है।",
            "kn": "Numerical Python: arrays ಮೇಲೆ ವೇಗದ maths ಮಾಡುವ library. import numpy as np ಇಂದ load ಆಗುತ್ತೆ."}),
        ("Array", {
            "en": "NumPy's collection of values of one type, made with np.array(). Maths on it works on every item.",
            "hi": "एक type की values का NumPy collection, np.array() से बनता है। इस पर maths हर item पर चलता है।",
            "kn": "ಒಂದೇ type ನ values ಇರುವ NumPy collection, np.array() ಇಂದ ಮಾಡುತ್ತಾರೆ. ಇದರ ಮೇಲಿನ maths ಪ್ರತಿ item ಮೇಲೂ ಆಗುತ್ತೆ."}),
        ("Vectorised", {
            "en": "Done on every item of an array at once, with no loop: doses / 1000.",
            "hi": "Array के हर item पर एक साथ, बिना loop के: doses / 1000।",
            "kn": "Array ನ ಪ್ರತಿ item ಮೇಲೆ ಒಂದೇ ಸಲ, loop ಇಲ್ಲದೆ: doses / 1000."}),
        ("Mean", {
            "en": "The average: the total divided by the number of values. arr.mean() in NumPy.",
            "hi": "Average: कुल जोड़ भाग values की संख्या। NumPy में arr.mean()।",
            "kn": "Average: ಒಟ್ಟು ಮೊತ್ತ ಭಾಗಿಸು values ಸಂಖ್ಯೆ. NumPy ನಲ್ಲಿ arr.mean()."}),
        ("Standard deviation", {
            "en": "How spread out the values are around the mean. arr.std(); small means consistent readings.",
            "hi": "Values mean के आसपास कितनी फैली हैं। arr.std(); छोटा मतलब readings एक जैसी हैं।",
            "kn": "Values mean ಸುತ್ತ ಎಷ್ಟು ಹರಡಿವೆ. arr.std(); ಕಡಿಮೆ ಅಂದ್ರೆ readings ಒಂದೇ ತರಹ ಇವೆ."}),
        ("Boolean mask", {
            "en": "An array of True and False from a condition; arr[mask] keeps the True items.",
            "hi": "Condition से बना True और False का array; arr[mask] सिर्फ़ True वाले items रखता है।",
            "kn": "Condition ಇಂದ ಬರುವ True ಮತ್ತು False ನ array; arr[mask] True items ಮಾತ್ರ ಉಳಿಸುತ್ತೆ."}),
    ],
    "3-5": [
        ("CSV", {
            "en": "Comma-Separated Values: a plain-text table, one record per line, values separated by commas.",
            "hi": "Comma-Separated Values: plain text की table, हर line में एक record, values commas से अलग।",
            "kn": "Comma-Separated Values: plain text table, ಪ್ರತಿ line ನಲ್ಲಿ ಒಂದು record, values commas ಇಂದ ಬೇರೆ."}),
        ("Header", {
            "en": "The first line of a CSV file, with the column names, like drug,strips.",
            "hi": "CSV file की पहली line, जिसमें columns के नाम होते हैं, जैसे drug,strips।",
            "kn": "CSV file ನ ಮೊದಲ line, columns ಹೆಸರುಗಳು ಇರುತ್ತವೆ, drug,strips ತರಹ."}),
        ("File mode", {
            "en": "How a file is opened: \"r\" to read, \"w\" to write (erases first), \"a\" to add at the end.",
            "hi": "File कैसे खुलती है: \"r\" पढ़ने, \"w\" लिखने (पहले मिटाकर), \"a\" आखिर में जोड़ने के लिए।",
            "kn": "File ಹೇಗೆ open ಆಗುತ್ತೆ: \"r\" ಓದಲು, \"w\" ಬರೆಯಲು (ಮೊದಲು ಅಳಿಸಿ), \"a\" ಕೊನೆಗೆ ಸೇರಿಸಲು."}),
        ("with", {
            "en": "with open(...) as f: opens a file and closes it automatically when the block ends.",
            "hi": "with open(...) as f: file खोलता है और block खत्म होते ही उसे अपने आप बंद करता है।",
            "kn": "with open(...) as f: file open ಮಾಡಿ, block ಮುಗಿದಾಗ ತಾನಾಗೇ close ಮಾಡುತ್ತೆ."}),
        ("csv.reader", {
            "en": "Reads a CSV file and gives each row as a list of strings.",
            "hi": "CSV file पढ़कर हर row को strings की list के रूप में देता है।",
            "kn": "CSV file ಓದಿ ಪ್ರತಿ row ಅನ್ನು strings ನ list ಆಗಿ ಕೊಡುತ್ತೆ."}),
        ("csv.DictReader", {
            "en": "Reads a CSV file and gives each row as a dictionary, using the header names as keys.",
            "hi": "CSV file पढ़कर हर row को dictionary के रूप में देता है, header के नाम keys बनते हैं।",
            "kn": "CSV file ಓದಿ ಪ್ರತಿ row ಅನ್ನು dictionary ಆಗಿ ಕೊಡುತ್ತೆ, header ಹೆಸರುಗಳು keys ಆಗುತ್ತವೆ."}),
    ],
    "3-6": [
        ("Structured data", {
            "en": "Data organised as records that all have the same fields, like a table.",
            "hi": "ऐसे records में रखा data जिनके fields एक जैसे हों, table की तरह।",
            "kn": "ಒಂದೇ fields ಇರುವ records ಆಗಿ ಜೋಡಿಸಿದ data, table ತರಹ."}),
        ("Record", {
            "en": "One row of a dataset: one patient, one visit or one report.",
            "hi": "Dataset की एक row: एक patient, एक visit या एक report।",
            "kn": "Dataset ನ ಒಂದು row: ಒಬ್ಬ patient, ಒಂದು visit ಅಥವಾ ಒಂದು report."}),
        ("Field", {
            "en": "One column of a dataset, like age or sugar. In Python, a key of each record's dictionary.",
            "hi": "Dataset का एक column, जैसे age या sugar। Python में हर record की dictionary की एक key।",
            "kn": "Dataset ನ ಒಂದು column, age ಅಥವಾ sugar ತರಹ. Python ನಲ್ಲಿ ಪ್ರತಿ record dictionary ನ ಒಂದು key."}),
        ("Missing value", {
            "en": "A field with no data recorded: None in Python, a blank cell in Excel.",
            "hi": "जिस field में data दर्ज न हो: Python में None, Excel में खाली cell।",
            "kn": "Data ದಾಖಲಾಗದ field: Python ನಲ್ಲಿ None, Excel ನಲ್ಲಿ ಖಾಲಿ cell."}),
        ("Data dictionary", {
            "en": "A list of every field with its name, type, unit and allowed values.",
            "hi": "हर field की list, उसके नाम, type, unit और allowed values के साथ।",
            "kn": "ಪ್ರತಿ field ನ ಹೆಸರು, type, unit ಮತ್ತು allowed values ಇರುವ list."}),
        ("De-identification", {
            "en": "Removing names, phone numbers and other identifiers so a record can't be traced to a person.",
            "hi": "नाम, phone number और दूसरी पहचान हटाना ताकि record किसी व्यक्ति तक न पहुँचे।",
            "kn": "Record ಒಬ್ಬ ವ್ಯಕ್ತಿಗೆ ಸಂಬಂಧಿಸದಂತೆ ಹೆಸರು, phone number ಮತ್ತು ಇತರ ಗುರುತುಗಳನ್ನು ತೆಗೆಯುವುದು."}),
    ],
    "3-7": [
        ("Batch", {
            "en": "One lot of a product made together, with its own batch number, tested before release.",
            "hi": "एक साथ बना product का एक lot, अपने batch number के साथ, release से पहले test होता है।",
            "kn": "ಒಟ್ಟಿಗೆ ತಯಾರಾದ product ನ ಒಂದು lot, ತನ್ನದೇ batch number ಜೊತೆ, release ಮುಂಚೆ test ಆಗುತ್ತೆ."}),
        ("Assay", {
            "en": "The test of how much drug a tablet contains, as a % of the amount on the label.",
            "hi": "Tablet में कितनी drug है उसका test, label पर लिखी मात्रा के % में।",
            "kn": "Tablet ನಲ್ಲಿ ಎಷ್ಟು drug ಇದೆ ಎಂಬ test, label ಮೇಲಿನ ಪ್ರಮಾಣದ % ಆಗಿ."}),
        ("Dissolution test", {
            "en": "Measures how much of the drug comes out of a tablet into liquid in a set time.",
            "hi": "तय समय में tablet से कितनी drug liquid में निकलती है, यह मापता है।",
            "kn": "ನಿಗದಿತ ಸಮಯದಲ್ಲಿ tablet ಇಂದ ಎಷ್ಟು drug liquid ಗೆ ಬರುತ್ತೆ ಅಂತ ಅಳೆಯುತ್ತೆ."}),
        ("Specification", {
            "en": "The limits a product must meet to be released, like assay 95% to 105%.",
            "hi": "Release होने के लिए product को जो limits पूरी करनी हैं, जैसे assay 95% से 105%।",
            "kn": "Release ಆಗಲು product ಪೂರೈಸಬೇಕಾದ limits, assay 95% ಇಂದ 105% ತರಹ."}),
        ("Data pipeline", {
            "en": "The steps data goes through: read, convert, check, summarise, report.",
            "hi": "वे steps जिनसे data गुज़रता है: पढ़ना, convert, check, सार, report।",
            "kn": "Data ಹಾದುಹೋಗುವ ಹಂತಗಳು: ಓದು, convert, check, ಸಾರಾಂಶ, report."}),
    ],
    "4-1": [
        ("pandas", {
            "en": "A Python library for working with tables of data: reading them, cleaning them and summarising them.",
            "hi": "Data की tables के साथ काम करने की Python library: पढ़ना, साफ़ करना और सार निकालना।",
            "kn": "Data ದ tables ಜೊತೆ ಕೆಲಸ ಮಾಡುವ Python library: ಓದುವುದು, ಸ್ವಚ್ಛ ಮಾಡುವುದು ಮತ್ತು ಸಾರಾಂಶ ತೆಗೆಯುವುದು."}),
        ("Series", {
            "en": "One column of data in which every value has a label. All the values are of one type.",
            "hi": "Data का एक column, जिसमें हर value का एक label होता है। सारी values एक ही type की होती हैं।",
            "kn": "Data ದ ಒಂದು column, ಇದರಲ್ಲಿ ಪ್ರತಿ value ಗೂ ಒಂದು label ಇರುತ್ತೆ. ಎಲ್ಲಾ values ಒಂದೇ type ನವು."}),
        ("Index", {
            "en": "The labels attached to the values of a Series, or to the rows of a DataFrame.",
            "hi": "Series की values, या DataFrame की rows के साथ लगे labels।",
            "kn": "Series ನ values ಗೆ, ಅಥವಾ DataFrame ನ rows ಗೆ ಅಂಟಿಕೊಂಡಿರುವ labels."}),
        ("DataFrame", {
            "en": "A table in pandas: rows labelled by the index, columns labelled by name. Each column is a Series.",
            "hi": "pandas में एक table: rows पर index के labels, columns पर नाम। हर column एक Series है।",
            "kn": "pandas ನಲ್ಲಿ ಒಂದು table: rows ಗೆ index ನ labels, columns ಗೆ ಹೆಸರು. ಪ್ರತಿ column ಒಂದು Series."}),
        ("Shape", {
            "en": "The size of a table, written as (number of rows, number of columns).",
            "hi": "Table का आकार, (rows की संख्या, columns की संख्या) के रूप में।",
            "kn": "Table ನ ಗಾತ್ರ, (rows ಸಂಖ್ಯೆ, columns ಸಂಖ್ಯೆ) ಆಗಿ."}),
    ],
    "4-2": [
        ("Delimiter", {
            "en": "The character that separates the values on each line of a data file: a comma, a semicolon or a tab.",
            "hi": "Data file की हर line में values को अलग करने वाला character: comma, semicolon या tab।",
            "kn": "Data file ನ ಪ್ರತಿ line ನಲ್ಲಿ values ಅನ್ನು ಬೇರ್ಪಡಿಸುವ character: comma, semicolon ಅಥವಾ tab."}),
        ("Tab-separated file", {
            "en": "A text file whose values are separated by tabs instead of commas. Many lab instruments save data this way.",
            "hi": "ऐसी text file जिसमें values comma की जगह tab से अलग होती हैं। कई lab instruments data ऐसे ही save करते हैं।",
            "kn": "Values comma ಬದಲು tab ಇಂದ ಬೇರ್ಪಟ್ಟಿರುವ text file. ಹಲವು lab instruments data ಅನ್ನು ಹೀಗೇ save ಮಾಡುತ್ತವೆ."}),
        ("Workbook", {
            "en": "One Excel file (.xlsx). It can hold one or more sheets.",
            "hi": "एक Excel file (.xlsx)। इसमें एक या ज़्यादा sheets हो सकती हैं।",
            "kn": "ಒಂದು Excel file (.xlsx). ಇದರಲ್ಲಿ ಒಂದು ಅಥವಾ ಹೆಚ್ಚು sheets ಇರಬಹುದು."}),
        ("Sheet", {
            "en": "One tab inside an Excel workbook, holding one table, like the March or April orders.",
            "hi": "Excel workbook के अंदर एक tab, जिसमें एक table होती है, जैसे March या April के orders।",
            "kn": "Excel workbook ಒಳಗಿನ ಒಂದು tab, ಒಂದು table ಇರುವಂಥದ್ದು, March ಅಥವಾ April orders ತರಹ."}),
        ("openpyxl", {
            "en": "The library pandas uses to read and write .xlsx Excel files. Install it once with pip install openpyxl.",
            "hi": "वह library जिससे pandas .xlsx Excel files पढ़ता और लिखता है। एक बार pip install openpyxl से install कीजिए।",
            "kn": ".xlsx Excel files ಓದಲು ಮತ್ತು ಬರೆಯಲು pandas ಬಳಸುವ library. ಒಮ್ಮೆ pip install openpyxl ಇಂದ install ಮಾಡಿ."}),
    ],
    "4-3": [
        ("head() and tail()", {
            "en": "Methods that show the first or last rows of a DataFrame: 5 unless you give a number.",
            "hi": "DataFrame की पहली या आखिरी rows दिखाने वाले methods: number न दें तो 5।",
            "kn": "DataFrame ನ ಮೊದಲ ಅಥವಾ ಕೊನೆಯ rows ತೋರಿಸುವ methods: number ಕೊಡದಿದ್ದರೆ 5."}),
        ("dtype", {
            "en": "The type of the values in a column: object (text), int64 (whole numbers) or float64 (decimals).",
            "hi": "Column की values का type: object (text), int64 (पूर्ण संख्याएँ) या float64 (दशमलव)।",
            "kn": "Column ನ values ನ type: object (text), int64 (ಪೂರ್ಣ ಸಂಖ್ಯೆಗಳು) ಅಥವಾ float64 (ದಶಮಾಂಶ)."}),
        ("info()", {
            "en": "Prints a DataFrame's rows, and every column's name, non-null count and type, on one screen.",
            "hi": "DataFrame की rows, और हर column का नाम, non-null count और type, एक screen पर print करता है।",
            "kn": "DataFrame ನ rows, ಮತ್ತು ಪ್ರತಿ column ನ ಹೆಸರು, non-null count ಮತ್ತು type ಅನ್ನು ಒಂದೇ screen ನಲ್ಲಿ print ಮಾಡುತ್ತೆ."}),
        ("describe()", {
            "en": "Gives count, mean, standard deviation, min, quartiles and max for every number column.",
            "hi": "हर number column का count, mean, standard deviation, min, quartiles और max देता है।",
            "kn": "ಪ್ರತಿ number column ನ count, mean, standard deviation, min, quartiles ಮತ್ತು max ಕೊಡುತ್ತೆ."}),
        ("value_counts()", {
            "en": "Counts how many times each different value appears in a column, like batches per drug.",
            "hi": "गिनता है कि column में हर अलग value कितनी बार आती है, जैसे हर drug के batches।",
            "kn": "Column ನಲ್ಲಿ ಪ್ರತಿ ಬೇರೆ value ಎಷ್ಟು ಸಲ ಬರುತ್ತೆ ಅಂತ ಎಣಿಸುತ್ತೆ, ಪ್ರತಿ drug ನ batches ತರಹ."}),
        ("NaN", {
            "en": "\"Not a Number\": how pandas marks a missing value, such as an empty cell in the file.",
            "hi": "\"Not a Number\": pandas missing value को ऐसे दिखाता है, जैसे file का खाली cell।",
            "kn": "\"Not a Number\": pandas missing value ಅನ್ನು ಹೀಗೆ ಗುರುತಿಸುತ್ತೆ, file ನ ಖಾಲಿ cell ತರಹ."}),
    ],
    "4-4": [
        ("Data cleaning", {
            "en": "Fixing a table's problems in code: duplicates, untidy text, wrong types and missing values.",
            "hi": "Table की problems को code से ठीक करना: duplicates, बिखरा text, गलत types और missing values।",
            "kn": "Table ನ problems ಅನ್ನು code ಇಂದ ಸರಿಪಡಿಸುವುದು: duplicates, ಅಸ್ತವ್ಯಸ್ತ text, ತಪ್ಪು types ಮತ್ತು missing values."}),
        ("drop_duplicates()", {
            "en": "Returns the table without rows that are exact copies of an earlier row.",
            "hi": "ऐसी rows के बिना table लौटाता है जो किसी पिछली row की हूबहू copy हैं।",
            "kn": "ಹಿಂದಿನ row ನ ನಿಖರ copy ಆಗಿರುವ rows ಇಲ್ಲದ table ಕೊಡುತ್ತೆ."}),
        (".str", {
            "en": "Runs a string method, like strip() or title(), on every value of a text column.",
            "hi": "Text column की हर value पर कोई string method चलाता है, जैसे strip() या title()।",
            "kn": "Text column ನ ಪ್ರತಿ value ಮೇಲೆ strip() ಅಥವಾ title() ತರಹದ string method ನಡೆಸುತ್ತೆ."}),
        ("pd.to_numeric()", {
            "en": "Converts a column to numbers; with errors=\"coerce\", anything that is not a number becomes NaN.",
            "hi": "Column को numbers में बदलता है; errors=\"coerce\" के साथ जो number नहीं वह NaN बन जाता है।",
            "kn": "Column ಅನ್ನು numbers ಆಗಿ ಬದಲಿಸುತ್ತೆ; errors=\"coerce\" ಜೊತೆ number ಅಲ್ಲದ್ದು NaN ಆಗುತ್ತೆ."}),
        ("dropna()", {
            "en": "Returns the table without rows that have missing values; subset limits it to chosen columns.",
            "hi": "Missing values वाली rows के बिना table लौटाता है; subset इसे चुने columns तक सीमित करता है।",
            "kn": "Missing values ಇರುವ rows ಇಲ್ಲದ table ಕೊಡುತ್ತೆ; subset ಅದನ್ನು ಆಯ್ದ columns ಗೆ ಸೀಮಿತಗೊಳಿಸುತ್ತೆ."}),
        ("fillna()", {
            "en": "Replaces missing values with a value you give, such as 0 or the column's median.",
            "hi": "Missing values को आपकी दी value से बदलता है, जैसे 0 या column का median।",
            "kn": "Missing values ಅನ್ನು ನೀವು ಕೊಡುವ value ಇಂದ ಬದಲಿಸುತ್ತೆ, 0 ಅಥವಾ column ನ median ತರಹ."}),
    ],
    "4-5": [
        ("Boolean mask", {
            "en": "A column of True and False, one per row, made by a condition such as qc[\"assay\"] < 95.",
            "hi": "True और False का column, हर row के लिए एक, qc[\"assay\"] < 95 जैसी condition से बना।",
            "kn": "ಪ್ರತಿ row ಗೆ ಒಂದು True ಅಥವಾ False ಇರುವ column, qc[\"assay\"] < 95 ತರಹದ condition ಇಂದ ಮಾಡಿದ್ದು."}),
        ("Filtering", {
            "en": "Keeping only the rows where a condition is True: df[condition].",
            "hi": "सिर्फ़ वे rows रखना जहाँ condition True है: df[condition]।",
            "kn": "Condition True ಆಗಿರುವ rows ಅನ್ನು ಮಾತ್ರ ಉಳಿಸುವುದು: df[condition]."}),
        ("& | ~", {
            "en": "and, or, not for masks. Each condition goes in its own round brackets.",
            "hi": "Masks के लिए and, or, not। हर condition अपने round brackets में।",
            "kn": "Masks ಗಾಗಿ and, or, not. ಪ್ರತಿ condition ತನ್ನದೇ round brackets ನಲ್ಲಿ."}),
        ("between()", {
            "en": "True where a value is inside a range, both ends included, like a specification limit.",
            "hi": "जहाँ value range के अंदर हो वहाँ True, दोनों सिरे शामिल, specification limit की तरह।",
            "kn": "Value range ಒಳಗಿದ್ದಲ್ಲಿ True, ಎರಡೂ ತುದಿ ಸೇರಿ, specification limit ತರಹ."}),
        ("isin()", {
            "en": "True where a value is one of the items in a list, such as a list of drug names.",
            "hi": "जहाँ value list की किसी item के बराबर हो वहाँ True, जैसे drug names की list।",
            "kn": "Value list ನ ಯಾವುದಾದರೂ item ಆಗಿದ್ದಲ್ಲಿ True, drug names ನ list ತರಹ."}),
        (".loc", {
            "en": "Selects rows and columns by label or mask; with = it changes those values in the table.",
            "hi": "Label या mask से rows और columns चुनता है; = के साथ table में वे values बदलता है।",
            "kn": "Label ಅಥವಾ mask ಇಂದ rows ಮತ್ತು columns ಆಯ್ಕೆ ಮಾಡುತ್ತೆ; = ಜೊತೆ table ನಲ್ಲಿ ಆ values ಬದಲಿಸುತ್ತೆ."}),
    ],
    "4-6": [
        ("groupby()", {
            "en": "Splits a table's rows into groups that share a value, so a calculation can be done for each group.",
            "hi": "Table की rows को एक जैसी value वाले groups में बाँटता है, ताकि हर group के लिए calculation हो सके।",
            "kn": "Table ನ rows ಅನ್ನು ಒಂದೇ value ಇರುವ groups ಆಗಿ ವಿಭಜಿಸುತ್ತೆ, ಪ್ರತಿ group ಗೆ calculation ಮಾಡಲು."}),
        ("Aggregation", {
            "en": "Reducing many values to one summary number, such as a mean, a count or a maximum.",
            "hi": "कई values को एक summary number में बदलना, जैसे mean, count या maximum।",
            "kn": "ಹಲವು values ಅನ್ನು ಒಂದು summary number ಆಗಿ ಇಳಿಸುವುದು, mean, count ಅಥವಾ maximum ತರಹ."}),
        ("agg()", {
            "en": "Works out several statistics for each group at once, one column per statistic.",
            "hi": "हर group के लिए कई statistics एक साथ निकालता है, हर statistic का एक column।",
            "kn": "ಪ್ರತಿ group ಗೆ ಹಲವು statistics ಅನ್ನು ಒಟ್ಟಿಗೆ ಲೆಕ್ಕ ಹಾಕುತ್ತೆ, ಪ್ರತಿ statistic ಗೆ ಒಂದು column."}),
        ("size()", {
            "en": "After groupby, the number of rows in each group.",
            "hi": "groupby के बाद, हर group में rows की संख्या।",
            "kn": "groupby ನಂತರ, ಪ್ರತಿ group ನಲ್ಲಿರುವ rows ಸಂಖ್ಯೆ."}),
        ("Pivot table", {
            "en": "A grid that summarises one column for every combination of two others, one as rows and one as columns.",
            "hi": "एक grid जो दो columns के हर combination के लिए एक column summarise करता है, एक rows में और एक columns में।",
            "kn": "ಇನ್ನೆರಡು columns ನ ಪ್ರತಿ combination ಗೆ ಒಂದು column ಅನ್ನು summarise ಮಾಡುವ grid, ಒಂದು rows ಆಗಿ ಮತ್ತೊಂದು columns ಆಗಿ."}),
        ("sort_values()", {
            "en": "Puts values in order, smallest first; ascending=False puts the largest first.",
            "hi": "Values को क्रम में रखता है, सबसे छोटी पहले; ascending=False सबसे बड़ी पहले रखता है।",
            "kn": "Values ಅನ್ನು ಕ್ರಮದಲ್ಲಿ ಇಡುತ್ತೆ, ಚಿಕ್ಕದು ಮೊದಲು; ascending=False ದೊಡ್ಡದನ್ನು ಮೊದಲು ಇಡುತ್ತೆ."}),
    ],
    "5-1": [
        ("Matplotlib", {
            "en": "The Python library for drawing charts. Its pyplot module is imported as plt.",
            "hi": "Charts बनाने की Python library। इसका pyplot module plt नाम से import होता है।",
            "kn": "Charts ಬರೆಯುವ Python library. ಇದರ pyplot module ಅನ್ನು plt ಎಂದು import ಮಾಡುತ್ತಾರೆ."}),
        ("Line plot", {
            "en": "A chart that puts a point at each (x, y) pair and joins the points in order, to show a trend.",
            "hi": "Chart जो हर (x, y) जोड़ी पर एक point रखता है और points को क्रम से जोड़ता है, trend दिखाने के लिए।",
            "kn": "ಪ್ರತಿ (x, y) ಜೋಡಿಗೆ ಒಂದು point ಇಟ್ಟು, points ಅನ್ನು ಕ್ರಮವಾಗಿ ಜೋಡಿಸುವ chart, trend ತೋರಿಸಲು."}),
        ("plt.plot()", {
            "en": "Draws a line plot: plt.plot(x, y), with x and y of the same length.",
            "hi": "Line plot बनाता है: plt.plot(x, y), x और y की length बराबर।",
            "kn": "Line plot ಬರೆಯುತ್ತೆ: plt.plot(x, y), x ಮತ್ತು y ಒಂದೇ length."}),
        ("Marker", {
            "en": "The symbol drawn at each measured point, set with marker=, e.g. \"o\" for a circle.",
            "hi": "हर measured point पर बना symbol, marker= से, जैसे circle के लिए \"o\"।",
            "kn": "ಪ್ರತಿ measured point ನಲ್ಲಿ ಬರೆಯುವ symbol, marker= ಮೂಲಕ, ಉದಾ. circle ಗೆ \"o\"."}),
        ("Legend", {
            "en": "The key that says which line is which. Give each line a label=, then call plt.legend().",
            "hi": "Key जो बताती है कौन-सी line कौन-सी है। हर line को label= दें, फिर plt.legend()।",
            "kn": "ಯಾವ line ಯಾವುದು ಎಂದು ಹೇಳುವ key. ಪ್ರತಿ line ಗೆ label= ಕೊಟ್ಟು, plt.legend() ಕರೆಯಿರಿ."}),
        ("plt.axhline()", {
            "en": "Draws a horizontal line across the chart at a y value, used to show a limit.",
            "hi": "किसी y value पर chart के आर-पार horizontal line, limit दिखाने के लिए।",
            "kn": "ಒಂದು y value ನಲ್ಲಿ chart ಅಡ್ಡಲಾಗಿ horizontal line, limit ತೋರಿಸಲು."}),
    ],
    "5-2": [
        ("Histogram", {
            "en": "A chart of how one measurement is spread: the range is cut into bins, and each bar counts the values in its bin.",
            "hi": "एक measurement कैसे फैली है उसका chart: range को bins में काटा जाता है, और हर bar अपने bin की values गिनता है।",
            "kn": "ಒಂದು measurement ಹೇಗೆ ಹರಡಿದೆ ಎಂಬ chart: range ಅನ್ನು bins ಆಗಿ ಕತ್ತರಿಸಿ, ಪ್ರತಿ bar ತನ್ನ bin ನ values ಎಣಿಸುತ್ತೆ."}),
        ("Bins", {
            "en": "The equal slices a histogram cuts the range into. bins=6 makes six; bins=range(244, 258, 2) sets the edges.",
            "hi": "वे बराबर हिस्से जिनमें histogram range को काटता है। bins=6 से छह; bins=range(244, 258, 2) edges तय करता है।",
            "kn": "Histogram range ಅನ್ನು ಕತ್ತರಿಸುವ ಸಮ ಭಾಗಗಳು. bins=6 ಆರು ಮಾಡುತ್ತೆ; bins=range(244, 258, 2) edges ನಿಗದಿ ಮಾಡುತ್ತೆ."}),
        ("Scatter plot", {
            "en": "One unjoined dot per item at its (x, y), to see whether two measurements move together.",
            "hi": "हर item का उसके (x, y) पर एक अलग dot, यह देखने के लिए कि दो measurements साथ बदलती हैं या नहीं।",
            "kn": "ಪ್ರತಿ item ಗೆ ಅದರ (x, y) ನಲ್ಲಿ ಜೋಡಿಸದ ಒಂದು dot, ಎರಡು measurements ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ ಎಂದು ನೋಡಲು."}),
        ("Correlation", {
            "en": "A number from -1 to +1 for how closely two measurements follow a straight line together. It does not prove cause.",
            "hi": "-1 से +1 तक का number जो बताता है दो measurements कितनी करीबी से साथ में सीधी line पर चलती हैं। यह cause साबित नहीं करता।",
            "kn": "ಎರಡು measurements ಎಷ್ಟು ಹತ್ತಿರವಾಗಿ ಜೊತೆಗೆ ನೇರ line ಅನುಸರಿಸುತ್ತವೆ ಎಂಬ -1 ಇಂದ +1 ರ number. ಇದು cause ಸಾಬೀತು ಮಾಡುವುದಿಲ್ಲ."}),
        ("Box plot", {
            "en": "A summary of a group: median line, a box from Q1 to Q3, whiskers, and outliers as circles. Good for comparing groups.",
            "hi": "एक group का सार: median line, Q1 से Q3 तक box, whiskers, और outliers circles की तरह। Groups की तुलना के लिए अच्छा।",
            "kn": "ಒಂದು group ನ ಸಾರಾಂಶ: median line, Q1 ಇಂದ Q3 ವರೆಗೆ box, whiskers, ಮತ್ತು outliers circles ಆಗಿ. Groups ಹೋಲಿಸಲು ಒಳ್ಳೆಯದು."}),
        ("Quartiles", {
            "en": "The three values that cut sorted data into four equal parts: Q1, the median and Q3. IQR = Q3 - Q1.",
            "hi": "वे तीन values जो sorted data को चार बराबर हिस्सों में काटती हैं: Q1, median और Q3। IQR = Q3 - Q1।",
            "kn": "Sorted data ಅನ್ನು ನಾಲ್ಕು ಸಮ ಭಾಗಗಳಾಗಿ ಕತ್ತರಿಸುವ ಮೂರು values: Q1, median ಮತ್ತು Q3. IQR = Q3 - Q1."}),
        ("Outlier", {
            "en": "A value more than 1.5 x IQR beyond the box. It is investigated, never deleted.",
            "hi": "Box से 1.5 x IQR से ज़्यादा दूर की value। इसकी जाँच होती है, इसे कभी delete नहीं किया जाता।",
            "kn": "Box ಇಂದ 1.5 x IQR ಗಿಂತ ಹೆಚ್ಚು ದೂರದ value. ಇದನ್ನು ತನಿಖೆ ಮಾಡಲಾಗುತ್ತೆ, ಎಂದೂ delete ಮಾಡುವುದಿಲ್ಲ."}),
    ],
    "5-3": [
        ("Axis label", {
            "en": "The name of what an axis measures, with its unit, set with plt.xlabel() and plt.ylabel().",
            "hi": "Axis क्या measure करती है उसका नाम, unit के साथ, plt.xlabel() और plt.ylabel() से।",
            "kn": "Axis ಏನನ್ನು measure ಮಾಡುತ್ತೆ ಎಂಬ ಹೆಸರು, unit ಜೊತೆ, plt.xlabel() ಮತ್ತು plt.ylabel() ಇಂದ."}),
        ("plt.ylim()", {
            "en": "Sets the range of the y axis, e.g. plt.ylim(0, 200). plt.xlim() does the same for x.",
            "hi": "y axis की range तय करता है, जैसे plt.ylim(0, 200)। plt.xlim() x के लिए यही करता है।",
            "kn": "y axis ನ range ನಿಗದಿ ಮಾಡುತ್ತೆ, ಉದಾ. plt.ylim(0, 200). plt.xlim() x ಗೆ ಇದನ್ನೇ ಮಾಡುತ್ತೆ."}),
        ("Annotation", {
            "en": "A note on a chart that points at one place, drawn with plt.annotate(), often with an arrow.",
            "hi": "Chart पर एक note जो किसी एक जगह की ओर इशारा करता है, plt.annotate() से, अक्सर arrow के साथ।",
            "kn": "Chart ಮೇಲೆ ಒಂದು ಜಾಗವನ್ನು ತೋರಿಸುವ note, plt.annotate() ಇಂದ, ಸಾಮಾನ್ಯವಾಗಿ arrow ಜೊತೆ."}),
        ("plt.axhspan()", {
            "en": "Shades a horizontal band between two y values, e.g. a target range.",
            "hi": "दो y values के बीच horizontal band को shade करता है, जैसे target range।",
            "kn": "ಎರಡು y values ನಡುವಿನ horizontal band ಅನ್ನು shade ಮಾಡುತ್ತೆ, ಉದಾ. target range."}),
        ("Subplots", {
            "en": "Several charts (axes) in one figure, made with plt.subplots(rows, cols).",
            "hi": "एक figure में कई charts (axes), plt.subplots(rows, cols) से बने।",
            "kn": "ಒಂದು figure ನಲ್ಲಿ ಹಲವು charts (axes), plt.subplots(rows, cols) ಇಂದ ಮಾಡಿದ್ದು."}),
        ("Axes", {
            "en": "One chart inside a figure, with its own x and y axis. Its methods: ax.plot(), ax.set_title(), ax.set_xlabel().",
            "hi": "Figure के अंदर एक chart, अपनी x और y axis के साथ। इसके methods: ax.plot(), ax.set_title(), ax.set_xlabel()।",
            "kn": "Figure ಒಳಗಿನ ಒಂದು chart, ತನ್ನದೇ x ಮತ್ತು y axis ಜೊತೆ. ಇದರ methods: ax.plot(), ax.set_title(), ax.set_xlabel()."}),
    ],
    "5-4": [
        ("Concentration–time curve", {
            "en": "A plot of a drug's plasma concentration against time after a dose: it rises during absorption, peaks, then falls during elimination.",
            "hi": "Dose के बाद समय के सामने drug की plasma concentration का plot: absorption में बढ़ता है, peak पर पहुँचता है, फिर elimination में गिरता है।",
            "kn": "Dose ನಂತರ ಸಮಯದ ಎದುರು drug ನ plasma concentration ನ plot: absorption ನಲ್ಲಿ ಏರುತ್ತೆ, peak ತಲುಪುತ್ತೆ, ನಂತರ elimination ನಲ್ಲಿ ಇಳಿಯುತ್ತೆ."}),
        ("Cmax and Tmax", {
            "en": "Cmax is the highest plasma concentration measured after a dose; Tmax is the time it was reached.",
            "hi": "Cmax dose के बाद मापी गई सबसे ऊँची plasma concentration है; Tmax वह समय जब वह पहुँची।",
            "kn": "Cmax dose ನಂತರ ಅಳೆದ ಅತಿ ಹೆಚ್ಚು plasma concentration; Tmax ಅದು ತಲುಪಿದ ಸಮಯ."}),
        ("Therapeutic window", {
            "en": "The concentration range between the minimum effective concentration (MEC) and the minimum toxic concentration (MTC).",
            "hi": "Minimum effective concentration (MEC) और minimum toxic concentration (MTC) के बीच की concentration range।",
            "kn": "Minimum effective concentration (MEC) ಮತ್ತು minimum toxic concentration (MTC) ನಡುವಿನ concentration range."}),
        ("AUC", {
            "en": "Area under the concentration–time curve: the total exposure of the body to a drug, in units like µg·h/mL.",
            "hi": "Concentration–time curve के नीचे का क्षेत्रफल: शरीर का drug से कुल exposure, µg·h/mL जैसी units में।",
            "kn": "Concentration–time curve ಕೆಳಗಿನ ವಿಸ್ತೀರ್ಣ: ದೇಹಕ್ಕೆ drug ನ ಒಟ್ಟು exposure, µg·h/mL ತರಹದ units ನಲ್ಲಿ."}),
        ("Trapezoidal rule", {
            "en": "A way to work out an area from samples: each strip is (t2 − t1) × (C1 + C2) / 2, and the strips are added up.",
            "hi": "Samples से क्षेत्रफल निकालने का तरीका: हर strip (t2 − t1) × (C1 + C2) / 2 है, और सारी strips जोड़ी जाती हैं।",
            "kn": "Samples ಇಂದ ವಿಸ್ತೀರ್ಣ ಕಂಡುಹಿಡಿಯುವ ವಿಧಾನ: ಪ್ರತಿ strip (t2 − t1) × (C1 + C2) / 2, ಮತ್ತು ಎಲ್ಲ strips ಕೂಡಿಸಲಾಗುತ್ತೆ."}),
        ("Half-life", {
            "en": "The time for the plasma concentration to fall to half, t½ = 0.693 / k, where k is the elimination rate constant.",
            "hi": "Plasma concentration के आधी होने का समय, t½ = 0.693 / k, जहाँ k elimination rate constant है।",
            "kn": "Plasma concentration ಅರ್ಧಕ್ಕೆ ಇಳಿಯುವ ಸಮಯ, t½ = 0.693 / k, ಇಲ್ಲಿ k elimination rate constant."}),
        ("Log scale", {
            "en": "An axis where each equal step multiplies the value, set with plt.yscale(\"log\"); it cannot show 0.",
            "hi": "ऐसी axis जिसमें हर बराबर कदम value को गुणा करता है, plt.yscale(\"log\") से; यह 0 नहीं दिखा सकती।",
            "kn": "ಪ್ರತಿ ಸಮ ಹೆಜ್ಜೆ value ಅನ್ನು ಗುಣಿಸುವ axis, plt.yscale(\"log\") ಇಂದ; ಇದು 0 ತೋರಿಸಲಾರದು."}),
        ("Bioequivalence", {
            "en": "When a generic gives the same AUC and Cmax as the original brand, within accepted limits, across a study's volunteers.",
            "hi": "जब generic, study के volunteers में, मान्य सीमाओं के अंदर original brand जैसा AUC और Cmax देता है।",
            "kn": "Study ಯ volunteers ನಲ್ಲಿ, ಒಪ್ಪಿದ ಮಿತಿಗಳ ಒಳಗೆ, generic original brand ನಷ್ಟೇ AUC ಮತ್ತು Cmax ಕೊಟ್ಟಾಗ."}),
    ],
    "5-5": [
        ("Adverse drug reaction (ADR)", {
            "en": "A harmful, unintended response to a medicine given at a normal dose.",
            "hi": "सामान्य dose पर दी गई दवा की हानिकारक, अनचाही प्रतिक्रिया।",
            "kn": "ಸಾಮಾನ್ಯ dose ನಲ್ಲಿ ಕೊಟ್ಟ ಔಷಧಿಯ ಹಾನಿಕಾರಕ, ಅನಪೇಕ್ಷಿತ ಪ್ರತಿಕ್ರಿಯೆ."}),
        ("Pharmacovigilance", {
            "en": "The science of detecting, assessing and preventing harmful effects of medicines after they reach patients.",
            "hi": "मरीज़ों तक पहुँचने के बाद दवाओं के हानिकारक प्रभावों को पहचानने, आँकने और रोकने का विज्ञान।",
            "kn": "ರೋಗಿಗಳನ್ನು ತಲುಪಿದ ನಂತರ ಔಷಧಿಗಳ ಹಾನಿಕಾರಕ ಪರಿಣಾಮಗಳನ್ನು ಪತ್ತೆ ಹಚ್ಚುವ, ಅಳೆಯುವ ಮತ್ತು ತಡೆಯುವ ವಿಜ್ಞಾನ."}),
        ("PvPI", {
            "en": "Pharmacovigilance Programme of India, run by the Indian Pharmacopoeia Commission; it collects suspected ADR reports through ADR monitoring centres.",
            "hi": "Pharmacovigilance Programme of India, Indian Pharmacopoeia Commission द्वारा चलाया जाता है; यह ADR monitoring centres के ज़रिए suspected ADR reports इकट्ठा करता है।",
            "kn": "Pharmacovigilance Programme of India, Indian Pharmacopoeia Commission ನಡೆಸುತ್ತೆ; ಇದು ADR monitoring centres ಮೂಲಕ suspected ADR reports ಸಂಗ್ರಹಿಸುತ್ತೆ."}),
        ("Bar chart", {
            "en": "A chart with one bar per category, its length showing the value: plt.bar() for vertical bars, plt.barh() for horizontal.",
            "hi": "हर category के लिए एक bar वाला chart, जिसकी लंबाई value दिखाती है: खड़ी bars के लिए plt.bar(), आड़ी के लिए plt.barh()।",
            "kn": "ಪ್ರತಿ category ಗೆ ಒಂದು bar ಇರುವ chart, ಅದರ ಉದ್ದ value ತೋರಿಸುತ್ತೆ: ನಿಂತ bars ಗೆ plt.bar(), ಅಡ್ಡ bars ಗೆ plt.barh()."}),
        ("Reporting rate", {
            "en": "Reports divided by how often a drug was used, e.g. reports / prescriptions × 1000 = reports per 1000 prescriptions.",
            "hi": "Reports को drug के use से भाग देना, जैसे reports / prescriptions × 1000 = हर 1000 prescriptions पर reports।",
            "kn": "Reports ಅನ್ನು drug ಬಳಕೆಯಿಂದ ಭಾಗಿಸುವುದು, ಉದಾ. reports / prescriptions × 1000 = ಪ್ರತಿ 1000 prescriptions ಗೆ reports."}),
        ("Grouped bar chart", {
            "en": "Bars for two or more groups side by side in each category, placed at x - width / 2 and x + width / 2.",
            "hi": "हर category में दो या ज़्यादा groups की bars साथ-साथ, x - width / 2 और x + width / 2 पर।",
            "kn": "ಪ್ರತಿ category ಯಲ್ಲಿ ಎರಡು ಅಥವಾ ಹೆಚ್ಚು groups ನ bars ಪಕ್ಕ ಪಕ್ಕ, x - width / 2 ಮತ್ತು x + width / 2 ರಲ್ಲಿ."}),
        ("Stacked bar chart", {
            "en": "Bars split into parts stacked on top of each other with bottom=, showing a total and how it divides.",
            "hi": "bottom= से एक के ऊपर एक रखे हिस्सों में बँटी bars, जो कुल और उसका बँटवारा दिखाती हैं।",
            "kn": "bottom= ಇಂದ ಒಂದರ ಮೇಲೊಂದು ಇಟ್ಟ ಭಾಗಗಳಾಗಿ ವಿಭಜಿಸಿದ bars, ಒಟ್ಟು ಮತ್ತು ಅದರ ಹಂಚಿಕೆ ತೋರಿಸುತ್ತವೆ."}),
        ("Signal", {
            "en": "In pharmacovigilance, a possible link between a drug and a reaction that is worth investigating; not proof.",
            "hi": "Pharmacovigilance में, drug और reaction के बीच संभावित संबंध जिसकी जाँच होनी चाहिए; सबूत नहीं।",
            "kn": "Pharmacovigilance ನಲ್ಲಿ, drug ಮತ್ತು reaction ನಡುವಿನ ತನಿಖೆಗೆ ಯೋಗ್ಯವಾದ ಸಂಭಾವ್ಯ ಸಂಬಂಧ; ಪುರಾವೆ ಅಲ್ಲ."}),
    ],
    "5-6": [
        ("Dissolution profile", {
            "en": "The % of a tablet's labelled dose released, plotted against time in a dissolution test.",
            "hi": "Dissolution test में tablet की labelled dose का निकला %, समय के सामने plot किया गया।",
            "kn": "Dissolution test ನಲ್ಲಿ tablet ನ labelled dose ನ ಬಿಡುಗಡೆಯಾದ %, ಸಮಯದ ಎದುರು plot ಮಾಡಿದ್ದು."}),
        ("Q value", {
            "en": "The amount of drug, as % of the labelled dose, that should be dissolved by a set time, e.g. Q = 80% at 30 min.",
            "hi": "तय समय तक घुलनी चाहिए drug की मात्रा, labelled dose के % में, जैसे 30 min पर Q = 80%।",
            "kn": "ನಿಗದಿತ ಸಮಯದೊಳಗೆ ಕರಗಬೇಕಾದ drug ಪ್ರಮಾಣ, labelled dose ನ % ಆಗಿ, ಉದಾ. 30 min ನಲ್ಲಿ Q = 80%."}),
        ("Stage S1", {
            "en": "The first stage of a dissolution test: 6 tablets, each of which must release at least Q + 5%; otherwise stage S2 tests 6 more.",
            "hi": "Dissolution test का पहला stage: 6 tablets, हर एक को कम से कम Q + 5% निकालना चाहिए; नहीं तो stage S2 में 6 और test होती हैं।",
            "kn": "Dissolution test ನ ಮೊದಲ stage: 6 tablets, ಪ್ರತಿಯೊಂದೂ ಕನಿಷ್ಠ Q + 5% ಬಿಡುಗಡೆ ಮಾಡಬೇಕು; ಇಲ್ಲದಿದ್ದರೆ stage S2 ನಲ್ಲಿ ಇನ್ನೂ 6 test ಆಗುತ್ತವೆ."}),
        ("Error bar", {
            "en": "A line above and below a point showing the spread, usually one standard deviation, drawn with plt.errorbar(x, y, yerr=sd).",
            "hi": "Point के ऊपर-नीचे फैलाव दिखाने वाली line, आमतौर पर एक standard deviation, plt.errorbar(x, y, yerr=sd) से।",
            "kn": "Point ನ ಮೇಲೆ-ಕೆಳಗೆ ಹರಡುವಿಕೆ ತೋರಿಸುವ line, ಸಾಮಾನ್ಯವಾಗಿ ಒಂದು standard deviation, plt.errorbar(x, y, yerr=sd) ಇಂದ."}),
        ("Sample standard deviation", {
            "en": "The standard deviation of a sample, dividing by n − 1; in NumPy, arr.std(ddof=1).",
            "hi": "Sample का standard deviation, n − 1 से भाग देकर; NumPy में arr.std(ddof=1)।",
            "kn": "Sample ನ standard deviation, n − 1 ಇಂದ ಭಾಗಿಸಿ; NumPy ನಲ್ಲಿ arr.std(ddof=1)."}),
        ("Similarity factor (f2)", {
            "en": "A score from 0 to 100 comparing two dissolution profiles; f2 of 50 or more means similar.",
            "hi": "दो dissolution profiles की तुलना करने वाला 0 से 100 का score; 50 या ज़्यादा का मतलब similar।",
            "kn": "ಎರಡು dissolution profiles ಹೋಲಿಸುವ 0 ಇಂದ 100 ರ score; 50 ಅಥವಾ ಹೆಚ್ಚು ಎಂದರೆ similar."}),
        ("Extended release", {
            "en": "A dosage form made to release its drug slowly over many hours, so it can be taken once or twice a day.",
            "hi": "ऐसी dosage form जो drug को कई घंटों में धीरे-धीरे निकालती है, ताकि दिन में एक या दो बार ली जा सके।",
            "kn": "ಹಲವು ಗಂಟೆಗಳಲ್ಲಿ drug ಅನ್ನು ನಿಧಾನವಾಗಿ ಬಿಡುಗಡೆ ಮಾಡುವ dosage form, ದಿನಕ್ಕೆ ಒಂದು ಅಥವಾ ಎರಡು ಸಲ ತೆಗೆದುಕೊಳ್ಳಲು."}),
        ("Testing into compliance", {
            "en": "Dropping results or re-testing until a batch passes; regulators treat it as falsifying data.",
            "hi": "Batch pass होने तक results हटाना या दोबारा test करना; regulators इसे data falsify करना मानते हैं।",
            "kn": "Batch pass ಆಗುವವರೆಗೆ results ತೆಗೆಯುವುದು ಅಥವಾ ಮತ್ತೆ test ಮಾಡುವುದು; regulators ಇದನ್ನು data ಸುಳ್ಳು ಮಾಡುವುದು ಎಂದು ಪರಿಗಣಿಸುತ್ತಾರೆ."}),
    ],
    "5-7": [
        ("Truncated axis", {
            "en": "An axis that does not start at zero and covers only a narrow range, which makes small changes look large.",
            "hi": "ऐसा axis जो zero से शुरू नहीं होता और सिर्फ़ छोटी range दिखाता है, जिससे छोटे बदलाव बड़े दिखते हैं।",
            "kn": "Zero ಇಂದ ಶುರುವಾಗದೆ ಕಿರಿದಾದ range ಮಾತ್ರ ತೋರಿಸುವ axis, ಇದರಿಂದ ಸಣ್ಣ ಬದಲಾವಣೆಗಳು ದೊಡ್ಡದಾಗಿ ಕಾಣುತ್ತವೆ."}),
        ("Trend line", {
            "en": "The best straight line through a set of points; in NumPy, np.polyfit(x, y, 1) gives its slope and starting value.",
            "hi": "Points के समूह से होकर सबसे अच्छी सीधी line; NumPy में np.polyfit(x, y, 1) उसका slope और शुरुआती value देता है।",
            "kn": "Points ಗುಂಪಿನ ಮೂಲಕ ಅತ್ಯುತ್ತಮ ನೇರ line; NumPy ನಲ್ಲಿ np.polyfit(x, y, 1) ಅದರ slope ಮತ್ತು ಆರಂಭಿಕ value ಕೊಡುತ್ತೆ."}),
        ("Extrapolation", {
            "en": "Using a trend beyond the range of the data, such as predicting month 36 from 12 months of tests; it assumes nothing changes.",
            "hi": "Data की range से आगे trend use करना, जैसे 12 महीनों के tests से महीना 36 का अनुमान; यह मानता है कि कुछ नहीं बदलेगा।",
            "kn": "Data ಯ range ಆಚೆಗೆ trend ಬಳಸುವುದು, ಉದಾ. 12 ತಿಂಗಳ tests ಇಂದ ತಿಂಗಳು 36 ಊಹಿಸುವುದು; ಏನೂ ಬದಲಾಗದು ಎಂದು ಭಾವಿಸುತ್ತೆ."}),
        ("Correlation coefficient (r)", {
            "en": "A number from −1 to +1 showing how closely two variables follow a straight line; np.corrcoef(x, y)[0, 1].",
            "hi": "−1 से +1 तक की संख्या जो बताती है कि दो variables कितनी करीबी से सीधी line पर चलते हैं; np.corrcoef(x, y)[0, 1]।",
            "kn": "ಎರಡು variables ಎಷ್ಟು ಹತ್ತಿರವಾಗಿ ನೇರ line ಅನುಸರಿಸುತ್ತವೆ ಎಂದು ತೋರಿಸುವ −1 ಇಂದ +1 ರ ಸಂಖ್ಯೆ; np.corrcoef(x, y)[0, 1]."}),
        ("Confounder", {
            "en": "A third factor linked to both of two variables, which can make them move together without one causing the other.",
            "hi": "दो variables दोनों से जुड़ा तीसरा factor, जो उन्हें साथ-साथ बदलता दिखा सकता है बिना एक के दूसरे का कारण बने।",
            "kn": "ಎರಡೂ variables ಗೆ ಸಂಬಂಧಿಸಿದ ಮೂರನೇ factor, ಒಂದು ಇನ್ನೊಂದಕ್ಕೆ ಕಾರಣವಾಗದೆ ಅವು ಜೊತೆಯಾಗಿ ಬದಲಾಗುವಂತೆ ಮಾಡಬಲ್ಲದು."}),
        ("Relative risk reduction", {
            "en": "How much a treatment lowers the event rate, as a share of the untreated rate: (placebo − drug) / placebo.",
            "hi": "Treatment event rate को कितना घटाता है, बिना treatment वाले rate के हिस्से के रूप में: (placebo − drug) / placebo।",
            "kn": "Treatment event rate ಅನ್ನು ಎಷ್ಟು ಇಳಿಸುತ್ತೆ, treatment ಇಲ್ಲದ rate ನ ಭಾಗವಾಗಿ: (placebo − drug) / placebo."}),
        ("Absolute risk reduction", {
            "en": "The plain difference in event rates between two groups: placebo − drug, in percentage points.",
            "hi": "दो groups के event rates का सीधा अंतर: placebo − drug, percentage points में।",
            "kn": "ಎರಡು groups ನ event rates ನ ನೇರ ವ್ಯತ್ಯಾಸ: placebo − drug, percentage points ನಲ್ಲಿ."}),
        ("Number needed to treat (NNT)", {
            "en": "How many patients must be treated to prevent one event: 100 divided by the absolute risk reduction in percentage points.",
            "hi": "एक event रोकने के लिए कितने मरीज़ों का treatment ज़रूरी है: 100 को percentage points में absolute risk reduction से भाग।",
            "kn": "ಒಂದು event ತಡೆಯಲು ಎಷ್ಟು ರೋಗಿಗಳಿಗೆ treatment ಬೇಕು: 100 ಅನ್ನು percentage points ನಲ್ಲಿ absolute risk reduction ಇಂದ ಭಾಗಿಸಿ."}),
    ],
}


def apply():
    for lesson, entries in G.items():
        folder = os.path.join(ROOT, "content", "bp101t", lesson)
        for lang in ["en", "hi", "kn"]:
            path = os.path.join(folder, f"{lang}.json")
            if not os.path.exists(path):  # translation not written yet
                continue
            doc = json.load(open(path, encoding="utf-8"))
            if lang == "en":
                doc["glossary"] = [{"term": t, "meaning": m["en"]} for t, m in entries]
            else:
                # translations merge by position; terms stay English
                doc["glossary"] = [{"meaning": m[lang]} for t, m in entries]
                if "glossary" not in doc.get("translatedSections", []):
                    doc["translatedSections"] = doc.get("translatedSections", []) + ["glossary"]
            json.dump(doc, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"lesson {lesson}: {len(entries)} words")


if __name__ == "__main__":
    apply()
