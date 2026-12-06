SPAG_L2_EXERCISES = {1: {'title': 'Sentence Demarcation & Semicolons',
     'rule': 'Eliminate comma splices by replacing commas between independent clauses with a semicolon or full stop.',
     'inputs': ['1. The delivery arrived two hours late, the frozen goods had already started to thaw.',
                '2. The morning shift completed their inventory audit, the evening shift still needs to tally the damaged stock.',
                '3. Customer complaints have surged this month, the management team must review our telephone response times.',
                '4. All staff must attend the fire drill tomorrow, attendance is compulsory for permanent and agency employees.'],
     'instruction': 'Rewrite each sentence using an appropriate semicolon (;) or full stop followed by a capital letter.'},
 2: {'title': 'Subordinating Conjunctions & Complex Sentences',
     'rule': 'Join clauses using subordinating conjunctions: although, whereas, unless, while, provided that.',
     'inputs': ['1. The warehouse was exceptionally busy. The dispatch team met every delivery target.',
                '2. Agency drivers will not be permitted on site. They must complete the mandatory safety briefing first.',
                '3. Electric vehicles require higher initial capital investment. Their running costs are significantly lower.',
                '4. Staff may request hybrid working. They must maintain their weekly performance targets.'],
     'instruction': 'Combine each pair of simple sentences into a sophisticated complex sentence using the specified subordinating '
                    'conjunctions.'},
 3: {'title': 'Active vs Passive Voice in Workplace Writing',
     'rule': 'Transform informal active blame into objective, professional passive phrasing suitable for official reports.',
     'inputs': ['1. Jordan dropped a pallet of glass bottles because he was rushing his forklift.',
                '2. Someone forgot to lock the chemical cabinet before leaving the laboratory.',
                "3. The maintenance contractor didn't inspect the elevator cables last Friday.",
                '4. Our receptionists gave incorrect appointment times to four dental patients.'],
     'instruction': 'Rewrite each statement in the professional passive voice to focus objectively on actions, causes, and impacts.'},
 4: {'title': 'Modal Verbs & Professional Hedging',
     'rule': 'Calibrate certainty with precision: replace aggressive absolutes with appropriate modal verbs (could, should, is likely to).',
     'inputs': ["1. If we don't buy new laptops right now, the entire department will fail.",
                '2. The client is definitely lying about when they sent the payment cheque.',
                '3. Installing solar panels will completely eliminate all our energy bills forever.',
                '4. The new shift rota is going to make all staff quit within a month.'],
     'instruction': 'Rewrite each blunt or exaggerated statement using professional modal hedging suitable for an executive briefing.'},
 5: {'title': 'Parallel Structure in Bulleted Lists',
     'rule': 'Ensure all bullet items start with matching grammatical forms (e.g. all imperative verbs or all gerunds).',
     'inputs': ['Review the mixed list below for an incident response plan:<br>&bull; Sounding the alarm immediately upon detecting '
                'smoke.<br>&bull; You must escort all visitors to Assembly Point C.<br>&bull; Do not re-enter the facility until given '
                'clearance.<br>&bull; Checking the toilets and meeting rooms for stranded personnel.'],
     'instruction': 'Rewrite the bulleted list so that every single point starts consistently with an active imperative verb.'},
 6: {'title': 'Apostrophes of Possession & Omission',
     'rule': "Correct apostrophe misuse: distinguish singular possession, plural possession, irregular plurals, and its vs it's.",
     'inputs': ["1. The nurses union submitted it's formal petition to the hospital directors office.",
                "2. All client files must be returned to the managers desk before the day's end.",
                '3. The company announced its new policy regarding childrens nursery vouchers.',
                "4. Both driver's vehicles were damaged when the warehouse roof lost it's guttering."],
     'instruction': 'Identify every misplaced or missing apostrophe in the sentences above and rewrite them correctly.'},
 7: {'title': 'Discourse Markers & Paragraph Linking',
     'rule': 'Use sophisticated cohesive devices: Furthermore, Consequently, In contrast, Nevertheless, As a result.',
     'inputs': ['Connect this fragmented report extract into a unified paragraph:<br>The facility experienced an unexpected power outage '
                'at 08:30. The backup generators activated within thirty seconds. The IT server room sustained no data loss. The automated '
                'packing conveyor lines shut down temporarily. Staff had to pack customer parcels manually until power was restored.'],
     'instruction': 'Re-write the extract into a fluent paragraph using at least three distinct discourse markers.'},
 8: {'title': 'Formal Vocabulary & Nominalisation',
     'rule': 'Raise the register of your writing by transforming verbs and casual adjectives into formal executive nouns.',
     'inputs': ["1. We need to look into how much money we're wasting on paper every week.",
                "2. When workers get fed up with their bosses, they don't work as hard.",
                '3. We tried out the new booking website and it was really clunky and annoying.',
                '4. The manager told everyone off because people kept turning up late for shifts.'],
     'instruction': 'Rewrite each colloquial statement into formal executive prose using nominalisation and sophisticated vocabulary.'}}

SPAG_L1_EXERCISES = {1: {'title': 'Sentence Demarcation & Capital Letters',
     'rule': 'Start every sentence with a capital letter, capitalise proper nouns (names, days, months, places) and "I", and end with a '
             'full stop (.), question mark (?), or exclamation mark (!).',
     'instruction': 'Rewrite each sentence below, adding the missing capital letters, full stops, commas, or question marks.',
     'inputs': ['1. the new warehouse opens next monday all staff must wear safety boots',
                '2. customer orders increased rapidly but our delivery vans arrived on time',
                '3. are you available for the health and safety training session tomorrow morning.',
                '4. please submit your completed timesheet to the office by 5:00 pm on friday']},
 2: {'title': 'Commas in Lists & Connecting Clauses',
     'rule': 'Use commas to separate three or more items in a list and to mark a clear pause after a starter clause (such as "Because...", '
             '"If...", or "When...").',
     'instruction': 'Rewrite each sentence below, inserting commas in the correct places.',
     'inputs': ['1. We ordered paper pens printer ink and envelopes for the office.',
                '2. Because the bus was delayed I arrived ten minutes late for my shift.',
                '3. The manager inspected the kitchen found it spotless and signed the audit form.',
                '4. If you need assistance with the till please ask Sarah or David.']},
 3: {'title': 'Verb Tenses & Subject-Verb Agreement',
     'rule': 'Keep past, present, and future verb tenses consistent throughout your writing, and make sure singular and plural subjects '
             'match their verbs ("we were", never "we was").',
     'instruction': 'Correct the verb tense or subject-verb agreement error in each sentence below.',
     'inputs': ['1. I work in the stockroom yesterday, and I tidied the shop floor tomorrow.',
                "2. The supervisor check the temperature logs every morning at eight o'clock.",
                '3. They was very pleased with the prompt delivery of their parcel.',
                '4. We has completed the stock audit and submit the final figures.']},
 4: {'title': 'Apostrophes for Possession & Omission',
     'rule': "Use an apostrophe to show missing letters in contractions (don't, it's = it is) and to show ownership (the customer's coat "
             "for one owner; the boys' tournament for plural owners).",
     'instruction': 'Rewrite each sentence below, adding or fixing the apostrophes.',
     'inputs': ['1. The customers coat was left in the reception area.',
                '2. Its important to lock the main entrance door before leaving.',
                '3. The boys football tournament (for multiple boys) will take place on Saturday afternoon.',
                "4. The company updated it's opening hours on the website."]},
 5: {'title': 'Using Joining Words (Connectives) & Complex Sentences',
     'rule': 'Link simple sentences into fluent compound and complex sentences using joining words such as because, although, or, however, '
             'first, and next.',
     'instruction': 'Combine or complete each pair of sentences using the joining word shown in brackets.',
     'inputs': ['1. I enjoy working in retail. I like helping customers solve problems. (Join using: because)',
                '2. The computer was expensive. It came with a two-year warranty. (Join using: although)',
                '3. You can travel by train. You can catch the express bus from the high street. (Join using: or)',
                '4. First, unpack the delivery boxes. _____, verify the quantities against the invoice. (Add a time connective)']},
 6: {'title': 'Spelling Rules, Plurals, Prefixes & Homophones',
     'rule': 'Spell common everyday and workplace words accurately, apply standard plural endings (-s, -es, -ies, -ves), and distinguish '
             "common homophones (their/there/they're, to/too/two).",
     'instruction': 'Complete the four spelling, plural, prefix, and homophone challenges below.',
     'inputs': ['1. Correct these 4 frequent exam spellings: neccessary, buisness, dissappointed, enviroment.',
                '2. Write the correct plurals of these 3 nouns: company -> companys, knife -> knifes, box -> boxs.',
                '3. Add the correct negative prefix (un-, dis-, in-, mis-) to: ___comfortable, ___agree, ___correct, ___understand.',
                '4. Choose the right homophones: "We went to (there / their / they\'re) house to collect (to / too / two) parcels, but '
                'nobody was (there / their)."']},
 7: {'title': 'Formal vs Informal Language & Register',
     'rule': 'Match your language to your reader: use polite, standard English without slang or contractions when writing to a manager, '
             'council, or company.',
     'instruction': 'Rewrite each informal, chatty sentence in polite, formal English suitable for a workplace letter or email.',
     'inputs': ['1. Informal: "I\'m writing coz I wanna know when the job starts."',
                '2. Informal: "The food was gross and we waited ages."',
                '3. Informal: "Tell me how much the tickets cost ASAP."',
                '4. Informal: "Cheers mate, see ya later."']},
 8: {'title': 'Proofreading & Checking Your Work',
     'rule': 'Always save 5 minutes at the end of each exam task to check capital letters, full stops, joining words, and tricky '
             'spellings.',
     'instruction': 'Read the workplace passage below, spot the 5 errors in spelling and joining words, and rewrite it accurately.',
     'inputs': ['On Tuesday morning, Mrs Patel visited the health centre to collect her prescription. Unfortunatly, the pharmacist was in '
                'a meeting, because she had to wait twenty minites. The receptionist was very polite but offered her a glass of water. Mrs '
                'Patel thanked the team of their assistance.']}}

MOCK_ENGLISH_L2_PAPERS = [{'paper_num': 1,
  'theme': 'Community Facilities & Sustainable Infrastructure',
  'task1': {'title': 'Task 1: Formal Proposal Letter &bull; Community Healthcare Grant',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250&ndash;350 words',
            'scenario': 'You are an administrative coordinator at a community health clinic in an urban borough. The Regional Health Board '
                        'has announced a &pound;5,000 community investment grant to fund grassroots facility improvements. Write a formal '
                        'proposal letter to the Board Director, Dr Angela Simmons, proposing how your clinic would utilise this funding.',
            'bullets': ['Explain specific accessibility and physical access barriers currently experienced by patients at your clinic.',
                        'Detail two distinct initiatives the &pound;5,000 grant would finance and how each will be implemented.',
                        'Outline how the clinical team will evaluate the success of the improvements over the next twelve months.']},
  'task2': {'title': 'Task 2: Informative &amp; Persuasive Article &bull; Electric Urban Travel',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200&ndash;250 words',
            'scenario': "A regional lifestyle and motoring magazine is publishing a special issue titled 'Urban Travel in 2030'. Many "
                        'motorists are anxious about moving away from petrol and diesel cars. Write an engaging, balanced article '
                        'evaluating whether electric vehicles and public charging networks are ready for everyday family use.',
            'bullets': ['Evaluate the practical and financial advantages of switching to electric vehicles.',
                        'Address genuine public concerns regarding charging infrastructure, range, and battery lifespan.',
                        'Provide a clear, balanced conclusion advising motorists on whether now is the right time to transition.']}},
 {'paper_num': 2,
  'theme': 'Logistics Safety & Vocational Apprenticeships',
  'task1': {'title': 'Task 1: Workplace Incident &amp; Safety Investigation Report',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250&ndash;350 words',
            'scenario': 'You are the Senior Logistics Team Leader at Apex Express Distribution Hub in Leeds. On Tuesday morning at 10:15 '
                        'am, a serious near-miss and forklift collision occurred in Loading Bay C: a forklift truck dislodged four pallets '
                        'of consumer electronics, causing them to topple across a pedestrian walkway. Operative David Clarke suffered a '
                        'sprained wrist. Write an official investigation report to Regional Operations Director Mr Robert Keane.',
            'bullets': ['Provide an objective factual account of the collision, including date, time, location, and equipment involved.',
                        'Analyse the human, training, and physical site factors that contributed to the incident.',
                        'Recommend three mandatory preventative safety measures with assigned deadlines to prevent a recurrence.']},
  'task2': {'title': 'Task 2: Persuasive Article for Regional Business Journal',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200&ndash;250 words',
            'scenario': 'The Yorkshire Business Review has invited opinion pieces on solving the national technical skills crisis. While '
                        'some business executives complain that training apprentices is too expensive and time-consuming, others credit '
                        'apprenticeships with business growth. Write a persuasive article arguing why investing in modern apprenticeships '
                        'is vital for regional industry.',
            'bullets': ['Analyse the causes and corporate costs of persistent skill shortages in modern industry.',
                        'Present compelling arguments demonstrating how apprenticeships reduce employee turnover and enhance productivity.',
                        'Conclude with a persuasive call to action urging corporate leaders to commit to vocational training.']}},
 {'paper_num': 3,
  'theme': 'Residential Facilities & Workplace Wellbeing',
  'task1': {'title': 'Task 1: Formal Letter of Grievance &amp; Demanded Rectification',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250&ndash;350 words',
            'scenario': 'You are Chairperson of the Highfield Residents Association in Birmingham. Over the past month, tenants in '
                        'Highfield Towers (a 12-storey block with elderly and disabled residents) have experienced persistent failures by '
                        'Sovereign Facilities Management: the primary elevator has been broken for 18 days, the main security gates are '
                        'unlocked, and communal refuse is overflowing. Write a formal grievance letter to Managing Director Mr Julian '
                        'Vance.',
            'bullets': ['Detail the specific service failures and explain the direct impact on vulnerable residents.',
                        'Criticise the inadequate response and lack of communication from the facilities management helpdesk.',
                        'State three explicit remedial actions demanded and establish a strict 48-hour deadline before legal escalation.']},
  'task2': {'title': 'Task 2: Workplace Health &amp; Wellbeing Guidance Leaflet',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200&ndash;250 words',
            'scenario': 'You are a Health and Safety Representative at a 24-hour Regional Medical Diagnostics and Logistics Centre. '
                        'Following an internal survey revealing high levels of physical exhaustion and insomnia among rotational shift '
                        'workers, management has asked you to produce an authoritative guidance leaflet to be distributed in staff rest '
                        "areas titled: 'Protecting Your Health & Energy: The Shift Worker's Guide'.",
            'bullets': ['Explain practical strategies for optimising daytime sleep and creating an effective sleep environment.',
                        'Offer actionable advice on meal timing, hydration, and avoiding energy-crashing foods on shift.',
                        'Provide clear contact information for internal support services and confidential counseling.']}},
 {'paper_num': 4,
  'theme': 'Corporate Decarbonisation & Adult Careers',
  'task1': {'title': 'Task 1: Strategic Workplace Email to Executive Board',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250&ndash;350 words',
            'scenario': 'You are the Sustainability Lead at Meridian Retail Logistics. Operating 45 diesel delivery vans and generating '
                        'over 8 tons of plastic waste monthly, the company faces growing criticism from corporate clients. The CEO, Ms '
                        "Elena Rostova, has invited staff proposals for the company's 'Net Zero 2030' roadmap. Draft a formal proposal "
                        'email to the Executive Board.',
            'bullets': ['Outline the commercial and environmental risks of maintaining current high-carbon operations.',
                        'Propose two high-impact initiatives (e.g. electric fleet transition and biodegradable packaging) with estimated '
                        'timelines.',
                        'Explain how achieving Net Zero credentials will enhance corporate reputation and attract commercial tenders.']},
  'task2': {'title': 'Task 2: Balanced Review • Regional Skills & Apprenticeships Fair',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200–250 words',
            'scenario': 'You recently attended the West Midlands Adult Skills & Apprenticeships Fair at the NEC. Write a balanced review '
                        'for a regional careers website, evaluating the employer exhibition, the one-to-one advice sessions, and whether '
                        'the event is worth attending for adult career changers.',
            'bullets': ['Evaluate the range of employer stands and the quality of the one-to-one advice sessions.',
                        'Describe what was most useful and what could be improved (for example queuing and signposting).',
                        'Give an overall star rating and a clear recommendation on who should attend.']}}]

MOCK_ENGLISH_L1_PAPERS = [{'paper_num': 1,
  'task1': {'bullets': ['Explain why you are applying for the weekend role and why you enjoy garden centre work.',
                        'Describe your relevant experience, teamwork skills, and how you help customers.',
                        'State the days and hours you are available to work and when you can attend an interview.'],
            'marks': 21,
            'scenario': 'You see an advertisement for a Part-Time Weekend Customer & Stock Assistant at Greendale Garden Centre. Write a '
                        'formal job application letter to the Store Manager, Mr Robert Green (Greendale Garden Centre, High Street, '
                        'Greendale, GD2 4PT).',
            'time': '35 Minutes',
            'title': 'Task 1: Formal Job Application Letter • Garden Centre Assistant',
            'words': '150–250 words'},
  'task2': {'bullets': ['Explain why independent local shops and cafés are important to your town.',
                        'Describe at least two things you enjoy about shopping on the local high street.',
                        'Suggest two practical ways residents and the council can support local businesses.'],
            'marks': 15,
            'scenario': 'Your local town website is running a campaign called "Love Our High Street" to encourage residents to use '
                        'independent local shops and cafés. Write an engaging article for the website explaining why people should support '
                        'local businesses.',
            'time': '25 Minutes',
            'title': 'Task 2: Website Article • Supporting Our Local High Street Shops',
            'words': '100–180 words'}},
 {'paper_num': 2,
  'task1': {'bullets': ['Describe the challenges new staff are experiencing with the till systems.',
                        'Explain how a 30-minute training session would help staff confidence and reduce customer queues.',
                        'Suggest a convenient day and time when this training could take place without disrupting trade.'],
            'marks': 21,
            'scenario': 'You work as a customer service assistant in a busy store. Several new staff members have joined recently and are '
                        'finding the till and customer return system difficult. Write an email to your Store Manager, Mrs Susan Clark, '
                        'proposing a short training refresher session.',
            'time': '35 Minutes',
            'title': 'Task 1: Email to Manager Proposing Staff Training',
            'words': '150–250 words'},
  'task2': {'bullets': ['State the date, time, and location of the community centre open day.',
                        'Highlight three exciting activities or free taster sessions happening on the day.',
                        'Include details about free refreshments and parking.'],
            'marks': 15,
            'scenario': 'Your local community centre is holding an open day next Saturday to promote its new clubs, sports activities, and '
                        'computer classes. Write the text for an eye-catching flyer to invite local residents.',
            'time': '25 Minutes',
            'title': 'Task 2: Information Flyer for Community Centre Open Day',
            'words': '100–180 words'}},
 {'paper_num': 3,
  'task1': {'bullets': ['Give the receipt number, date of purchase, and price paid.',
                        'Explain clearly what the fault is and why it is dangerous.',
                        'State whether you require a full refund or an immediate replacement product.'],
            'marks': 21,
            'scenario': 'You bought an electric kettle from Home Appliances Ltd two weeks ago for £28.00. Yesterday, the kettle stopped '
                        'boiling and the power switch started sparking. Write a letter of complaint to the Customer Service Manager.',
            'time': '35 Minutes',
            'title': 'Task 1: Letter of Complaint • Faulty Electrical Appliance',
            'words': '150–250 words'},
  'task2': {'bullets': ['State the starting date for the new parking permit scheme.',
                        'Explain where and how staff can collect their new parking permits.',
                        'Warn staff about the consequences of parking without a valid permit.'],
            'marks': 15,
            'scenario': 'You work in building security. From next Monday, all employees parking in the staff car park must display a new '
                        'electronic permit disc on their windscreen. Write a clear notice for the staff noticeboard.',
            'time': '25 Minutes',
            'title': 'Task 2: Staff Notice • Updated Car Park Permit Regulations',
            'words': '100–180 words'}},
 {'paper_num': 4,
  'task1': {'bullets': ['Explain politely why you have fallen behind with your coursework.',
                        'Describe the work you have already completed so far.',
                        'Ask for an extension until next Friday and offer to bring medical evidence.'],
            'marks': 21,
            'scenario': 'You are studying an adult vocational course at college. Your major assignment is due this Friday, but you have '
                        'had flu all week and had to care for your sick child. Write an email to your course tutor, Mr James Scott, '
                        'requesting a one-week extension.',
            'time': '35 Minutes',
            'title': 'Task 1: Email to College Tutor Requesting Coursework Extension',
            'words': '150–250 words'},
  'task2': {'bullets': ['Describe the location and features of the park.',
                        'Mention what you liked about the playground and walking paths.',
                        'Suggest one or two improvements the local council could make.'],
            'marks': 15,
            'scenario': 'Write a review of a local public park for a community website. Give your opinion on the cleanliness, playground '
                        'equipment, and outdoor walking paths.',
            'time': '25 Minutes',
            'title': 'Task 2: Review of Local Park & Play Facilities',
            'words': '100–180 words'}}]

WORKBOOK_MOCK_L2_PAPERS = [{'paper_num': 1,
  'theme': 'Commercial Tenancy & Workplace Ergonomics',
  'task1': {'title': 'Task 1: Formal Complaint Letter • Commercial Roof Leak & Stock Damage',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250–350 words',
            'scenario': 'You are the Operations Manager of Heritage Books & Stationery Ltd, renting Unit 6 at Riverside Retail Park '
                        '(managed by Crestwood Commercial Estates Ltd, 80 Queen Street, Bristol, BS1 4QP). Following heavy rainfall on '
                        'Sunday night, a long-standing fault in the roof valley guttering caused water to pour through the stockroom '
                        'ceiling, destroying £3,400 of specialist art books and forcing you to close the shop for two days. Write a formal '
                        'complaint letter to the Estates Director, Mr Philip Sterling.',
            'bullets': ['Detail the roof leak incident, the resulting stock damage, and the two previous maintenance requests (Refs: '
                        'CR-402 and CR-459) that were ignored.',
                        'Explain the financial and operational impact of closing the retail branch during a busy trading week.',
                        'Demand emergency roof repairs within 48 hours, reimbursement for damaged inventory, and a rent abatement for the '
                        'two days of forced closure.'],
            'model': '<b>Unit 6, Riverside Retail Park, Bristol, BS3 2NA</b><br>19 November 2026<br><br><b>Mr Philip Sterling, Estates '
                     'Director</b><br>Crestwood Commercial Estates Ltd, 80 Queen Street, Bristol, BS1 4QP<br><br>Dear Mr '
                     'Sterling,<br><br><b>RE: Formal Complaint – Unrepaired Roof Guttering &amp; Severe Stockroom Water Ingress (Unit '
                     '6)</b><br><br>I am writing to register a formal complaint regarding a serious structural water leak at Unit 6 on '
                     "Sunday 15 November, which resulted directly from your maintenance contractor's failure to address two previously "
                     'logged repair requests (References CR-402 and CR-459).<br><br>Upon opening the premises on Monday morning, staff '
                     'discovered that blocked valley guttering above our rear stockroom had overflowed through the suspended ceiling '
                     'tiles. Consequently, £3,400 of specialist art publications were saturated beyond salvage, and water pooling near the '
                     'distribution board forced us to isolate the mains electricity and close the store for forty-eight '
                     'hours.<br><br>Under Clause 9 of our commercial lease, Crestwood Commercial Estates is contractually obliged to '
                     'maintain the exterior roof structure in wind- and water-tight condition. We therefore require emergency roofing '
                     'contractors on site within 48 hours, full written confirmation of liability for our £3,400 inventory claim, and a '
                     'two-day rent credit on our December quarter invoice.<br><br>Yours sincerely,<br><b>Hannah Jenkins</b> (Operations '
                     'Manager, Heritage Books Ltd)'},
  'task2': {'title': 'Task 2: Workplace Guidance Leaflet • Display Screen Ergonomics & Eye Health',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200–250 words',
            'scenario': 'You are the Occupational Health Coordinator at a large regional administration hub. Recent staff health '
                        'questionnaires showed a 35% rise in neck strain, lower-back ache, and digital eye fatigue among desk-based '
                        'employees. Write an authoritative guidance leaflet titled "Healthy Posture & Screen Habits at Work" for all '
                        'office and remote staff.',
            'bullets': ['Explain how to adjust desk chairs, keyboards, and monitor heights to achieve healthy ergonomic posture.',
                        'Outline practical habits to prevent digital eye strain and physical stiffness during long computer shifts.',
                        'Explain how employees can request a free workstation assessment or anti-glare screen filter through Occupational '
                        'Health.'],
            'model': '<b>HEALTHY POSTURE &amp; SCREEN HABITS AT WORK</b><br><i>Essential Ergonomic Guidance for Office &amp; Remote '
                     'Personnel</i><br><br>Spending six to eight hours daily at a workstation without proper adjustments can trigger '
                     'chronic lumbar pain, repetitive strain injuries, and persistent headaches.<br><br><b>1. Optimising Your Workstation '
                     'Setup</b><br>&bull; <b>Monitor Height:</b> Position the top of your screen level with your eyes, approximately an '
                     "arm's length away, to prevent neck flexion.<br>&bull; <b>Chair &amp; Lumbar Support:</b> Adjust your seat height so "
                     'your thighs remain horizontal and your feet rest flat on the floor or a footrest.<br><br><b>2. Protecting Your Eyes '
                     '&amp; Circulation</b><br>&bull; <b>The 20-20-20 Rule:</b> Every 20 minutes, look at an object 20 feet away for 20 '
                     'seconds to relax ocular muscles.<br>&bull; <b>Micro-Breaks:</b> Stand up and stretch your shoulders for five minutes '
                     'every hour.<br><br><b>Book a Free DSE Assessment:</b> Email <i>occupationalhealth@adminhub.co.uk</i> or dial <b>ext. '
                     '3105</b> to request a personalised workstation check or anti-glare filter.'}},
 {'paper_num': 2,
  'theme': 'Staff Retention & Enterprise Software Evaluation',
  'task1': {'title': 'Task 1: Internal Management Report • Fulfilment Centre Staff Turnover & Overtime',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250–350 words',
            'scenario': 'You are the HR & Operations Analyst at Velocity Parcel Fulfilment in Coventry. Over the past six months, '
                        'warehouse picker turnover has reached 34%, and agency overtime spending has exceeded budget by £42,000. Write a '
                        'formal management report for the Operations Board investigating the causes of staff attrition and recommending '
                        'practical retention solutions.',
            'bullets': ['Present the key findings from exit interviews and shift data (unpredictable last-minute overtime, cold breakroom '
                        'facilities, and lack of progression).',
                        'Evaluate the operational and financial impact of high staff turnover on picking accuracy and agency recruitment '
                        'costs.',
                        'Recommend three structured retention measures with clear timelines and named departmental leads.'],
            'model': '<b>INTERNAL MANAGEMENT REPORT: FULFILMENT CENTRE ATTRITION &amp; OVERTIME AUDIT</b><br><b>To:</b> Executive '
                     'Operations Board &emsp; <b>From:</b> HR &amp; Operations Analyst &emsp; <b>Date:</b> 16 November 2026<br><br><b>1. '
                     'Executive Summary &amp; Exit Interview Findings:</b><br>During Q2 and Q3, operative turnover across Coventry '
                     'Fulfilment Hub rose to 34%, driving a £42,000 overspend on emergency agency labour. Exit interviews conducted with '
                     '28 departing employees identified three primary drivers: compulsory same-day overtime announcements, inadequate '
                     'heating and catering in Breakroom B, and the absence of a structured progression pathway to Senior '
                     'Picker.<br><br><b>2. Operational &amp; Financial Impact:</b><br>Reliance on uninducted agency personnel has '
                     'increased order-picking error rates by 4.8% and doubled supervisor onboarding hours.<br><br><b>3. Strategic '
                     "Recommendations:</b><br>&bull; <b>Rota Notice Guarantee:</b> Mandate 72 hours' minimum notice for voluntary overtime "
                     'shifts by 1 December (Lead: Shift Planning).<br>&bull; <b>Welfare Upgrade:</b> Refurbish Breakroom B heating and '
                     'subsidised hot vending by 15 December (Lead: Facilities).<br>&bull; <b>Tiered Pay Progression:</b> Launch a '
                     'six-month Senior Operative competency framework in January (Lead: HR).'},
  'task2': {'title': 'Task 2: Critical Product Review • "ScheduleFlow Pro" Rota & Payroll App',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200–250 words',
            'scenario': 'Your department recently completed a one-month pilot of "ScheduleFlow Pro", a smartphone and desktop software '
                        'platform for managing staff shift rotas, annual leave requests, and timesheet approvals. Write an objective '
                        "review for the company's Digital Operations Bulletin evaluating whether the software should be rolled out across "
                        'all branches.',
            'bullets': ["Evaluate the software's positive features, including instant shift-swap notifications and automated payroll "
                        'export.',
                        'Critique the technical drawbacks experienced during the pilot, such as battery drain on older phones and '
                        'confusing overtime codes.',
                        'Give a balanced final recommendation and star rating out of five.'],
            'model': "<b>Software Evaluation: 'ScheduleFlow Pro' Workforce Rota Platform</b><br><i>Reviewed by the Branch Operations Pilot "
                     'Team &bull; Rating: 4 / 5 Stars</i><br><br>Following a four-week live trial across 85 retail and warehouse '
                     'employees, ScheduleFlow Pro has proven to be a highly capable scheduling solution that streamlines daily rota '
                     "administration.<br><br><b>Key Operational Strengths:</b><br>The smartphone app's one-click shift-swap approval and "
                     'automated annual leave calendar reduced managerial scheduling time by four hours per week. Furthermore, direct CSV '
                     'integration with our payroll software eliminated manual timesheet keying errors completely.<br><br><b>Technical '
                     'Limitations:</b><br>Nevertheless, two drawbacks require attention prior to company-wide deployment. Background GPS '
                     'clock-in tracking caused noticeable battery drain on older Android handsets, and the dropdown menu for bank-holiday '
                     'overtime rates remains unnecessarily complex.<br><br><b>Final Verdict:</b><br>Provided the vendor disables '
                     'continuous background GPS polling in version 2.4, we strongly recommend rolling out ScheduleFlow Pro across all '
                     'regional branches.'}},
 {'paper_num': 3,
  'theme': 'Apprentice Mentorship & Circular Economy',
  'task1': {'title': 'Task 1: Formal Proposal Email • Launching a Staff Apprentice Mentorship Programme',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250–350 words',
            'scenario': 'You are the Lead Training Coordinator at Precision Engineering Solutions. Each September, the company recruits '
                        'twelve Level 2 and Level 3 engineering and administration apprentices, but several struggle during their first '
                        'term with workplace confidence and portfolio deadlines. Write a formal proposal email to the Human Resources '
                        'Director, Mrs Claire Barker, proposing a structured Peer Mentorship Scheme.',
            'bullets': ['Explain the transition challenges faced by new apprentices and how early support improves qualification '
                        'completion rates.',
                        'Outline how the mentorship scheme will operate (matching each apprentice with an experienced technician, '
                        'fortnightly 30-minute check-ins, and mentor training).',
                        'Detail the low financial cost and long-term productivity benefits for the engineering and admin teams.'],
            'model': '<b>TO:</b> Claire Barker (Human Resources Director)<br><b>FROM:</b> Lead Training Coordinator<br><b>DATE:</b> 20 '
                     'November 2026<br><b>SUBJECT:</b> Strategic Proposal: Structured Peer Mentorship Programme for Incoming '
                     'Apprentices<br><br>Dear Claire,<br><br>I am submitting a proposal to establish a formal Peer Mentorship Programme '
                     'for our incoming cohort of twelve engineering and business administration apprentices starting in '
                     'January.<br><br><b>1. Rationale &amp; Retention Need:</b><br>First-term review data indicates that new apprentices '
                     'frequently struggle to balance workshop safety protocols with off-the-job portfolio evidence, leading to preventable '
                     'anxiety and two early withdrawals last year.<br><br><b>2. Proposed Programme Structure:</b><br>Each apprentice will '
                     'be paired with a qualified technician or senior administrator who has completed a half-day mentor coaching workshop. '
                     'Pairs will hold timetabled 30-minute fortnightly review sessions every second Wednesday morning to review technical '
                     'competencies and college deadlines.<br><br><b>3. Cost-Benefit Summary:</b><br>The programme requires zero external '
                     'consultancy spend and only one hour of protected mentor time per month, while accelerating apprentice productivity '
                     'and strengthening leadership skills among existing staff.<br><br>Kind regards,<br><b>Samira Khan</b> (Lead Training '
                     'Coordinator)'},
  'task2': {'title': 'Task 2: Persuasive Magazine Article • "Why Repair and Reuse Must Replace Fast Throwaway Culture"',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200–250 words',
            'scenario': 'A regional lifestyle magazine is running a feature on sustainable living and household budgets. Write a '
                        'persuasive article arguing why consumers and local councils should support community repair cafés, clothing '
                        'alterations, and refurbished electronics instead of constantly buying cheap disposable goods.',
            'bullets': ['Examine the environmental and household financial cost of our "throwaway culture" in clothing and small '
                        'appliances.',
                        'Highlight how community repair cafés and buying refurbished technology save money and build practical skills.',
                        'Conclude with a persuasive call to action encouraging readers to repair or reuse one item this month.'],
            'model': '<b>Why Repair and Reuse Must Replace Our Throwaway Culture</b><br><i>By Jordan Evans &bull; Sustainable Living '
                     'Columnist</i><br><br>How many times have you discarded a toaster because of a loose fuse, or replaced a winter coat '
                     'simply because a zip snagged? For decades, aggressive retail marketing has convinced us that buying cheap '
                     'replacements is easier than repairing what we already own.<br><br><b>Counting the True Cost</b><br>This disposable '
                     'mindset is devastating both our household budgets and our environment. British households discard over a million '
                     'tonnes of textiles and electrical items annually, sending valuable copper, lithium, and cotton straight to landfill '
                     'while families spend hundreds of pounds on short-lived replacements.<br><br><b>The Community Repair '
                     'Revolution</b><br>Fortunately, a smarter alternative is thriving on our high streets. Volunteer-run Repair Cafés and '
                     'certified refurbished electronics stores allow residents to fix appliances for pennies and purchase guaranteed '
                     "laptops at 40% below retail price. Before clicking 'buy new' this month, visit your local repair hub—your wallet and "
                     'our planet will thank you.'}},
 {'paper_num': 4,
  'theme': 'Town Centre Regeneration & Workplace Safety Governance',
  'task1': {'title': 'Task 1: Persuasive Article • Town Centre “Shop Local” Loyalty Card',
            'marks': 21,
            'time': '35 Minutes',
            'words': '250–350 words',
            'scenario': 'You are the Chair of the Westbridge Independent Traders Forum. Footfall on Westbridge High Street has fallen by '
                        '18% over two years due to out-of-town retail parks and online shopping. Write a persuasive article for the '
                        'Traders’ Forum newsletter, urging the 80 local shopkeepers, café owners, and service businesses to join a unified '
                        '“Westbridge Rewards Loyalty Card” scheme.',
            'bullets': ['Acknowledge the tough trading climate facing independent high-street businesses and why acting alone is no longer '
                        'enough.',
                        'Explain how the shared “Westbridge Rewards Card” works and that it costs just £15 a month per business.',
                        'End with a call to action urging businesses to sign up before the festive shopping launch.'],
            'model': '<b>Westbridge Rewards: Why Independent Traders Must Unite</b><br><i>By the Chair, Westbridge Independent Traders '
                     'Forum</i><br><br>Every independent trader in Westbridge knows how tough the past two years have been. Out-of-town '
                     'retail parks offer free parking, global online giants promise next-day delivery, and as a result our high-street '
                     'footfall has fallen by 18%. Trading alone behind our own counters is no longer enough to survive.<br><br><b>Stronger '
                     'Together</b><br>The new Westbridge Rewards Loyalty Card changes that. For a modest £15 a month, every participating '
                     'bakery, florist, barber, bookshop, and café becomes part of a single town-wide loyalty network. When a resident buys '
                     'a morning coffee on Market Street, they earn points they can redeem at the hardware store or greengrocer next door — '
                     'keeping money circulating locally rather than leaking to national chains.<br><br><b>The Proof</b><br>Pilot schemes '
                     'in neighbouring market towns boosted repeat local spending by 22% within six months. If just half of our 80 traders '
                     'join, Westbridge could launch its own card before the festive season and start winning customers back.<br><br>Sign '
                     'up at the registration desk tonight and help us launch across fifty shops before December. Together, we can bring '
                     'Westbridge High Street back to life.'},
  'task2': {'title': 'Task 2: Formal Report • Contractor Sign-In & Hot-Work Permit Compliance',
            'marks': 15,
            'time': '25 Minutes',
            'words': '200–250 words',
            'scenario': 'You are the Facilities & Compliance Manager at Horizon Manufacturing Park. Last week, an external welding '
                        'contractor carried out grinding work in Workshop 3 without signing in at reception or completing a hot-work '
                        'permit. Write a formal report to the Site Director recommending stricter contractor sign-in and hot-work permit '
                        'controls.',
            'bullets': ['Record the incident factually, including what happened, when, and where.',
                        'Analyse the fire and safety risks posed by the breach.',
                        'Recommend mandatory controls with clear deadlines to prevent a recurrence.'],
            'model': '<b>REPORT ON CONTRACTOR SIGN-IN & HOT-WORK PERMIT COMPLIANCE</b><br><b>To:</b> Site Director &nbsp;|&nbsp; '
                     '<b>From:</b> Facilities & Compliance Manager &nbsp;|&nbsp; <b>Date:</b> [date]<br><br><b>1. Incident</b><br>On '
                     '[date], an external welding contractor carried out grinding work in Workshop 3 without signing in at reception and '
                     'without completing the required hot-work permit. The breach was discovered during a routine compliance '
                     'walk-through.<br><br><b>2. Risks</b><br>Unsupervised hot work near combustible stores presents a serious fire risk. '
                     'If an evacuation had been required, the site would not have known the contractor was on the premises, compromising '
                     'our emergency roll-call and insurance obligations.<br><br><b>3. Recommendations</b><br><ul><li>Require photo-ID '
                     'sign-in and a completed hot-work permit before any contractor begins work (immediate).</li><li>Issue all contractors '
                     'with a one-page site induction covering sign-in and permit rules (within two weeks).</li><li>Carry out unannounced '
                     'spot-checks on contractor compliance each month (ongoing).</li></ul><p>I recommend these controls be implemented '
                     'before the next scheduled maintenance window.</p>'}}]

WORKBOOK_MOCK_L1_PAPERS = [{'paper_num': 1,
  'task1': {'title': 'Task 1: Formal Letter to Landlord • Leaking Kitchen Sink & Damp Cupboard',
            'marks': 21,
            'time': '35 Minutes',
            'words': '150–250 words',
            'scenario': 'You rent Flat 6, Meadow Court, Derby, DE1 3RT from City Homes Letting Agency (22 Market Place, Derby, DE1 1QT). '
                        'For the past ten days, the cold water pipe under your kitchen sink has been leaking steadily. The wooden cupboard '
                        'floor is now damp and swollen, and you have to empty a bucket twice a day. Write a formal letter to the Property '
                        'Manager, Mrs Helen Brooks, requesting an urgent plumber visit.',
            'bullets': ['Describe the leaking pipe under the kitchen sink, how long it has been leaking, and the damage to the cupboard.',
                        'Explain the practical inconvenience caused to your household and the risk of water leaking through to the flat '
                        'below.',
                        'Tell Mrs Brooks which days and times you are at home this week for a plumber to visit.'],
            'model': '<b>Flat 6, Meadow Court, Derby, DE1 3RT</b><br>14 November 2026<br><br><b>Mrs Helen Brooks, Property '
                     'Manager</b><br>City Homes Letting Agency, 22 Market Place, Derby, DE1 1QT<br><br>Dear Mrs Brooks,<br><br><b>Re: '
                     'Urgent Plumbing Repair – Leaking Kitchen Sink Pipe at Flat 6</b><br><br>I am writing to report a worsening water '
                     'leak on the cold water pipe underneath my kitchen sink, which started ten days ago on 4 November.<br><br>Although I '
                     'have placed a plastic bucket under the joint and empty it twice every day, water has soaked into the base of the '
                     'wooden kitchen unit. The cupboard floor is now damp, swollen, and smelling of mould. I am very worried that if the '
                     'pipe bursts completely, water will leak through the floorboards into Flat 4 downstairs.<br><br>Please could you '
                     'arrange for a qualified plumber to repair the pipe as soon as possible? I work mornings, so I am at home every '
                     'weekday after 1:30 pm and all day on Saturday.<br><br>Yours sincerely,<br><b>Jamie Foster</b>'},
  'task2': {'title': 'Task 2: Student Advice Leaflet • "Eating Well on a Tight Budget"',
            'marks': 15,
            'time': '25 Minutes',
            'words': '100–180 words',
            'scenario': 'Your college Student Welfare Team is producing a welcome pack for adult learners and apprentices. Many students '
                        'spend too much money on takeaway snacks and vending machines during college days. Write the text for a helpful '
                        'advice leaflet titled "Eating Well on a Tight Budget".',
            'bullets': ['Give three simple tips for cutting weekly food shopping costs (such as writing a meal list and buying supermarket '
                        'own-brand staples).',
                        'Suggest easy, healthy lunches students can prepare at home and bring to college.',
                        'Remind students where they can use free microwaves and hot water taps on campus.'],
            'model': '<b>EATING WELL ON A TIGHT STUDENT BUDGET</b><br><i>Smart, Healthy Food Tips for College Learners &amp; '
                     'Apprentices</i><br><br>Buying daily takeaway lunches and vending machine snacks can easily cost over £25 a week! '
                     'Follow these simple steps to eat nutritious meals and save money:<br><br><b>1. Smart Supermarket '
                     'Shopping</b><br>&bull; Always write a weekly meal plan and shopping list before entering the supermarket.<br>&bull; '
                     'Choose supermarket own-brand pasta, rice, oats, and tinned beans, and buy frozen vegetables so nothing goes to '
                     'waste.<br><br><b>2. Easy Packed Lunches for College</b><br>&bull; Cook an extra portion of chilli, pasta, or '
                     'vegetable curry in the evening and pack it in a reusable tub.<br>&bull; Bring a refillable water bottle and a piece '
                     'of fruit instead of fizzy drinks.<br><br><b>Free Campus Kitchenette:</b> Students can use the free microwaves, '
                     'kettles, and chilled water fountains in the Ground Floor Student Lounge every day from 8:00 am to 7:00 pm!'}},
 {'paper_num': 2,
  'task1': {'title': 'Task 1: Email to Manager • Suggesting First Aid & Safety Refresher Training',
            'marks': 21,
            'time': '35 Minutes',
            'words': '150–250 words',
            'scenario': 'You work at Hillside Sports & Leisure Centre. Last Saturday, a badminton player twisted their ankle in the sports '
                        'hall, and the two weekend staff on duty were unsure where the ice packs and accident report book were kept '
                        'because our last first-aid briefing was two years ago. Write a polite email to the Centre Manager, Mr David Ross, '
                        'suggesting a short first-aid and emergency refresher session for all staff.',
            'bullets': ['Describe briefly what happened in the sports hall last Saturday and why staff felt unprepared.',
                        'Explain how a 1-hour refresher session on first-aid boxes and accident forms would improve safety for customers '
                        'and staff.',
                        'Suggest holding the training on a quiet Thursday morning and offer to check the contents of the reception '
                        'first-aid kit.'],
            'model': '<b>To:</b> david.ross@hillsidesports.co.uk<br><b>Subject:</b> Suggestion for Staff First Aid &amp; Accident '
                     'Procedure Refresher<br><br>Dear Mr Ross,<br><br>I am writing to suggest a short first-aid and emergency procedure '
                     'refresher session for our leisure centre staff.<br><br>Last Saturday afternoon, a customer twisted her ankle while '
                     'playing badminton in Court 2. Although we helped her sit down safely, the weekend assistants on duty were unsure '
                     'where the spare cold compresses and the official Accident Report Book were stored because several new staff have '
                     'joined since our last briefing two years ago.<br><br>Running a practical one-hour refresher session would ensure '
                     'every team member knows how to log minor injuries accurately and locate emergency supplies immediately. Thursday '
                     'morning between 9:00 am and 10:00 am is our quietest period in the centre, so holding the session then would not '
                     'disrupt classes.<br><br>In the meantime, I am happy to check and restock the reception first-aid kit this '
                     'afternoon.<br><br>Kind regards,<br><b>Taylor Morgan</b> (Leisure Attendant)'},
  'task2': {'title': 'Task 2: Workplace Notice • New Staff Locker Room & Security Code Rules',
            'marks': 15,
            'time': '25 Minutes',
            'words': '100–180 words',
            'scenario': 'You are the Office Administrator at Beacon Call Centre. Over the weekend, new keypad locks and personal lockers '
                        'were installed in the Ground Floor Staff Changing Room. Write a clear notice for the staff noticeboard explaining '
                        'the new rules starting on Monday.',
            'bullets': ['Announce that the new Ground Floor lockers are ready to use from Monday morning and give the keypad door code '
                        '(4829#).',
                        'Explain that staff must bring their own padlock for day lockers and clear out lockers at the end of each shift.',
                        'Tell staff who to speak to at Reception if they have a permanent medical or cycling locker request.'],
            'model': '<b>STAFF NOTICE: NEW GROUND FLOOR LOCKER ROOM RULES</b><br><b>Effective From:</b> Monday 23 November 2026 &bull; '
                     '<b>Location:</b> Ground Floor Changing Area<br><br>Our refurbished staff changing room and new steel day lockers are '
                     'now complete and ready for use from Monday morning.<br><br><b>Important Rules for All Staff:</b><br>&bull; <b>Keypad '
                     'Entry Code:</b> Enter code <b>4829#</b> on the digital door keypad. Please do not share this code with '
                     'visitors.<br>&bull; <b>Day Lockers &amp; Padlocks:</b> Please bring your own sturdy padlock to secure your locker '
                     'during your shift.<br>&bull; <b>Clear Lockers Daily:</b> All day lockers must be emptied at the end of your shift so '
                     'night-shift colleagues can use them.<br><br><b>Need a Permanent Locker?</b> Staff who cycle to work or need to store '
                     'medical items on site should speak to Reception (<b>ext. 102</b>) to apply for a permanent allocated locker.'}},
 {'paper_num': 3,
  'task1': {'title': 'Task 1: Formal Complaint Letter • Faulty Phone Screen Repair at "QuickFix Mobile"',
            'marks': 21,
            'time': '35 Minutes',
            'words': '150–250 words',
            'scenario': 'Last Tuesday (10 November), you paid £65.00 at QuickFix Mobile Repairs (19 Station Parade, Reading, RG1 2BA) to '
                        'have a cracked screen replaced on your smartphone (Receipt No: QF-1184). Three days later, the replacement '
                        'touchscreen stopped responding to touch on the bottom half and a bright green line appeared down the screen, even '
                        'though you have not dropped it. Write a formal letter of complaint to the Shop Manager.',
            'bullets': ['Give the date of the repair, your receipt number (QF-1184), the phone model, and the £65.00 price paid.',
                        'Describe the fault with the replacement screen and explain why you need a working phone for work and family '
                        'contact.',
                        'Ask for the screen to be replaced again free of charge under their 90-day repair guarantee, or a full £65.00 '
                        'refund.'],
            'model': '<b>29 Elmhurst Road, Reading, RG2 7HL</b><br>16 November 2026<br><br><b>The Shop Manager, QuickFix Mobile '
                     'Repairs</b><br>19 Station Parade, Reading, RG1 2BA<br><br>Dear Sir or Madam,<br><br><b>Re: Faulty Smartphone Screen '
                     'Replacement (Receipt Ref: QF-1184)</b><br><br>I am writing to complain about a faulty replacement screen fitted to '
                     'my Samsung Galaxy smartphone at your Reading branch on Tuesday 10 November 2026, for which I paid £65.00 by debit '
                     'card.<br><br>Just three days after collecting the phone, a bright vertical green line appeared down the display and '
                     'the lower half of the touchscreen stopped responding completely. The phone has been kept in a protective leather '
                     'case and has not been dropped or exposed to water. Because I rely on my phone for my work shift rota and messages '
                     "from my child's school, this fault is causing major inconvenience.<br><br>Under your advertised 90-day parts and "
                     'labour guarantee, please fit a working replacement screen free of charge this week or issue a full refund of '
                     '£65.00.<br><br>Yours faithfully,<br><b>Chris Palmer</b>'},
  'task2': {'title': 'Task 2: Community Magazine Article • "Why Everyone Should Use Our Local Library"',
            'marks': 15,
            'time': '25 Minutes',
            'words': '100–180 words',
            'scenario': 'Your town newsletter is encouraging residents to make full use of the refurbished Central Library on Highfield '
                        'Road. Many residents think libraries only lend books, and do not know about the free Wi-Fi, computer printing, '
                        "children's story clubs, and quiet study desks. Write a lively article for the community magazine.",
            'bullets': ['Explain that joining the library is completely free and offers much more than just borrowing books.',
                        'Describe at least three modern services available (such as free computers/Wi-Fi, job-search printing, and '
                        "Saturday children's clubs).",
                        'Encourage readers to pop into Central Library this week with proof of address to get their free card.'],
            'model': '<b>Why Everyone Should Rediscover Our Local Library!</b><br><i>By Chris Palmer &bull; Community '
                     'Reporter</i><br><br>When did you last step inside Central Library on Highfield Road? If you think our local library '
                     "is only for borrowing paperback novels, you are missing out on one of our town's best free resources!<br><br><b>More "
                     'Than Just Books</b><br>Following its recent refurbishment, Central Library offers fast, free Wi-Fi, twenty modern '
                     'desktop computers, and low-cost printing—perfect for updating your CV, printing travel tickets, or revising for '
                     'college exams at a quiet study desk.<br><br><b>Activities for All Ages</b><br>Every Saturday morning at 10:30 am, '
                     "families can enjoy the free Children's Story and Lego Club, while Wednesday afternoons feature a friendly Digital "
                     'Drop-In for anyone wanting help with smartphones or tablets.<br><br>Membership is 100% free! Pop into Central '
                     'Library this week with one proof of address and pick up your library card today.'}},
 {'paper_num': 4,
  'task1': {'title': 'Task 1: Email to Volunteer Coordinator • Offering to Help at the Community Food Hub',
            'marks': 21,
            'time': '35 Minutes',
            'words': '150–250 words',
            'scenario': 'You saw a poster at the community centre asking for local volunteers to help at the "Bridgewater Community Food & '
                        'Warm Hub" during the winter months. They need volunteers to pack food parcels, welcome visitors with hot drinks, '
                        'or deliver boxes to elderly residents. Write an email to the Volunteer Coordinator, Ms Priya Shah '
                        '(volunteer@bridgewaterhub.org.uk), offering your help.',
            'bullets': ['Explain why you would like to volunteer at the Community Food & Warm Hub this winter.',
                        'Describe the practical skills you can offer (such as stock sorting, friendly customer service, or a clean driving '
                        'licence).',
                        'Give the exact days and hours you are free each week and ask what ID or induction is needed.'],
            'model': '<b>To:</b> volunteer@bridgewaterhub.org.uk<br><b>Subject:</b> Volunteer Application – Bridgewater Community Food '
                     '&amp; Warm Hub<br><br>Dear Ms Shah,<br><br>I am writing in response to your poster at the community centre appealing '
                     'for winter volunteers at the Bridgewater Community Food and Warm Hub.<br><br>I have lived in Bridgewater for five '
                     'years and would love to give a few hours each week to support local families and elderly neighbours during the cold '
                     'winter months. In my weekday job as a pharmacy stock assistant, I check expiry dates, organise shelves, and chat '
                     'warmly with elderly customers. I also hold a full, clean UK driving licence and have my own car, so I can help pack '
                     'food parcels or deliver boxes to housebound residents.<br><br>I am free every Wednesday afternoon from 1:00 pm to '
                     '5:00 pm and all day on Saturdays. Please let me know what identification I should bring to the volunteer '
                     'induction.<br><br>Best wishes,<br><b>Robin Clarke</b> (Tel: 07700 900654)'},
  'task2': {'title': 'Task 2: Customer Review • "FreshSpin Launderette & Dry Cleaners"',
            'marks': 15,
            'time': '25 Minutes',
            'words': '100–180 words',
            'scenario': 'Your washing machine broke down last week, so you visited "FreshSpin Launderette & Dry Cleaners" on Station Road '
                        'to wash and dry two large bags of family laundry and a winter duvet. Write a balanced review for a local business '
                        'review website.',
            'bullets': ['Describe what impressed you (the large, fast washing machines, spotless floor, and helpful attendant).',
                        'Mention one minor downside (such as the coin change machine being out of order or limited seating).',
                        'Say whether you would recommend FreshSpin Launderette and give a star rating out of five.'],
            'model': '<b>Customer Review: FreshSpin Launderette &amp; Dry Cleaners, Station Road</b><br><i>Reviewed by Robin Clarke &bull; '
                     'Rating: 4 / 5 Stars</i><br><br>When my home washing machine broke down last week, I visited FreshSpin Launderette on '
                     'Station Road with two heavy bags of family laundry and a king-size winter duvet.<br><br><b>What Went Well</b><br>I '
                     'was really impressed by how bright, warm, and spotless the shop was. The large-capacity drum washers cleaned our '
                     'duvet in just 35 minutes, and the high-speed dryers left everything warm and folded in half the time I expected. The '
                     'attendant on duty, Mr Khan, was very friendly and showed me which programme to select.<br><br><b>Room for '
                     'Improvement</b><br>The only downside was that the wall-mounted coin change machine was out of order, and contactless '
                     'card payment is only available on two of the dryers.<br><br>Overall, I give FreshSpin 4 out of 5 stars and highly '
                     'recommend it for bulky laundry!'}}]

