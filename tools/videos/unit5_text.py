"""Unit V episode text (lessons 5.1-5.7): concepts, quiz picks and narration in en/hi/kn.
The concept code is each lesson's chart program trimmed to the lines that draw the chart."""

TITLE = {'5-1': {'en': 'Line plots', 'hi': 'Line plots', 'kn': 'Line plots'},
 '5-2': {'en': 'Histograms, scatter and box plots', 'hi': 'Histogram, scatter और box plots', 'kn': 'Histogram, scatter ಮತ್ತು box plots'},
 '5-3': {'en': 'Labels, titles and legends', 'hi': 'Labels, titles और legends', 'kn': 'Labels, titles ಮತ್ತು legends'},
 '5-4': {'en': 'Concentration–time curves', 'hi': 'Concentration–time curves', 'kn': 'Concentration–time curves'},
 '5-5': {'en': 'ADR reporting rates', 'hi': 'ADR reporting rates', 'kn': 'ADR reporting rates'},
 '5-6': {'en': 'Dissolution profiles', 'hi': 'Dissolution profiles', 'kn': 'Dissolution profiles'},
 '5-7': {'en': 'Interpreting plots scientifically', 'hi': 'Plots को वैज्ञानिक तरीके से पढ़ना', 'kn': 'Plots ಅನ್ನು ವೈಜ್ಞಾನಿಕವಾಗಿ ಓದುವುದು'}}

ICON = {'5-1': '📈', '5-2': '📊', '5-3': '🏷️', '5-4': '🩸', '5-5': '📋', '5-6': '🧪', '5-7': '🔍'}

NEXT = {'5-1': '5-2', '5-2': '5-3', '5-3': '5-4', '5-4': '5-5', '5-5': '5-6', '5-6': '5-7'}

EP = {'5-1': {'concepts': [(0, 'import matplotlib.pyplot as plt\nmonths = [0, 3, 6, 9, 12]\nassay = [100.1, 99.6, 99.0, 98.7, 98.1]\nplt.plot(months, assay)', None, 'chart'),
                      (2,
                       'import matplotlib.pyplot as plt\n'
                       'months = [0, 1, 2, 3, 6]\n'
                       'a25 = [100.1, 99.9, 99.8, 99.6, 99.2]\n'
                       'a40 = [100.1, 99.0, 98.1, 97.2, 94.6]\n'
                       'plt.plot(months, a25, marker="o", label="25 °C / 60% RH")\n'
                       'plt.plot(months, a40, marker="s", label="40 °C / 75% RH")\n'
                       'plt.xlabel("Month")\n'
                       'plt.ylabel("Assay (%)")\n'
                       'plt.legend()',
                       None,
                       'chart'),
                      (3,
                       'import matplotlib.pyplot as plt\n'
                       'months = [0, 1, 2, 3, 6]\n'
                       'a25 = [100.1, 99.9, 99.8, 99.6, 99.2]\n'
                       'a40 = [100.1, 99.0, 98.1, 97.2, 94.6]\n'
                       'plt.plot(months, a40, marker="o")\n'
                       'plt.axhline(95, color="red", linestyle="--")\n'
                       'plt.xlabel("Month")\n'
                       'plt.ylabel("Assay (%)")',
                       None,
                       'chart')],
         'quiz': (4, [0, 1, 2]),
         'say': {'en': {'hook': ['Five assay results in a row: one hundred point one, ninety-nine point six, ninety-nine, ninety-eight point seven, ninety-eight point one. Is the drug losing '
                                 'potency?',
                                 'Today: line plots with Matplotlib, two lines on one chart, and a limit line.'],
                        'c': ['plt dot plot takes the months for x and the assay for y, and joins the five points. Read the y axis: it runs only from ninety-eight to a hundred, so a two percent fall '
                              'looks steep.',
                              'Each plot call adds a line to the same chart, and the legend says which is which. At twenty-five degrees the line is almost flat; at forty degrees it falls five and a '
                              'half percent in six months.',
                              'axhline draws a horizontal line right across the chart. Here the red dashed line is the ninety-five percent limit, and month six, at ninety-four point six, is below '
                              'it.'],
                        'e': ['x and y must be the same length. Five months and four results give a ValueError.',
                              "And spell the colour the way Matplotlib knows it. grean isn't a colour, so you get a ValueError."]},
                 'hi': {'hook': ['लगातार पाँच assay results: सौ point एक, निन्यानवे point छह, निन्यानवे, अट्ठानवे point सात, अट्ठानवे point एक। क्या दवा की potency घट रही है?',
                                 'आज: Matplotlib से line plots, एक chart पर दो lines, और एक limit line।'],
                        'c': ['plt dot plot x के लिए months और y के लिए assay लेता है, और पाँचों points जोड़ देता है। y axis पढ़िए: वो सिर्फ़ अट्ठानवे से सौ तक है, इसलिए दो percent की गिरावट तेज़ '
                              'दिखती है।',
                              'हर plot call उसी chart में एक line जोड़ता है, और legend बताता है कौन-सी line कौन-सी है। पच्चीस degree पर line लगभग सीधी है; चालीस degree पर छह महीने में साढ़े पाँच '
                              'percent गिरती है।',
                              'axhline पूरे chart के आर-पार एक horizontal line खींचता है। यहाँ लाल dashed line पचानवे percent की limit है, और छठा महीना, चौरानवे point छह, उसके नीचे है।'],
                        'e': ['x और y की length बराबर होनी चाहिए। पाँच months और चार results से ValueError आता है।',
                              'और colour का नाम वैसे लिखिए जैसे Matplotlib जानता है। grean कोई colour नहीं है, इसलिए ValueError आता है।']},
                 'kn': {'hook': ['ಸಾಲಾಗಿ ಐದು assay results: ನೂರು point ಒಂದು, ತೊಂಬತ್ತೊಂಬತ್ತು point ಆರು, ತೊಂಬತ್ತೊಂಬತ್ತು, ತೊಂಬತ್ತೆಂಟು point ಏಳು, ತೊಂಬತ್ತೆಂಟು point ಒಂದು. ಔಷಧದ potency ಕಡಿಮೆ ಆಗ್ತಿದೆಯಾ?',
                                 'ಇವತ್ತು: Matplotlib ಇಂದ line plots, ಒಂದೇ chart ನಲ್ಲಿ ಎರಡು lines, ಮತ್ತು ಒಂದು limit line.'],
                        'c': ['plt dot plot x ಗೆ months, y ಗೆ assay ತೆಗೆದುಕೊಂಡು ಐದೂ points ಜೋಡಿಸುತ್ತೆ. y axis ಓದಿ: ಅದು ತೊಂಬತ್ತೆಂಟರಿಂದ ನೂರರವರೆಗೆ ಮಾತ್ರ, ಹಾಗಾಗಿ ಎರಡು percent ಇಳಿತ ಕಡಿದಾಗಿ ಕಾಣುತ್ತೆ.',
                              'ಪ್ರತಿ plot call ಅದೇ chart ಗೆ ಒಂದು line ಸೇರಿಸುತ್ತೆ, legend ಯಾವ line ಯಾವುದು ಅಂತ ಹೇಳುತ್ತೆ. ಇಪ್ಪತ್ತೈದು degree ನಲ್ಲಿ line ಬಹುತೇಕ ಸಮತಟ್ಟು; ನಲವತ್ತು degree ನಲ್ಲಿ ಆರು ತಿಂಗಳಲ್ಲಿ '
                              'ಐದೂವರೆ percent ಇಳಿಯುತ್ತೆ.',
                              'axhline chart ಉದ್ದಕ್ಕೂ ಒಂದು horizontal line ಎಳೆಯುತ್ತೆ. ಇಲ್ಲಿ ಕೆಂಪು dashed line ತೊಂಬತ್ತೈದು percent limit, ಆರನೇ ತಿಂಗಳು, ತೊಂಬತ್ತನಾಲ್ಕು point ಆರು, ಅದರ ಕೆಳಗಿದೆ.'],
                        'e': ['x ಮತ್ತು y ಒಂದೇ length ಇರಬೇಕು. ಐದು months ಮತ್ತು ನಾಲ್ಕು results ValueError ಕೊಡುತ್ತವೆ.',
                              'ಮತ್ತು colour ಹೆಸರನ್ನು Matplotlib ಗೆ ಗೊತ್ತಿರುವ ಹಾಗೆ ಬರೆಯಿರಿ. grean colour ಅಲ್ಲ, ಅದಕ್ಕೇ ValueError.']}}},
 '5-2': {'concepts': [(0,
                       'import matplotlib.pyplot as plt\n'
                       'weights = [248.2, 251.5, 249.8, 252.3, 247.1, 250.6, 253.9, 249.0, 246.5, 251.1,\n'
                       '           250.2, 248.7, 255.4, 249.5, 252.8, 250.9, 244.8, 251.7, 249.9, 250.4]\n'
                       'plt.hist(weights, bins=range(244, 258, 2), edgecolor="black")\n'
                       'plt.xlabel("Weight (mg)")\n'
                       'plt.ylabel("Number of tablets")',
                       None,
                       'chart'),
                      (1,
                       'import matplotlib.pyplot as plt\n'
                       'import pandas as pd\n'
                       'batches = pd.DataFrame({\n'
                       '    "hardness": [4.1, 4.8, 5.2, 5.5, 6.0, 6.3, 6.8, 7.1, 7.5, 8.0, 8.4, 9.0],\n'
                       '    "dt": [3.2, 4.0, 4.1, 5.0, 5.4, 5.2, 6.3, 6.9, 7.0, 8.1, 8.8, 9.6],\n'
                       '})\n'
                       'plt.scatter(batches["hardness"], batches["dt"])\n'
                       'plt.xlabel("Hardness (kN)")\n'
                       'plt.ylabel("Disintegration time (min)")',
                       None,
                       'chart'),
                      (2,
                       'import matplotlib.pyplot as plt\n'
                       'import statistics\n'
                       'line_a = [88, 91, 85, 90, 87, 92, 89, 86, 90, 88]\n'
                       'line_b = [84, 79, 88, 82, 85, 80, 83, 86, 81, 70]\n'
                       'plt.boxplot([line_a, line_b], labels=["Line A", "Line B"])\n'
                       'plt.ylabel("Dissolved at 30 min (%)")',
                       None,
                       'chart')],
         'quiz': (0, [2, 0, 1]),
         'say': {'en': {'hook': ["Twenty tablets weighed one by one. There's no first or last tablet, so a line plot would be a meaningless zigzag.",
                                 'Today: three charts for three questions. Histograms for spread, scatter plots for two measurements, and box plots for groups.'],
                        'c': ['A histogram cuts the range into bins, two milligrams wide, and counts the tablets in each. The hill in the middle, at two forty-eight to two fifty-two, says most '
                              'tablets are close to the average.',
                              "A scatter plot puts one dot per batch and doesn't join them. The dots rise together: harder tablets take longer to disintegrate, with a correlation of zero point nine "
                              'nine.',
                              'A box plot sums up a group in one picture. The line in the box is the median: eighty-eight and a half for line A, eighty-two and a half for line B, which also has a '
                              'lone point at seventy.'],
                        'e': ['A scatter plot needs one y for every x. Four hardness values and three times give a ValueError.',
                              'And give one label for every box. Two boxes with one label give a ValueError.']},
                 'hi': {'hook': ['बीस tablets एक-एक करके तौली गईं। कोई पहली या आखिरी tablet नहीं है, इसलिए line plot बेमतलब का zigzag होगा।',
                                 'आज: तीन सवालों के लिए तीन charts। फैलाव के लिए histogram, दो measurements के लिए scatter plot, और groups के लिए box plot।'],
                        'c': ['Histogram range को दो milligram चौड़े bins में काटता है और हर bin की tablets गिनता है। बीच का उभार, दो सौ अड़तालीस से दो सौ बावन पर, बताता है कि ज़्यादातर tablets '
                              'average के पास हैं।',
                              'Scatter plot हर batch का एक dot रखता है और उन्हें जोड़ता नहीं। Dots साथ-साथ ऊपर जाते हैं: ज़्यादा hard tablets disintegrate होने में ज़्यादा time लेती हैं, correlation '
                              'zero point nine nine।',
                              'Box plot एक group को एक picture में समेटता है। Box के अंदर की line median है: line A की साढ़े अठासी, line B की साढ़े बयासी, और line B का सत्तर पर एक अकेला point भी '
                              'है।'],
                        'e': ['Scatter plot में हर x के लिए एक y चाहिए। चार hardness values और तीन times से ValueError आता है।',
                              'और हर box के लिए एक label दीजिए। दो boxes और एक label से ValueError आता है।']},
                 'kn': {'hook': ['ಇಪ್ಪತ್ತು tablets ಒಂದೊಂದಾಗಿ ತೂಕ ಮಾಡಲಾಯಿತು. ಮೊದಲ ಅಥವಾ ಕೊನೆಯ tablet ಇಲ್ಲ, ಹಾಗಾಗಿ line plot ಅರ್ಥವಿಲ್ಲದ zigzag ಆಗುತ್ತೆ.',
                                 'ಇವತ್ತು: ಮೂರು ಪ್ರಶ್ನೆಗಳಿಗೆ ಮೂರು charts. ಹರಡುವಿಕೆಗೆ histogram, ಎರಡು measurements ಗೆ scatter plot, groups ಗೆ box plot.'],
                        'c': ['Histogram range ಅನ್ನು ಎರಡು milligram ಅಗಲದ bins ಆಗಿ ಕತ್ತರಿಸಿ, ಪ್ರತಿ bin ನ tablets ಎಣಿಸುತ್ತೆ. ಮಧ್ಯದ ಗುಡ್ಡ, ಇನ್ನೂರ ನಲವತ್ತೆಂಟರಿಂದ ಇನ್ನೂರ ಐವತ್ತೆರಡು, ಹೆಚ್ಚಿನ tablets average '
                              'ಹತ್ತಿರ ಇವೆ ಅಂತ ಹೇಳುತ್ತೆ.',
                              'Scatter plot ಪ್ರತಿ batch ಗೆ ಒಂದು dot ಇಡುತ್ತೆ, ಅವನ್ನು ಜೋಡಿಸಲ್ಲ. Dots ಜೊತೆಯಾಗಿ ಏರುತ್ತವೆ: ಹೆಚ್ಚು hard tablets disintegrate ಆಗಲು ಹೆಚ್ಚು time ತೆಗೆದುಕೊಳ್ಳುತ್ತವೆ, correlation '
                              'zero point nine nine.',
                              'Box plot ಒಂದು group ಅನ್ನು ಒಂದೇ picture ನಲ್ಲಿ ತೋರಿಸುತ್ತೆ. Box ಒಳಗಿನ line median: line A ಗೆ ಎಂಬತ್ತೆಂಟೂವರೆ, line B ಗೆ ಎಂಬತ್ತೆರಡೂವರೆ, line B ಗೆ ಎಪ್ಪತ್ತರಲ್ಲಿ ಒಂಟಿ point ಕೂಡ '
                              'ಇದೆ.'],
                        'e': ['Scatter plot ನಲ್ಲಿ ಪ್ರತಿ x ಗೆ ಒಂದು y ಬೇಕು. ನಾಲ್ಕು hardness values ಮತ್ತು ಮೂರು times ValueError ಕೊಡುತ್ತವೆ.',
                              'ಮತ್ತು ಪ್ರತಿ box ಗೆ ಒಂದು label ಕೊಡಿ. ಎರಡು boxes ಮತ್ತು ಒಂದು label ValueError ಕೊಡುತ್ತವೆ.']}}},
 '5-3': {'concepts': [(0,
                       'import matplotlib.pyplot as plt\n'
                       'days = list(range(1, 15))\n'
                       'fasting = [182, 176, 179, 171, 168, 165, 160, 152, 146, 141, 138, 133, 129, 127]\n'
                       'plt.plot(days, fasting, marker="o")\n'
                       'plt.title("Fasting blood glucose, patient P-017", fontsize=14)\n'
                       'plt.xlabel("Day")\n'
                       'plt.ylabel("Glucose (mg/dL)")',
                       None,
                       'chart'),
                      (1,
                       'import matplotlib.pyplot as plt\n'
                       'days = list(range(1, 15))\n'
                       'fasting = [182, 176, 179, 171, 168, 165, 160, 152, 146, 141, 138, 133, 129, 127]\n'
                       'post_meal = [248, 240, 244, 236, 231, 226, 220, 205, 196, 190, 184, 178, 172, 169]\n'
                       'plt.plot(days, fasting, marker="o", label="Fasting")\n'
                       'plt.plot(days, post_meal, marker="s", label="2 h after a meal")\n'
                       'plt.xlabel("Day")\n'
                       'plt.ylabel("Glucose (mg/dL)")\n'
                       'plt.legend(loc="upper right")',
                       None,
                       'chart'),
                      (2,
                       'import matplotlib.pyplot as plt\n'
                       'days = list(range(1, 15))\n'
                       'fasting = [182, 176, 179, 171, 168, 165, 160, 152, 146, 141, 138, 133, 129, 127]\n'
                       'plt.plot(days, fasting, marker="o")\n'
                       'plt.xlabel("Day")\n'
                       'plt.ylabel("Glucose (mg/dL)")\n'
                       'plt.ylim(0, 200)\n'
                       'plt.xticks(days)\n'
                       'plt.grid(True, alpha=0.3)',
                       None,
                       'chart')],
         'quiz': (2, [1, 0, 3]),
         'say': {'en': {'hook': ["A pharmacist sends a doctor a glucose chart. Which line is fasting? What are the units? If the chart can't answer, it has failed.",
                                 'Today: titles, axis labels with units, legends, and honest axes.'],
                        'c': ['title names the chart, and xlabel and ylabel name the axes, with the unit: milligrams per decilitre. Fasting glucose fell from a week one mean of one seventy-one point '
                              'six to one thirty-eight.',
                              'Each line gets a label, and legend draws the key. Both lines fall to the right, so the upper right corner is empty, and the legend goes there, covering no data.',
                              'ylim from zero to two hundred shows the fall at its true size: fifty-five milligrams, about thirty percent. xticks marks every day, and a light grid helps you read the '
                              'values.'],
                        'e': ['On a chart from subplots, the title is set with set title. Calling title gives a TypeError.',
                              'And unpack only the charts you made. Three names for two charts give a ValueError.']},
                 'hi': {'hook': ['एक pharmacist doctor को glucose chart भेजता है। Fasting वाली line कौन-सी है? Units क्या हैं? अगर chart जवाब न दे सके, तो वो fail है।',
                                 'आज: titles, units के साथ axis labels, legends, और ईमानदार axes।'],
                        'c': ['title chart का नाम लिखता है, और xlabel और ylabel axes के नाम, unit के साथ: milligram per decilitre। Fasting glucose पहले हफ़्ते के mean एक सौ इकहत्तर point छह से घटकर '
                              'एक सौ अड़तीस हुआ।',
                              'हर line को label मिलता है, और legend key बनाता है। दोनों lines दाईं ओर गिरती हैं, इसलिए ऊपर दायाँ कोना खाली है, और legend वहीं जाता है, किसी data को नहीं ढकता।',
                              'ylim शून्य से दो सौ तक गिरावट को उसके असली size में दिखाता है: पचपन milligram, लगभग तीस percent। xticks हर दिन mark करता है, और हल्का grid values पढ़ने में मदद करता '
                              'है।'],
                        'e': ['subplots वाले chart में title set title से लगता है। title call करने से TypeError आता है।',
                              'और सिर्फ़ उतने charts unpack कीजिए जितने बनाए। दो charts के लिए तीन नाम से ValueError आता है।']},
                 'kn': {'hook': ['ಒಬ್ಬ pharmacist doctor ಗೆ glucose chart ಕಳಿಸ್ತಾರೆ. Fasting line ಯಾವುದು? Units ಏನು? Chart ಉತ್ತರ ಕೊಡದಿದ್ದರೆ, ಅದು fail.',
                                 'ಇವತ್ತು: titles, units ಜೊತೆ axis labels, legends, ಮತ್ತು ಪ್ರಾಮಾಣಿಕ axes.'],
                        'c': ['title chart ಗೆ ಹೆಸರು ಕೊಡುತ್ತೆ, xlabel ಮತ್ತು ylabel axes ಗೆ ಹೆಸರು ಕೊಡುತ್ತವೆ, unit ಜೊತೆ: milligram per decilitre. Fasting glucose ಮೊದಲ ವಾರದ mean ನೂರ ಎಪ್ಪತ್ತೊಂದು point '
                              'ಆರರಿಂದ ನೂರ ಮೂವತ್ತೆಂಟಕ್ಕೆ ಇಳಿಯಿತು.',
                              'ಪ್ರತಿ line ಗೆ label, legend key ಎಳೆಯುತ್ತೆ. ಎರಡೂ lines ಬಲಕ್ಕೆ ಇಳಿಯುತ್ತವೆ, ಹಾಗಾಗಿ ಮೇಲಿನ ಬಲ ಮೂಲೆ ಖಾಲಿ, legend ಅಲ್ಲಿ ಹೋಗುತ್ತೆ, ಯಾವ data ನೂ ಮುಚ್ಚಲ್ಲ.',
                              'ಸೊನ್ನೆಯಿಂದ ಇನ್ನೂರರ ylim ಇಳಿತವನ್ನು ಅದರ ನಿಜವಾದ size ನಲ್ಲಿ ತೋರಿಸುತ್ತೆ: ಐವತ್ತೈದು milligram, ಸುಮಾರು ಮೂವತ್ತು percent. xticks ಪ್ರತಿ ದಿನ mark ಮಾಡುತ್ತೆ, ತಿಳಿ grid values ಓದಲು '
                              'ಸಹಾಯ ಮಾಡುತ್ತೆ.'],
                        'e': ['subplots chart ನಲ್ಲಿ title ಅನ್ನು set title ಇಂದ ಹಾಕಬೇಕು. title call ಮಾಡಿದರೆ TypeError.',
                              'ಮತ್ತು ನೀವು ಮಾಡಿದಷ್ಟೇ charts unpack ಮಾಡಿ. ಎರಡು charts ಗೆ ಮೂರು ಹೆಸರು ValueError ಕೊಡುತ್ತೆ.']}}},
 '5-4': {'concepts': [(1,
                       'import matplotlib.pyplot as plt\n'
                       'times = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 24]\n'
                       'conc = [0.0, 4.9, 6.8, 7.2, 7.1, 6.7, 6.0, 4.2, 3.0, 1.5, 0.2]\n'
                       'cmax = max(conc)\n'
                       'i = conc.index(cmax)\n'
                       'tmax = times[i]\n'
                       'plt.plot(times, conc, marker="o")\n'
                       'plt.annotate("Cmax " + str(cmax), xy=(tmax, cmax), xytext=(5, 7.8),\n'
                       '             arrowprops={"arrowstyle": "->"})\n'
                       'plt.xlabel("Time after dose (h)")\n'
                       'plt.ylabel("Plasma concentration (µg/mL)")\n'
                       'plt.ylim(0, 9)',
                       None,
                       'chart'),
                      (2,
                       'import matplotlib.pyplot as plt\n'
                       'times = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 24]\n'
                       'conc = [0.0, 4.9, 6.8, 7.2, 7.1, 6.7, 6.0, 4.2, 3.0, 1.5, 0.2]\n'
                       'MEC = 2\n'
                       'MTC = 10\n'
                       'plt.plot(times, conc, marker="o", label="Plasma concentration")\n'
                       'plt.axhspan(MEC, MTC, color="green", alpha=0.15, label="Therapeutic window")\n'
                       'plt.xlabel("Time after dose (h)")\n'
                       'plt.ylabel("Plasma concentration (µg/mL)")\n'
                       'plt.ylim(0, 12)\n'
                       'plt.legend()',
                       None,
                       'chart'),
                      (3,
                       'import matplotlib.pyplot as plt\n'
                       'import numpy as np\n'
                       'times = [0, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 24]\n'
                       'conc = [0.0, 4.9, 6.8, 7.2, 7.1, 6.7, 6.0, 4.2, 3.0, 1.5, 0.2]\n'
                       'auc = 0\n'
                       'for i in range(len(times) - 1):\n'
                       '    width = times[i + 1] - times[i]\n'
                       '    auc = auc + width * (conc[i] + conc[i + 1]) / 2\n'
                       'plt.plot(times, conc, marker="o")\n'
                       'plt.fill_between(times, conc, alpha=0.3)\n'
                       'plt.xlabel("Time after dose (h)")\n'
                       'plt.ylabel("Plasma concentration (µg/mL)")',
                       None,
                       'chart')],
         'quiz': (0, [0, 2, 1]),
         'say': {'en': {'hook': ['A volunteer swallows a five hundred milligram tablet, and blood samples are taken for twenty-four hours. Plotted against time, they tell the whole story of the '
                                 'dose.',
                                 'Today: concentration–time curves, Cmax and Tmax, the therapeutic window, and the area under the curve.'],
                        'c': ["max finds the highest concentration, seven point two micrograms per millilitre: that's Cmax. Its position in the list points to the matching time, one and a half "
                              "hours: that's Tmax.",
                              'The green band runs from the minimum effective concentration, two, to the minimum toxic concentration, ten. The curve stays in the window from half an hour to eight '
                              'hours.',
                              'The area under the curve is the total exposure. The trapezoidal rule adds up the strips between samples: sixty-one point one microgram hours per millilitre over '
                              'twenty-four hours.'],
                        'e': ['A NumPy array has no index method. Calling it gives an AttributeError; use argmax instead.',
                              "And the log of zero doesn't exist. The zero hour sample gives a ValueError, so leave it out of a log scale."]},
                 'hi': {'hook': ['एक volunteer पाँच सौ milligram की tablet निगलता है, और चौबीस घंटे blood samples लिए जाते हैं। Time के against plot करें, तो ये dose की पूरी कहानी बताते हैं।',
                                 'आज: concentration–time curves, Cmax और Tmax, therapeutic window, और curve के नीचे का area।'],
                        'c': ['max सबसे ज़्यादा concentration ढूँढता है, सात point दो microgram per millilitre: यही Cmax है। List में उसकी position matching time बताती है, डेढ़ घंटा: यही Tmax है।',
                              'हरा band minimum effective concentration, दो, से minimum toxic concentration, दस, तक है। Curve आधे घंटे से आठ घंटे तक window के अंदर रहता है।',
                              'Curve के नीचे का area कुल exposure है। Trapezoidal rule samples के बीच की strips जोड़ता है: चौबीस घंटों में इकसठ point एक microgram hour per millilitre।'],
                        'e': ['NumPy array में index method नहीं होता। उसे call करने से AttributeError आता है; उसकी जगह argmax use कीजिए।',
                              'और zero का log होता ही नहीं। Zero hour का sample ValueError देता है, इसलिए log scale में उसे छोड़ दीजिए।']},
                 'kn': {'hook': ['ಒಬ್ಬ volunteer ಐನೂರು milligram tablet ನುಂಗುತ್ತಾರೆ, ಇಪ್ಪತ್ತನಾಲ್ಕು ಗಂಟೆ blood samples ತೆಗೆಯಲಾಗುತ್ತೆ. Time ಎದುರು plot ಮಾಡಿದರೆ, ಅವು dose ನ ಪೂರ್ತಿ ಕಥೆ ಹೇಳುತ್ತವೆ.',
                                 'ಇವತ್ತು: concentration–time curves, Cmax ಮತ್ತು Tmax, therapeutic window, ಮತ್ತು curve ಕೆಳಗಿನ area.'],
                        'c': ['max ಅತಿ ಹೆಚ್ಚು concentration ಹುಡುಕುತ್ತೆ, ಏಳು point ಎರಡು microgram per millilitre: ಅದೇ Cmax. List ನಲ್ಲಿ ಅದರ position matching time ತೋರಿಸುತ್ತೆ, ಒಂದೂವರೆ ಗಂಟೆ: ಅದೇ Tmax.',
                              'ಹಸಿರು band minimum effective concentration, ಎರಡು, ಇಂದ minimum toxic concentration, ಹತ್ತು, ವರೆಗೆ. Curve ಅರ್ಧ ಗಂಟೆಯಿಂದ ಎಂಟು ಗಂಟೆವರೆಗೆ window ಒಳಗೆ ಇರುತ್ತೆ.',
                              'Curve ಕೆಳಗಿನ area ಒಟ್ಟು exposure. Trapezoidal rule samples ನಡುವಿನ strips ಕೂಡಿಸುತ್ತೆ: ಇಪ್ಪತ್ತನಾಲ್ಕು ಗಂಟೆಯಲ್ಲಿ ಅರವತ್ತೊಂದು point ಒಂದು microgram hour per millilitre.'],
                        'e': ['NumPy array ಗೆ index method ಇಲ್ಲ. ಅದನ್ನು call ಮಾಡಿದರೆ AttributeError; ಬದಲಿಗೆ argmax ಬಳಸಿ.',
                              'ಮತ್ತು ಸೊನ್ನೆಯ log ಇಲ್ಲ. Zero hour sample ValueError ಕೊಡುತ್ತೆ, ಹಾಗಾಗಿ log scale ನಲ್ಲಿ ಅದನ್ನು ಬಿಡಿ.']}}},
 '5-5': {'concepts': [(1,
                       'import matplotlib.pyplot as plt\n'
                       'data = {"Nausea": 38, "Skin rash": 46, "Headache": 12,\n'
                       '        "Diarrhoea": 21, "Dizziness": 9, "Itching": 17}\n'
                       'order = sorted(data, key=data.get)\n'
                       'values = [data[r] for r in order]\n'
                       'bars = plt.barh(order, values)\n'
                       'plt.bar_label(bars)\n'
                       'plt.title("Suspected ADR reports by reaction, one year")\n'
                       'plt.xlabel("Number of reports")',
                       None,
                       'chart'),
                      (2,
                       'import matplotlib.pyplot as plt\n'
                       'drugs = ["Antibiotic A", "Antibiotic B", "Antibiotic C"]\n'
                       'reports = [120, 45, 80]\n'
                       'prescriptions = [60000, 9000, 25000]\n'
                       'rates = []\n'
                       'for i in range(len(drugs)):\n'
                       '    rates.append(reports[i] / prescriptions[i] * 1000)\n'
                       'fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))\n'
                       'ax1.bar(drugs, reports)\n'
                       'ax1.set_title("Reports")\n'
                       'ax1.set_ylabel("Number of reports")\n'
                       'ax2.bar(drugs, rates, color="orange")\n'
                       'ax2.set_title("Reports per 1000 prescriptions")\n'
                       'ax2.set_ylabel("Rate per 1000")\n'
                       'plt.tight_layout()',
                       None,
                       'chart'),
                      (4,
                       'import matplotlib.pyplot as plt\n'
                       'drugs = ["Antibiotic A", "Antibiotic B", "Antibiotic C"]\n'
                       'serious = [6, 9, 4]\n'
                       'non_serious = [114, 36, 76]\n'
                       'plt.bar(drugs, non_serious, label="Non-serious")\n'
                       'plt.bar(drugs, serious, bottom=non_serious, label="Serious", color="red")\n'
                       'plt.title("Suspected ADR reports by seriousness")\n'
                       'plt.ylabel("Number of reports")\n'
                       'plt.legend()',
                       None,
                       'chart')],
         'quiz': (1, [2, 0, 1]),
         'say': {'en': {'hook': ['Antibiotic A has a hundred and twenty adverse reaction reports; Antibiotic B has forty-five. Is A nearly three times as risky? Not until you ask how many patients '
                                 'took each drug.',
                                 'Today: bar charts, counts against rates, and stacked bars.'],
                        'c': ['Sort the bars, turn them sideways so long names fit, and write the value on each one. Now the reader sees at once: skin rash is the most reported, dizziness the least.',
                              'Divide reports by prescriptions, times a thousand. The two charts tell opposite stories: by count, A looks worst; by rate, A is the lowest, two per thousand, against '
                              'five for B.',
                              "A stacked bar splits each bar into non-serious and serious reports. B has fewer reports than A, but one in five of B's reports is serious, against one in twenty for "
                              'A.'],
                        'e': ['Every bar needs a value. Four names and three counts give a ValueError.', 'And check before you divide. A drug with zero prescriptions gives a ZeroDivisionError.']},
                 'hi': {'hook': ['Antibiotic A की एक सौ बीस adverse reaction reports हैं; Antibiotic B की पैंतालीस। क्या A लगभग तीन गुना risky है? जब तक ये न पूछें कि हर दवा कितने patients ने ली, तब '
                                 'तक नहीं।',
                                 'आज: bar charts, counts बनाम rates, और stacked bars।'],
                        'c': ['Bars को sort कीजिए, लंबे नामों के लिए उन्हें आड़ा कीजिए, और हर bar पर value लिखिए। अब reader तुरंत देखता है: skin rash सबसे ज़्यादा reported है, dizziness सबसे कम।',
                              'Reports को prescriptions से भाग दीजिए, फिर हज़ार से गुणा। दोनों charts उलटी कहानी बताते हैं: count से A सबसे बुरा लगता है; rate से A सबसे कम है, दो per thousand, B के '
                              'पाँच के मुकाबले।',
                              'Stacked bar हर bar को non-serious और serious reports में बाँटता है। B की reports A से कम हैं, पर B की हर पाँच में से एक report serious है, A की बीस में से एक।'],
                        'e': ['हर bar को एक value चाहिए। चार नाम और तीन counts से ValueError आता है।', 'और भाग देने से पहले check कीजिए। Zero prescriptions वाली दवा से ZeroDivisionError आता है।']},
                 'kn': {'hook': ['Antibiotic A ಗೆ ನೂರ ಇಪ್ಪತ್ತು adverse reaction reports; Antibiotic B ಗೆ ನಲವತ್ತೈದು. A ಸುಮಾರು ಮೂರು ಪಟ್ಟು risky ಆ? ಪ್ರತಿ ಔಷಧ ಎಷ್ಟು patients ತೆಗೆದುಕೊಂಡರು ಅಂತ ಕೇಳುವವರೆಗೆ '
                                 'ಹೇಳಲಾಗಲ್ಲ.',
                                 'ಇವತ್ತು: bar charts, counts ಮತ್ತು rates, ಮತ್ತು stacked bars.'],
                        'c': ['Bars ಅನ್ನು sort ಮಾಡಿ, ಉದ್ದ ಹೆಸರುಗಳಿಗೆ ಅಡ್ಡವಾಗಿ ತಿರುಗಿಸಿ, ಪ್ರತಿ bar ಮೇಲೆ value ಬರೆಯಿರಿ. ಈಗ reader ತಕ್ಷಣ ನೋಡ್ತಾರೆ: skin rash ಅತಿ ಹೆಚ್ಚು reported, dizziness ಅತಿ ಕಡಿಮೆ.',
                              'Reports ಅನ್ನು prescriptions ಇಂದ ಭಾಗಿಸಿ, ಸಾವಿರದಿಂದ ಗುಣಿಸಿ. ಎರಡು charts ವಿರುದ್ಧ ಕಥೆ ಹೇಳುತ್ತವೆ: count ಪ್ರಕಾರ A ಕೆಟ್ಟದಾಗಿ ಕಾಣುತ್ತೆ; rate ಪ್ರಕಾರ A ಅತಿ ಕಡಿಮೆ, ಸಾವಿರಕ್ಕೆ '
                              'ಎರಡು, B ಗೆ ಐದು.',
                              'Stacked bar ಪ್ರತಿ bar ಅನ್ನು non-serious ಮತ್ತು serious reports ಆಗಿ ಹಂಚುತ್ತೆ. B ಗೆ A ಗಿಂತ ಕಡಿಮೆ reports, ಆದರೆ B ಯ ಐದರಲ್ಲಿ ಒಂದು report serious, A ಯ ಇಪ್ಪತ್ತರಲ್ಲಿ ಒಂದು.'],
                        'e': ['ಪ್ರತಿ bar ಗೆ ಒಂದು value ಬೇಕು. ನಾಲ್ಕು ಹೆಸರುಗಳು ಮತ್ತು ಮೂರು counts ValueError ಕೊಡುತ್ತವೆ.',
                              'ಮತ್ತು ಭಾಗಿಸುವ ಮುಂಚೆ check ಮಾಡಿ. Zero prescriptions ಇರುವ ಔಷಧ ZeroDivisionError ಕೊಡುತ್ತೆ.']}}},
 '5-6': {'concepts': [(0,
                       'import matplotlib.pyplot as plt\n'
                       'times = [0, 5, 10, 15, 20, 30, 45, 60]\n'
                       'released = [0, 30, 55, 72, 82, 91, 96, 98]\n'
                       'plt.plot(times, released, marker="o")\n'
                       'plt.title("Dissolution profile, batch R-21")\n'
                       'plt.xlabel("Time (min)")\n'
                       'plt.ylabel("Drug released (%)")\n'
                       'plt.ylim(0, 105)\n'
                       'plt.xticks(times)',
                       None,
                       'chart'),
                      (2,
                       'import matplotlib.pyplot as plt\n'
                       'vessels = ["V1", "V2", "V3", "V4", "V5", "V6"]\n'
                       'at_30 = [92, 95, 88, 83, 94, 90]\n'
                       'Q = 80\n'
                       'plt.bar(vessels, at_30)\n'
                       'plt.axhline(Q + 5, color="orange", linestyle="--", label="S1 limit: Q + 5 = 85 %")\n'
                       'plt.axhline(Q, color="red", label="Q = 80 %")\n'
                       'plt.title("Batch R-22, 30 min")\n'
                       'plt.ylabel("Drug released (%)")\n'
                       'plt.ylim(0, 115)\n'
                       'plt.legend(loc="upper center", ncol=2)',
                       None,
                       'chart'),
                      (3,
                       'import matplotlib.pyplot as plt\n'
                       'import math\n'
                       'times = [0, 5, 10, 15, 20, 30, 45, 60]\n'
                       'ref = [0, 30, 55, 72, 82, 91, 96, 98]\n'
                       'test = [0, 24, 47, 66, 78, 89, 95, 98]\n'
                       'plt.plot(times, ref, marker="o", label="Reference (R)")\n'
                       'plt.plot(times, test, marker="s", label="Test (T)")\n'
                       'plt.title("Reference vs test")\n'
                       'plt.xlabel("Time (min)")\n'
                       'plt.ylabel("Drug released (%)")\n'
                       'plt.ylim(0, 105)\n'
                       'plt.legend(loc="lower right")',
                       None,
                       'chart')],
         'quiz': (2, [0, 2, 1]),
         'say': {'en': {'hook': ['A tablet does nothing until its drug dissolves. So six tablets go into six vessels of warm liquid, and samples are taken at fixed times.',
                                 'Today: dissolution profiles, the stage S1 test, and comparing two products with f2.'],
                        'c': ['Time on the x axis, percent of the dose released on the y axis, from zero to a hundred. This immediate-release tablet reaches eighty-two percent at twenty minutes and '
                              'levels off near ninety-eight.',
                              'With Q at eighty percent, stage S1 needs every tablet at eighty-five or more. Tablet V4 released eighty-three: above Q, but below the dashed line, so the batch goes to '
                              'stage S2.',
                              'The similarity factor f2 compares two profiles. Here the test runs a few percent below the reference, and f2 is sixty-two point three. Fifty or more means similar.'],
                        'e': ["Lists don't subtract. ref minus test gives a TypeError; make them NumPy arrays first.",
                              'And count the columns. Three time points have positions zero to two, so column three gives an IndexError.']},
                 'hi': {'hook': ['Tablet तब तक कुछ नहीं करती जब तक उसकी दवा घुल न जाए। इसलिए छह tablets गर्म liquid के छह vessels में जाती हैं, और तय समय पर samples लिए जाते हैं।',
                                 'आज: dissolution profiles, stage S1 test, और f2 से दो products की तुलना।'],
                        'c': ['x axis पर time, y axis पर release हुई dose का percent, शून्य से सौ तक। ये immediate-release tablet बीस minute में बयासी percent तक पहुँचती है और अट्ठानवे के पास स्थिर '
                              'हो जाती है।',
                              'Q अस्सी percent हो, तो stage S1 में हर tablet पचासी या ज़्यादा चाहिए। Tablet V4 ने तिरासी release किया: Q से ऊपर, पर dashed line से नीचे, इसलिए batch stage S2 में जाता '
                              'है।',
                              'Similarity factor f2 दो profiles की तुलना करता है। यहाँ test, reference से कुछ percent नीचे चलता है, और f2 बासठ point तीन है। पचास या ज़्यादा मतलब similar।'],
                        'e': ['Lists घटाई नहीं जातीं। ref minus test से TypeError आता है; पहले उन्हें NumPy arrays बनाइए।',
                              'और columns गिनिए। तीन time points की positions शून्य से दो तक हैं, इसलिए column तीन से IndexError आता है।']},
                 'kn': {'hook': ['ಔಷಧ ಕರಗುವವರೆಗೆ tablet ಏನೂ ಮಾಡಲ್ಲ. ಹಾಗಾಗಿ ಆರು tablets ಬೆಚ್ಚಗಿನ liquid ನ ಆರು vessels ಗೆ ಹೋಗುತ್ತವೆ, ನಿಗದಿತ ಸಮಯದಲ್ಲಿ samples ತೆಗೆಯಲಾಗುತ್ತೆ.',
                                 'ಇವತ್ತು: dissolution profiles, stage S1 test, ಮತ್ತು f2 ಇಂದ ಎರಡು products ಹೋಲಿಕೆ.'],
                        'c': ['x axis ನಲ್ಲಿ time, y axis ನಲ್ಲಿ release ಆದ dose ನ percent, ಸೊನ್ನೆಯಿಂದ ನೂರರವರೆಗೆ. ಈ immediate-release tablet ಇಪ್ಪತ್ತು minute ನಲ್ಲಿ ಎಂಬತ್ತೆರಡು percent ತಲುಪಿ, ತೊಂಬತ್ತೆಂಟರ '
                              'ಹತ್ತಿರ ಸ್ಥಿರವಾಗುತ್ತೆ.',
                              'Q ಎಂಬತ್ತು percent ಆದರೆ, stage S1 ನಲ್ಲಿ ಪ್ರತಿ tablet ಎಂಬತ್ತೈದು ಅಥವಾ ಹೆಚ್ಚು ಬೇಕು. Tablet V4 ಎಂಬತ್ತಮೂರು release ಮಾಡಿತು: Q ಗಿಂತ ಮೇಲೆ, ಆದರೆ dashed line ಕೆಳಗೆ, ಹಾಗಾಗಿ batch '
                              'stage S2 ಗೆ ಹೋಗುತ್ತೆ.',
                              'Similarity factor f2 ಎರಡು profiles ಹೋಲಿಸುತ್ತೆ. ಇಲ್ಲಿ test, reference ಗಿಂತ ಕೆಲವು percent ಕೆಳಗೆ ಇದೆ, f2 ಅರವತ್ತೆರಡು point ಮೂರು. ಐವತ್ತು ಅಥವಾ ಹೆಚ್ಚು ಅಂದರೆ similar.'],
                        'e': ['Lists ಕಳೆಯಲು ಆಗಲ್ಲ. ref minus test TypeError ಕೊಡುತ್ತೆ; ಮೊದಲು ಅವನ್ನು NumPy arrays ಮಾಡಿ.',
                              'ಮತ್ತು columns ಎಣಿಸಿ. ಮೂರು time points ನ positions ಸೊನ್ನೆಯಿಂದ ಎರಡು, ಹಾಗಾಗಿ column ಮೂರು IndexError ಕೊಡುತ್ತೆ.']}}},
 '5-7': {'concepts': [(0,
                       'import matplotlib.pyplot as plt\n'
                       'months = [0, 3, 6, 9, 12]\n'
                       'assay = [100.1, 99.6, 99.0, 98.7, 98.1]\n'
                       'fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))\n'
                       'ax1.plot(months, assay, marker="o")\n'
                       'ax1.set_title("Automatic axis: looks steep")\n'
                       'ax1.set_xlabel("Month")\n'
                       'ax1.set_ylabel("Assay (%)")\n'
                       'ax2.plot(months, assay, marker="o")\n'
                       'ax2.axhline(95, color="red", linestyle="--", label="Limit 95 %")\n'
                       'ax2.set_ylim(90, 102)\n'
                       'ax2.set_title("With the limit: well inside")\n'
                       'ax2.set_xlabel("Month")\n'
                       'ax2.legend()',
                       None,
                       'chart'),
                      (2,
                       'import matplotlib.pyplot as plt\n'
                       'import numpy as np\n'
                       'paracetamol = [120, 180, 260, 310, 150, 400, 220, 350]\n'
                       'dengue = [14, 25, 30, 44, 15, 52, 31, 40]\n'
                       'plt.scatter(paracetamol, dengue)\n'
                       'plt.title("Paracetamol sales and dengue cases")\n'
                       'plt.xlabel("Paracetamol strips sold (hundreds)")\n'
                       'plt.ylabel("Dengue cases")',
                       None,
                       'chart'),
                      (4,
                       'import matplotlib.pyplot as plt\n'
                       'placebo = 20 / 1000 * 100\n'
                       'drug = 10 / 1000 * 100\n'
                       'bars = plt.bar(["Placebo", "Drug"], [placebo, drug])\n'
                       'plt.bar_label(bars, fmt="%.1f %%")\n'
                       'plt.title("Heart attacks in one year")\n'
                       'plt.ylabel("Patients (%)")\n'
                       'plt.ylim(0, 2.5)',
                       None,
                       'chart')],
         'quiz': (3, [2, 0, 1]),
         'say': {'en': {'hook': ['A chart can be true and still mislead. The axis range, the line through the points, the comparison chosen: all push the reader towards a conclusion.',
                                 'Today: read the axes first, correlation is not causation, and what fifty percent fewer really means.'],
                        'c': ['The same five points, drawn twice. On a y axis from ninety-eight to a hundred the fall looks alarming; from ninety to a hundred and two, with the limit at ninety-five, '
                              "it's nearly flat, with three percent to spare.",
                              "Eight districts: more paracetamol sold where there are more dengue cases, with r at zero point nine seven. Paracetamol doesn't cause dengue; dengue causes fever, and "
                              'fever sends people to buy paracetamol.',
                              "Placebo two percent, drug one percent. That's a fifty percent relative reduction, but an absolute reduction of one percentage point: treat a hundred patients for a "
                              'year to prevent one heart attack.'],
                        'e': ['A trend line needs x and y of the same length. Five months and four results give a TypeError.',
                              'And round the number, not the table. corrcoef returns a table, so take the value at zero, one before you round it.']},
                 'hi': {'hook': ['Chart सच्चा होकर भी गुमराह कर सकता है। Axis की range, points के बीच की line, चुनी गई तुलना: सब reader को एक नतीजे की ओर धकेलते हैं।',
                                 'आज: पहले axes पढ़िए, correlation का मतलब causation नहीं, और पचास percent कम का असली मतलब।'],
                        'c': ['वही पाँच points, दो बार। अट्ठानवे से सौ तक के y axis पर गिरावट डरावनी लगती है; नब्बे से एक सौ दो तक, पचानवे पर limit के साथ, लगभग सीधी है, तीन percent की गुंजाइश के '
                              'साथ।',
                              'आठ districts: जहाँ dengue cases ज़्यादा, वहाँ paracetamol ज़्यादा बिका, r zero point nine seven। Paracetamol से dengue नहीं होता; dengue से बुखार होता है, और बुखार '
                              'लोगों को paracetamol खरीदने भेजता है।',
                              'Placebo दो percent, दवा एक percent। ये पचास percent relative कमी है, पर absolute कमी एक percentage point: एक heart attack रोकने के लिए सौ patients का साल भर इलाज।'],
                        'e': ['Trend line के लिए x और y की length बराबर चाहिए। पाँच months और चार results से TypeError आता है।',
                              'और number को round कीजिए, table को नहीं। corrcoef table लौटाता है, इसलिए round करने से पहले zero, one वाली value लीजिए।']},
                 'kn': {'hook': ['Chart ಸತ್ಯವಾಗಿದ್ದೂ ದಾರಿ ತಪ್ಪಿಸಬಹುದು. Axis range, points ಮೂಲಕ ಎಳೆದ line, ಆಯ್ಕೆ ಮಾಡಿದ ಹೋಲಿಕೆ: ಎಲ್ಲವೂ reader ಅನ್ನು ಒಂದು ತೀರ್ಮಾನದ ಕಡೆ ತಳ್ಳುತ್ತವೆ.',
                                 'ಇವತ್ತು: ಮೊದಲು axes ಓದಿ, correlation ಅಂದರೆ causation ಅಲ್ಲ, ಮತ್ತು ಐವತ್ತು percent ಕಡಿಮೆ ಅಂದರೆ ನಿಜವಾಗಿ ಏನು.'],
                        'c': ['ಅದೇ ಐದು points, ಎರಡು ಸಲ. ತೊಂಬತ್ತೆಂಟರಿಂದ ನೂರರ y axis ನಲ್ಲಿ ಇಳಿತ ಆತಂಕಕಾರಿ; ತೊಂಬತ್ತರಿಂದ ನೂರ ಎರಡರವರೆಗೆ, ತೊಂಬತ್ತೈದರಲ್ಲಿ limit ಜೊತೆ, ಬಹುತೇಕ ಸಮತಟ್ಟು, ಮೂರು percent '
                              'ಅಂತರದೊಂದಿಗೆ.',
                              'ಎಂಟು districts: dengue cases ಹೆಚ್ಚಿರುವಲ್ಲಿ paracetamol ಹೆಚ್ಚು ಮಾರಾಟ, r zero point nine seven. Paracetamol dengue ತರಲ್ಲ; dengue ಜ್ವರ ತರುತ್ತೆ, ಜ್ವರ ಜನರನ್ನು paracetamol '
                              'ಖರೀದಿಗೆ ಕಳಿಸುತ್ತೆ.',
                              'Placebo ಎರಡು percent, ಔಷಧ ಒಂದು percent. ಇದು ಐವತ್ತು percent relative ಇಳಿಕೆ, ಆದರೆ absolute ಇಳಿಕೆ ಒಂದು percentage point: ಒಂದು heart attack ತಡೆಯಲು ನೂರು patients ಗೆ ಒಂದು '
                              'ವರ್ಷ ಚಿಕಿತ್ಸೆ.'],
                        'e': ['Trend line ಗೆ x ಮತ್ತು y ಒಂದೇ length ಇರಬೇಕು. ಐದು months ಮತ್ತು ನಾಲ್ಕು results TypeError ಕೊಡುತ್ತವೆ.',
                              'ಮತ್ತು number ಅನ್ನು round ಮಾಡಿ, table ಅನ್ನಲ್ಲ. corrcoef table ಕೊಡುತ್ತೆ, ಹಾಗಾಗಿ round ಮಾಡುವ ಮುಂಚೆ zero, one value ತೆಗೆದುಕೊಳ್ಳಿ.']}}}}

SPEAK = {'5-1': {'en': {'q1': 'What does axhline with ninety-five draw?',
                'q2': 'The answer is B: a horizontal line across the chart at ninety-five. axhline draws a horizontal line at a y value, used for limits. axvline is vertical.',
                'r1': 'Import pyplot as plt, then plt dot plot draws a line plot: a point at each x and y pair, joined in order. plt dot show shows it.',
                'r3': 'marker, color and linestyle change the look; xlabel, ylabel and title name the axes and the chart.',
                'r4': 'Several plot calls draw several lines on one chart; label and legend say which is which.'},
         'hi': {'q1': 'पचानवे के साथ axhline क्या बनाता है?',
                'q2': 'सही जवाब है B: पचानवे पर chart के आर-पार एक horizontal line। axhline किसी y value पर horizontal line बनाता है, limits के लिए। axvline vertical है।',
                'r1': 'pyplot को plt नाम से import कीजिए, फिर plt dot plot line plot बनाता है: हर x और y जोड़ी पर एक point, क्रम से जुड़े। plt dot show उसे दिखाता है।',
                'r3': 'marker, color और linestyle look बदलते हैं; xlabel, ylabel और title axes और chart को नाम देते हैं।',
                'r4': 'कई plot calls एक chart पर कई lines बनाते हैं; label और legend बताते हैं कौन-सी line कौन-सी है।'},
         'kn': {'q1': 'ತೊಂಬತ್ತೈದರ ಜೊತೆ axhline ಏನು ಬರೆಯುತ್ತೆ?',
                'q2': 'ಸರಿಯಾದ ಉತ್ತರ B: ತೊಂಬತ್ತೈದರಲ್ಲಿ chart ಉದ್ದಕ್ಕೂ ಒಂದು horizontal line. axhline ಒಂದು y value ನಲ್ಲಿ horizontal line ಎಳೆಯುತ್ತೆ, limits ಗಾಗಿ. axvline vertical.',
                'r1': 'pyplot ಅನ್ನು plt ಅಂತ import ಮಾಡಿ, ನಂತರ plt dot plot line plot ಬರೆಯುತ್ತೆ: ಪ್ರತಿ x ಮತ್ತು y ಜೋಡಿಗೆ ಒಂದು point, ಕ್ರಮವಾಗಿ ಜೋಡಿಸಿದ್ದು. plt dot show ಅದನ್ನು ತೋರಿಸುತ್ತೆ.',
                'r3': 'marker, color ಮತ್ತು linestyle look ಬದಲಿಸುತ್ತವೆ; xlabel, ylabel ಮತ್ತು title axes ಮತ್ತು chart ಗೆ ಹೆಸರು ಕೊಡುತ್ತವೆ.',
                'r4': 'ಹಲವು plot calls ಒಂದೇ chart ಮೇಲೆ ಹಲವು lines ಬರೆಯುತ್ತವೆ; label ಮತ್ತು legend ಯಾವುದು ಯಾವುದು ಅಂತ ಹೇಳುತ್ತವೆ.'}},
 '5-2': {'en': {'r1': 'A histogram shows how one measurement is spread: each bar counts the values in its bin.',
                'r2': 'A scatter plot shows whether two measurements move together, and the correlation runs from minus one to plus one. Correlation is not cause.',
                'r3': 'A box plot compares groups: the median in the box, the box from Q1 to Q3, and whiskers to the extreme normal values.',
                'r4': 'Points more than one and a half times the IQR beyond the box are drawn as outliers. An outlier is investigated, never deleted or retested away.'},
         'hi': {'r1': 'Histogram दिखाता है कि एक measurement कैसे फैली है: हर bar अपने bin की values गिनता है।',
                'r2': 'Scatter plot दिखाता है कि दो measurements साथ बदलती हैं या नहीं, और correlation minus one से plus one तक होता है। Correlation, cause नहीं है।',
                'r3': 'Box plot groups की तुलना करता है: box में median, Q1 से Q3 तक box, और सामान्य extreme values तक whiskers।',
                'r4': 'Box से IQR के डेढ़ गुने से ज़्यादा दूर के points outliers बनते हैं। Outlier की जाँच होती है, उसे कभी delete या दोबारा test करके हटाया नहीं जाता।'},
         'kn': {'r1': 'Histogram ಒಂದು measurement ಹೇಗೆ ಹರಡಿದೆ ಅಂತ ತೋರಿಸುತ್ತೆ: ಪ್ರತಿ bar ತನ್ನ bin ನ values ಎಣಿಸುತ್ತೆ.',
                'r2': 'Scatter plot ಎರಡು measurements ಜೊತೆಯಾಗಿ ಬದಲಾಗುತ್ತವೆಯೇ ಅಂತ ತೋರಿಸುತ್ತೆ, correlation minus one ಇಂದ plus one ವರೆಗೆ. Correlation ಅಂದರೆ cause ಅಲ್ಲ.',
                'r3': 'Box plot groups ಹೋಲಿಸುತ್ತೆ: box ನಲ್ಲಿ median, Q1 ಇಂದ Q3 ವರೆಗೆ box, ಸಾಮಾನ್ಯ extreme values ವರೆಗೆ whiskers.',
                'r4': 'Box ಇಂದ IQR ನ ಒಂದೂವರೆ ಪಟ್ಟಿಗಿಂತ ಹೆಚ್ಚು ದೂರದ points outliers. Outlier ತನಿಖೆ ಮಾಡಲಾಗುತ್ತೆ, ಎಂದೂ delete ಅಥವಾ ಮರು-test ಮಾಡಿ ತೆಗೆಯುವುದಿಲ್ಲ.'}},
 '5-3': {'en': {'q1': 'Why set the y limits from zero to two hundred on a chart of a fall from one eighty-two to one twenty-seven?',
                'r1': 'title, xlabel and ylabel name the chart and its axes, and every axis label carries its unit.',
                'r2': 'Give each line a label, then call legend after the plots, with loc to put it where it covers no data.',
                'r3': 'ylim sets an honest range, xticks places the ticks and grid helps reading values. A chart must not exaggerate an effect.',
                'r4': 'annotate points at events, text writes notes, and axhspan shades a target band.'},
         'hi': {'q1': 'एक सौ बयासी से एक सौ सत्ताईस तक की गिरावट वाले chart पर y limits शून्य से दो सौ क्यों रखें?',
                'r1': 'title, xlabel और ylabel chart और उसकी axes को नाम देते हैं, और हर axis label में उसकी unit होती है।',
                'r2': 'हर line को label दीजिए, फिर plots के बाद legend call कीजिए, loc के साथ, ताकि वो कोई data न ढके।',
                'r3': 'ylim ईमानदार range तय करता है, xticks ticks रखता है और grid values पढ़ने में मदद करता है। Chart को effect बढ़ा-चढ़ाकर नहीं दिखाना चाहिए।',
                'r4': 'annotate घटनाओं की ओर इशारा करता है, text notes लिखता है, और axhspan target band shade करता है।'},
         'kn': {'q1': 'ನೂರ ಎಂಬತ್ತೆರಡರಿಂದ ನೂರ ಇಪ್ಪತ್ತೇಳರ ಇಳಿತದ chart ಮೇಲೆ y limits ಸೊನ್ನೆಯಿಂದ ಇನ್ನೂರು ಯಾಕೆ?',
                'r1': 'title, xlabel ಮತ್ತು ylabel chart ಮತ್ತು ಅದರ axes ಗೆ ಹೆಸರು ಕೊಡುತ್ತವೆ, ಪ್ರತಿ axis label ನಲ್ಲಿ ಅದರ unit ಇರುತ್ತೆ.',
                'r2': 'ಪ್ರತಿ line ಗೆ label ಕೊಡಿ, plots ಆದ ಮೇಲೆ legend call ಮಾಡಿ, loc ಜೊತೆ, data ಮುಚ್ಚದ ಜಾಗದಲ್ಲಿ.',
                'r3': 'ylim ಪ್ರಾಮಾಣಿಕ range ನಿಗದಿ ಮಾಡುತ್ತೆ, xticks ticks ಇಡುತ್ತೆ, grid values ಓದಲು ಸಹಾಯ ಮಾಡುತ್ತೆ. Chart effect ಅನ್ನು ಉತ್ಪ್ರೇಕ್ಷಿಸಬಾರದು.',
                'r4': 'annotate ಘಟನೆಗಳನ್ನು ತೋರಿಸುತ್ತೆ, text notes ಬರೆಯುತ್ತೆ, axhspan target band shade ಮಾಡುತ್ತೆ.'}},
 '5-4': {'en': {'r2': 'Cmax is the highest concentration, and Tmax is the time at the same position in the list. Cmax is the highest measured value, not a guess between samples.',
                'r3': 'The therapeutic window, from MEC to MTC, is shaded with axhspan. The time the curve stays above MEC guides the dosing interval.',
                'r4': 'The AUC, the total exposure, is worked out with the trapezoidal rule, and shaded with fill between.'},
         'hi': {'r2': 'Cmax सबसे ऊँचा concentration है, और Tmax list में उसी position का time। Cmax सबसे ऊँची मापी गई value है, samples के बीच का अनुमान नहीं।',
                'r3': 'MEC से MTC तक की therapeutic window axhspan से shade होती है। Curve MEC से ऊपर जितनी देर रहता है, उससे dosing interval तय होता है।',
                'r4': 'AUC, यानी कुल exposure, trapezoidal rule से निकलता है, और fill between से shade होता है।'},
         'kn': {'r2': 'Cmax ಅತಿ ಹೆಚ್ಚು concentration, Tmax list ನಲ್ಲಿ ಅದೇ position ನ time. Cmax ಅತಿ ಹೆಚ್ಚು ಅಳೆದ value, samples ನಡುವಿನ ಅಂದಾಜು ಅಲ್ಲ.',
                'r3': 'MEC ಇಂದ MTC ವರೆಗಿನ therapeutic window axhspan ಇಂದ shade ಆಗುತ್ತೆ. Curve MEC ಗಿಂತ ಮೇಲೆ ಇರುವ ಸಮಯ dosing interval ಗೆ ದಾರಿ ತೋರಿಸುತ್ತೆ.',
                'r4': 'AUC, ಅಂದರೆ ಒಟ್ಟು exposure, trapezoidal rule ಇಂದ ಲೆಕ್ಕ ಆಗುತ್ತೆ, fill between ಇಂದ shade ಆಗುತ್ತೆ.'}},
 '5-5': {'en': {'q2': 'The answer is A: Y, six per thousand. X is two hundred over a hundred thousand, times a thousand: two. Y is sixty over ten thousand, times a thousand: six. Y has fewer reports '
                      'but a three times higher rate.',
                'r1': 'A bar chart compares separate categories. Sort the bars, write the value on each, and keep the axis starting at zero.',
                'r2': 'A reporting rate, reports divided by prescriptions times a thousand, allows for how much each drug is used. Counts alone make the most-used drug look worst.',
                'r3': 'Grouped bars sit side by side, half a bar width either side of each position. Stacked bars use bottom to show a total and its parts.'},
         'hi': {'q2': 'सही जवाब है A: Y, हज़ार में छह। X है एक लाख में दो सौ, गुणा हज़ार: दो। Y है दस हज़ार में साठ, गुणा हज़ार: छह। Y की reports कम हैं, पर rate तीन गुना।',
                'r1': 'Bar chart अलग-अलग categories की तुलना करता है। Bars sort कीजिए, हर bar पर value लिखिए, और axis शून्य से शुरू रखिए।',
                'r2': 'Reporting rate, यानी reports भाग prescriptions गुणा हज़ार, हर दवा के use को ध्यान में रखता है। अकेले counts सबसे ज़्यादा use होने वाली दवा को सबसे बुरा दिखाते हैं।',
                'r3': 'Grouped bars साथ-साथ होती हैं, हर position के दोनों ओर आधी bar की चौड़ाई पर। Stacked bars कुल और उसके हिस्से दिखाने के लिए bottom use करती हैं।'},
         'kn': {'q2': 'ಸರಿಯಾದ ಉತ್ತರ A: Y, ಸಾವಿರಕ್ಕೆ ಆರು. X ಒಂದು ಲಕ್ಷದಲ್ಲಿ ಇನ್ನೂರು, ಗುಣಿಸು ಸಾವಿರ: ಎರಡು. Y ಹತ್ತು ಸಾವಿರದಲ್ಲಿ ಅರವತ್ತು, ಗುಣಿಸು ಸಾವಿರ: ಆರು. Y ಗೆ ಕಡಿಮೆ reports, ಆದರೆ ಮೂರು ಪಟ್ಟು rate.',
                'r1': 'Bar chart ಬೇರೆ ಬೇರೆ categories ಹೋಲಿಸುತ್ತೆ. Bars sort ಮಾಡಿ, ಪ್ರತಿ bar ಮೇಲೆ value ಬರೆಯಿರಿ, axis ಸೊನ್ನೆಯಿಂದ ಶುರುವಾಗಲಿ.',
                'r2': 'Reporting rate, ಅಂದರೆ reports ಭಾಗಿಸು prescriptions ಗುಣಿಸು ಸಾವಿರ, ಪ್ರತಿ ಔಷಧ ಎಷ್ಟು ಬಳಕೆಯಾಯಿತು ಅಂತ ಪರಿಗಣಿಸುತ್ತೆ. ಕೇವಲ counts ಹೆಚ್ಚು ಬಳಸುವ ಔಷಧವನ್ನು ಕೆಟ್ಟದಾಗಿ ತೋರಿಸುತ್ತವೆ.',
                'r3': 'Grouped bars ಪಕ್ಕ ಪಕ್ಕ, ಪ್ರತಿ position ನ ಎರಡೂ ಕಡೆ ಅರ್ಧ bar ಅಗಲದಲ್ಲಿ. Stacked bars ಒಟ್ಟು ಮತ್ತು ಭಾಗಗಳನ್ನು ತೋರಿಸಲು bottom ಬಳಸುತ್ತವೆ.'}},
 '5-6': {'en': {'q1': 'Q is eighty percent at thirty minutes. At stage S1, what must each of the six tablets release?',
                'q2': 'The answer is B: at least eighty-five percent. Stage S1 needs every tablet at Q plus five, here eighty-five. Otherwise the test goes on to S2.',
                'r2': 'Keep six tablets as a 2D array. The mean and standard deviation down each column give the values at each time, and errorbar shows them.',
                'r3': 'With a specification Q, stage S1 needs every tablet at Q plus five or more; otherwise the test goes to S2. Every result is reported: re-testing to pass is testing into '
                      'compliance.'},
         'hi': {'q1': 'तीस minute पर Q अस्सी percent है। Stage S1 पर छह में से हर tablet को कितना release करना चाहिए?',
                'q2': 'सही जवाब है B: कम से कम पचासी percent। Stage S1 में हर tablet Q plus पाँच पर चाहिए, यहाँ पचासी। नहीं तो test S2 पर जाता है।',
                'r2': 'छह tablets को 2D array में रखिए। हर column का mean और standard deviation हर समय की values देते हैं, और errorbar उन्हें दिखाता है।',
                'r3': 'Specification Q के साथ, stage S1 में हर tablet Q plus पाँच या ज़्यादा पर चाहिए; नहीं तो test S2 पर जाता है। हर result report होता है: pass करने के लिए दोबारा test करना testing '
                      'into compliance है।'},
         'kn': {'q1': 'ಮೂವತ್ತು minute ನಲ್ಲಿ Q ಎಂಬತ್ತು percent. Stage S1 ನಲ್ಲಿ ಆರು tablets ಪ್ರತಿಯೊಂದೂ ಎಷ್ಟು release ಮಾಡಬೇಕು?',
                'q2': 'ಸರಿಯಾದ ಉತ್ತರ B: ಕನಿಷ್ಠ ಎಂಬತ್ತೈದು percent. Stage S1 ಗೆ ಪ್ರತಿ tablet Q plus ಐದು ಬೇಕು, ಇಲ್ಲಿ ಎಂಬತ್ತೈದು. ಇಲ್ಲದಿದ್ದರೆ test S2 ಗೆ ಹೋಗುತ್ತೆ.',
                'r2': 'ಆರು tablets ಅನ್ನು 2D array ಆಗಿ ಇಡಿ. ಪ್ರತಿ column ನ mean ಮತ್ತು standard deviation ಪ್ರತಿ ಸಮಯದ values ಕೊಡುತ್ತವೆ, errorbar ಅವನ್ನು ತೋರಿಸುತ್ತೆ.',
                'r3': 'Specification Q ಜೊತೆ, stage S1 ಗೆ ಪ್ರತಿ tablet Q plus ಐದು ಅಥವಾ ಹೆಚ್ಚು ಬೇಕು; ಇಲ್ಲದಿದ್ದರೆ test S2 ಗೆ. ಪ್ರತಿ result report ಆಗುತ್ತೆ: pass ಮಾಡಲು ಮತ್ತೆ test ಮಾಡುವುದು testing into '
                      'compliance.'}},
 '5-7': {'en': {'q1': 'The correlation between ice cream sales and heat stroke cases is zero point nine five. What can you conclude?',
                'r2': 'polyfit with degree one fits a straight trend line. Beyond the data it is extrapolation, a prediction that later tests must confirm.',
                'r3': 'corrcoef gives r. A strong correlation does not show which causes which, or rule out a confounder.'},
         'hi': {'q1': 'Ice cream की बिक्री और heat stroke cases के बीच correlation zero point nine five है। आप क्या निष्कर्ष निकाल सकते हैं?',
                'r2': 'Degree one के साथ polyfit सीधी trend line fit करता है। Data से आगे यह extrapolation है, एक अनुमान जिसकी पुष्टि आगे के tests करेंगे।',
                'r3': 'corrcoef r देता है। मज़बूत correlation न यह दिखाता है कि कौन किसका कारण है, न confounder को खारिज करता है।'},
         'kn': {'q1': 'Ice cream ಮಾರಾಟ ಮತ್ತು heat stroke cases ನಡುವಿನ correlation zero point nine five. ನೀವು ಏನು ತೀರ್ಮಾನಿಸಬಹುದು?',
                'r2': 'Degree one ಜೊತೆ polyfit ನೇರ trend line fit ಮಾಡುತ್ತೆ. Data ಆಚೆಗೆ ಅದು extrapolation, ಮುಂದಿನ tests ದೃಢೀಕರಿಸಬೇಕಾದ ಊಹೆ.',
                'r3': 'corrcoef r ಕೊಡುತ್ತೆ. ಬಲವಾದ correlation ಯಾವುದು ಯಾವುದಕ್ಕೆ ಕಾರಣ ಅಂತ ತೋರಿಸಲ್ಲ, confounder ಅನ್ನು ತಳ್ಳಿಹಾಕುವುದೂ ಇಲ್ಲ.'}}}
