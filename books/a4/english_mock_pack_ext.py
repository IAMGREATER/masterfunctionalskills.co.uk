# -*- coding: utf-8 -*-
"""
books/a4/english_mock_pack_ext.py
=============================================================================
Upgraded 3-Text / 30-Mark (60-Minute) Reading Section Extensions for
MasterFunctionalSkills_Mock_Pack_English_L2.pdf:
  - Standalone full-page Text C official/policy documents for Mocks 1–6
  - Expanded Text A & Text B for Mock 6 (matched to full-page depth)
  - Full 30-mark Reading Question sets across 3 question pages per mock:
      Part 1 (Q1–Q5): 10 marks
      Part 2 (Q6–Q9): 10 marks
      Part 3 (Q10 6m Comparison + Q11 4m 3-Text Synthesis): 10 marks
  - Complete Reading Q1–Q11 Model Answers synced with Text A, Text B & Text C
=============================================================================
"""

MOCK6_TEXT_A_EXT = {
    "source": "National Health Technology Symposium Paper",
    "headline": "Digital Healthcare &amp; Telemedicine: Restoring Access Without Sacrificing Clinical Safety",
    "paragraphs": [
        "Across England, outpatient departments and primary care networks now deliver more than <b>3.2 million non-emergency virtual consultations annually</b>, reshaping how patients manage chronic illnesses. Following an 18-month multi-trust evaluation led by Medical Director Dr Helena Vance, audited outcomes confirmed that <b>44% of routine post-operative follow-ups</b> and dermatology reviews are safely completed via encrypted video consultation, cutting average patient wait times by 11 days.",
        "Equally striking is the drop in missed appointments: clinic non-attendance rates fell from <b>11.8% to 4.2%</b> once working carers and rural residents could join five-minute medication reviews from home. Dr Vance contends that well-designed telemedicine can <i>&lsquo;restore personal dignity&rsquo;</i> to disabled and housebound patients, sparing them exhausting, expensive two-hour public transport journeys just to collect stable blood-test feedback.",
        "However, Dr Vance explicitly cautions against overreach: <i>&lsquo;Virtual care cannot serve as an indiscriminate universal replacement for bedside medicine. Physical palpation, chest auscultation, and urgent diagnostic triage remain irreducibly tactile.&rsquo;</i> Digital healthcare is not an algorithmic substitute for human nursing; rather, when restricted to clinically vetted pathways, it releases precious specialist clinic capacity for acute face-to-face presentations."
    ],
}

MOCK6_TEXT_B_EXT = {
    "source": "Community Patient Advocacy Forum Report",
    "headline": "Bridging the Digital Divide: Safeguarding Accessibility for Vulnerable Patients",
    "paragraphs": [
        "While metropolitan health boards celebrate rapid smartphone migration, independent surveys conducted across <b>1,800 elderly and low-income households</b> expose deep public apprehension. Over <b>28% of patients aged 70 and above</b> report lacking compatible touchscreen devices, up-to-date mobile data plans, or reliable home broadband capable of streaming encrypted video appointments without constant buffering and dropped audio.",
        "Forum Advocacy Director David Osei warns strongly against coercive digital-only gateways: <i>&lsquo;When GP surgeries and hospital outpatient clinics lock repeat prescriptions and bookings behind smartphone apps and QR questionnaires, they construct formidable barriers against society&rsquo;s most frail individuals. A frightened patient in acute pain should never be reduced to wrestling with forgotten passwords or automated error screens.&rsquo;</i>",
        "The Forum concludes that high-quality patient accessibility depends upon genuine hybrid optionality. Regional healthcare centres must retain dedicated, rapid-answer <b>telephone helplines</b> and staffed walk-in reception desks alongside virtual portals. Furthermore, trained <b>digital inclusion coordinators</b> should be stationed inside neighbourhood clinics to help willing patients install apps safely, ensuring administrative efficiency never eclipses compassionate care."
    ],
}

ENGLISH_L2_TEXT_C = {
    1: {
        "source": "Department for Transport &bull; Official Urban Clean Air Compliance Notice (CAZ-2026)",
        "headline": "Local Authority Air Quality Transition Standard &amp; Commercial Fleet Relief Rules",
        "paragraphs": [
            "<b>1. Mandatory Phasing &amp; Sunset Exemptions:</b> Every municipal authority operating a Clean Air Zone (CAZ) must enforce Euro 6 emissions limits across non-private goods vehicles while granting an automatic <b>12-month Sunset Transition Permit</b> to registered self-employed tradespeople employing fewer than five staff, exempting them from daily penalty fees while retrofit applications clear.",
            "<b>2. Targeted Grant Matching &amp; Charging Infrastructure:</b> Councils applying CAZ daily penalties must hypothecate 100% of net surplus income into two audited local funds: (a) <b>60%</b> towards zero-interest commercial van upgrade loans capped at &pound;15,000 per business, and (b) <b>40%</b> towards dedicated outer-estate overnight commercial fast-charging bays reserved exclusively for accredited local trades.",
            "<b>3. Quarterly Governance Reporting:</b> Traffic authorities must publish quarterly roadside nitrogen dioxide (NO<sub>2</sub>) readings alongside charger uptime percentages (minimum <b>95% reliability target</b>) on a public municipal transparency dashboard."
        ],
    },
    2: {
        "source": "Advisory Conciliation &amp; Workplace Standards Code (Code HW-2026)",
        "headline": "National Hybrid Working Charter: Employer Duties, Hours &amp; Apprentice Safeguarding",
        "paragraphs": [
            "<b>Article 1 &bull; Mandatory Workstation &amp; Right-to-Disconnect Protocol:</b> Employers operating hybrid or home-working contracts must supply an ergonomic display-screen kit (adjustable chair, external monitor, and keyboard) within 14 days of onboarding and enforce a formal <b>Right to Disconnect</b> blocking non-emergency automated notifications between <b>18:30 and 08:00</b>.",
            "<b>Article 2 &bull; Protected Junior Mentoring Hours:</b> To protect early-career progression, apprentices and graduate trainees in their first 18 months must not be scheduled for more than two solitary home-working days per week. Line managers must guarantee at least <b>three scheduled in-person collaboration hours weekly</b> alongside named peer mentors.",
            "<b>Article 3 &bull; Quarterly Well-Being Audits:</b> Human Resources teams shall conduct anonymous workload and burnout surveys every quarter and report action plans directly to recognised workplace health and safety committees."
        ],
    },
    3: {
        "source": "Qualifications &amp; Skills Parity Office &bull; Official Careers Guidance Bulletin",
        "headline": "Post-18 Technical &amp; Academic Progression Framework: Employer &amp; University Compact",
        "paragraphs": [
            "<b>Standard 1 &bull; Parity of Admissions Information:</b> Secondary schools and sixth-form colleges must provide impartial, structured careers interviews covering <b>both</b> UCAS Honours degrees and Level 6 Degree Apprenticeships equally, supported by verified salary-progression and completion-rate data.",
            "<b>Standard 2 &bull; Guaranteed Off-the-Job Academic Rigour:</b> Under national funding rules, every Level 4&ndash;7 apprentice must receive a legally protected <b>minimum 20% off-the-job study allocation</b> dedicated to foundational theory, critical research, and analytical ethics delivered by accredited university partners.",
            "<b>Standard 3 &bull; Modular Credit Portability:</b> Universities and technical institutes must enable credit transfers under the <b>Lifelong Learning Entitlement (LLE)</b> so learners can combine modular academic study and accredited workplace competence seamlessly across a 40-year career."
        ],
    },
    4: {
        "source": "UK Office for Digital Governance &bull; Workplace Algorithmic Accountability Regulation",
        "headline": "Binding Principles for Safe Workplace AI Deployment &amp; Human-in-the-Loop Oversight",
        "paragraphs": [
            "<b>Rule 1 &bull; High-Risk Human Sign-Off:</b> Employers must never deploy fully autonomous algorithmic scoring as the sole determinant in staff hiring, redundancy selection, disciplinary sanctions, or mortgage underwriting. A trained human reviewer must verify and sign off every adverse decision.",
            "<b>Rule 2 &bull; Mandatory Pre-Deployment Bias Auditing:</b> Before launching machine-learning screening software, organisations must conduct an independent <b>Algorithmic Equality Audit</b> checking false-rejection rates across gender, ethnicity, age, and neurodiversity groups, repeated every <b>12 months</b>.",
            "<b>Rule 3 &bull; Workforce Transparency &amp; Upskilling Duty:</b> Staff must receive formal written notice whenever workplace software tracks productivity metrics, backed by a funded <b>15-hour digital literacy &amp; verification module</b> teaching employees how to spot software hallucinations."
        ],
    },
    5: {
        "source": "Local Government Infrastructure Commission &bull; Civic Leisure Sustainability Guidelines",
        "headline": "Public Sports &amp; Community Hub Governance Model: Co-Investment &amp; Accountability",
        "paragraphs": [
            "<b>Guideline 1 &bull; Protected Cross-Department Budgeting:</b> Municipal councils refurbishing community leisure hubs must establish transparent <b>ring-fenced capital accounts</b> showing clearly that capital grants derive from central Health &amp; Wellbeing regeneration funds rather than adult social care or SEND budgets.",
            "<b>Guideline 2 &bull; Hybrid Social-Enterprise Trusts:</b> Councils facing ongoing revenue deficits are advised to transfer daily facility operations to accredited not-for-profit <b>Community Leisure Trusts</b> combining low-cost public peak access with commercial daytime conference hire and integrated local physiotherapy clinic rentals.",
            "<b>Guideline 3 &bull; Mandatory Annual Impact Metrics:</b> Every publicly co-funded pavilion must publish an annual open ledger detailing net ratepayer subsidy, off-peak concession uptake by over-65s, and audited youth diversion hours."
        ],
    },
    6: {
        "source": "Health &amp; Digital Equity Regulator &bull; Official Telemedicine Access Code (TMC-11)",
        "headline": "National Patient Choice &amp; Digital Inclusion Standard for Outpatient Services",
        "paragraphs": [
            "<b>Clause 1 &bull; Informed Opt-In Right:</b> Patients offered video or app-based follow-up consultations retain an unconditional formal right to request a <b>face-to-face hospital clinic or staffed telephone call</b> without clinical delay or administrative penalty.",
            "<b>Clause 2 &bull; High-Risk Clinical Exclusions:</b> Virtual-only assessment is strictly prohibited for acute chest pain, undiagnosed neurological symptoms, paediatric emergencies, or first-time oncology consultations requiring physical examination.",
            "<b>Clause 3 &bull; Funded Practice Inclusion Support:</b> All Primary Care Networks must provide <b>onsite Digital Inclusion Navigators</b> at least 15 hours per week plus toll-free telephone triage lines answered by trained receptionists."
        ],
    },
}

ENGLISH_L2_READING_EXT = {
    1: {
        "p2": [
            {"q": "According to Text C, what is the duration of the mandatory Sunset Transition Permit for small self-employed tradespeople, and how many staff maximum qualify? [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Explain how net CAZ surplus funds must be split between commercial loans and charging infrastructure in Text C. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Analyse two organisational or structural features used in Text A and explain how they strengthen Dr Vance's public health argument. [3 Marks]", "marks": 3, "lines": 3},
            {"q": "Identify one key point of agreement across Text A, Text B, and Text C regarding clean urban air and electric charging support, explaining briefly why all three writers support it. [3 Marks]", "marks": 3, "lines": 3},
        ],
        "p3": [
            {"q": "<b>The Flagship Comparison Question:</b> Compare how the writers of Text A and Text B present contrasting perspectives on the fairness and economic impact of Clean Air Zones. Compare their viewpoints, statistical evidence, tone, and emotive language, integrating short quotes with comparative connectives. [6 Marks]", "marks": 6, "lines": 7},
            {"q": "<b>Cross-Text Synthesis:</b> Synthesising proposals from Text A, Text B, and Text C, summarise four balanced policy measures a city council should adopt to cut pollution without harming independent tradespeople. [4 Marks]", "marks": 4, "lines": 4},
        ],
        "sols": [
            ("Mock 1 &bull; Reading Solutions (Q1&ndash;Q9)",
             "<b>Q1 (2m):</b> 36,000 premature deaths annually; &pound;20 billion hospital burden (or 37% NO<sub>2</sub> drop / 22% asthma reduction).<br>"
             "<b>Q2 (2m):</b> Clean breathable air is a basic right for every urban child, not an exclusive privilege for wealthy suburbs.<br>"
             "<b>Q3 (2m):</b> Fact: compliant diesel vans cost &pound;16,000+ (or 68% decline inner contracts). Opinion: <i>'reckless disregard'</i> or <i>'punitive stealth tax'</i>.<br>"
             "<b>Q4 (2m):</b> Rising interest rates, skyrocketing insurance premiums, extortionate commercial fuel bills (any two).<br>"
             "<b>Q5 (2m):</b> Emotive hyperbole/metaphor (<i>'punitive stealth tax'</i>, <i>'bankrupting local trade'</i>) provoking anger and sympathy.<br>"
             "<b>Q6 (2m):</b> 12-month Sunset Transition Permit (1m) for registered firms employing fewer than 5 staff (1m).<br>"
             "<b>Q7 (2m):</b> 60% into zero-interest van loans up to &pound;15k (1m); 40% into reserved outer-estate commercial chargers with 95% uptime target (1m).<br>"
             "<b>Q8 (3m):</b> Headline framing, Health Security Agency data, and Mayor Richard Cole authority quote build empirical weight.<br>"
             "<b>Q9 (3m):</b> All three accept cleaner air saves lives (1m), agree tradespeople face high transition costs (1m), and require reliable outer-estate charging plus targeted finance (1m)."),
            ("Mock 1 &bull; Reading Q10 Comparison &amp; Q11 Synthesis (10 Marks)",
             "<b>Q10 Band 4 Comparison Example Answer (6 Marks):</b> Text A defends Clean Air Zones as vital health policy, citing <i>'36,000 premature deaths'</i> and a <i>'22%'</i> drop in childhood asthma backed by <i>'&pound;45 million'</i> in grants. In sharp contrast, Graham Fletcher in Text B condemns charges as a <i>'punitive stealth tax'</i>, arguing <i>'68%'</i> of tradespeople reject city jobs because vans cost <i>'&pound;16,000'</i> to <i>'&pound;38,000'</i>. Whereas Dr Vance balances health metrics with Mayor Cole's moral appeal (<i>'luxury for the privileged'</i>), Fletcher uses indignant hyperbolic phrasing (<i>'bankrupting local trade'</i>, <i>'perpetually out of order'</i>). Both nonetheless concur that small businesses require robust charging and transition funding.<br>"
             "<b>Q11 Cross-Text Synthesis (4 Marks):</b> (1) 12-month Sunset Transition Permit; (2) 60% zero-interest upgrade loans up to &pound;15k alongside scrappage grants; (3) 40% reserved outer-estate overnight chargers; (4) quarterly public NO<sub>2</sub> and 95% charger uptime audits."),
        ],
    },
    2: {
        "p2": [
            {"q": "According to Text C Article 1, within how many days must workstation equipment be provided, and between which exact hours does the Right to Disconnect apply? [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Explain the two protective rules in Text C Article 2 designed to safeguard apprentices and graduate trainees. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Analyse how Text B uses rhetorical devices and personal testimony from a trainee engineer to convince the reader of remote burnout. [3 Marks]", "marks": 3, "lines": 3},
            {"q": "Identify one shared responsibility of modern employers agreed across Text A, Text B, and Text C, supporting your point with two brief details. [3 Marks]", "marks": 3, "lines": 3},
        ],
        "p3": [
            {"q": "<b>The Flagship Comparison Question:</b> Compare how Text A and Text B use language, statistical evidence, and tone to convey opposing viewpoints on the wellbeing impact of remote work, linking quotes from both passages. [6 Marks]", "marks": 6, "lines": 7},
            {"q": "<b>Cross-Text Synthesis:</b> Synthesising ideas from Text A, Text B, and Text C, recommend four specific workplace interventions employers must adopt to create a healthy, balanced hybrid policy. [4 Marks]", "marks": 4, "lines": 4},
        ],
        "sols": [
            ("Mock 2 &bull; Reading Solutions (Q1&ndash;Q9)",
             "<b>Q1 (2m):</b> 19% rise in task completion; 32% fall in sickness absence (or 40% recruitment surge).<br>"
             "<b>Q2 (2m):</b> Flexible autonomy must remain paired with digital tools, guidance, and structured mentorship rather than abandoning workers.<br>"
             "<b>Q3 (2m):</b> Fact: 64% report isolation (or 58% anxiety/burnout). Opinion: home sanctuary is <i>'utterly eroded'</i>.<br>"
             "<b>Q4 (2m):</b> Junior apprentices and new graduates losing desk-side coaching.<br>"
             "<b>Q5 (2m):</b> <i>'Hyper-connectivity'</i>, <i>'coerced'</i>, <i>'utterly eroded'</i>, or <i>'digital burnout'</i>.<br>"
             "<b>Q6 (2m):</b> Equipment within 14 days (1m); Right to Disconnect 18:30 to 08:00 (1m).<br>"
             "<b>Q7 (2m):</b> Max 2 solitary WFH days/week in first 18 months (1m); min 3 weekly in-person mentoring/collaboration hours (1m).<br>"
             "<b>Q8 (3m):</b> Triadic headline (<i>'Isolation, Burnout and Blurred Lines'</i>) plus trainee webcam testimony dramatises mentoring loss.<br>"
             "<b>Q9 (3m):</b> All three agree employers must equip remote workers (1m), schedule structured mentoring for juniors (1m), and prevent out-of-hours digital overwork (1m)."),
            ("Mock 2 &bull; Reading Q10 Comparison &amp; Q11 Synthesis (10 Marks)",
             "<b>Q10 Band 4 Comparison Example Answer (6 Marks):</b> Text A presents hybrid work optimistically via Eleanor Cross, citing <i>'19%'</i> higher task completion, <i>'32%'</i> less sickness, and better sleep. Conversely, Sarah Jenkins in Text B exposes <i>'psychological fallout'</i>, quoting <i>'64%'</i> isolation and a trainee staring at a <i>'pixelated webcam grid'</i>. Cross writes in confident corporate prose (<i>'Autonomy is not abandonment'</i>), while Jenkins uses urgent union rhetoric (<i>'coerced into continuous availability'</i>). Yet both acknowledge that poorly managed remote work harms junior staff unless deliberate mentoring exists.<br>"
             "<b>Q11 Cross-Text Synthesis (4 Marks):</b> (1) Supply ergonomic kits within 14 days; (2) Enforce 18:30–08:00 Right to Disconnect; (3) Cap early-career WFH at 2 days with 3h weekly in-person mentoring; (4) Run quarterly anonymous burnout audits."),
        ],
    },
    3: {
        "p2": [
            {"q": "According to Text C Standard 2, what minimum percentage of off-the-job study time is legally protected for apprentices, and who delivers it? [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Explain how the Lifelong Learning Entitlement (Standard 3 in Text C) helps bridge vocational and university study across a career. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Analyse the persuasive effectiveness of the quotation from robotics apprentice Claire Bennett in Text A. [3 Marks]", "marks": 3, "lines": 3},
            {"q": "Identify one concern about future careers or skills parity highlighted across Text A, Text B, and Text C, supporting your point with two details. [3 Marks]", "marks": 3, "lines": 3},
        ],
        "p3": [
            {"q": "<b>The Flagship Comparison Question:</b> Compare how Text A and Text B use language, financial figures, and tone to argue the relative merits of Degree Apprenticeships versus traditional university degrees, integrating quotes from both texts. [6 Marks]", "marks": 6, "lines": 7},
            {"q": "<b>Cross-Text Synthesis:</b> Synthesising evidence from Text A, Text B, and Text C, advise a school leaver on four practical criteria to weigh when choosing between a Degree Apprenticeship and full-time university. [4 Marks]", "marks": 4, "lines": 4},
        ],
        "sols": [
            ("Mock 3 &bull; Reading Solutions (Q1&ndash;Q9)",
             "<b>Q1 (2m):</b> Zero tuition debt (funded by Levy) plus earning over &pound;75,000 in salary across four years.<br>"
             "<b>Q2 (2m):</b> Most effective route enabling people from any background to enter skilled well-paid careers without student debt.<br>"
             "<b>Q3 (2m):</b> Adaptable critical reasoning/research skills plus &pound;130k+ (men) / &pound;100k+ (women) lifetime earnings premium.<br>"
             "<b>Q4 (2m):</b> Fact: repayments are income-contingent. Opinion: university is an <i>'intellectual laboratory'</i> (or narrow skills become <i>'obsolete'</i>).<br>"
             "<b>Q5 (2m):</b> Lecture halls teach abstract theory, whereas apprenticeships build live workplace accountability alongside paid salary.<br>"
             "<b>Q6 (2m):</b> Minimum 20% off-the-job protected study (1m), delivered by accredited university partners (1m).<br>"
             "<b>Q7 (2m):</b> Modular credit portability (LLE) lets workers combine academic modules and accredited workplace skills over a 40-year career.<br>"
             "<b>Q8 (3m):</b> First-person success proof (mortgage-ready, debt-free at 22 vs indebted peers) builds vivid emotional appeal.<br>"
             "<b>Q9 (3m):</b> All three highlight rapid technological change (1m), the need for theoretical depth plus workplace skills (1m), and fair impartial advice/credit routes (1m)."),
            ("Mock 3 &bull; Reading Q10 Comparison &amp; Q11 Synthesis (10 Marks)",
             "<b>Q10 Band 4 Comparison Example Answer (6 Marks):</b> Jonathan Prendergast in Text A dismisses traditional degrees as leaving graduates saddled with debt while Degree Apprentices earn <i>'&pound;75,000'</i> and quote Claire Bennett being mortgage-ready at 22. In contrast, Professor Mansoor in Text B elevates university as an <i>'intellectual laboratory'</i> fostering <i>'analytical agility'</i> across five-decade careers and a <i>'&pound;130,000'</i> earnings premium. Prendergast sounds pragmatic and urgent (<i>'cultural prejudice... collapsing'</i>), whereas Mansoor uses elevated academic diction to warn against short-termism.<br>"
             "<b>Q11 Cross-Text Synthesis (4 Marks):</b> Compare (1) debt-free salary vs income-contingent tuition costs; (2) learning style (80/20 workplace + 20% off-the-job study vs campus inquiry); (3) long-term adaptability vs immediate sector entry; (4) modular LLE credit portability."),
        ],
    },
    4: {
        "p2": [
            {"q": "According to Text C Rule 2, what check must employers run before deploying screening software, and how often must it be repeated? [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Identify two employee protections guaranteed under Rule 1 and Rule 3 of Text C regarding AI monitoring and upskilling. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Analyse how Dr Katherine Ward uses emotive and cautionary diction in Text B to warn against blind automation. [3 Marks]", "marks": 3, "lines": 3},
            {"q": "Explain one essential principle regarding human judgement on which Text A, Text B, and Text C all agree, giving two supporting points. [3 Marks]", "marks": 3, "lines": 3},
        ],
        "p3": [
            {"q": "<b>The Flagship Comparison Question:</b> Compare how Text A and Text B present conflicting perspectives on workplace Artificial Intelligence, examining examples, rhetorical techniques, and authorial tone with integrated quotes. [6 Marks]", "marks": 6, "lines": 7},
            {"q": "<b>Cross-Text Synthesis:</b> Synthesising guidance from Text A, Text B, and Text C, outline four enforceable governance safeguards an organisation should establish before rolling out workplace AI. [4 Marks]", "marks": 4, "lines": 4},
        ],
        "sols": [
            ("Mock 4 &bull; Reading Solutions (Q1&ndash;Q9)",
             "<b>Q1 (2m):</b> Data entry, diary scheduling, and routine document drafting (any two).<br>"
             "<b>Q2 (2m):</b> AI functions as an assistive tool boosting staff speed and focus rather than removing human jobs.<br>"
             "<b>Q3 (2m):</b> Reproduces systemic bias against women, minority candidates, and neurodiverse applicants.<br>"
             "<b>Q4 (2m):</b> Fact: AI is used in hiring/underwriting (or produces hallucinations). Opinion: staff become <i>'passive button-pushers'</i>.<br>"
             "<b>Q5 (2m):</b> <i>'Atrophy'</i> means to gradually weaken, decline, or shrink through lack of regular practice.<br>"
             "<b>Q6 (2m):</b> Independent Algorithmic Equality Audit (1m), repeated every 12 months (1m).<br>"
             "<b>Q7 (2m):</b> Written notice of workplace tracking (1m) and funded 15-hour verification module to spot hallucinations (1m).<br>"
             "<b>Q8 (3m):</b> Cautionary phrases (<i>'insidious deskilling'</i>, <i>'catastrophic blunders'</i>, <i>'sleepwalking'</i>) provoke urgent ethical alarm.<br>"
             "<b>Q9 (3m):</b> All three agree humans must retain final oversight (1m), verify automated outputs against errors (1m), and build staff digital upskilling (1m)."),
            ("Mock 4 &bull; Reading Q10 Comparison &amp; Q11 Synthesis (10 Marks)",
             "<b>Q10 Band 4 Comparison Example Answer (6 Marks):</b> Text A hails AI as empowering augmentation allowing specialists to scan <i>'10,000 images'</i> and staff to <i>'reclaim 6.5 hours'</i> weekly. Conversely, Dr Ward in Text B condemns <i>'corrosive'</i>, <i>'unchecked'</i> automation that perpetuates hiring discrimination and breeds <i>'insidious deskilling'</i>. While Text A projects forward-looking corporate optimism, Text B writes with urgent ethical warning, condemning staff reduced to <i>'passive button-pushers'</i>. Both ultimately demand active human supervision.<br>"
             "<b>Q11 Cross-Text Synthesis (4 Marks):</b> (1) Human-in-the-loop sign-off on high-risk hiring/decisions; (2) Annual independent Algorithmic Equality Audits; (3) Written tracking transparency; (4) Funded 15-hour hallucination/verification staff training."),
        ],
    },
    5: {
        "p2": [
            {"q": "According to Text C Guideline 1, how should councils ensure community leisure hub funding does not drain adult social care or SEND budgets? [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Explain how the Community Leisure Trust model in Text C Guideline 2 balances affordable public sport with commercial income. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Analyse the persuasive language devices used by Councillor Morris in Text A (such as antithesis, statistics, and coach testimony). [3 Marks]", "marks": 3, "lines": 3},
            {"q": "Identify one underlying value regarding public health and fiscal accountability shared across Text A, Text B, and Text C, giving two supporting points. [3 Marks]", "marks": 3, "lines": 3},
        ],
        "p3": [
            {"q": "<b>The Flagship Comparison Question:</b> Compare how Councillor Morris (Text A) and Victoria Hemming (Text B) present contrasting arguments over council sports spending, evaluating language, statistics, and tone with linked quotes. [6 Marks]", "marks": 6, "lines": 7},
            {"q": "<b>Cross-Text Synthesis:</b> Synthesising models across Text A, Text B, and Text C, propose four practical strategies to fund sustainable community sports facilities without burdening local taxpayers. [4 Marks]", "marks": 4, "lines": 4},
        ],
        "sols": [
            ("Mock 5 &bull; Reading Solutions (Q1&ndash;Q9)",
             "<b>Q1 (2m):</b> &pound;3.91 combined social/economic return per &pound;1 invested (&pound;1.20 direct healthcare savings).<br>"
             "<b>Q2 (2m):</b> Local teens (boxing/football), elderly residents (mobility classes), neurodivergent children (sensory play) (any two).<br>"
             "<b>Q3 (2m):</b> Adult social care, child protection, and SEND education budgets (any two).<br>"
             "<b>Q4 (2m):</b> Fact: council tax rose 28% (or &pound;4.2m capital / &pound;380k subsidy). Opinion: centres are <i>'notorious financial black holes'</i>.<br>"
             "<b>Q5 (2m):</b> Costly showpiece developments built for political prestige rather than essential value.<br>"
             "<b>Q6 (2m):</b> Establish transparent ring-fenced capital accounts separate from core adult social care and SEND revenue.<br>"
             "<b>Q7 (2m):</b> Transfer operations to not-for-profit Community Leisure Trusts pairing concession public sessions with commercial daytime conference and physiotherapy clinic rentals.<br>"
             "<b>Q8 (3m):</b> Antithesis (<i>'never... optional indulgence; it is... preventative health'</i>) plus coach Marcus Adeleke's youth testimony gives emotional force.<br>"
             "<b>Q9 (3m):</b> All three value healthy community recreation (1m), expect clear financial accountability (1m), and support sustainable trust or grant models over unchecked debt (1m)."),
            ("Mock 5 &bull; Reading Q10 Comparison &amp; Q11 Synthesis (10 Marks)",
             "<b>Q10 Band 4 Comparison Example Answer (6 Marks):</b> Councillor Morris frames Redgrave Hub as vital social prevention delivering <i>'&pound;3.91'</i> return and cutting anti-social incidents by <i>'44%'</i>. In direct opposition, Victoria Hemming in Text B denounces municipal hubs as <i>'notorious financial black holes'</i> costing <i>'&pound;380,000'</i> annually amid a <i>'28%'</i> council-tax rise. Morris deploys inspiring civic rhetoric and youth coach testimony, whereas Hemming adopts sharp, fiscal-sceptic language (<i>'vanity projects'</i>) demanding private or trust alternatives.<br>"
             "<b>Q11 Cross-Text Synthesis (4 Marks):</b> (1) Ring-fence central Health & Wellbeing capital grants away from care budgets; (2) Lease operations to not-for-profit Community Leisure Trusts; (3) Cross-subsidise off-peak concessions via clinic/conference hire; (4) Publish annual impact and subsidy ledgers."),
        ],
    },
    6: {
        "p1": [
            {"q": "In Text A, identify two verified statistics demonstrating the operational scale and attendance impact of virtual healthcare. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "In your own words, explain what is meant by <i>&lsquo;the digital divide&rsquo;</i> in Text B and identify the percentage of over-70s affected. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Analyse the writer's tone in Text A, citing one short quotation to support your explanation. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Identify two organisational or structural features used in Text B to shape its argument clearly. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "What does Dr Helena Vance mean when she says telemedicine can <i>&lsquo;restore personal dignity&rsquo;</i> to disabled or rural patients? [2 Marks]", "marks": 2, "lines": 2},
        ],
        "p2": [
            {"q": "According to Text C Clause 1 &amp; 2, name the unconditional patient right regarding clinic appointments and list two excluded clinical conditions. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "State the weekly support allocation for Primary Care Digital Inclusion Navigators under Text C Clause 3. [2 Marks]", "marks": 2, "lines": 2},
            {"q": "Analyse how David Osei in Text B uses stark statistical evidence alongside emotive imagery to convey urgency. [3 Marks]", "marks": 3, "lines": 3},
            {"q": "Identify one shared clinical priority regarding face-to-face human support endorsed across Text A, Text B, and Text C, giving two supporting points. [3 Marks]", "marks": 3, "lines": 3},
        ],
        "p3": [
            {"q": "<b>The Flagship Comparison Question:</b> Compare how Dr Vance (Text A) and David Osei (Text B) present contrasting viewpoints on virtual healthcare, comparing evidence, vocabulary, and tone with integrated quotations. [6 Marks]", "marks": 6, "lines": 7},
            {"q": "<b>Cross-Text Synthesis:</b> Synthesising recommendations from Text A, Text B, and Text C, outline four practical measures healthcare centres must put in place to deliver safe, inclusive telemedicine. [4 Marks]", "marks": 4, "lines": 4},
        ],
        "sols": [
            ("Mock 6 &bull; Reading Solutions (Q1&ndash;Q9)",
             "<b>Q1 (2m):</b> 3.2 million virtual consultations annually; 44% post-op reviews safe via video; missed appointments cut from 11.8% to 4.2% (any two).<br>"
             "<b>Q2 (2m):</b> The access gap excluding those without devices/broadband (1m), affecting over 28% of patients aged 70+ (1m).<br>"
             "<b>Q3 (2m):</b> Measured, clinically balanced tone: celebrates gains yet warns video is not an <i>'indiscriminate universal replacement'</i>.<br>"
             "<b>Q4 (2m):</b> Bold headline and source attribution plus authoritative direct quote from Advocacy Director David Osei.<br>"
             "<b>Q5 (2m):</b> Saves rural/disabled patients tiring, expensive 2-hour bus/train trips just for brief routine medication checks.<br>"
             "<b>Q6 (2m):</b> Unconditional right to request face-to-face or telephone contact (1m); excludes acute chest pain, neurological symptoms, paediatric emergencies, or first oncology exams (any two = 1m).<br>"
             "<b>Q7 (2m):</b> Onsite Digital Inclusion Navigators for at least 15 hours/week (1m) plus toll-free receptionist telephone triage (1m).<br>"
             "<b>Q8 (3m):</b> <i>'28% of over-70s'</i> paired with vivid pathos (<i>'frightened patient in acute pain'</i> battling error messages) creates urgency.<br>"
             "<b>Q9 (3m):</b> All three agree face-to-face exams remain vital (1m), telephone/walk-in choice protects vulnerable patients (1m), and human inclusion staff must support app setup (1m)."),
            ("Mock 6 &bull; Reading Q10 Comparison &amp; Q11 Synthesis (10 Marks)",
             "<b>Q10 Band 4 Comparison Example Answer (6 Marks):</b> Text A highlights operational success under Dr Vance—<i>'3.2 million'</i> consultations and non-attendance dropping to <i>'4.2%'</i>—restoring dignity to housebound patients. Conversely, Text B shifts focus to social exclusion under David Osei, revealing <i>'28%'</i> of over-70s lack devices and condemning <i>'coercive digital gateways'</i>. Vance speaks in calm medical authority (<i>'irreducibly tactile'</i>), while Osei uses urgent advocacy pathos (<i>'patient in acute pain'</i>). Both agree digital tools must complement, never coerce, human nursing.<br>"
             "<b>Q11 Cross-Text Synthesis (4 Marks):</b> (1) Restrict video care to vetted routine reviews excluding chest/acute triage; (2) Guarantee unconditional opt-in to walk-in/phone clinics; (3) Fund 15h/week onsite Digital Inclusion Navigators; (4) Keep toll-free receptionist helplines."),
        ],
    },
}
