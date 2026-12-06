# -*- coding: utf-8 -*-
"""
books/spag/spag_extra_workouts.py
=============================================================================
Provides unique, progressive non-duplicated workout sets and answer keys for:
1. Spelling, Punctuation & Grammar Guide (Entry 3) (12 distinct Sentence Building Workouts + Keys)
2. Spelling, Punctuation & Grammar Guide (Level 1) (Workouts 7-12 unique passages, errors & Keys)
3. Spelling, Punctuation & Grammar Guide (Level 2) (Workouts 7-12 unique forensic documents & Keys)
=============================================================================
"""

E3_WORKOUTS_12 = [
    {
        "num": 1,
        "title": "Parcel Delivery Log",
        "context": "Warehouse Despatch Notes",
        "instruction": "Each line below is missing capital letters or ending punctuation (. or ?).",
        "sentences": [
            "the parcel van arrived at gate b on monday morning",
            "sam and i stacked twenty heavy boxes on the pallet",
            "has the courier signed the delivery sheet yet",
        ],
        "prompts": [
            "Rewrite sentence 1 with capital letters and a full stop:",
            "Rewrite sentence 2 with capital letters for 'Sam' and 'I' plus a full stop:",
            "Rewrite sentence 3 with a capital letter and a question mark:",
        ],
        "key": "1. The parcel van arrived at Gate B on Monday morning. 2. Sam and I stacked twenty heavy boxes on the pallet. 3. Has the courier signed the delivery sheet yet?",
    },
    {
        "num": 2,
        "title": "Staff Shift Rota",
        "context": "Retail Store Scheduling",
        "instruction": "Fix the missing capital letters, days of the week, and verb errors.",
        "sentences": [
            "patel is covering the early bakery shift on tuesday",
            "yesterday i sorted the price labels and stocked the shelves",
            "are the new summer uniforms kept in locker room c",
        ],
        "prompts": [
            "Rewrite sentence 1 with capital letters and a full stop:",
            "Rewrite sentence 2 starting with a capital letter and capital 'I':",
            "Rewrite sentence 3 with a capital letter and question mark:",
        ],
        "key": "1. Patel is covering the early bakery shift on Tuesday. 2. Yesterday I sorted the price labels and stocked the shelves. 3. Are the new summer uniforms kept in Locker Room C?",
    },
    {
        "num": 3,
        "title": "College Enrolment Desk",
        "context": "Adult Education Registration",
        "instruction": "Correct the missing capitals for names, months, and sentence endings.",
        "sentences": [
            "english classes at leeds college start in september",
            "my tutor abdul checked my homework folder after lunch",
            "did you bring your photo card to reception today",
        ],
        "prompts": [
            "Rewrite sentence 1 with capitals for 'English', 'Leeds College', and 'September':",
            "Rewrite sentence 2 with capitals for 'My' and 'Abdul':",
            "Rewrite sentence 3 as a clear question with a capital and '?':",
        ],
        "key": "1. English classes at Leeds College start in September. 2. My tutor Abdul checked my homework folder after lunch. 3. Did you bring your photo card to reception today?",
    },
    {
        "num": 4,
        "title": "Clinic Reception Desk",
        "context": "Community Healthcare Appointments",
        "instruction": "Correct the capitals for titles, commas in a list, and ending marks.",
        "sentences": [
            "mrs davies booked a blood test with dr khan on friday",
            "please bring your appointment card glasses and water bottle",
            "can patients park outside the main clinic entrance",
        ],
        "prompts": [
            "Rewrite sentence 1 fixing all proper nouns and ending punctuation:",
            "Rewrite sentence 2 adding a capital letter, list comma, and full stop:",
            "Rewrite sentence 3 with a capital letter and question mark:",
        ],
        "key": "1. Mrs Davies booked a blood test with Dr Khan on Friday. 2. Please bring your appointment card, glasses and water bottle. 3. Can patients park outside the main clinic entrance?",
    },
    {
        "num": 5,
        "title": "Cafe Breakfast Orders",
        "context": "High Street Catering Counter",
        "instruction": "Fix apostrophes for missing letters (contractions) and polite requests.",
        "sentences": [
            "we do not serve hot toast after eleven oclock on sundays",
            "im making two pot teas a black coffee and an orange juice",
            "would you like brown sauce with your egg roll",
        ],
        "prompts": [
            "Rewrite sentence 1 with a capital, apostrophe in 'o'clock', and capital 'Sundays':",
            "Rewrite sentence 2 fixing 'I'm' and adding the comma in the list:",
            "Rewrite sentence 3 as a complete question:",
        ],
        "key": "1. We do not serve hot toast after eleven o'clock on Sundays. 2. I'm making two pot teas, a black coffee and an orange juice. 3. Would you like brown sauce with your egg roll?",
    },
    {
        "num": 6,
        "title": "Library Opening Times",
        "context": "Local Council Community Hub",
        "instruction": "Fix joining words (and, but, so) and place-name capital letters.",
        "sentences": [
            "central library opens at nine every morning it closes at five",
            "maria wanted to borrow a cookery book the shelf was empty",
            "join the computer club on wednesday afternoon at four",
        ],
        "prompts": [
            "Join sentence 1 cleanly using 'and' (or two proper sentences):",
            "Join sentence 2 using 'but' with a comma or full stop:",
            "Rewrite sentence 3 fixing the capital for 'Wednesday' and ending punctuation:",
        ],
        "key": "1. Central Library opens at nine every morning and closes at five. 2. Maria wanted to borrow a cookery book, but the shelf was empty. 3. Join the computer club on Wednesday afternoon at four.",
    },
    {
        "num": 7,
        "title": "Bus Travel Information",
        "context": "Public Transport Notices",
        "instruction": "Correct town names, numbers, and verb agreement in travel updates.",
        "sentences": [
            "the number twelve bus leave bristol bus station at ten",
            "both trains was delayed because heavy fog covered the track",
            "do the evening coach stop outside park road supermarket",
        ],
        "prompts": [
            "Rewrite sentence 1 fixing 'leaves' and capitals for 'Bristol':",
            "Rewrite sentence 2 fixing 'trains were delayed' and ending punctuation:",
            "Rewrite sentence 3 fixing 'Does' and adding the question mark:",
        ],
        "key": "1. The number twelve bus leaves Bristol bus station at ten. 2. Both trains were delayed because heavy fog covered the track. 3. Does the evening coach stop outside Park Road Supermarket?",
    },
    {
        "num": 8,
        "title": "Supermarket Stock & Prices",
        "context": "Checkout & Aisle Customer Help",
        "instruction": "Correct plurals, homophones (there/their), and capital letters.",
        "sentences": [
            "the two woman placed there shopping baskets near till four",
            "fresh apples oranges pears and bananas are on special offer",
            "where do staff keep the spare plastic carrier bag",
        ],
        "prompts": [
            "Rewrite sentence 1 fixing 'women' and 'their':",
            "Rewrite sentence 2 adding a capital letter and list commas:",
            "Rewrite sentence 3 fixing plural 'bags' and the question mark:",
        ],
        "key": "1. The two women placed their shopping baskets near Till Four. 2. Fresh apples, oranges, pears and bananas are on special offer. 3. Where do staff keep the spare plastic carrier bags?",
    },
    {
        "num": 9,
        "title": "Warehouse Safety Signage",
        "context": "Loading Bay Health & Safety",
        "instruction": "Correct urgent warnings (!), silent letters, and compound sentences.",
        "sentences": [
            "danger wet floor near door six dont slip near the forklift",
            "every worker must wear hard hats safety boots and gloves",
            "tom hurt his wrist when he tryed to lift the heavy crate",
        ],
        "prompts": [
            "Rewrite sentence 1 with an exclamation mark after 'Danger!' and apostrophe in 'don't':",
            "Rewrite sentence 2 with capital letter and list commas:",
            "Rewrite sentence 3 fixing the spelling 'tried' and capital 'Tom':",
        ],
        "key": "1. Danger! Wet floor near Door Six, so don't slip near the forklift! 2. Every worker must wear hard hats, safety boots and gloves. 3. Tom hurt his wrist when he tried to lift the heavy crate.",
    },
    {
        "num": 10,
        "title": "Community Park Event",
        "context": "Volunteer Neighbourhood Flyer",
        "instruction": "Fix joining words (because / so), months, and plural nouns.",
        "sentences": [
            "the spring park tidy starts in april at oakwood green",
            "many child brought litter pickers bin bags and gardening gloves",
            "we worked quickly the heavy rain started before midday",
        ],
        "prompts": [
            "Rewrite sentence 1 with capitals for 'April' and 'Oakwood Green':",
            "Rewrite sentence 2 fixing irregular plural 'children' and list commas:",
            "Join sentence 3 smoothly using 'because' or 'before':",
        ],
        "key": "1. The spring park tidy starts in April at Oakwood Green. 2. Many children brought litter pickers, bin bags and gardening gloves. 3. We worked quickly because the heavy rain started before midday.",
    },
    {
        "num": 11,
        "title": "Telephone Message Pad",
        "context": "Front Office Reception Note",
        "instruction": "Check past tense verbs, contractions, and polite closing notes.",
        "sentences": [
            "mr clarke phoned at two oclock while you was out",
            "he said he cant attend thursdays plumbing inspection",
            "please ring him back on 01632 960412 before four thirty",
        ],
        "prompts": [
            "Rewrite sentence 1 fixing 'Mr Clarke', 'o'clock', and 'were out':",
            "Rewrite sentence 2 adding apostrophes in 'can't' and 'Thursday's':",
            "Rewrite sentence 3 with a capital letter and full stop:",
        ],
        "key": "1. Mr Clarke phoned at two o'clock while you were out. 2. He said he can't attend Thursday's plumbing inspection. 3. Please ring him back on 01632 960412 before four thirty.",
    },
    {
        "num": 12,
        "title": "Fire Drill Procedure",
        "context": "Emergency Building Safety Note",
        "instruction": "Fix clear step-by-step instructions, capitals, and homophones.",
        "sentences": [
            "hear is the clear evacuation route for all workshop staff",
            "walk calmly down the main stairs and wait outside gate a",
            "never go back inside to collect coats bags or car keys",
        ],
        "prompts": [
            "Rewrite sentence 1 fixing 'Here' instead of 'hear':",
            "Rewrite sentence 2 fixing capital 'Walk' and 'Gate A':",
            "Rewrite sentence 3 adding list commas and full stop:",
        ],
        "key": "1. Here is the clear evacuation route for all workshop staff. 2. Walk calmly down the main stairs and wait outside Gate A. 3. Never go back inside to collect coats, bags or car keys.",
    },
]


L1_WORKOUTS_7_TO_12 = [
    {
        "workout_num": 7,
        "title": "Proofreading Workout 7: Punctuation & Shifts in Workplace Emails",
        "coverage": "Units 1 to 10 Synthesis: Run-On Sentences, Contractions & List Commas",
        "doc_title": "WORKPLACE EMAIL: BANK HOLIDAY ROTA UPDATE",
        "doc_text": (
            "hi team, Please check the updated rota for monday 25 may. Two warehouse operatives has requested leave, "
            "so we need extra cover for morning deliveries. When you arrive at 07:30 please collect your scanner hi-vis "
            "vest and safety clipboard. Nobody shouldnt park near the loading roller door because lorries reverse "
            "early in the morning. Let me know if you cant work your allocated shift."
        ),
        "ans": "1. 'hi team,' -> 'Hi team,' + capital 'Monday 25 May'. 2. 'operatives has' -> 'operatives have'. 3. '07:30 please' -> '07:30, please'; add list comma 'scanner, hi-vis vest and safety clipboard'. 4. Double negative 'Nobody shouldnt' -> 'Nobody should'. 5. 'cant' -> 'can't'.",
    },
    {
        "workout_num": 8,
        "title": "Proofreading Workout 8: Apostrophes & Plurals in Retail Notices",
        "coverage": "Units 8 to 14 Synthesis: Plural Nouns, Possession & Present/Past Tenses",
        "doc_title": "STAFF NOTICEBOARD: NEW POINT-OF-SALE POLICY",
        "doc_text": (
            "All store cashier's must verify receipts before issuing refunds. Last week, three customer brought faulty "
            "kettle's back without proof of purchase. Every supervisors folder contain clear refund forms for damaged "
            "items. When the till system froze yesterday morning, manager Priya Singh resetted the terminal within two minutes."
        ),
        "ans": "1. 'cashier's' -> 'cashiers' (plural, no apostrophe). 2. 'three customer brought' -> 'three customers brought'. 3. 'kettle's' -> 'kettles'. 4. 'supervisors folder contain' -> 'supervisor's folder contains'. 5. 'resetted' -> 'reset'.",
    },
    {
        "workout_num": 9,
        "title": "Proofreading Workout 9: Subject-Verb Agreement in Site Reports",
        "coverage": "Units 15 to 21 Synthesis: Agreement, There is/are & Standard English",
        "doc_title": "FACILITIES INSPECTION REPORT: WEST WING BLOCK",
        "doc_text": (
            "There was three broken ceiling lights on the second floor landing during Tuesday's check. Neither the caretaking "
            "team nor the night porter were told about the leaky radiator in Room 12. We seen water dripping onto the carpet tiles "
            "and placed a yellow warning sign nearby. Everyone in the maintenance office work hard to keep our buildings safe."
        ),
        "ans": "1. 'There was three' -> 'There were three'. 2. 'nor the night porter were' -> 'was' (singular nearest subject). 3. 'We seen' -> 'We saw'. 4. 'Tuesday's' -> check ok; 'Everyone... work hard' -> 'works hard'. 5. Formal check: 'leaky' -> 'leaking' (optional style improvement; key errors = was/were, were/was, seen/saw, work/works, plus capital 'Second Floor Landing' not required).",
    },
    {
        "workout_num": 10,
        "title": "Proofreading Workout 10: Essential Homophones in Customer Care",
        "coverage": "Units 22 to 24 Synthesis: Their/There/They're, Too/To, Where/Wear & New/Knew",
        "doc_title": "CUSTOMER SERVICE REPLY: ORDER #8491 DISPATCH",
        "doc_text": (
            "Thank you for calling our customer care desk about you're missing garden furniture order. We new the courier "
            "had trouble locating your street because the house numbers were hidden behind a hedge. There driver will return "
            "to your address tomorrow morning to drop off too heavy parcels. Please sign the tablet wear the delivery assistant points."
        ),
        "ans": "1. 'you're missing' -> 'your missing'. 2. 'We new' -> 'We knew'. 3. 'There driver' -> 'Their driver'. 4. 'too heavy parcels' -> 'two heavy parcels'. 5. 'wear the delivery' -> 'where the delivery'.",
    },
    {
        "workout_num": 11,
        "title": "Proofreading Workout 11: Prefixes, Suffixes & Everyday Spelling",
        "coverage": "Units 25 to 26 + Annexe D Synthesis: Un-/Dis-/Mis- & Double Letters",
        "doc_title": "APPRENTICE INDUCTION GUIDE: DIGITAL SIGN-IN",
        "doc_text": (
            "It is absolutly necesary for new apprentices to complete their induction checklist before entering the workshop. "
            "Please do not disapear from your workstation without informing your mentor. Unfortunatly, two laptops went missing "
            "last month because staff forgot to lock the storage cupboard. Remember to double-check your accomodation travel form."
        ),
        "ans": "1. 'absolutly' -> 'absolutely'. 2. 'necesary' -> 'necessary'. 3. 'disapear' -> 'disappear'. 4. 'Unfortunatly' -> 'Unfortunately'. 5. 'accomodation' -> 'accommodation'.",
    },
    {
        "workout_num": 12,
        "title": "Proofreading Workout 12: Full Level 1 Examination Readiness Audit",
        "coverage": "Complete Units 1 to 26 Mastery Check (Capitalisation, Punctuation, Grammar & Spelling)",
        "doc_title": "LOCAL COMMUNITY NOTICE: SUMMER HEALTH & JOBS FAIR",
        "doc_text": (
            "come along to the valleyfield town hall on saturday 18 july for our free summer jobs and skills fair. Over thirty "
            "local employers has booked stalls to meet jobseekers from across the region. You can speak to career advisers "
            "print your CV and book free mock interviews. Their are free refreshments available all day in the main foyer, "
            "please ask our welcome volunteers if you need step-free lift access."
        ),
        "ans": "1. 'come along... valleyfield town hall on saturday 18 july' -> 'Come along... Valleyfield Town Hall on Saturday 18 July'. 2. 'employers has' -> 'employers have'. 3. List comma: 'career advisers, print your CV and...'. 4. 'Their are' -> 'There are'. 5. Comma splice 'foyer, please ask' -> 'foyer. Please ask'.",
    },
]


L2_WORKOUTS_7_TO_12 = [
    {
        "workout": 7,
        "title": "Executive Correspondence Audit: Comma Splices & Parenthesis",
        "coverage": "Units 1 to 5 Synthesis: Clauses, Fronted Adverbials & Non-Defining Relative Clauses",
        "doc_title": "OPERATIONAL BRIEFING: REGIONAL AMBULANCE HANDOVER",
        "doc_text": (
            "Following last week's acute ward review emergency admission times dropped by 14 percent across all three hospital hubs. "
            "Because paramedics completed digital triage forms prior to arrival at the main bay. The triage sister who oversees night "
            "handovers praised the updated protocol, she also recommended installing two additional charging docks. Consequently all rapid "
            "response vehicles, must be logged into the central telemetry dashboard before 06:00."
        ),
        "ans": "1. Add comma after fronted adverbial: 'review, emergency admission times'. 2. Attach subordinate fragment to sentence 1 (remove full stop before 'Because' -> 'hubs because paramedics... arrival at the main bay.'). 3. Pair parenthetical commas: 'sister, who oversees night handovers, praised'. 4. Fix comma splice: 'protocol; she also recommended' (or ', and she'). 5. Add comma after 'Consequently,' and remove stray comma after 'vehicles'.",
    },
    {
        "workout": 8,
        "title": "Governance Documentation: Colons, Semicolons & Compound Hyphens",
        "coverage": "Units 6 to 9 Synthesis: Semicolon Linking, List Colons & Phrasal Adjectives",
        "doc_title": "COMPLIANCE POLICY MEMO: PROCUREMENT & VENDOR VETTING",
        "doc_text": (
            "Every external supplier must meet three mandatory standards, valid public liability cover, ISO quality accreditation "
            "and audited modern slavery compliance. Our existing contractor remains reliable, however, delayed timber shipments "
            "threaten the phase two timeline. Please attach the up to date safety certificate; and circulate a high-level summary "
            "to directors who sit on the newly-formed scrutiny committee."
        ),
        "ans": "1. Replace comma before list with a colon: 'standards: valid public...'. 2. Replace comma before 'however' with semicolon: 'reliable; however,'. 3. Hyphenate pre-noun modifier: 'up-to-date safety certificate'. 4. Remove semicolon before coordinating conjunction 'and' (use comma or no punctuation before 'and circulate'). 5. Remove hyphen after '-ly' adverb: 'newly formed'.",
    },
    {
        "workout": 9,
        "title": "Possessive Distinctions & Contraction Accuracy in HR Policies",
        "coverage": "Units 10 to 12 Synthesis: Plural Possessives, Joint Ownership & Its/It's",
        "doc_title": "HUMAN RESOURCES CIRCULAR: ANNUAL LEAVE & APPRAISALS",
        "doc_text": (
            "All employees must submit they're holiday requests before the end of quarter two. The two warehouse managers offices "
            "have been relocated next to the main reception lobby. Although the HR portal updated its password policy yesterday, "
            "staff noted that it's layout remains intuitive for trainees'. Please sign the peoples' consultation form before leaving."
        ),
        "ans": "1. 'they're holiday' -> 'their holiday'. 2. Plural possessive 'managers offices' -> 'managers' offices'. 3. 'it's layout' -> 'its layout' (possessive determiner). 4. Unneeded possessive apostrophe 'for trainees'.' -> 'for trainees.'. 5. Irregular plural possessive 'peoples'' -> 'people's'.",
    },
    {
        "workout": 10,
        "title": "Modal Verbs, Active/Passive Balance & Tense Control",
        "coverage": "Units 13 to 16 Synthesis: Diplomatic Modals, Present Perfect & Dangling Modifiers",
        "doc_title": "CUSTOMER RELATIONS ESCALATION: RAIL SIGNAL FAILURE",
        "doc_text": (
            "Since the overhead line fault occurred at dawn, engineers worked continuously for nine hours to restore commuter lines. "
            "Walking down the crowded platform, the departure screen suddenly went completely blank. Passengers had to of waited "
            "outside Gate 4 while ticket inspectors checked smartcards. If a refund form is submitted online, the finance team "
            "would processed claims within five working days."
        ),
        "ans": "1. Present perfect with 'Since...': 'have worked' (or 'have been working'). 2. Fix dangling modifier: 'As passengers walked down the crowded platform, the departure screen...'. 3. 'had to of waited' -> 'had to have waited' (or 'must have waited'). 4. Fix conditional verb: 'will process claims'. 5. Style/consistency check: ensure modal precision ('must' vs 'would').",
    },
    {
        "workout": 11,
        "title": "Agreement Across Prepositional Phrases & Parallel Bullet Syntax",
        "coverage": "Units 17 to 21 Synthesis: Indefinite Pronouns, Prepositional Clauses & Lists",
        "doc_title": "BOARD EXECUTIVE SUMMARY: DIGITAL INFRASTRUCTURE UPGRADE",
        "doc_text": (
            "Neither of the regional data centres have experienced unscheduled downtime since the fibre switchover in March. "
            "A comprehensive folder containing hardware invoices, warranty terms, and server logs were archived by the IT lead. "
            "Key next priorities for the technical division include:\n"
            "• auditing cloud backup encryption speeds,\n"
            "• to train reception staff on two-factor sign-in,\n"
            "• decommissioning legacy desktop workstations."
        ),
        "ans": "1. Singular indefinite pronoun 'Neither... have' -> 'Neither... has'. 2. Head noun is 'A comprehensive folder' -> singular verb 'was archived' (not 'were'). 3. Parallel bullet syntax: change bullet 2 'to train reception staff' -> 'training reception staff'. 4. Remove trailing comma after 'speeds,' and ensure consistent bullet punctuation (either no end commas/periods except final period, or full periods). 5. Semicolon/comma check across clauses.",
    },
    {
        "workout": 12,
        "title": "Academic Register, Confusable Homophones & Lexical Precision",
        "coverage": "Units 22 to 26 Synthesis: Affect/Effect, Practice/Practise, Principal & Prepositions",
        "doc_title": "EDITORIAL OPINION ARTICLE: URBAN CLEAN AIR CORRIDORS",
        "doc_text": (
            "City planners must consider how traffic diversion schemes will effect independent shopkeepers across historic market squares. "
            "Our principle recommendation is that council officers practice transparent consultation before drafting final bylaws. "
            "Without affordable electric van grants, small firms will loose vital wholesale deliveries and face steeper operating costs. "
            "Authorities should adopt a complementary freight strategy tailored around local business hours."
        ),
        "ans": "1. Verb needed: 'will effect' -> 'will affect'. 2. 'principle recommendation' -> 'principal recommendation' (main adjective). 3. Verb needed in UK English: 'practice transparent consultation' -> 'practise transparent consultation'. 4. 'will loose' -> 'will lose'. 5. 'complementary' is actually correct here (goes well together) — watch also 'tailored around' -> standard formal collocation 'tailored to'.",
    },
]
