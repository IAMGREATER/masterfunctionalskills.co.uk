# -*- coding: utf-8 -*-
"""
books/a4/reading_mocks_data.py
=============================================================================
Full 3-Text Official-Style Reading Mock Exams for Level 1 (30 marks, 60 mins)
and Level 2 (35 marks, 75 mins), each featuring standalone full-page Text A,
Text B, and Text C non-fiction source documents, structured comprehension
question pages, and complete worked model solutions.
=============================================================================
"""

L1_MOCKS = [
    {
        "num": 1,
        "title": "Community Healthcare & Clinic Operations",
        "topic_summary": "community healthcare services, verified patient feedback, and clinical staff operations",
        "time": "60 minutes",
        "marks": 30,
        "gold_tip": "Read each question carefully to identify whether it asks about Text A, Text B, or Text C.",
        "watch_tip": "For two-mark comparison questions, mention a clear point from BOTH texts.",
        "texts": [
            {
                "label": "Text A",
                "heading": "Greendale Wellbeing &amp; Health Centre: Patient Guide",
                "meta": "Public Information Leaflet &bull; Greendale Community Health Partnership &bull; Updated October 2026",
                "body": (
                    "<p><b>Welcome to Greendale Wellbeing &amp; Health Centre</b><br>"
                    "Located at 14 Station Road, Greendale Wellbeing &amp; Health Centre serves more than 18,400 "
                    "residents across the Valleyfield district. Our modern, step-free building brings together GP consultations, "
                    "community nursing, and preventative wellbeing services under a single roof.</p>"
                    "<p><b>Opening Hours &amp; Walk-In Access</b></p>"
                    "<ul>"
                    "<li><b>Monday to Friday:</b> Open from <b>07:30 to 19:30</b>, including early morning and evening appointments for working patients.</li>"
                    "<li><b>Saturday Morning Clinic:</b> Open <b>08:30 to 13:00</b> for pre-booked blood tests, dressings, and repeat prescription queries.</li>"
                    "<li><b>Sunday &amp; Bank Holidays:</b> Closed (patients should dial <b>111</b> for urgent non-emergency clinical advice).</li>"
                    "</ul>"
                    "<p><b>Specialist Services Offered</b><br>"
                    "Alongside routine medical appointments, our nursing team runs three free drop-in programmes every week: "
                    "<b>comprehensive health checks</b> (blood pressure and cholesterol), <b>smoking cessation clinics</b> "
                    "on Tuesday afternoons, and <b>diabetes prevention workshops</b> on Thursday evenings. Patients may also book "
                    "appointments in person at the ground-floor reception desk or online through the Patient Access portal.</p>"
                    "<p><b>Parking, Facilities &amp; Cancellation Policy</b><br>"
                    "Patients travelling by car receive <b>two hours of free parking</b> in the Oak Street car park by registering their "
                    "number plate on the waiting room tablet screen. Self-service digital check-in kiosks sit beside the main entrance to help "
                    "reduce queues. Please note that missed appointments cost the centre over <b>&pound;12,000</b> every year and delay care for others. "
                    "If you cannot attend, please cancel at least <b>48 hours in advance</b> by telephone or online.</p>"
                ),
            },
            {
                "label": "Text B",
                "heading": "Valleyfield Patient Forum: Verified Resident Reviews",
                "meta": "Independent Public Review Board &bull; Online Patient Feedback Thread &bull; October 2026",
                "body": (
                    "<p><b>Review 1 &bull; David T. (Verified Visitor &bull; 5 Stars)</b><br>"
                    "<em>&lsquo;I visited the Greendale Wellbeing Centre yesterday afternoon for a routine blood pressure check. "
                    "From the moment I stepped through the automatic doors, everything felt calm and well organised. "
                    "The automated check-in screen was effortless to use and recognised my booking in seconds. "
                    "My nurse, Sister Sarah, was exceptionally kind and reassuring, explaining every number on the monitor so I felt completely at ease. "
                    "The modern waiting area was spotlessly clean and spacious, with plenty of natural daylight. "
                    "Without a doubt, this is the finest healthcare facility in the Valleyfield district!&rsquo;</em></p>"
                    "<p><b>Review 2 &bull; Nadia K. (Verified Visitor &bull; 4 Stars)</b><br>"
                    "<em>&lsquo;I attended Thursday&rsquo;s diabetes prevention workshop with my father. The workshop leader handed out "
                    "clear, practical meal-planning booklets that we still keep on our kitchen worktop. Reception staff were courteous "
                    "and helped us validate our free two-hour parking on the tablet. My only minor criticism is that the main telephone "
                    "line stays busy between 08:00 and 09:00, so it is far quicker to manage bookings through the website portal. Overall, "
                    "the service deserves heartfelt praise.&rsquo;</em></p>"
                    "<p><b>Forum Moderator Summary Note</b><br>"
                    "Reviews posted on the Valleyfield Patient Forum reflect individual visitor experiences and are checked against "
                    "appointment attendance codes before publication. Over the past quarter, 94% of reviewers rated staff friendliness "
                    "as very good, though 28% suggested adding an extra dedicated telephone advisor during morning peak hours.</p>"
                ),
            },
            {
                "label": "Text C",
                "heading": "Operational Staff Memo: Annual Flu Vaccination Logistics",
                "meta": "Internal Workplace Communication &bull; From: Clinic Operations Manager &bull; To: All Nursing &amp; Admin Staff &bull; Date: 12 October 2026",
                "body": (
                    "<p><b>MANDATORY TRAINING &amp; CLINIC DATES</b><br>"
                    "All nursing, healthcare assistant, and reception staff must complete their mandatory infection control refresher "
                    "training by <b>Friday 24 October</b>. This short e-learning module ensures clinical standards remain consistent across all shifts. "
                    "Annual flu vaccination clinics will commence on <b>Monday 3 November</b> in <b>Seminar Room B</b> on the first floor.</p>"
                    "<p><b>CLINICAL APPOINTMENT FLOW &amp; WORKPLACE STANDARDS</b><br>"
                    "To maintain smooth patient flow and avoid waiting-room bottlenecks, please follow these operational procedures carefully:</p>"
                    "<ul>"
                    "<li><b>Strict Slot Timing:</b> Adhere strictly to <b>10-minute appointment slots</b> throughout the morning and afternoon sessions.</li>"
                    "<li><b>Visual Guidance:</b> Laminated patient pathway flowcharts are displayed on the noticeboard inside the <b>staff breakroom</b> for quick reference.</li>"
                    "<li><b>Incident Reporting:</b> Any adverse vaccine reactions must be logged immediately in the <b>yellow clinical incident binder</b> within <b>30 minutes of occurrence</b>.</li>"
                    "<li><b>Stock Replenishment:</b> Cold-chain vaccine fridges must be checked twice daily at 08:00 and 16:00 and signed off on the clipboard log.</li>"
                    "</ul>"
                    "<p><b>STAFF SUPPORT &amp; LAYOUT REMINDER</b><br>"
                    "Bold headings and bulleted instructions have been used in this memo so busy clinical teams can locate urgent "
                    "compliance rules at a glance during shift handovers. As a thank-you for supporting the autumn campaign, "
                    "all participating staff will receive a complimentary hot beverage voucher redeemable in the ground-floor cafeteria.</p>"
                ),
            },
        ],
        "q_pages": [
            (
                "Reading Questions &bull; Text A",
                [
                    {"q": "<b>Question 1:</b> According to Text A, at what time does the Greendale Wellbeing Centre close from Monday to Friday? (1 mark)", "lines": 2},
                    {"q": "<b>Question 2:</b> Name two specialist drop-in services offered by the nursing team in Text A. (2 marks)", "lines": 2},
                    {"q": "<b>Question 3:</b> How far in advance must patients cancel an unwanted appointment? (1 mark)", "lines": 2},
                    {"q": "<b>Question 4:</b> State how much missed appointments cost the centre every year according to Text A. (1 mark)", "lines": 2},
                    {"q": "<b>Question 5:</b> What is the main purpose of Text A? (1 mark)", "options": [
                        "To complain about regional healthcare funding",
                        "To inform the public about clinic services, hours, and policies",
                        "To advertise private gym memberships",
                        "To instruct readers how to train as a doctor",
                    ]},
                ],
            ),
            (
                "Reading Questions &bull; Text B",
                [
                    {"q": "<b>Question 6:</b> Extract one verifiable fact from David T.&rsquo;s review in Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 7:</b> Extract one personal opinion from David T.&rsquo;s review in Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 8:</b> Explain how David uses adjectives to give a positive impression of the staff and facilities. Include two examples from Text B. (2 marks)", "lines": 3},
                    {"q": "<b>Question 9:</b> In David&rsquo;s review, what does the word &lsquo;reassuring&rsquo; suggest about Sister Sarah? (1 mark)", "lines": 2},
                    {"q": "<b>Question 10:</b> According to Nadia K.&rsquo;s review and the moderator note in Text B, give two points about telephone bookings. (2 marks)", "lines": 3},
                ],
            ),
            (
                "Reading Questions &bull; Text C",
                [
                    {"q": "<b>Question 11:</b> By which exact date must staff complete their infection control refresher training? (1 mark)", "lines": 2},
                    {"q": "<b>Question 12:</b> Where are the laminated patient pathway flowcharts displayed? (1 mark)", "lines": 2},
                    {"q": "<b>Question 13:</b> Where must adverse vaccine reactions be recorded, and within what timeframe? (2 marks)", "lines": 3},
                    {"q": "<b>Question 14:</b> Identify two layout features used in Text C and explain how each helps busy staff read the memo. (3 marks)", "lines": 4},
                ],
            ),
            (
                "Comparison &amp; Synthesis Across Texts A, B &amp; C",
                [
                    {"q": "<b>Question 15:</b> Compare the target audience of Text A with the target audience of Text C, supporting your answer with details from both documents. (3 marks)", "lines": 4},
                    {"q": "<b>Question 16:</b> Text A and Text B both mention digital check-in and booking services. Identify one similarity and one difference in what they say. (3 marks)", "lines": 4},
                    {"q": "<b>Question 17:</b> Using information from Text A, Text B, and Text C, list four practical steps a first-time patient or new clinic receptionist should follow to ensure a smooth appointment. (4 marks)", "lines": 5},
                ],
            ),
        ],
        "solutions": [
            ("Q1", "19:30 (7:30 pm)", "1m", "Direct retrieval from Text A opening hours."),
            ("Q2", "Health checks / Smoking cessation clinics / Diabetes prevention workshops (any two)", "2m", "1m each."),
            ("Q3", "At least 48 hours in advance", "1m", "Direct retrieval."),
            ("Q4", "Over £12,000 every year", "1m", "Direct retrieval."),
            ("Q5", "B: To inform the public about clinic services, hours, and policies", "1m", "MCQ correct option."),
            ("Q6", "Visited yesterday afternoon / Nurse was Sister Sarah / Had a blood pressure check", "1m", "Verifiable fact."),
            ("Q7", "Effortless to use / Exceptionally kind / Finest healthcare facility in the Valleyfield district", "1m", "Opinion."),
            ("Q8", "Quotes two positive adjectives ('kind', 'reassuring', 'clean', 'spacious') and explains they show friendly care and high hygiene standards", "2m", "1m quote + 1m effect."),
            ("Q9", "She made David feel calm, relaxed, and free from worry", "1m", "Context vocabulary."),
            ("Q10", "Main phone line stays busy 08:00–09:00; 28% suggested adding an extra morning phone advisor", "2m", "1m per valid point."),
            ("Q11", "Friday 24 October", "1m", "Direct retrieval from Text C."),
            ("Q12", "In the staff breakroom", "1m", "Direct retrieval."),
            ("Q13", "Yellow clinical incident binder (1m), within 30 minutes of occurrence (1m)", "2m", "1m each part."),
            ("Q14", "Bold headings divide sections clearly (1.5m) and bullet points list rules concisely so staff scan fast during handovers (1.5m)", "3m", "Feature + clear functional explanation."),
            ("Q15", "Text A addresses local patients/public with welcoming guide language, whereas Text C is written for internal nursing and administrative staff using operational rules", "3m", "Balanced contrast with evidence."),
            ("Q16", "Similarity: both mention automated check-in kiosks and online booking; Difference: Text A explains rules (parking registration, 48h notice), while Text B judges speed ('effortless') vs busy phone lines", "3m", "Similarity + difference."),
            ("Q17", "Register vehicle plate for free 2-hour parking; use online portal or kiosk instead of 08:00–09:00 phones; cancel 48h ahead if unable to attend; staff keep 10-min slots / follow breakroom flowcharts (any 4)", "4m", "1m per synthesised step."),
        ],
    },
    {
        "num": 2,
        "title": "Council Apprenticeships &amp; Depot Safety",
        "topic_summary": "council apprenticeship recruitment, an apprentice case study, and depot safety rules",
        "time": "60 minutes",
        "marks": 30,
        "gold_tip": "Use scanning skills for dates, salaries, and email addresses so you copy every character accurately.",
        "watch_tip": "Do not confuse a writer's personal opinion with a proven factual figure.",
        "texts": [
            {
                "label": "Text A",
                "heading": "Valleyfield Council Apprenticeship Programme 2026–27",
                "meta": "Official Recruitment Information Pack &bull; Human Resources Directorate &bull; Valleyfield Borough Council",
                "body": (
                    "<p><b>Earn While You Learn with Valleyfield Council</b><br>"
                    "The Valleyfield Council Apprenticeship Programme offers structured, paid apprenticeships across three "
                    "expanding vocational pathways: <b>digital skills</b>, <b>business administration</b>, and <b>horticulture</b>. "
                    "Apprentices work alongside qualified supervisors while studying one day per week at college.</p>"
                    "<p><b>Pay, Leave &amp; Entry Criteria</b></p>"
                    "<ul>"
                    "<li><b>Starting Salary:</b> <b>&pound;19,500 per annum</b>, rising automatically upon successful six-month probation review.</li>"
                    "<li><b>Annual Leave &amp; Benefits:</b> <b>25 days</b> of paid annual leave plus Bank Holidays, local bus pass discounts, and pension enrolment.</li>"
                    "<li><b>Academic Funding:</b> All qualifications up to <b>Level 3</b> are fully funded by the Council with zero tuition fees.</li>"
                    "<li><b>Eligibility:</b> Applicants must be aged 16 or over and hold GCSEs in English and Maths at Grade 3 or Functional Skills Level 1.</li>"
                    "</ul>"
                    "<p><b>How to Apply &amp; Interview Accessibility</b><br>"
                    "All completed application forms must be submitted via the online jobs portal no later than <b>Friday 28 November 2026</b>. "
                    "Shortlisted candidates will be invited to practical group assessment days during the second week of December. "
                    "Valleyfield Council is an inclusive employer: if you require reasonable adjustments for your interview or written tasks, "
                    "please email the <b>disability support coordinator</b> at <b>hr@valleyfield.gov.uk</b> at least seven days beforehand.</p>"
                ),
            },
            {
                "label": "Text B",
                "heading": "Apprentice Voices: Case Study by Marcus Davies",
                "meta": "Council Career Newsletter Feature &bull; Autumn 2026 Edition",
                "body": (
                    "<p><b>From Nervous School Leaver to Confident Technician</b><br>"
                    "<em>&lsquo;Joining the council digital support team last September was the best decision of my career! I left school feeling "
                    "unsure which direction to take, and I was admittedly nervous on my very first morning. However, my workplace mentor, "
                    "<b>Subi</b>, sat beside me and guided me patiently through every software deployment until I felt confident working "
                    "independently.&rsquo;</em></p>"
                    "<p><b>Real Workplace Responsibility from Week One</b><br>"
                    "<em>&lsquo;Rather than just making tea or filing paperwork, apprentices are trusted with meaningful tasks right away. "
                    "Last month alone, I configured <b>85 new laptops</b> for community support staff working in clinics and libraries across "
                    "the borough. I also visited the logistics depot twice to barcode incoming monitors. The workplace culture here is "
                    "wonderfully welcoming and positive — colleagues always spare five minutes to answer technical questions. Every Thursday "
                    "I attend college classes to complete my Level 3 qualification without paying a penny in course fees. I would strongly "
                    "recommend applying before the November deadline closes!&rsquo;</em></p>"
                    "<p><b>Employer Follow-Up Note:</b> Marcus has recently been nominated for Regional Apprentice of the Year after reducing "
                    "IT helpdesk ticket wait times by 18% during his first six months.</p>"
                ),
            },
            {
                "label": "Text C",
                "heading": "Depot Health &amp; Safety Policy Notice (Notice HS-04)",
                "meta": "Mandatory Site Compliance Regulation &bull; Logistics &amp; IT Hardware Depot &bull; Effective Immediately",
                "body": (
                    "<p><b>COMPULSORY PROTECTIVE EQUIPMENT (PPE)</b><br>"
                    "All warehouse staff, IT hardware couriers, and visiting apprentices must wear <b>high-visibility vests</b> and "
                    "<b>steel toe-capped safety boots</b> at all times inside the logistics bay. Safety equipment is issued free of charge "
                    "from the supervisor kiosk before entering the work floor.</p>"
                    "<p><b>STRICT VEHICLE &amp; PEDESTRIAN ZONE CONTROLS</b></p>"
                    "<ul>"
                    "<li><b>Designated Walkways:</b> Forklift operating lanes are marked with yellow cross-hatch lines. Pedestrians must strictly remain inside the <b>green painted walkways</b>.</li>"
                    "<li><b>NO MOBILE PHONES OR EARPHONES:</b> Using mobile phones is <b>STRICTLY PROHIBITED</b> while walking through loading bays. Earphones must never be worn because they prevent staff from hearing forklift reverse warning alarms.</li>"
                    "<li><b>SPILLAGE RESPONSE:</b> In the event of any oil, water, or chemical spillage, immediately erect yellow <b>&lsquo;Caution: Wet Floor&rsquo;</b> warning cones and notify the shift supervisor.</li>"
                    "</ul>"
                    "<p><b>REGULATORY COMPLIANCE &amp; DISCIPLINARY WARNING</b><br>"
                    "Notice HS-04 uses bold uppercase lettering and clear warning headings to highlight life-critical safety rules. "
                    "Failure to observe these site notices may result in formal disciplinary action under Section 4 of the Employment Contract.</p>"
                ),
            },
        ],
        "q_pages": [
            (
                "Reading Questions &bull; Text A",
                [
                    {"q": "<b>Question 1:</b> According to Text A, what is the starting annual salary for a council apprentice? (1 mark)", "lines": 2},
                    {"q": "<b>Question 2:</b> State two apprenticeship fields offered on the Valleyfield Council programme. (2 marks)", "lines": 2},
                    {"q": "<b>Question 3:</b> What is the final deadline date for submitting an online application? (1 mark)", "lines": 2},
                    {"q": "<b>Question 4:</b> Who should applicants contact for reasonable interview adjustments, and by which email address? (2 marks)", "lines": 2},
                    {"q": "<b>Question 5:</b> What text type is Text A? (1 mark)", "options": [
                        "An informal personal diary entry",
                        "An informative official recruitment guide",
                        "A critical newspaper restaurant review",
                        "A household appliance repair manual",
                    ]},
                ],
            ),
            (
                "Reading Questions &bull; Text B",
                [
                    {"q": "<b>Question 6:</b> Extract one verifiable fact from Marcus Davies&rsquo;s case study in Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 7:</b> Extract one personal opinion expressed by Marcus in Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 8:</b> How did Marcus&rsquo;s mentor Subi support him during his first weeks? (2 marks)", "lines": 3},
                    {"q": "<b>Question 9:</b> Explain what Marcus means when he says colleagues &lsquo;spare five minutes&rsquo; and why this matters to a new starter. (2 marks)", "lines": 3},
                ],
            ),
            (
                "Reading Questions &bull; Text C",
                [
                    {"q": "<b>Question 10:</b> Name the two items of compulsory PPE required in the depot logistics bay. (2 marks)", "lines": 2},
                    {"q": "<b>Question 11:</b> Why are earphones banned in the loading bays according to Text C? (1 mark)", "lines": 2},
                    {"q": "<b>Question 12:</b> What immediate action must an employee take if a liquid spillage occurs? (2 marks)", "lines": 3},
                    {"q": "<b>Question 13:</b> Explain why Text C uses bold uppercase lettering for key phrases such as STRICTLY PROHIBITED. (2 marks)", "lines": 3},
                ],
            ),
            (
                "Comparison &amp; Synthesis Across Texts A, B &amp; C",
                [
                    {"q": "<b>Question 14:</b> Compare the purpose and tone of Text A with Text C, even though both are official Council documents. (3 marks)", "lines": 4},
                    {"q": "<b>Question 15:</b> What evidence across Text A and Text B confirms that apprentices receive strong training and financial support? (3 marks)", "lines": 4},
                    {"q": "<b>Question 16:</b> Imagine you are starting an IT apprenticeship next week and must visit the depot with hardware. Using Text A, Text B, and Text C, explain four practical things you should expect or do. (4 marks)", "lines": 5},
                ],
            ),
        ],
        "solutions": [
            ("Q1", "£19,500 per annum", "1m", "Direct retrieval from Text A."),
            ("Q2", "Digital skills / Business administration / Horticulture (any two)", "2m", "1m each."),
            ("Q3", "Friday 28 November 2026", "1m", "Direct retrieval."),
            ("Q4", "Disability support coordinator (1m) at hr@valleyfield.gov.uk (1m)", "2m", "1m + 1m."),
            ("Q5", "B: An informative official recruitment guide", "1m", "MCQ key."),
            ("Q6", "Configured 85 new laptops / Mentor is Subi / Attends college every Thursday (any one)", "1m", "Verifiable fact."),
            ("Q7", "Best decision of my career / Workplace culture is wonderfully welcoming and positive", "1m", "Personal opinion."),
            ("Q8", "Sat beside him and guided him patiently through software deployments until he worked independently", "2m", "2 details."),
            ("Q9", "Staff willingly take a short break to help him learn; this reduces first-day nerves for new apprentices", "2m", "Meaning + effect."),
            ("Q10", "High-visibility vests AND steel toe-capped safety boots", "2m", "1m each."),
            ("Q11", "They prevent staff from hearing forklift reverse warning alarms", "1m", "Safety reason."),
            ("Q12", "Erect yellow 'Caution: Wet Floor' cones immediately (1m) and notify the shift supervisor (1m)", "2m", "1m + 1m."),
            ("Q13", "Draws immediate visual attention to high-risk rules so staff obey urgent hazards without delay", "2m", "Layout feature + effect."),
            ("Q14", "Text A uses an encouraging, informative tone to attract applicants; Text C uses a strict, commanding tone to enforce compulsory workplace safety law", "3m", "Purpose + tone comparison."),
            ("Q15", "Text A confirms £19,500 salary, 25 days leave, and funded Level 3 tuition; Text B shows weekly college attendance and mentoring from Subi", "3m", "Linked evidence."),
            ("Q16", "Collect hi-vis vest & steel-toe boots from kiosk; walk only in green walkways; keep mobile/earphones off; ask mentor/colleagues if unsure (any 4)", "4m", "1m per valid action."),
        ],
    },
]

L2_MOCKS = [
    {
        "num": 1,
        "title": "Clinical Automation &amp; AI Governance",
        "topic_summary": "clinical AI adoption, trade union concerns, and national patient safety governance standards",
        "time": "75 minutes",
        "marks": 35,
        "gold_tip": "For the 6-mark comparison, weave Text A and Text B together paragraph by paragraph using comparative connectives.",
        "watch_tip": "Ensure you explain HOW rhetorical devices, statistics, or tone affect the reader.",
        "texts": [
            {
                "label": "Text A",
                "heading": "Precision Diagnostics: Why Clinical AI Is Rescuing Overstretched Wards",
                "meta": "Health Technology Quarterly &bull; Opinion Feature by Dr Elena Vance, Consultant Radiologist",
                "body": (
                    "<p><b>Breaking the National Scan Backlog</b><br>"
                    "Every winter, diagnostic departments across the country brace themselves against unprecedented waiting lists. Yet at St Jude&rsquo;s Regional "
                    "Infirmary, a landmark 18-month pilot of automated chest-scan triage software has quietly transformed patient outcomes. Since deployment, "
                    "scan reporting backlogs have plunged by <b>42%</b>, allowing clinicians to flag urgent referrals within hours rather than weeks. Independently audited "
                    "trials showed the neural triage tool detects subtle malignant micro-tumours with <b>96.8% precision</b>, acting as an tireless second pair of eyes "
                    "alongside tired duty doctors.</p>"
                    "<p><b>Protecting Exhausted Healthcare Staff</b><br>"
                    "Critics often portray medical software as an impersonal replacement for human judgement. In truth, smart triage rescues overstretched "
                    "clinicians from catastrophic burnout. When junior registrars spend midnight shifts manually sorting thousands of routine clear X-rays, fatigue "
                    "multiplies the risk of human oversight. Automating repetitive preliminary screening frees senior doctors to spend precious face-to-face time "
                    "counselling worried families and designing complex treatment plans.</p>"
                    "<p><b>Measured Progress with Guardrails</b><br>"
                    "None of this implies blind deference to silicon. As our clinical governance board repeatedly emphasises, &lsquo;unsupervised automation invites "
                    "algorithmic bias, particularly across diverse patient demographic groups that were under-represented in historical training datasets.&rsquo; "
                    "That is precisely why human consultants retain final sign-off on every positive diagnosis. The choice before health leaders is not machines "
                    "versus compassion; it is whether to equip dedicated staff with modern diagnostic armour or leave them overwhelmed.</p>"
                ),
            },
            {
                "label": "Text B",
                "heading": "Patients Are Not Data Points: The Hidden Cost of Automated Triage",
                "meta": "Healthcare Workers&rsquo; Union Gazette &bull; Editorial by Sarah Jenkins, National Bargaining Officer",
                "body": (
                    "<p><b>Cost-Cutting Dressed Up as Innovation</b><br>"
                    "Beneath the glossy tech jargon of conference brochures lies an aggressive cost-cutting drive. Several regional health boards are quietly freezing "
                    "vacant radiographer posts while transferring imaging analysis to centralised remote diagnostic hubs operated by private contractors. "
                    "Remote hubs dehumanise medicine, isolating vulnerable patients behind cold glowing screens at the very moment they most need empathetic, "
                    "face-to-face explanation.</p>"
                    "<p><b>Accountability in the Dark</b><br>"
                    "Public trusts already hold multimillion-pound software procurement contracts with overseas corporations. Yet when an opaque algorithm "
                    "misreads atypical symptoms or silently delays an urgent appointment, who bears legal accountability? Certainly not the Silicon Valley "
                    "venture capitalists profiting handsomely from public healthcare budgets! Leaving junior clinicians to rubber-stamp automated alerts erodes "
                    "hard-won clinical instincts over time.</p>"
                    "<p><b>Putting Safe Staffing First</b><br>"
                    "Staff surveys conducted across twelve urban hospitals reveal that 71% of diagnostic technicians were given fewer than three hours of training "
                    "before new triage portals went live. Worse still, broken legacy printers and sluggish hospital Wi-Fi waste more time each morning than any "
                    "algorithm saves. Before spending another penny on unproven software licences, health authorities must recruit trained radiographers, restore "
                    "local diagnostic units, and guarantee transparent liability rules that protect patients ahead of corporate shareholders.</p>"
                ),
            },
            {
                "label": "Text C",
                "heading": "National Healthcare Implementation Guidelines: Clinical AI Safety Standard",
                "meta": "Departmental Statutory Framework &bull; Document Code HLT-AI-2026 &bull; Compulsory Compliance Notice",
                "body": (
                    "<p><b>Section 1 &bull; Pre-Deployment Risk &amp; Equality Checks</b><br>"
                    "All Regional Healthcare Trusts proposing to adopt automated clinical triage or diagnostic software must complete a formal <b>Data Protection "
                    "Impact Assessment (DPIA)</b> prior to software procurement. Procurement teams must verify in writing that vendor training datasets reflect local "
                    "population diversity and publish baseline false-negative error rates.</p>"
                    "<p><b>Section 2 &bull; Human Sign-Off &amp; Staff Competency Standards</b></p>"
                    "<ul>"
                    "<li><b>Mandatory Secondary Validation:</b> Automated tools may prioritise worklists but must never issue unreviewed diagnoses; trusts must ensure <b>secondary validation by a senior consultant radiologist</b> for all high-risk classifications.</li>"
                    "<li><b>Structured Training Allocation:</b> Employers must deliver a mandatory <b>20-hour technical training</b> programme for every clinician and technician interfacing with clinical decision-support systems before independent use.</li>"
                    "<li><b>Continuous Governance Audits:</b> Bi-annual performance and equity audits must be submitted to the independent <b>Healthcare Governance Committee</b> every six months.</li>"
                    "</ul>"
                    "<p><b>Section 3 &bull; Patient Transparency</b><br>"
                    "Clinics must display clear waiting-room notices explaining where digital screening aids are used and affirming every patient&rsquo;s right "
                    "to request direct consultant review.</p>"
                ),
            },
        ],
        "q_pages": [
            (
                "Reading Questions &bull; Text A",
                [
                    {"q": "<b>Question 1:</b> According to Text A, by what exact percentage have scan reporting backlogs fallen during the St Jude&rsquo;s pilot? (1 mark)", "lines": 2},
                    {"q": "<b>Question 2:</b> Identify three specific benefits of automated triage claimed by Dr Vance in Text A. (3 marks)", "lines": 4},
                    {"q": "<b>Question 3:</b> Explain what Dr Vance means by the phrase &lsquo;algorithmic bias&rsquo; in paragraph 3. (1 mark)", "lines": 2},
                    {"q": "<b>Question 4:</b> Analyse how the writer of Text A uses persuasive vocabulary (&lsquo;catastrophic burnout&rsquo;, &lsquo;diagnostic armour&rsquo;) and statistics to influence the reader&rsquo;s view of clinical AI. (3 marks)", "lines": 4},
                    {"q": "<b>Question 5:</b> What is the primary purpose of Text A? (1 mark)", "options": [
                        "To demand the immediate dismissal of human radiologists",
                        "To advocate for the measured adoption of clinical AI tools alongside human doctors",
                        "To sell commercial software licences to private gyms",
                        "To teach beginners how to program medical computers",
                    ]},
                ],
            ),
            (
                "Reading Questions &bull; Text B",
                [
                    {"q": "<b>Question 6:</b> Extract one verifiable fact from Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 7:</b> Extract one subjective opinion from Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 8:</b> Explain how Sarah Jenkins uses a rhetorical question (&lsquo;who bears legal accountability?&rsquo;) and emotive imagery (&lsquo;cold glowing screens&rsquo;) to shape reader opinion. (2 marks)", "lines": 3},
                    {"q": "<b>Question 9:</b> How would you describe the overall tone of Text B? Support your answer with two short quotations and explain their effect. (3 marks)", "lines": 4},
                ],
            ),
            (
                "Reading Questions &bull; Text C",
                [
                    {"q": "<b>Question 10:</b> Identify the statutory risk check that Healthcare Trusts must complete prior to procuring AI software. (1 mark)", "lines": 2},
                    {"q": "<b>Question 11:</b> State two mandatory safeguards covering clinician training and ongoing review in Section 2 of Text C. (2 marks)", "lines": 3},
                    {"q": "<b>Question 12:</b> Explain how two organisational and layout features of Text C convey official regulatory authority. (3 marks)", "lines": 3},
                    {"q": "<b>Question 13:</b> Using Text B and Text C, explain how Text C&rsquo;s training and audit rules directly answer concerns raised in Text B. (3 marks)", "lines": 4},
                ],
            ),
            (
                "Extended Comparison &amp; Cross-Text Synthesis",
                [
                    {"q": "<b>Question 14 (6-Mark Comparison):</b> Compare how the writers of Text A and Text B present differing perspectives on automated diagnostic systems in healthcare. Compare: &bull; differing attitudes to clinical risk and patient care; &bull; how facts, surveys, or quotations are used; &bull; tone and persuasive techniques, linking quotes from both texts with comparative connectives. (6 marks)", "lines": 9},
                    {"q": "<b>Question 15 (Synthesis):</b> Synthesising ideas from Text A, Text B, and Text C, summarise four essential safeguards required before introducing clinical AI into hospital clinics. (4 marks)", "lines": 5},
                ],
            ),
        ],
        "solutions": [
            ("Q1", "42%", "1m", "Direct retrieval from Text A."),
            ("Q2", "Detects malignant micro-tumours at 96.8% precision (1m); Flags urgent referrals within hours (1m); Reduces clinician burnout (1m)", "3m", "1m each."),
            ("Q3", "Systematic errors in automated software caused by unrepresentative historical training data disadvantaging some demographic groups", "1m", "Vocab definition in context."),
            ("Q4", "'Catastrophic burnout' builds sympathy for doctors (1m); 'diagnostic armour' frames AI heroically (1m); '42%' backlog metric adds authority (1m)", "3m", "Quote + persuasive impact."),
            ("Q5", "B: To advocate for the measured adoption of clinical AI tools alongside human doctors", "1m", "MCQ key."),
            ("Q6", "Public trusts hold software procurement contracts / 71% of technicians received under 3 hours of training", "1m", "Verifiable fact."),
            ("Q7", "Remote hubs dehumanise medicine / Corporate shareholders prioritised over patients", "1m", "Subjective opinion."),
            ("Q8", "Rhetorical question sows doubt about corporate responsibility; 'cold glowing screens' contrasts robotic detachment with warm human care", "2m", "1m device/quote + 1m impact."),
            ("Q9", "Indignant, urgent, and sceptical ('aggressive cost-cutting drive', 'cold glowing screens', 'profiting handsomely'), warning against outsourcing care", "3m", "1m tone + 1m quotes + 1m effect."),
            ("Q10", "Data Protection Impact Assessment (DPIA)", "1m", "Direct retrieval."),
            ("Q11", "Mandatory 20-hour technical training (1m) and bi-annual Governance Committee audits every 6 months (1m)", "2m", "1m each."),
            ("Q12", "Numbered statutory section headings ('Section 1–3'), bold key terms, bullet lists, and modal auxiliary 'must' communicate binding legal rules", "3m", "2 features + effect."),
            ("Q13", "Text B states 71% had under 3 hours' training, whereas Text C mandates a 20-hour training course plus 6-month governance audits", "3m", "Cross-text link."),
            ("Q15", "(1) Consultant secondary validation; (2) Mandatory 20-hour clinician training; (3) Pre-deployment DPIA equality checks; (4) Clear patient waiting-room transparency", "4m", "Synthesised across A, B, C."),
        ],
        "q14_exemplar": (
            "Text A presents a progressive, cautiously optimistic stance, arguing that AI 'rescues overstretched clinicians' and cuts backlogs by '42%'. "
            "Conversely, Text B adopts an indignant trade-union perspective, condemning automated triage as 'an aggressive cost-cutting drive' that 'dehumanises medicine'.<br><br>"
            "While Dr Vance validates her case using clinical trial metrics ('96.8% precision') and protective metaphors ('diagnostic armour'), Sarah Jenkins uses staff survey figures ('71% given fewer than three hours') alongside provocative rhetorical questions ('who bears legal accountability?') to challenge corporate outsourcing.<br><br>"
            "Nevertheless, both writers share common ground: Dr Vance warns that 'unsupervised automation invites algorithmic bias' and insists human consultants retain sign-off, echoing Jenkins's demand for trained local staff and strict accountability."
        ),
    },
    {
        "num": 2,
        "title": "Remote Working &amp; The Future of Cities",
        "topic_summary": "remote workplace economics, city-centre retail decline, and urban regeneration policy",
        "time": "75 minutes",
        "marks": 35,
        "gold_tip": "Balance your comparison equally between Text A and Text B instead of summarising Text A first and Text B afterwards.",
        "watch_tip": "Do not invent outside examples — ground every analytical point in exact phrases from the texts.",
        "texts": [
            {
                "label": "Text A",
                "heading": "The Freedom Economy: Why Flexible Work Builds Stronger Regions",
                "meta": "National Workplace Monitor &bull; Economics Column by Priya Sharma",
                "body": (
                    "<p><b>Reclaiming Time and Household Income</b><br>"
                    "The rapid transition towards flexible and hybrid working has liberated millions of British workers from exhausting, expensive daily commutes. "
                    "National labour studies confirm that full-time remote employees save an average of <b>&pound;2,800 annually</b> in rail fares and reclaim "
                    "<b>380 hours a year</b> previously lost standing on crowded platforms. Far from slacking at home, audited productivity across professional "
                    "services has risen by <b>14%</b>, decisively refuting the antiquated myth that employees only focus when surveilled in noisy open-plan offices.</p>"
                    "<p><b>Revitalising Local High Streets</b><br>"
                    "For decades, economic policy funnelled salaries exclusively into crowded central business districts while commuter towns slept empty "
                    "between nine and five. Decentralised working reverses that imbalance: spending that once flowed solely into city-centre chains now "
                    "invigorates neighbourhood bakeries, independent bookshops, and family-run gyms across suburban and coastal towns.</p>"
                    "<p><b>Wider Access to Talent</b><br>"
                    "Flexible contracts also open skilled careers to working parents, carers, and disabled professionals who were historically locked out "
                    "by rigid two-hour peak-rail schedules. Forward-thinking employers should celebrate lower staff turnover and measure output by results "
                    "rather than desk attendance.</p>"
                ),
            },
            {
                "label": "Text B",
                "heading": "Hollowed Out High Streets: A Civic Crisis We Cannot Ignore",
                "meta": "City Centre Retail Coalition &bull; Urgent Open Letter by Arthur Pendelton, Chair",
                "body": (
                    "<p><b>An Economic Emergency in Our Town Centres</b><br>"
                    "Walk through any major commercial district at lunchtime on a Monday or Friday and the warning signs are unmistakable: our city "
                    "centres are becoming ghost towns. Official retail footfall trackers show pedestrian numbers across city cores have plunged by <b>35%</b> "
                    "compared with pre-pandemic levels. That steep collapse has pushed hundreds of independent sandwich bars, dry cleaners, cobblers, and "
                    "family-owned cafés towards insolvency.</p>"
                    "<p><b>Abandoning Civic Life</b><br>"
                    "Corporate boards and comfortable home-workers casually abandon the shared civic ecosystem that sustained urban commerce, public transport "
                    "revenues, and apprenticeship mentoring for generations. When junior graduates sit alone in spare bedrooms staring at webcams, they miss "
                    "the spontaneous coaching and hallway conversations that build real workplace resilience. Without urgent, coordinated return-to-office "
                    "mandates, British urban culture faces irreversible extinction.</p>"
                    "<p><b>Who Pays for Empty Towers?</b><br>"
                    "Local councils already face mounting business-rate shortfalls as mid-sized retailers surrender leases. If vibrant central streets collapse "
                    "into boarded-up corridors, property values fall, bus routes are axed, and evening theatres lose customers. Rebuilding city vibrancy demands "
                    "leadership now, not complacency.</p>"
                ),
            },
            {
                "label": "Text C",
                "heading": "Parliamentary Commission on Future Urban Planning: Action Blueprint",
                "meta": "Policy Summary Report &bull; Cross-Party Infrastructure &amp; Housing Committee &bull; November 2026",
                "body": (
                    "<p><b>Strategic Overview</b><br>"
                    "Working patterns have permanently evolved towards a three-day office / two-day home norm. Rather than fighting irreversible social change, "
                    "municipal authorities must adapt city centres into balanced residential, cultural, and collaborative hubs through three numbered directives.</p>"
                    "<p><b>Mandatory Urban Regeneration Measures</b></p>"
                    "<ol>"
                    "<li><b>Directive 1 &bull; Office-to-Housing Conversion:</b> Local authorities must grant expedited planning permission to convert obsolete, long-vacant commercial office towers into energy-efficient affordable residential apartments and mixed-use studios.</li>"
                    "<li><b>Directive 2 &bull; Municipal Enterprise Hubs:</b> Establish regional &lsquo;Enterprise Hubs&rsquo; inside underused town-hall annexes, providing subsidised <b>gigabit broadband</b>, bookable <b>hot-desking suites</b>, and affordable <b>childcare facilities</b>. All capital setup grants will be financed directly from the <b>National Infrastructure Levelling Fund</b>.</li>"
                    "<li><b>Directive 3 &bull; Structured Anchor Days:</b> Major employers are urged to coordinate Tuesday&ndash;Thursday collaborative &lsquo;anchor days&rsquo; dedicated specifically to graduate mentoring, training workshops, and team design rather than solitary email typing.</li>"
                    "</ol>"
                ),
            },
        ],
        "q_pages": [
            (
                "Reading Questions &bull; Text A",
                [
                    {"q": "<b>Question 1:</b> According to Text A, how much money do full-time remote workers save annually on rail fares? (1 mark)", "lines": 2},
                    {"q": "<b>Question 2:</b> Identify three measurable benefits of remote working reported in Text A besides rail savings. (3 marks)", "lines": 4},
                    {"q": "<b>Question 3:</b> What does Priya Sharma mean by &lsquo;decentralised working&rsquo; in paragraph 2? (1 mark)", "lines": 2},
                    {"q": "<b>Question 4:</b> Analyse how Text A uses evaluative language (&lsquo;liberated&rsquo;, &lsquo;antiquated myth&rsquo;, &lsquo;invigorates&rsquo;) and evidence to win reader support. (3 marks)", "lines": 4},
                    {"q": "<b>Question 5:</b> Identify the primary purpose of Text A. (1 mark)", "options": [
                        "To persuade readers that flexible working benefits workers and regional towns",
                        "To explain how rail companies calculate annual season tickets",
                        "To criticise staff who visit independent bookshops",
                        "To call for the immediate demolition of suburban high streets",
                    ]},
                ],
            ),
            (
                "Reading Questions &bull; Text B",
                [
                    {"q": "<b>Question 6:</b> Extract one verifiable factual statistic from Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 7:</b> Extract one subjective opinion expressed by Arthur Pendelton in Text B. (1 mark)", "lines": 2},
                    {"q": "<b>Question 8:</b> Explain how Pendelton uses catastrophic imagery (&lsquo;ghost towns&rsquo;, &lsquo;irreversible extinction&rsquo;, &lsquo;boarded-up corridors&rsquo;) and contrast to convey urgency. (3 marks)", "lines": 4},
                    {"q": "<b>Question 9:</b> How would you describe the tone of Text B? Support your view with two short quotations and explain its impact. (3 marks)", "lines": 4},
                ],
            ),
            (
                "Reading Questions &bull; Text C",
                [
                    {"q": "<b>Question 10:</b> According to Directive 1, what expedited permission should local authorities grant? (1 mark)", "lines": 2},
                    {"q": "<b>Question 11:</b> Name two facilities provided inside Enterprise Hubs and state which national fund finances them. (3 marks)", "lines": 3},
                    {"q": "<b>Question 12:</b> Explain how the numbered directive layout of Text C helps council planners act on the report. (2 marks)", "lines": 3},
                    {"q": "<b>Question 13:</b> Explain how Directive 3 in Text C addresses Arthur Pendelton&rsquo;s concern in Text B regarding junior graduates. (2 marks)", "lines": 3},
                ],
            ),
            (
                "Extended Comparison &amp; Cross-Text Synthesis",
                [
                    {"q": "<b>Question 14 (6-Mark Comparison):</b> Compare how the writers of Text A and Text B present conflicting perspectives on remote working. Compare: &bull; differing claims about where economic value is created or lost; &bull; how each author portrays office workers vs city businesses; &bull; contrasting tone, statistics, and persuasive devices with integrated quotes. (6 marks)", "lines": 9},
                    {"q": "<b>Question 15 (Synthesis):</b> Synthesising recommendations from Text A, Text B, and Text C, propose four practical strategies to balance flexible employee working with vibrant city centres. (4 marks)", "lines": 5},
                ],
            ),
        ],
        "solutions": [
            ("Q1", "£2,800 annually", "1m", "Direct retrieval from Text A."),
            ("Q2", "Reclaims 380 travel hours/year (1m); rises in productivity by 14% (1m); opens jobs to parents/carers/disabled workers (1m)", "3m", "1m each."),
            ("Q3", "Spreading work away from central city offices into homes, suburban neighbourhoods, and regional towns", "1m", "Context definition."),
            ("Q4", "'Liberated' frames commuting as imprisonment (1m); 'antiquated myth' dismisses office attendance rules (1m); 'invigorates' paints regional growth energetically (1m)", "3m", "Quotes + persuasive effect."),
            ("Q5", "A: To persuade readers that flexible working benefits workers and regional towns", "1m", "MCQ key."),
            ("Q6", "Pedestrian footfall across city cores has plunged by 35%", "1m", "Verifiable fact."),
            ("Q7", "City centres are becoming ghost towns / Urban culture faces irreversible extinction", "1m", "Subjective opinion."),
            ("Q8", "Apocalyptic metaphors ('ghost towns', 'extinction') create urgency (2m) while contrasting booming suburban hubs with 'boarded-up corridors' pressures immediate office returns (1m)", "3m", "Quotes + impact."),
            ("Q9", "Alarmist, urgent, and pleading ('ghost towns', 'insolvency', 'irreversible extinction', 'leadership now'), pressurising employers to act", "3m", "1m tone + 1m quotes + 1m effect."),
            ("Q10", "Expedited planning permission to convert vacant offices into residential apartments and mixed-use studios", "1m", "Direct retrieval."),
            ("Q11", "Subsidised gigabit broadband / hot-desking suites / affordable childcare (any 2 = 2m), funded by National Infrastructure Levelling Fund (1m)", "3m", "2m + 1m."),
            ("Q12", "Bold numbered directives and action headings give busy council planners an unambiguous step-by-step action checklist", "2m", "Feature + functional benefit."),
            ("Q13", "Text B warns isolated graduates miss coaching; Directive 3 schedules Tuesday–Thursday 'anchor days' specifically for mentoring and workshops", "2m", "Cross-text link."),
            ("Q15", "(1) Convert vacant offices into homes; (2) Fund regional Enterprise Hubs; (3) Schedule collaborative Tuesday–Thursday anchor days; (4) Support commuter-belt high-street shops", "4m", "Synthesised across A, B, C."),
        ],
        "q14_exemplar": (
            "Text A champions remote work as a progressive economic win, citing '£2,800' saved, '380 hours' reclaimed, and '14%' higher productivity as wealth flows to regional bakeries and high streets. "
            "In sharp contrast, Text B condemns remote work as an urban disaster, warning that a '35%' footfall collapse drives city sandwich bars and cafés towards 'insolvency'.<br><br>"
            "Tone and imagery diverge starkly: Priya Sharma adopts an optimistic, empowering voice ('liberated', 'invigorates'), dismissing office surveillance as an 'antiquated myth', whereas Arthur Pendelton deploys alarmist, apocalyptic rhetoric ('ghost towns', 'irreversible extinction') to demand mandatory office returns.<br><br>"
            "While Sharma focuses on individual wellbeing, carers, and suburban towns, Pendelton champions collective civic institutions and graduate mentoring inside central hubs."
        ),
    },
]
