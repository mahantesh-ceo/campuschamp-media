"""Unit IV lesson videos (4.1-4.6, pandas): narration and on-screen words per language.

Same episode shape as the earlier units (see unit1_text.py). The read_csv examples in 4.2 read and write
files, so their output is given here (checked by running them next to a stock.csv of
"drug,strips / Paracetamol,120 / Metformin,45 / Insulin,0"); every other example is run by the builder.
"""

TITLE = {'4-2': {'en': 'Reading CSV and Excel files', 'hi': 'CSV और Excel files पढ़ना', 'kn': 'CSV ಮತ್ತು Excel files ಓದುವುದು'},
 '4-3': {'en': 'Inspecting data', 'hi': 'Data की जाँच', 'kn': 'Data ಪರಿಶೀಲನೆ'},
 '4-4': {'en': 'Cleaning data and missing values',
         'hi': 'Data की सफ़ाई और missing values',
         'kn': 'Data ಸ್ವಚ್ಛಗೊಳಿಸುವುದು ಮತ್ತು missing values'},
 '4-5': {'en': 'Filtering and selecting data', 'hi': 'Data filter और select करना', 'kn': 'Data filter ಮತ್ತು select ಮಾಡುವುದು'},
 '4-6': {'en': 'Grouping and aggregation', 'hi': 'Grouping और aggregation', 'kn': 'Grouping ಮತ್ತು aggregation'},
 '5-1': {'en': 'Line plots', 'hi': 'Line plots', 'kn': 'Line plots'}}

ICON = {'4-1': '🗂️', '4-2': '📥', '4-3': '🔍', '4-4': '🧹', '4-5': '🎯', '4-6': '📊'}

NEXT = {'4-1': '4-2', '4-2': '4-3', '4-3': '4-4', '4-4': '4-5', '4-5': '4-6', '4-6': '5-1'}

EP = {'4-1': {'quiz': (1, [0, 1, 3]),
         'concepts': [(0,
                       'import pandas as pd\n'
                       'stock = pd.Series(\n'
                       '    [120, 45, 0],\n'
                       '    index=["Paracetamol", "Metformin", "Insulin"],\n'
                       ')\n'
                       'print(stock)',
                       None,
                       'code'),
                      (1,
                       'import pandas as pd\n'
                       'stock = pd.Series(\n'
                       '    [120, 45, 0],\n'
                       '    index=["Paracetamol", "Metformin", "Insulin"],\n'
                       ')\n'
                       'print(stock["Metformin"])',
                       None,
                       'code'),
                      (2,
                       'import pandas as pd\n'
                       'register = pd.DataFrame({\n'
                       '    "drug": ["Paracetamol", "Metformin"],\n'
                       '    "price": [20, 35],\n'
                       '})\n'
                       'print(register.shape)\n'
                       'print(register["price"].sum())',
                       None,
                       'code')],
         'say': {'en': {'hook': ['A stock register lists each medicine by name. A plain list only knows positions; a pandas '
                                 'Series knows the name of every value.',
                                 'Today: pandas Series and DataFrames, the tables the rest of this unit is built on.'],
                        'c': ["A Series is one column of values, with a label for each one. print shows every medicine's name "
                              'beside its stock, and the type at the end.',
                              'The index lets you ask by name, not by position. Asking for Metformin gives forty-five.',
                              'A DataFrame is a table: several columns sharing one index. shape gives two rows and two columns, '
                              'and the price column adds up to fifty-five.'],
                        'e': ["Ask for a label that isn't in the index, even with one letter missing, and pandas gives a "
                              'KeyError.',
                              'And every column of a new DataFrame must have the same length. Otherwise you get a ValueError.']},
                 'hi': {'hook': ['Stock register हर दवा को नाम से लिखता है। सादी list सिर्फ positions जानती है; pandas Series हर '
                                 'value का नाम जानती है।',
                                 'आज: pandas Series और DataFrames, वो tables जिन पर ये पूरा unit बना है।'],
                        'c': ['Series values का एक column है, हर value के साथ एक label। print हर दवा का नाम उसके stock के साथ '
                              'दिखाता है, और आखिर में type।',
                              'Index से नाम से माँग सकते हैं, position से नहीं। Metformin माँगने पर पैंतालीस मिलता है।',
                              'DataFrame एक table है: कई columns, एक ही index। shape देता है दो rows और दो columns, और price '
                              'column का जोड़ पचपन है।'],
                        'e': ['ऐसा label माँगा जो index में नहीं है, चाहे एक letter छूटा हो, तो pandas KeyError देता है।',
                              'और नए DataFrame के हर column की length बराबर होनी चाहिए। वरना ValueError आता है।']},
                 'kn': {'hook': ['Stock register ಪ್ರತಿ ಔಷಧವನ್ನು ಹೆಸರಿಂದ ಬರೆಯುತ್ತೆ. ಸಾಮಾನ್ಯ list ಗೆ positions ಮಾತ್ರ ಗೊತ್ತು; '
                                 'pandas Series ಗೆ ಪ್ರತಿ value ನ ಹೆಸರು ಗೊತ್ತು.',
                                 'ಇವತ್ತು: pandas Series ಮತ್ತು DataFrames, ಈ unit ಪೂರ್ತಿ ಇವುಗಳ ಮೇಲೆ ನಿಂತಿದೆ.'],
                        'c': ['Series ಅಂದರೆ values ನ ಒಂದು column, ಪ್ರತಿ value ಗೆ ಒಂದು label. print ಪ್ರತಿ ಔಷಧದ ಹೆಸರನ್ನು ಅದರ stock '
                              'ಜೊತೆ ತೋರಿಸುತ್ತೆ, ಕೊನೆಯಲ್ಲಿ type.',
                              'Index ಇಂದ ಹೆಸರಿನಿಂದ ಕೇಳಬಹುದು, position ಇಂದ ಅಲ್ಲ. Metformin ಕೇಳಿದರೆ ನಲವತ್ತೈದು ಸಿಗುತ್ತೆ.',
                              'DataFrame ಒಂದು table: ಹಲವು columns, ಒಂದೇ index. shape ಎರಡು rows ಮತ್ತು ಎರಡು columns ಕೊಡುತ್ತೆ, '
                              'price column ನ ಮೊತ್ತ ಐವತ್ತೈದು.'],
                        'e': ['Index ನಲ್ಲಿ ಇಲ್ಲದ label ಕೇಳಿದರೆ, ಒಂದು ಅಕ್ಷರ ತಪ್ಪಿದರೂ, pandas KeyError ಕೊಡುತ್ತೆ.',
                              'ಮತ್ತು ಹೊಸ DataFrame ನ ಪ್ರತಿ column ಒಂದೇ length ಇರಬೇಕು. ಇಲ್ಲದಿದ್ದರೆ ValueError ಬರುತ್ತೆ.']}}},
 '4-2': {'quiz': (3, [2, 0, 1]),
         'concepts': [(0,
                       'import pandas as pd\nstock = pd.read_csv("stock.csv")\nprint(stock)',
                       '          drug  strips\n0  Paracetamol     120\n1    Metformin      45\n2      Insulin       0',
                       'code'),
                      (1,
                       'import pandas as pd\n'
                       'stock = pd.read_csv("stock.csv", index_col="drug")\n'
                       'print(stock["strips"]["Metformin"])',
                       '45',
                       'code'),
                      (4,
                       'import pandas as pd\n'
                       'stock = pd.read_csv("stock.csv")\n'
                       'stock.to_csv("backup.csv", index=False)\n'
                       'print(pd.read_csv("backup.csv").shape)',
                       '(3, 2)',
                       'code')],
         'say': {'en': {'hook': ['Nobody types a thousand rows of stock into a program. The data is already in a CSV file or an '
                                 'Excel workbook.',
                                 'Today: reading CSV and Excel files into pandas in one line, and writing results back out.'],
                        'c': ['pandas reads the whole file into a DataFrame in one line. The header becomes the column names, '
                              'and the numbers are already numbers.',
                              "Choosing the drug column as the index labels each row by its drug, so you can ask for Metformin's "
                              'strips by name: forty-five.',
                              'Writing the table out saves it as a new CSV file. index equals False leaves out the row numbers, '
                              'so reading it back gives the same three rows and two columns.'],
                        'e': ["A file name has to match exactly, capital letters too. Stock with a capital S doesn't exist, so "
                              'pandas gives a FileNotFoundError.',
                              "And if you ask for a column the file doesn't have, pandas stops with a ValueError."]},
                 'hi': {'hook': ['कोई भी हज़ार rows का stock program में type नहीं करता। Data पहले से CSV file या Excel workbook '
                                 'में होता है।',
                                 'आज: CSV और Excel files को एक line में pandas में पढ़ना, और results वापस लिखना।'],
                        'c': ['pandas पूरी file को एक line में DataFrame में पढ़ लेता है। Header column के नाम बन जाता है, और '
                              'numbers पहले से numbers होते हैं।',
                              'Drug column को index चुनने से हर row पर उसकी दवा का label लग जाता है, इसलिए Metformin की strips '
                              'नाम से माँग सकते हैं: पैंतालीस।',
                              'Table को बाहर लिखने से वो नई CSV file में save होता है। index बराबर False row numbers छोड़ देता '
                              'है, इसलिए वापस पढ़ने पर वही तीन rows और दो columns मिलते हैं।'],
                        'e': ['File का नाम बिल्कुल match होना चाहिए, capital letters भी। Capital S वाली Stock file है ही नहीं, '
                              'इसलिए pandas FileNotFoundError देता है।',
                              'और file में जो column नहीं है उसे माँगा, तो pandas ValueError पर रुकता है।']},
                 'kn': {'hook': ['ಸಾವಿರ rows stock ಅನ್ನು ಯಾರೂ program ಗೆ type ಮಾಡಲ್ಲ. Data ಮೊದಲೇ CSV file ಅಥವಾ Excel workbook '
                                 'ನಲ್ಲಿ ಇರುತ್ತೆ.',
                                 'ಇವತ್ತು: CSV ಮತ್ತು Excel files ಅನ್ನು ಒಂದೇ line ನಲ್ಲಿ pandas ಗೆ ಓದುವುದು, ಮತ್ತು results ವಾಪಸ್ '
                                 'ಬರೆಯುವುದು.'],
                        'c': ['pandas ಇಡೀ file ಅನ್ನು ಒಂದೇ line ನಲ್ಲಿ DataFrame ಆಗಿ ಓದುತ್ತೆ. Header column ಹೆಸರುಗಳಾಗುತ್ತೆ, '
                              'numbers ಮೊದಲೇ numbers ಆಗಿರುತ್ತವೆ.',
                              'Drug column ಅನ್ನು index ಆಗಿ ಆರಿಸಿದರೆ ಪ್ರತಿ row ಗೆ ಅದರ ಔಷಧದ label ಬರುತ್ತೆ, ಹಾಗಾಗಿ Metformin ನ '
                              'strips ಅನ್ನು ಹೆಸರಿಂದ ಕೇಳಬಹುದು: ನಲವತ್ತೈದು.',
                              'Table ಅನ್ನು ಹೊರಗೆ ಬರೆದರೆ ಅದು ಹೊಸ CSV file ಆಗಿ save ಆಗುತ್ತೆ. index ಸಮ False row numbers ಬಿಡುತ್ತೆ, '
                              'ಹಾಗಾಗಿ ವಾಪಸ್ ಓದಿದಾಗ ಅದೇ ಮೂರು rows ಮತ್ತು ಎರಡು columns ಸಿಗುತ್ತವೆ.'],
                        'e': ['File ಹೆಸರು ನಿಖರವಾಗಿ match ಆಗಬೇಕು, capital letters ಕೂಡ. Capital S ಇರುವ Stock file ಇಲ್ಲ, ಅದಕ್ಕೇ '
                              'pandas FileNotFoundError ಕೊಡುತ್ತೆ.',
                              'ಮತ್ತು file ನಲ್ಲಿ ಇಲ್ಲದ column ಕೇಳಿದರೆ pandas ValueError ಕೊಟ್ಟು ನಿಲ್ಲುತ್ತೆ.']}}},
 '4-3': {'quiz': (2, [1, 0, 2]),
         'concepts': [(1,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "batch": ["B1", "B2", "B3", "B4"],\n'
                       '    "assay": [99.2, 94.1, 101.5, None],\n'
                       '})\n'
                       'print(qc.shape)\n'
                       'print(qc["assay"].dtype)',
                       None,
                       'code'),
                      (3,
                       'import pandas as pd\nassay = pd.Series([99.2, 94.1, 101.5, 98.0])\nprint(assay.describe().round(1))',
                       None,
                       'code'),
                      (4,
                       'import pandas as pd\nassay = pd.Series([99.2, 94.1, None, 98.0])\nprint(assay.isna().sum())',
                       None,
                       'code')],
         'say': {'en': {'hook': ['Before you calculate anything from a lab file, look at it. How many rows? Which types? Is '
                                 'anything missing?',
                                 'Today: inspecting a DataFrame with shape, dtypes, describe and isna.'],
                        'c': ['shape gives rows and columns: four batches, two columns. The assay column is float sixty-four, a '
                              'decimal type, and a missing value would need one anyway.',
                              'describe gives the count, mean, spread, minimum, quartiles and maximum in one call. The minimum, '
                              'ninety-four point one, is below ninety-five, so at least one batch fails.',
                              'isna marks every missing value as True, and sum counts them: one assay result is missing.'],
                        'e': ['shape is a value, not a method. Write it with round brackets, as if you were calling it, and '
                              'Python gives a TypeError.',
                              'And describe is a method. Forget its round brackets and use square brackets on it, and you get a '
                              'TypeError too.']},
                 'hi': {'hook': ['Lab file से कुछ भी गणना करने से पहले उसे देखिए। कितनी rows? कौन-से types? कुछ missing तो नहीं?',
                                 'आज: shape, dtypes, describe और isna से DataFrame की जाँच।'],
                        'c': ['shape rows और columns देता है: चार batches, दो columns। Assay column float चौंसठ है, decimal '
                              'type, और missing value को वैसे भी यही चाहिए।',
                              'describe एक ही call में count, mean, फैलाव, minimum, quartiles और maximum देता है। Minimum '
                              'चौरानवे point एक, पचानवे से कम है, इसलिए कम से कम एक batch fail है।',
                              'isna हर missing value को True बनाता है, और sum उन्हें गिनता है: एक assay result missing है।'],
                        'e': ['shape एक value है, method नहीं। उसे गोल brackets के साथ लिखा, जैसे call कर रहे हों, तो Python '
                              'TypeError देता है।',
                              'और describe एक method है। उसके गोल brackets भूलकर उस पर square brackets लगाए, तो भी TypeError आता '
                              'है।']},
                 'kn': {'hook': ['Lab file ಇಂದ ಯಾವುದೇ ಲೆಕ್ಕ ಮಾಡುವ ಮೊದಲು ಅದನ್ನು ನೋಡಿ. ಎಷ್ಟು rows? ಯಾವ types? ಏನಾದರೂ missing '
                                 'ಇದೆಯಾ?',
                                 'ಇವತ್ತು: shape, dtypes, describe ಮತ್ತು isna ಇಂದ DataFrame ಪರಿಶೀಲನೆ.'],
                        'c': ['shape rows ಮತ್ತು columns ಕೊಡುತ್ತೆ: ನಾಲ್ಕು batches, ಎರಡು columns. Assay column float ಅರವತ್ನಾಲ್ಕು, '
                              'decimal type, missing value ಗೂ ಇದೇ ಬೇಕು.',
                              'describe ಒಂದೇ call ನಲ್ಲಿ count, mean, ಹರಡುವಿಕೆ, minimum, quartiles ಮತ್ತು maximum ಕೊಡುತ್ತೆ. '
                              'Minimum ತೊಂಬತ್ನಾಲ್ಕು point ಒಂದು, ತೊಂಬತ್ತೈದಕ್ಕಿಂತ ಕಡಿಮೆ, ಅದಕ್ಕೇ ಕನಿಷ್ಠ ಒಂದು batch fail.',
                              'isna ಪ್ರತಿ missing value ಅನ್ನು True ಮಾಡುತ್ತೆ, sum ಅವನ್ನು ಎಣಿಸುತ್ತೆ: ಒಂದು assay result missing.'],
                        'e': ['shape ಒಂದು value, method ಅಲ್ಲ. ಅದನ್ನು call ಮಾಡುವಂತೆ ದುಂಡು brackets ಜೊತೆ ಬರೆದರೆ Python TypeError '
                              'ಕೊಡುತ್ತೆ.',
                              'ಮತ್ತು describe ಒಂದು method. ಅದರ ದುಂಡು brackets ಮರೆತು ಅದರ ಮೇಲೆ square brackets ಹಾಕಿದರೆ, ಅದೂ '
                              'TypeError.']}}},
 '4-4': {'quiz': (5, [2, 0, 3]),
         'concepts': [(1,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "batch": ["B1", "B2", "B2"],\n'
                       '    "assay": [99.2, 94.1, 94.1],\n'
                       '})\n'
                       'print(qc.duplicated().sum())\n'
                       'print(len(qc.drop_duplicates()))',
                       None,
                       'code'),
                      (2,
                       'import pandas as pd\n'
                       'drugs = pd.Series([" paracetamol ", "METFORMIN"])\n'
                       'clean = drugs.str.strip().str.title()\n'
                       'print(clean.tolist())',
                       None,
                       'code'),
                      (3,
                       'import pandas as pd\n'
                       'diss = pd.Series(["82", "pending", "79"])\n'
                       'nums = pd.to_numeric(diss, errors="coerce")\n'
                       'print(nums.tolist())',
                       None,
                       'code')],
         'say': {'en': {'hook': ['Real files arrive dirty: the same batch entered twice, names typed in different ways, words in '
                                 'a number column, empty cells.',
                                 'Today: cleaning a DataFrame, fixing each problem in code so the fix can be repeated.'],
                        'c': ['duplicated marks every row that repeats an earlier one, and sum counts them: one. Dropping the '
                              'duplicates removes it, and two rows are left.',
                              'Text methods sit behind dot str. strip removes the spaces at the ends, and title gives each name '
                              'one capital letter, so both drugs are written the same way.',
                              'pandas can turn a text column into numbers. With errors set to coerce, a word like pending '
                              'becomes NaN, a missing value, instead of stopping the program.'],
                        'e': ['Convert a column that still has a word in it, without coerce, and you get a ValueError.',
                              'And string methods need dot str in front of them. Call strip straight on a Series, and you get an '
                              'AttributeError.']},
                 'hi': {'hook': ['असली files गंदी आती हैं: एक ही batch दो बार, नाम अलग-अलग तरह से लिखे, number column में शब्द, '
                                 'खाली cells।',
                                 'आज: DataFrame की सफ़ाई, हर problem को code से ठीक करना ताकि fix दोहराया जा सके।'],
                        'c': ['duplicated हर उस row को mark करता है जो पहले वाली row को दोहराती है, और sum उन्हें गिनता है: एक। '
                              'Duplicates हटाने पर वो चली जाती है, और दो rows बचती हैं।',
                              'Text methods dot str के पीछे होते हैं। strip किनारों की spaces हटाता है, और title हर नाम को एक '
                              'capital letter देता है, इसलिए दोनों दवाएँ एक ही तरह लिखी जाती हैं।',
                              'pandas text column को numbers में बदल सकता है। errors को coerce रखने पर pending जैसा शब्द NaN बन '
                              'जाता है, यानी missing value, और program रुकता नहीं।'],
                        'e': ['जिस column में अभी भी कोई शब्द है उसे coerce के बिना बदला, तो ValueError आता है।',
                              'और string methods के आगे dot str चाहिए। Series पर सीधे strip call किया, तो AttributeError आता '
                              'है।']},
                 'kn': {'hook': ['ನಿಜವಾದ files ಗಲೀಜಾಗಿ ಬರುತ್ತವೆ: ಒಂದೇ batch ಎರಡು ಸಲ, ಹೆಸರುಗಳು ಬೇರೆ ಬೇರೆ ತರಹ, number column ನಲ್ಲಿ '
                                 'ಪದಗಳು, ಖಾಲಿ cells.',
                                 'ಇವತ್ತು: DataFrame ಸ್ವಚ್ಛಗೊಳಿಸುವುದು, ಪ್ರತಿ problem ಅನ್ನು code ಇಂದ ಸರಿಪಡಿಸುವುದು, ಆಗ fix ಮತ್ತೆ '
                                 'ಮಾಡಬಹುದು.'],
                        'c': ['duplicated ಹಿಂದಿನ row ಅನ್ನು ಪುನರಾವರ್ತಿಸುವ ಪ್ರತಿ row ಅನ್ನು mark ಮಾಡುತ್ತೆ, sum ಅವನ್ನು ಎಣಿಸುತ್ತೆ: '
                              'ಒಂದು. Duplicates ತೆಗೆದರೆ ಅದು ಹೋಗುತ್ತೆ, ಎರಡು rows ಉಳಿಯುತ್ತವೆ.',
                              'Text methods dot str ಹಿಂದೆ ಇರುತ್ತವೆ. strip ತುದಿಗಳ spaces ತೆಗೆಯುತ್ತೆ, title ಪ್ರತಿ ಹೆಸರಿಗೆ ಒಂದು '
                              'capital letter ಕೊಡುತ್ತೆ, ಹಾಗಾಗಿ ಎರಡೂ ಔಷಧಗಳು ಒಂದೇ ತರಹ ಕಾಣುತ್ತವೆ.',
                              'pandas text column ಅನ್ನು numbers ಮಾಡಬಹುದು. errors ಅನ್ನು coerce ಇಟ್ಟರೆ pending ತರಹದ ಪದ NaN '
                              'ಆಗುತ್ತೆ, ಅಂದರೆ missing value, program ನಿಲ್ಲಲ್ಲ.'],
                        'e': ['ಇನ್ನೂ ಪದ ಇರುವ column ಅನ್ನು coerce ಇಲ್ಲದೆ ಬದಲಿಸಿದರೆ ValueError ಬರುತ್ತೆ.',
                              'ಮತ್ತು string methods ಮುಂದೆ dot str ಬೇಕು. Series ಮೇಲೆ ನೇರವಾಗಿ strip call ಮಾಡಿದರೆ AttributeError '
                              'ಬರುತ್ತೆ.']}}},
 '4-5': {'quiz': (3, [1, 3, 0]),
         'concepts': [(2,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "batch": ["B1", "B2", "B3"],\n'
                       '    "assay": [99.2, 94.1, 101.5],\n'
                       '})\n'
                       'low = qc["assay"] < 95\n'
                       'print(qc[low])',
                       None,
                       'code'),
                      (3,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "batch": ["B1", "B2", "B3"],\n'
                       '    "assay": [99.2, 94.1, 106.0],\n'
                       '})\n'
                       'ok = (qc["assay"] >= 95) & (qc["assay"] <= 105)\n'
                       'print(qc[ok]["batch"].tolist())',
                       None,
                       'code'),
                      (5,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "batch": ["B1", "B2", "B3"],\n'
                       '    "assay": [99.2, 94.1, 101.5],\n'
                       '})\n'
                       'qc["status"] = "Release"\n'
                       'qc.loc[qc["assay"] < 95, "status"] = "Hold"\n'
                       'print(qc)',
                       None,
                       'code')],
         'say': {'en': {'hook': ['Which batches can we release? Out of hundreds of rows, you need only the ones that pass.',
                                 'Today: filtering a DataFrame with conditions, combining them, and setting values with loc.'],
                        'c': ['A condition on a column gives True or False for every row. Put it inside square brackets, and '
                              'only the True rows are kept: batch B2, at ninety-four point one.',
                              'Two conditions are joined with an ampersand, and each one needs its own round brackets. Only B1 '
                              'is inside ninety-five to a hundred and five; B3, at a hundred and six, is too high.',
                              'loc picks rows and a column together, so you can set values. Every batch starts as Release, and '
                              'the low one is changed to Hold.'],
                        'e': ['pandas conditions are joined with the ampersand, not with the word and. Use and, and you get a '
                              'ValueError: the truth value of a Series is ambiguous.',
                              'And to pick several columns, put their names in a list, inside double square brackets. Single '
                              'brackets give a KeyError.']},
                 'hi': {'hook': ['कौन-से batches release कर सकते हैं? सैकड़ों rows में से आपको सिर्फ पास होने वाली चाहिए।',
                                 'आज: conditions से DataFrame filter करना, उन्हें जोड़ना, और loc से values set करना।'],
                        'c': ['Column पर condition हर row के लिए True या False देती है। उसे square brackets में रखिए, और सिर्फ '
                              'True rows बचती हैं: batch B2, चौरानवे point एक।',
                              'दो conditions ampersand से जुड़ती हैं, और हर एक को अपने गोल brackets चाहिए। पचानवे से एक सौ पाँच '
                              'के अंदर सिर्फ B1 है; B3, एक सौ छह, ज़्यादा है।',
                              'loc rows और column एक साथ चुनता है, इसलिए values set कर सकते हैं। हर batch Release से शुरू होता '
                              'है, और कम वाला Hold में बदल जाता है।'],
                        'e': ['pandas में conditions ampersand से जुड़ती हैं, and शब्द से नहीं। and लिखा, तो ValueError आता है: '
                              'Series की truth value ambiguous है।',
                              'और कई columns चुनने के लिए उनके नाम list में, double square brackets के अंदर रखिए। Single '
                              'brackets KeyError देते हैं।']},
                 'kn': {'hook': ['ಯಾವ batches release ಮಾಡಬಹುದು? ನೂರಾರು rows ನಲ್ಲಿ ಪಾಸ್ ಆಗುವವು ಮಾತ್ರ ಬೇಕು.',
                                 'ಇವತ್ತು: conditions ಇಂದ DataFrame filter ಮಾಡುವುದು, ಅವನ್ನು ಜೋಡಿಸುವುದು, ಮತ್ತು loc ಇಂದ values set '
                                 'ಮಾಡುವುದು.'],
                        'c': ['Column ಮೇಲಿನ condition ಪ್ರತಿ row ಗೆ True ಅಥವಾ False ಕೊಡುತ್ತೆ. ಅದನ್ನು square brackets ಒಳಗೆ ಇಟ್ಟರೆ '
                              'True rows ಮಾತ್ರ ಉಳಿಯುತ್ತವೆ: batch B2, ತೊಂಬತ್ನಾಲ್ಕು point ಒಂದು.',
                              'ಎರಡು conditions ampersand ಇಂದ ಸೇರುತ್ತವೆ, ಪ್ರತಿಯೊಂದಕ್ಕೂ ತನ್ನದೇ ದುಂಡು brackets ಬೇಕು. ತೊಂಬತ್ತೈದರಿಂದ '
                              'ನೂರ ಐದರ ಒಳಗೆ B1 ಮಾತ್ರ; B3, ನೂರ ಆರು, ಹೆಚ್ಚು.',
                              'loc rows ಮತ್ತು column ಅನ್ನು ಒಟ್ಟಿಗೆ ಆರಿಸುತ್ತೆ, ಹಾಗಾಗಿ values set ಮಾಡಬಹುದು. ಪ್ರತಿ batch Release '
                              'ಇಂದ ಶುರುವಾಗುತ್ತೆ, ಕಡಿಮೆ ಇರುವುದು Hold ಆಗುತ್ತೆ.'],
                        'e': ['pandas ನಲ್ಲಿ conditions ampersand ಇಂದ ಸೇರುತ್ತವೆ, and ಪದದಿಂದ ಅಲ್ಲ. and ಬಳಸಿದರೆ ValueError: Series '
                              'ನ truth value ambiguous.',
                              'ಮತ್ತು ಹಲವು columns ಆರಿಸಲು ಅವುಗಳ ಹೆಸರುಗಳನ್ನು list ನಲ್ಲಿ, double square brackets ಒಳಗೆ ಇಡಿ. Single '
                              'brackets KeyError ಕೊಡುತ್ತವೆ.']}}},
 '4-6': {'quiz': (0, [0, 3, 1]),
         'concepts': [(0,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "drug": ["Paracetamol", "Metformin"] * 2,\n'
                       '    "diss": [82, 78, 88, 74],\n'
                       '})\n'
                       'print(qc.groupby("drug")["diss"].mean())',
                       None,
                       'code'),
                      (1,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "drug": ["Paracetamol", "Metformin"] * 2,\n'
                       '    "diss": [82, 78, 88, 74],\n'
                       '})\n'
                       'print(qc.groupby("drug")["diss"].agg(["min", "max"]))',
                       None,
                       'code'),
                      (2,
                       'import pandas as pd\n'
                       'qc = pd.DataFrame({\n'
                       '    "drug": ["Paracetamol", "Metformin"] * 2,\n'
                       '    "diss": [82, 78, 88, 74],\n'
                       '})\n'
                       'qc["fail"] = qc["diss"] < 80\n'
                       'print(qc.groupby("drug")["fail"].sum())',
                       None,
                       'code')],
         'say': {'en': {'hook': ["The production manager doesn't want two hundred rows. She wants one number per drug.",
                                 'Today: grouping and aggregation with groupby, agg, and counting per group.'],
                        'c': ['groupby splits the rows by drug, and mean gives one number for each group: Metformin seventy-six, '
                              'Paracetamol eighty-five.',
                              'agg gives several statistics per group in one table, here the minimum and maximum dissolution of '
                              'each drug.',
                              'A condition makes a True or False column, and its sum per group counts the failures: both '
                              'Metformin batches are below eighty, and no Paracetamol batch is.'],
                        'e': ["The column you group by must be spelled exactly. Drug with a capital D isn't there, so you get a "
                              'KeyError.',
                              "And use the names pandas knows. There is no average; it's called mean, and average gives an "
                              'AttributeError.']},
                 'hi': {'hook': ['Production manager को दो सौ rows नहीं चाहिए। उन्हें हर दवा का एक number चाहिए।',
                                 'आज: groupby, agg, और हर group की गिनती से grouping और aggregation।'],
                        'c': ['groupby rows को दवा के हिसाब से बाँटता है, और mean हर group का एक number देता है: Metformin '
                              'छिहत्तर, Paracetamol पचासी।',
                              'agg एक ही table में हर group के कई statistics देता है, यहाँ हर दवा का minimum और maximum '
                              'dissolution।',
                              'Condition True या False का column बनाती है, और हर group में उसका sum failures गिनता है: Metformin '
                              'के दोनों batches अस्सी से नीचे हैं, और Paracetamol का कोई नहीं।'],
                        'e': ['जिस column से group करते हैं उसका नाम बिल्कुल सही होना चाहिए। Capital D वाला Drug है ही नहीं, '
                              'इसलिए KeyError आता है।',
                              'और pandas के जाने-पहचाने नाम use कीजिए। average नहीं है; उसे mean कहते हैं, और average से '
                              'AttributeError आता है।']},
                 'kn': {'hook': ['Production manager ಗೆ ಇನ್ನೂರು rows ಬೇಡ. ಅವರಿಗೆ ಪ್ರತಿ ಔಷಧಕ್ಕೆ ಒಂದು number ಬೇಕು.',
                                 'ಇವತ್ತು: groupby, agg, ಮತ್ತು ಪ್ರತಿ group ಎಣಿಕೆಯಿಂದ grouping ಮತ್ತು aggregation.'],
                        'c': ['groupby rows ಅನ್ನು ಔಷಧದ ಪ್ರಕಾರ ಹಂಚುತ್ತೆ, mean ಪ್ರತಿ group ಗೆ ಒಂದು number ಕೊಡುತ್ತೆ: Metformin '
                              'ಎಪ್ಪತ್ತಾರು, Paracetamol ಎಂಬತ್ತೈದು.',
                              'agg ಒಂದೇ table ನಲ್ಲಿ ಪ್ರತಿ group ಗೆ ಹಲವು statistics ಕೊಡುತ್ತೆ, ಇಲ್ಲಿ ಪ್ರತಿ ಔಷಧದ minimum ಮತ್ತು '
                              'maximum dissolution.',
                              'Condition True ಅಥವಾ False column ಮಾಡುತ್ತೆ, ಪ್ರತಿ group ನಲ್ಲಿ ಅದರ sum failures ಎಣಿಸುತ್ತೆ: '
                              'Metformin ನ ಎರಡೂ batches ಎಂಬತ್ತಕ್ಕಿಂತ ಕೆಳಗೆ, Paracetamol ನದು ಯಾವುದೂ ಇಲ್ಲ.'],
                        'e': ['Group ಮಾಡುವ column ಹೆಸರು ನಿಖರವಾಗಿರಬೇಕು. Capital D ಇರುವ Drug ಇಲ್ಲ, ಅದಕ್ಕೇ KeyError.',
                              'ಮತ್ತು pandas ಗೆ ಗೊತ್ತಿರುವ ಹೆಸರುಗಳನ್ನು ಬಳಸಿ. average ಇಲ್ಲ; ಅದನ್ನು mean ಅಂತಾರೆ, average '
                              'AttributeError ಕೊಡುತ್ತೆ.']}}}}

SPEAK = {'4-1': {'en': {'r2': 'The index lets you ask for a value by its name, like Metformin. The label must match exactly, or you get a KeyError.',
                'r4': 'Look at a table before you use it: shape gives rows and columns, columns gives the names, and one column name in square brackets gives that column.'},
         'hi': {'r2': 'Index से value को उसके नाम से माँग सकते हैं, जैसे Metformin। Label बिल्कुल match होना चाहिए, वरना KeyError आता है।',
                'r4': 'Table use करने से पहले उसे देखिए: shape rows और columns देता है, columns नाम देता है, और square brackets में column का नाम वो column देता है।'},
         'kn': {'r2': 'Index ಇಂದ value ಅನ್ನು ಅದರ ಹೆಸರಿನಿಂದ ಕೇಳಬಹುದು, Metformin ತರಹ. Label ನಿಖರವಾಗಿ match ಆಗಬೇಕು, ಇಲ್ಲದಿದ್ದರೆ KeyError ಬರುತ್ತೆ.',
                'r4': 'Table ಬಳಸುವ ಮುಂಚೆ ನೋಡಿ: shape rows ಮತ್ತು columns ಕೊಡುತ್ತೆ, columns ಹೆಸರುಗಳನ್ನು ಕೊಡುತ್ತೆ, square brackets ನಲ್ಲಿ column ಹೆಸರು ಆ column ಕೊಡುತ್ತೆ.'}},
 '4-2': {'en': {'q1': 'pandas reads a workbook with two sheets, March and April, without naming a sheet. Which sheet does it read?',
                'q2': 'The answer is C: March, the first. Without a sheet name, pandas reads the first sheet. Name the sheet you want.',
                'r1': 'pandas reads a CSV file into a DataFrame in one line: the header becomes column names, lines become rows, and number columns become numbers.',
                'r2': 'index col makes a column the row labels, and use cols reads only the columns you list.',
                'r3': 'sep sets the separator. Instrument files are often tab-separated. If you get one column after reading, the separator is wrong.',
                'r4': 'For an Excel workbook, give the sheet name to read one sheet. Without it, you get the first sheet.'},
         'hi': {'q1': 'pandas दो sheets, March और April, वाली workbook को बिना sheet का नाम दिए पढ़ता है। कौन-सी sheet पढ़ी जाती है?',
                'q2': 'सही जवाब है C: March, पहली sheet। Sheet का नाम न दें तो pandas पहली sheet पढ़ता है। जो sheet चाहिए उसका नाम दीजिए।',
                'r1': 'pandas एक line में CSV file को DataFrame में पढ़ता है: header column के नाम बनता है, lines rows बनती हैं, और number columns numbers बनते हैं।',
                'r2': 'index col एक column को row labels बनाता है, और use cols सिर्फ़ list वाले columns पढ़ता है।',
                'r3': 'sep separator तय करता है। Instrument files अक्सर tab-separated होती हैं। पढ़ने के बाद एक ही column मिले, तो separator गलत है।',
                'r4': 'Excel workbook में एक sheet पढ़ने के लिए sheet का नाम दीजिए। नाम न दें तो पहली sheet मिलती है।'},
         'kn': {'q1': 'pandas ಎರಡು sheets, March ಮತ್ತು April, ಇರುವ workbook ಅನ್ನು sheet ಹೆಸರು ಕೊಡದೆ ಓದುತ್ತೆ. ಯಾವ sheet ಓದುತ್ತೆ?',
                'q2': 'ಸರಿಯಾದ ಉತ್ತರ C: March, ಮೊದಲ sheet. Sheet ಹೆಸರು ಕೊಡದಿದ್ದರೆ pandas ಮೊದಲ sheet ಓದುತ್ತೆ. ಬೇಕಾದ sheet ಹೆಸರು ಕೊಡಿ.',
                'r1': 'pandas ಒಂದೇ line ನಲ್ಲಿ CSV file ಅನ್ನು DataFrame ಗೆ ಓದುತ್ತೆ: header column ಹೆಸರುಗಳಾಗುತ್ತೆ, lines rows ಆಗುತ್ತೆ, number columns numbers ಆಗುತ್ತೆ.',
                'r2': 'index col ಒಂದು column ಅನ್ನು row labels ಮಾಡುತ್ತೆ, use cols ನೀವು list ಮಾಡಿದ columns ಮಾತ್ರ ಓದುತ್ತೆ.',
                'r3': 'sep separator ನಿರ್ಧರಿಸುತ್ತೆ. Instrument files ಹೆಚ್ಚಾಗಿ tab-separated. ಓದಿದ ಮೇಲೆ ಒಂದೇ column ಬಂದರೆ separator ತಪ್ಪು.',
                'r4': 'Excel workbook ನಲ್ಲಿ ಒಂದು sheet ಓದಲು sheet ಹೆಸರು ಕೊಡಿ. ಕೊಡದಿದ್ದರೆ ಮೊದಲ sheet ಸಿಗುತ್ತೆ.'}},
 '4-3': {'en': {'q1': 'In info, the dissolution column shows seven non-null values, and the table has eight rows. What does that tell you?',
                'r2': 'head and tail show the first and last rows. shape, columns and dtypes give the size, the names and the types. Object means text.',
                'r3': "info shows every column's non-null count and type. Fewer non-null values than rows means missing values.",
                'r4': 'describe gives the count, mean, standard deviation, minimum, quartiles and maximum. Check the minimum and maximum against your limits, because a good mean can hide a failing '
                      'batch.'},
         'hi': {'q1': 'info में dissolution column सात non-null values दिखाता है, और table में आठ rows हैं। इससे क्या पता चलता है?',
                'r2': 'head और tail पहली और आखिरी rows दिखाते हैं। shape, columns और dtypes size, नाम और types देते हैं। Object मतलब text।',
                'r3': 'info हर column का non-null count और type दिखाता है। Rows से कम non-null values मतलब missing values।',
                'r4': 'describe count, mean, standard deviation, minimum, quartiles और maximum देता है। Minimum और maximum को अपनी limits से मिलाइए, क्योंकि अच्छा mean fail batch को छिपा सकता है।'},
         'kn': {'q1': 'info ನಲ್ಲಿ dissolution column ಏಳು non-null values ತೋರಿಸುತ್ತೆ, table ನಲ್ಲಿ ಎಂಟು rows ಇವೆ. ಇದು ಏನು ಹೇಳುತ್ತೆ?',
                'r2': 'head ಮತ್ತು tail ಮೊದಲ ಮತ್ತು ಕೊನೆಯ rows ತೋರಿಸುತ್ತವೆ. shape, columns ಮತ್ತು dtypes size, ಹೆಸರುಗಳು ಮತ್ತು types ಕೊಡುತ್ತವೆ. Object ಅಂದರೆ text.',
                'r3': 'info ಪ್ರತಿ column ನ non-null count ಮತ್ತು type ತೋರಿಸುತ್ತೆ. Rows ಗಿಂತ ಕಡಿಮೆ non-null values ಅಂದರೆ missing values.',
                'r4': 'describe count, mean, standard deviation, minimum, quartiles ಮತ್ತು maximum ಕೊಡುತ್ತೆ. Minimum ಮತ್ತು maximum ಅನ್ನು ನಿಮ್ಮ limits ಜೊತೆ ಹೋಲಿಸಿ, ಯಾಕೆಂದರೆ ಒಳ್ಳೆಯ mean fail batch '
                      'ಅನ್ನು ಅಡಗಿಸಬಹುದು.'}},
 '4-4': {'en': {'r2': 'duplicated with sum counts repeated rows, and drop duplicates removes them. Tidy the text first, so the copies match.',
                'r3': 'strip and title give every value in a text column one spelling. Check the result with unique.',
                'r4': 'to numeric with errors set to coerce turns a text column into numbers, and every word into NaN. So look at the words first.'},
         'hi': {'r2': 'duplicated के साथ sum दोहराई rows गिनता है, और drop duplicates उन्हें हटाता है। पहले text साफ़ कीजिए, ताकि copies match करें।',
                'r3': 'strip और title text column की हर value को एक spelling देते हैं। Result को unique से check कीजिए।',
                'r4': 'to numeric, errors को coerce रखकर, text column को numbers में बदलता है, और हर शब्द को NaN में। इसलिए पहले शब्द देखिए।'},
         'kn': {'r2': 'duplicated ಜೊತೆ sum ಪುನರಾವರ್ತಿತ rows ಎಣಿಸುತ್ತೆ, drop duplicates ಅವನ್ನು ತೆಗೆಯುತ್ತೆ. Copies match ಆಗಲಿ ಅಂತ ಮೊದಲು text ಸ್ವಚ್ಛ ಮಾಡಿ.',
                'r3': 'strip ಮತ್ತು title text column ನ ಪ್ರತಿ value ಗೆ ಒಂದೇ spelling ಕೊಡುತ್ತವೆ. Result ಅನ್ನು unique ಇಂದ check ಮಾಡಿ.',
                'r4': 'to numeric, errors ಅನ್ನು coerce ಇಟ್ಟು, text column ಅನ್ನು numbers ಆಗಿ, ಪ್ರತಿ ಪದವನ್ನು NaN ಆಗಿ ಬದಲಿಸುತ್ತೆ. ಹಾಗಾಗಿ ಮೊದಲು ಪದಗಳನ್ನು ನೋಡಿ.'}},
 '4-5': {'en': {'q1': 'A batch has an assay of exactly one hundred and five. Is between ninety-five and one hundred and five True for it?',
                'q2': 'The answer is C: Yes, between includes both ends. By default it includes both ends, as a pharmacopoeial range does.',
                'r1': 'One column name in square brackets selects one column, a Series. A list of names in double brackets selects several, a DataFrame.',
                'r2': 'A condition such as assay less than ninety-five makes a mask: True or False for every row. Summing the mask counts the Trues.',
                'r3': 'Putting the mask in square brackets filters the table. It keeps only the True rows, with their labels, and leaves the original unchanged.',
                'r4': 'Combine masks with and, or and not, each condition in its own brackets. between tests a range, ends included, and isin tests a list.'},
         'hi': {'q1': 'एक batch का assay ठीक एक सौ पाँच है। क्या उसके लिए पंचानवे और एक सौ पाँच के बीच वाला between True है?',
                'q2': 'सही जवाब है C: हाँ, between दोनों सिरे शामिल करता है। Default रूप से दोनों सिरे शामिल होते हैं, जैसे pharmacopoeial range में।',
                'r1': 'Square brackets में एक column का नाम एक column चुनता है, यानी Series। Double brackets में नामों की list कई columns चुनती है, यानी DataFrame।',
                'r2': 'assay पंचानवे से कम जैसी condition mask बनाती है: हर row के लिए True या False। Mask का sum Trues गिनता है।',
                'r3': 'Mask को square brackets में रखने से table filter होता है। सिर्फ़ True rows उनके labels के साथ रहती हैं, और original table नहीं बदलता।',
                'r4': 'Masks को and, or और not से जोड़िए, हर condition अपने brackets में। between range test करता है, सिरे शामिल, और isin list test करता है।'},
         'kn': {'q1': 'ಒಂದು batch ನ assay ನಿಖರವಾಗಿ ನೂರ ಐದು. ತೊಂಬತ್ತೈದು ಮತ್ತು ನೂರ ಐದರ between ಅದಕ್ಕೆ True ಆಗುತ್ತಾ?',
                'q2': 'ಸರಿಯಾದ ಉತ್ತರ C: ಹೌದು, between ಎರಡೂ ತುದಿ ಸೇರಿಸುತ್ತೆ. Default ಆಗಿ ಎರಡೂ ತುದಿ ಸೇರುತ್ತವೆ, pharmacopoeial range ತರಹ.',
                'r1': 'Square brackets ನಲ್ಲಿ ಒಂದು column ಹೆಸರು ಒಂದು column ಆಯ್ಕೆ ಮಾಡುತ್ತೆ, ಅಂದರೆ Series. Double brackets ನಲ್ಲಿ ಹೆಸರುಗಳ list ಹಲವು columns, ಅಂದರೆ DataFrame.',
                'r2': 'assay ತೊಂಬತ್ತೈದಕ್ಕಿಂತ ಕಡಿಮೆ ತರಹದ condition mask ಮಾಡುತ್ತೆ: ಪ್ರತಿ row ಗೆ True ಅಥವಾ False. Mask ನ sum Trues ಎಣಿಸುತ್ತೆ.',
                'r3': 'Mask ಅನ್ನು square brackets ನಲ್ಲಿ ಇಟ್ಟರೆ table filter ಆಗುತ್ತೆ. True rows ಮಾತ್ರ ಅವುಗಳ labels ಜೊತೆ ಉಳಿಯುತ್ತೆ, original table ಬದಲಾಗಲ್ಲ.',
                'r4': 'Masks ಅನ್ನು and, or ಮತ್ತು not ಇಂದ ಜೋಡಿಸಿ, ಪ್ರತಿ condition ತನ್ನ brackets ನಲ್ಲಿ. between range test ಮಾಡುತ್ತೆ, ತುದಿಗಳು ಸೇರಿ, isin list test ಮಾಡುತ್ತೆ.'}},
 '4-6': {'en': {'q1': 'You group the QC table by drug, take the dissolution column, and ask for the mean. What do you get back?',
                'r1': 'groupby splits the rows by a key, applies a function such as mean to each group, and combines the answers: one per group.',
                'r2': 'agg with a list such as count, mean, min and max gives several statistics per group. Always show the count beside a mean.',
                'r3': 'size counts the rows in each group. Summing a True or False column per group counts the failures, and its mean is the failure fraction.',
                'r4': 'Group by a list of keys to get every combination, or lay it out as a grid with a pivot table.'},
         'hi': {'q1': 'आप QC table को drug से group करते हैं, dissolution column लेते हैं, और mean माँगते हैं। क्या मिलता है?',
                'r1': 'groupby rows को key से बाँटता है, हर group पर mean जैसा function लगाता है, और जवाब जोड़ता है: हर group का एक।',
                'r2': 'count, mean, min और max जैसी list के साथ agg हर group के कई statistics देता है। Mean के साथ हमेशा count दिखाइए।',
                'r3': 'size हर group की rows गिनता है। हर group में True या False column का sum failures गिनता है, और उसका mean failure fraction है।',
                'r4': 'हर combination के लिए keys की list से group कीजिए, या pivot table से उसे grid में दिखाइए।'},
         'kn': {'q1': 'QC table ಅನ್ನು drug ಇಂದ group ಮಾಡಿ, dissolution column ತೆಗೆದುಕೊಂಡು, mean ಕೇಳುತ್ತೀರಿ. ಏನು ಸಿಗುತ್ತೆ?',
                'r1': 'groupby rows ಅನ್ನು key ಇಂದ ಹಂಚುತ್ತೆ, ಪ್ರತಿ group ಮೇಲೆ mean ತರಹದ function ಹಚ್ಚುತ್ತೆ, ಉತ್ತರಗಳನ್ನು ಜೋಡಿಸುತ್ತೆ: ಪ್ರತಿ group ಗೆ ಒಂದು.',
                'r2': 'count, mean, min ಮತ್ತು max ತರಹದ list ಜೊತೆ agg ಪ್ರತಿ group ಗೆ ಹಲವು statistics ಕೊಡುತ್ತೆ. Mean ಪಕ್ಕ ಯಾವಾಗಲೂ count ತೋರಿಸಿ.',
                'r3': 'size ಪ್ರತಿ group ನ rows ಎಣಿಸುತ್ತೆ. ಪ್ರತಿ group ನಲ್ಲಿ True ಅಥವಾ False column ನ sum failures ಎಣಿಸುತ್ತೆ, ಅದರ mean failure fraction.',
                'r4': 'ಪ್ರತಿ combination ಗೆ keys ನ list ಇಂದ group ಮಾಡಿ, ಅಥವಾ pivot table ಇಂದ grid ಆಗಿ ತೋರಿಸಿ.'}}}
