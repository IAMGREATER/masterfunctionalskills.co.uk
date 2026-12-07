"""
books/a4/reading_level_overrides.py
=============================================================================
Provides level-specific curriculum standards (strictly separating Level 1
codes L1.9–L1.18 from Level 2 codes L2.11–L2.19) and 12 dedicated Level 2
Task A practice drills (with worked steps and benchmark answers) so the
Reading Level 1 Core Guide and Reading Level 2 Core Guide never repeat
combined specification labels or shared Topic Drill questions.
=============================================================================
"""

L1_SPEC_POINTS = {
    1: [
        ("L1.11", "Identify meanings in texts and distinguish unambiguously between verifiable facts and subjective opinions."),
        ("L1.9", "Identify main points, factual records, dates, and straightforward details in everyday functional texts."),
    ],
    2: [
        ("L1.13", "Use surrounding context clues, brackets, and reference strategies to work out the meaning of unfamiliar words."),
        ("L1.11", "Identify what is directly said and straightforward hinted meanings in everyday workplace notices and emails."),
    ],
    3: [
        ("L1.17", "Read and understand a range of specialist workplace words in context using in-text cues or simple glossaries."),
        ("L1.13", "Use reference strategies, prefixes, and adjacent explanations to check technical occupational vocabulary."),
    ],
    4: [
        ("L1.14", "Understand organisational and presentational features (headings, bold text, boxed alerts, bullet points) to locate relevant information."),
        ("L1.18", "Use punctuation (colons, dashes, brackets, exclamation marks) and visual emphasis to aid understanding."),
    ],
    5: [
        ("L1.14", "Use organisational and structural features (tables, indexes, menus, numbered steps, subheadings) to locate relevant information quickly."),
        ("L1.9", "Extract specific operational times, prices, and instructions accurately from timetables and staff handbooks."),
    ],
    6: [
        ("L1.15", "Work out from images, photographs, safety diagrams, and captions meanings not directly said in the accompanying text."),
        ("L1.14", "Use captions, labels, and chart keys alongside written text to locate relevant practical information."),
    ],
    7: [
        ("L1.12", "Recognise how straightforward language features (direct address, persuasive words, imperatives, statistics) vary for audiences and purposes."),
        ("L1.16", "Recognise vocabulary typically associated with persuasive flyers, adverts, and community appeals."),
    ],
    8: [
        ("L1.9", "Identify the writer's main viewpoint, message, and supporting reasons across short articles, reviews, and letters."),
        ("L1.11", "Distinguish between proven facts and one-sided opinions when following a straightforward viewpoint."),
    ],
    9: [
        ("L1.16", "Recognise vocabulary typically associated with formal, informal, polite, reassuring, or urgent texts."),
        ("L1.12 / L1.18", "Recognise how word choices and punctuation shape tone for colleagues, customers, or patients."),
    ],
    10: [
        ("L1.16", "Recognise layout conventions and vocabulary associated with specific text types (leaflet, notice, email, article, formal letter)."),
        ("L1.12", "Recognise how language and format features are varied to suit target readers and text purposes."),
    ],
    11: [
        ("L1.10", "Compare information, ideas, and opinions across two straightforward texts on a shared topic."),
        ("L1.9", "Identify clear similarities and differences in main points and details presented by two writers."),
    ],
    12: [
        ("L1.12", "Recognise how language and textual features serve different purposes (to instruct, inform, advise, or persuade) and audiences."),
        ("L1.16", "Recognise key instructional, informative, or persuasive vocabulary clues that reveal why a text was written."),
    ],
}


L2_SPEC_POINTS = {
    1: [
        ("L2.18", "Follow an argument, identifying different points of view and distinguishing verifiable fact from subjective opinion."),
        ("L2.17", "Analyse complex texts, recognising value-laden vocabulary, selective statistics, and opinions framed as facts."),
    ],
    2: [
        ("L2.13", "Identify implicit and inferred meaning, unspoken assumptions, and subtle subtext in extended texts."),
        ("L2.15", "Use contextual strategies and reference resources to determine precise word meanings and idioms in complex sources."),
    ],
    3: [
        ("L2.15", "Use glossaries, footnotes, and reference resources to interpret complex specialist and regulatory terminology accurately."),
        ("L2.17", "Analyse how technical, legal, and domain-specific vocabulary establishes institutional authority and formality."),
    ],
    4: [
        ("L2.16", "Understand organisational and presentational features and use them to locate relevant information in complex sources."),
        ("L2.14", "Understand how typographic hierarchy, warning banners, and visual emphasis shape urgency and meaning for specific audiences."),
    ],
    5: [
        ("L2.16", "Evaluate how structural architecture (executive summaries, comparison matrices, sidebars, indexes) supports complex navigation."),
        ("L2.11", "Identify when overview main points are sufficient versus when specific fine-grained regulatory details are essential."),
    ],
    6: [
        ("L2.14", "Understand how visual features, infographics, charts, and captioned photographs shape meaning for different audiences and purposes."),
        ("L2.15 / L2.13", "Use legends, keys, and captions to interpret quantitative data and infer meanings not explicitly stated in prose."),
    ],
    7: [
        ("L2.14", "Understand the relationship between rhetorical devices (tricolon, antithesis, hyperbole, statistics) and how they shape meaning."),
        ("L2.19", "Identify how persuasive styles of writing and writer's voice engage, reassure, or lobby specialist audiences."),
    ],
    8: [
        ("L2.18", "Follow complex lines of argument, identifying concessions, counter-claims, and distinguishing factual evidence from opinion."),
        ("L2.17", "Analyse texts of varying complexity to detect overt or covert bias and commercial or ideological vested interests."),
    ],
    9: [
        ("L2.19", "Identify different styles of writing and subtle shifts in writer's voice (diplomatic, ironic, sceptical, clinical, indignant)."),
        ("L2.17", "Analyse how levels of formality, passive syntax, and euphemism signal institutional distance or bias."),
    ],
    10: [
        ("L2.14", "Understand how specialist genre conventions and textual features shape meaning for specific audiences and purposes."),
        ("L2.11", "Identify when high-level genre scanning suffices versus when close reading of contractual or policy detail is required."),
    ],
    11: [
        ("L2.12", "Compare information, ideas, and opinions across different extended texts, including how writers convey those views."),
        ("L2.18", "Synthesise competing arguments, factual evidence, and rhetorical methods across multiple sources."),
    ],
    12: [
        ("L2.14", "Understand how textual features and devices shape both primary and secondary purposes for specific target audiences."),
        ("L2.19", "Identify how writer's voice, register, and stylistic choices adapt across complex informative and persuasive genres."),
    ],
}


L1_THEORY_OVERRIDES = {
    1: {
        "key_concept": "A fact can be checked and proven true or false using records, dates, prices, or measurements (e.g. 'The gym opens at 06:00'). An opinion is a personal belief, feeling, or value judgment ('Our trainers are the best in town').",
        "golden_rule": "Test every claim by asking: 'Can I prove this using a receipt, timetable, or official record?' Look for opinion clues such as 'best', 'wonderful', 'unfair', 'should', and 'must'.",
        "examiner_trap": "Do not copy a whole mixed sentence as a fact if it also contains an opinion word like 'amazing' or 'ridiculous'. Slice out only the factual part.",
        "model_criterion": "Level 1 mark schemes award 1 mark for quoting or paraphrasing a purely factual detail and 1 mark for isolating a clear personal opinion.",
    },
    2: {
        "key_concept": "Direct meaning is written clearly on the page. When you meet an unfamiliar word in a notice or email, read the whole sentence before and after it to spot a simpler synonym or explanation.",
        "golden_rule": "Check that your replacement word matches the grammar of the original sentence (e.g. replace a past-tense '-ed' verb with another past-tense verb, or a plural noun with a plural noun).",
        "examiner_trap": "Watch out for everyday words with two meanings (e.g. 'book' = reserve a seat vs a printed volume; 'fine' = penalty fee vs good). Always pick the meaning that fits the workplace sentence.",
        "model_criterion": "For Level 1 replacement questions, test your chosen word by reading it aloud inside the original sentence to confirm it sounds natural and keeps the exact meaning.",
    },
    3: {
        "key_concept": "Workplace manuals and safety notices often explain specialist terms straight away inside brackets, after a dash, or in a small footer note (e.g. 'PPE — protective gloves, boots, and goggles').",
        "golden_rule": "Break unfamiliar compound words into familiar parts (e.g. 'non-slip' = will not slide; 'hygiene' = cleanliness; 'chilled' = kept cold) and scan nearby lines for acronym expansions.",
        "examiner_trap": "Never guess what an acronym stands for from memory if the passage defines it in brackets or a key. Examiners also reject circular answers like 'food hygiene means keeping food hygienic'.",
        "model_criterion": "Full-mark Level 1 vocabulary answers translate the technical word into plain, everyday English without repeating the same root word.",
    },
    4: {
        "key_concept": "Presentational features are the visual design tools you notice before reading every word: main headings, subheadings, bold text, bullet points, numbered lists, and shaded warning boxes.",
        "golden_rule": "Always give a two-part answer: (1) name the exact presentational feature, and (2) explain HOW it helps the reader in this specific text (e.g. 'bullet points list the 4 safety items clearly so staff can check them fast').",
        "examiner_trap": "Writing vague answers like 'it catches the eye', 'it looks neat', or 'it makes it less boring' scores 0 marks. Also do not confuse layout features with language features like adjectives.",
        "model_criterion": "Examiners look for clear practical reasons why formatting helps busy readers—such as finding opening times quickly or spotting an urgent deadline.",
    },
    5: {
        "key_concept": "Organisational features arrange a whole page so readers can jump straight to what they need without reading every paragraph: tables, timetables, numbered steps, FAQs, and sidebars.",
        "golden_rule": "When a writer puts shift times, ticket prices, or contact numbers into a table or numbered list, explain that it saves time and prevents mistakes when comparing details.",
        "examiner_trap": "If a Level 1 question asks how layout helps the reader, do not simply copy the facts from inside the table. Explain the benefit of the table structure itself.",
        "model_criterion": "Strong Level 1 answers name the organisational device (e.g. 'numbered steps' or 'two-column timetable') and explain how it guides navigation.",
    },
    6: {
        "key_concept": "Photographs, safety symbols, simple charts, and captions work together with written text to show what something looks like, warn of danger, or add a detail not written in the main paragraph.",
        "golden_rule": "Look closely at every image AND read its caption or labels. In Level 1 exams, a 1-mark retrieval fact is often printed only inside a diagram label or photo caption.",
        "examiner_trap": "Never write 'The picture is for people who cannot read'. Instead, describe what the image actually shows (e.g. 'showing knees bent while lifting a box') and why it helps the reader.",
        "model_criterion": "Level 1 marks for L1.15 require you to explain the practical message shown clearly in the picture (such as safe posture or friendly service) linked to the text.",
    },
    7: {
        "key_concept": "Writers choose particular language devices to get a response from readers: direct address ('you'/'your'), positive or urgent adjectives, short commands (imperatives like 'Book now!'), and simple facts or numbers.",
        "golden_rule": "Use the simple 3-part Pattern: Name the language feature -> Quote a short phrase -> State how it makes the reader feel or what it encourages them to do.",
        "examiner_trap": "Do not list presentational features like 'bold letters' or 'bullet points' when the question asks for language features. Stick to word choices and phrases.",
        "model_criterion": "At Level 1, clear plain-English explanations (e.g. 'using \"you\" speaks directly to local residents so they feel involved') earn full marks.",
    },
    8: {
        "key_concept": "A writer's point of view is what they think or want changed on an issue—for example, supporting extended library hours or complaining about noisy deliveries—backed up by simple reasons or examples.",
        "golden_rule": "Check whether the writer presents both sides fairly or gives only one side. One-sided texts that rely on strong adjectives ('terrible', 'essential') show a clear one-sided view.",
        "examiner_trap": "Read carefully when a writer mentions someone else's view before disagreeing ('Some people say X, but...'). Make sure you identify the writer's own view, not the view they oppose.",
        "model_criterion": "Level 1 answers clearly state the writer's main stance and back it up with one or two direct reasons or examples from the passage.",
    },
    9: {
        "key_concept": "Tone is how the writing would sound if someone read it aloud: friendly, polite, reassuring, formal, apologetic, or urgent. Formal texts avoid slang and contractions; friendly texts use everyday chatty words.",
        "golden_rule": "Name the tone with a clear descriptive word (e.g. 'reassuring', 'polite', 'urgent') and copy one short word or phrase that proves it.",
        "examiner_trap": "Avoid vague labels like 'good tone' or 'normal tone'. Be specific about whether the writer sounds welcoming, strict, disappointed, or enthusiastic.",
        "model_criterion": "Level 1 mark schemes reward pairing an accurate tone adjective with an exact word or punctuation clue (such as an exclamation mark or polite greeting).",
    },
    10: {
        "key_concept": "Different text types have clear clues: emails show 'From/To/Subject'; formal letters show addresses and 'Dear/Yours sincerely'; leaflets use short sections and contact details; reviews give star ratings and opinions.",
        "golden_rule": "When asked who the text is for (target audience), be specific—for example, 'new apprentices starting in September' or 'local dog owners', never just 'everyone'.",
        "examiner_trap": "Do not confuse an online forum thread (which shows different usernames and replies) with a single-author newspaper article or formal letter.",
        "model_criterion": "Full marks for text type and audience combine a clear format identification with specific target-reader clues from the passage.",
    },
    11: {
        "key_concept": "Comparing texts means finding what two short texts say that is the same (similarities) and what is different (differences) about the same topic, event, or workplace change.",
        "golden_rule": "Always mention BOTH Text A and Text B in your answer using simple linking words such as 'Both texts say...', 'Text A states..., whereas Text B argues...', or 'In contrast'.",
        "examiner_trap": "If you write only about Text A—even in great detail—and forget to mention Text B, you cannot score the comparison marks.",
        "model_criterion": "Level 1 comparison answers clearly pair one specific point from Text A with the matching or contrasting point from Text B.",
    },
    12: {
        "key_concept": "Every text has a main purpose: to inform (give facts), to instruct (tell you step by step how to do something), to advise (offer helpful tips), or to persuade (convince you to buy, join, or agree).",
        "golden_rule": "Never write just 'to inform' or 'to persuade'. Always finish the sentence: 'To [verb] [who] about [what specific topic/action]'.",
        "examiner_trap": "A leaflet may list useful facts first, but if its final call is 'Join before Friday for 20% off!', its main purpose is to persuade you to sign up.",
        "model_criterion": "Full-mark Level 1 purpose answers name the correct purpose verb and add the exact topic or action from the source text.",
    },
}


L2_THEORY_OVERRIDES = {
    1: {
        "key_concept": "Level 2 writers frequently embed value judgments inside factual-sounding sentences ('After reducing delays by 18%, our network is now the region's most dependable operator'). You must separate verifiable metrics from unprovable assertions.",
        "golden_rule": "Audit bridge verbs ('proving', 'demonstrating', 'confirming') and authority quotes: an expert's superlative ('the safest system available') remains a subjective opinion unless independently measured.",
        "examiner_trap": "Quoting a hybrid clause containing both a real statistic and a loaded adjective forfeits the fact mark; isolate strictly the verifiable proposition.",
        "model_criterion": "Band 4 responses at Level 2 dissect mixed clauses cleanly and explain why selective data framing creates an illusion of objectivity.",
    },
    2: {
        "key_concept": "Implicit meaning and subtext operate beneath literal surface statements—revealed through understatement, euphemism, ironic contrast, and deliberate omissions across multi-paragraph prose.",
        "golden_rule": "When replacing advanced or idiomatic vocabulary in context, verify both semantic nuance (positive/negative connotation) and syntactic fit (exact tense, number, and register).",
        "examiner_trap": "Relying on the most common everyday meaning of polysemous words (e.g. 'compromised', 'reservations', 'clinical') rather than the specific institutional or figurative sense in the extract.",
        "model_criterion": "Band 4 answers decode what a writer hints at without stating outright, anchoring every inference to precise lexical cues.",
    },
    3: {
        "key_concept": "Regulatory, legal, and technical texts use specialist terminology, Latinate compounds, and inline parenthetical glosses to maintain unambiguous precision and project institutional authority.",
        "golden_rule": "Cross-reference footnotes, legends, and appositive dashes first; where no gloss exists, analyse morphological roots ('non-friable', 'preclude', 'algorithmic') alongside surrounding contrast clues.",
        "examiner_trap": "Offering vague or circular paraphrases of technical vocabulary, or misinterpreting how formal jargon distances a writer from personal blame.",
        "model_criterion": "Band 4 candidates translate complex domain terminology accurately while explaining why the author retains or defines that technical register.",
    },
    4: {
        "key_concept": "In complex documents, presentational hierarchy—banner alerts, typography contrast, callout panels, and imperative lists—controls reader triage, cognitive load, and perceived urgency.",
        "golden_rule": "Connect each presentational choice directly to audience behaviour under pressure (e.g. 'separates statutory deadlines from narrative commentary so busy managers act immediately').",
        "examiner_trap": "Merely cataloguing formatting elements without analysing how typographic prominence shapes meaning or directs selective skimming.",
        "model_criterion": "Band 4 analysis links specific visual-structural devices to both reader usability and the text's communicative authority.",
    },
    5: {
        "key_concept": "Extended reports and briefings deploy executive summaries, comparison matrices, sidebars, and numbered clauses so decision-makers can distinguish overview points from critical compliance detail.",
        "golden_rule": "Evaluate why the editor spatially isolated financial penalties, risk tables, or criteria grids from main prose rather than burying them mid-paragraph.",
        "examiner_trap": "Summarising the data inside a table or sidebar instead of analysing how its structural placement supports rapid cross-referencing and accountability.",
        "model_criterion": "Level 2 marks under L2.11 and L2.16 reward explaining when skimming structural summaries suffices versus when fine detail retrieval is vital.",
    },
    6: {
        "key_concept": "Campaign literature and analytical reports pair photographs, multi-variable charts, and quantified captions to fuse emotional persuasion with statistical credibility.",
        "golden_rule": "Examine the juxtaposition between image and caption/legend: identify what emotion or conflict the visual triggers and how the accompanying numbers or key validate the writer's thesis.",
        "examiner_trap": "Describing an image literally ('it shows cars in traffic') without evaluating how the visual-verbal pairing slants or substantiates the argument.",
        "model_criterion": "Band 4 answers interpret chart legends/captions accurately and explain how visual evidence reinforces explicit or implied textual claims.",
    },
    7: {
        "key_concept": "Level 2 writers orchestrate rhetorical devices—tricolon (rule of three), antithesis, hyperbole, personification, and strategic statistics—to steer reader emotion, ethics, and logical assent.",
        "golden_rule": "Apply the Band 4 analytical triad: (1) name the precise rhetorical device, (2) embed a concise quotation, and (3) evaluate its exact psychological or persuasive impact on the target audience.",
        "examiner_trap": "Generic effect statements ('makes the reader want to read on') or confusing structural layout features with rhetorical language devices.",
        "model_criterion": "Full marks require explaining how specific phrasing manipulates urgency, moral responsibility, or scepticism in context.",
    },
    8: {
        "key_concept": "Sophisticated arguments weave concessions ('Whilst X offers savings...'), counter-claims, and vested commercial or ideological interests beneath an apparently measured surface.",
        "golden_rule": "Interrogate author credentials, funding motives, and omitted counter-evidence: compare adjectives applied to allies ('modern', 'clean') with those targeting critics ('nostalgic', 'crumbling').",
        "examiner_trap": "Treating a writer's rhetorical concession as their core viewpoint, or equating passionate conviction with objective proof.",
        "model_criterion": "Band 4 evaluations trace the full logical arc of an argument while exposing subtle bias and selective evidence.",
    },
    9: {
        "key_concept": "Writer's voice and register vary deliberately across complex sources—shifting between clinical detachment, diplomatic hedging, legalistic defence, biting irony, or indignant appeal.",
        "golden_rule": "Pinpoint exact tonal adjectives ('detached', 'sceptical', 'impassioned', 'conciliatory') and tie them to syntactic evidence such as passive voice, modal verbs, or euphemisms.",
        "examiner_trap": "Writing broad labels like 'formal tone' or 'negative attitude' without quoting the specific lexical or grammatical markers that construct that voice.",
        "model_criterion": "Band 4 responses under L2.19 and L2.17 analyse how register and word choice position the reader toward the subject.",
    },
    10: {
        "key_concept": "Specialist genres—executive briefings, regulatory notices, investigative journalism, and hybrid advertorials—signal authority, restriction levels, and audience expertise through structural conventions.",
        "golden_rule": "Inspect metadata headers ('Classification', 'Prepared for'), subheadings, and closing disclaimers to identify hybrid genres where neutral reporting masks commercial lobbying.",
        "examiner_trap": "Misclassifying multi-contributor forum debates or sponsored policy features as neutral journalistic articles.",
        "model_criterion": "Band 4 analysis links genre architecture directly to institutional authority, target readership expertise, and reading depth.",
    },
    11: {
        "key_concept": "The flagship Level 2 comparison task tests not only WHAT two extended texts argue, but HOW they convey opposing perspectives through evidence type, tone, and rhetorical craft.",
        "golden_rule": "Integrate Text A and Text B continuously within every paragraph using comparative connectives ('whereas', 'conversely', 'in sharp contrast', 'similarly both concede'), balancing quotations equally.",
        "examiner_trap": "Writing two separated summaries (Text A then Text B) or comparing content points while ignoring differences in tone, register, and persuasive technique.",
        "model_criterion": "Top-band responses (5–6 marks) bring together agreements, differences, and stylistic methods seamlessly across both texts.",
    },
    12: {
        "key_concept": "Extended Level 2 texts often operate with dual purposes: a visible primary aim (e.g. advising on energy saving or clinical safety) paired with a secondary institutional or persuasive aim.",
        "golden_rule": "Identify both primary and secondary purposes clearly, linking each to specific textual evidence and explaining how the audience's prior stakes shape vocabulary and calls to action.",
        "examiner_trap": "Stating a bare verb ('to inform') without specifying the dual intent, target demographic, or underlying commercial/policy objective.",
        "model_criterion": "Band 4 answers evaluate how language, structure, and tone are calibrated to achieve layered explicit and implicit purposes.",
    },
}


L2_TASK_A_REPLACEMENTS = {
    1: {
        "marks": "2 Marks",
        "question": (
            "Read this excerpt from a commercial energy supplier brochure:<br>"
            "<em>'Switching to our Emerald Tariff reduced average customer billing disputes by 31% in 2025, proving we operate the UK's most transparent domestic billing department.'</em><br>"
            "Identify <strong>one verifiable factual claim</strong> and <strong>one subjective opinion framed as a conclusion</strong>."
        ),
        "solution_steps": (
            "1. Verifiable fact: 'Switching to our Emerald Tariff reduced average customer billing disputes by 31% in 2025' (measurable audit statistic) [1 Mark].<br>"
            "2. Subjective opinion: 'we operate the UK's most transparent domestic billing department' (superlative value claim not proven by one dispute metric) [1 Mark]."
        ),
        "correct_answer": "Fact: Dispute count dropped by 31% in 2025. | Opinion: Operating 'the UK's most transparent domestic billing department'.",
        "tutor_tip": "Watch for the bridge verb 'proving' — writers often bolt an unverified superlative opinion onto a genuine statistic.",
    },
    2: {
        "marks": "2 Marks",
        "question": (
            "Read this extract from a logistics governance review:<br>"
            "<em>'Expanding overnight dispatch bays seemed commercially astute, yet neighbourhood noise complaints promptly proved a pyrrhic victory for regional management.'</em><br>"
            "Using context clues, explain what the phrase <strong>'a pyrrhic victory'</strong> implies here."
        ),
        "solution_steps": (
            "1. Contrast cue: 'yet neighbourhood noise complaints promptly...' signals an undesirable consequence following apparent success [1 Mark].<br>"
            "2. Meaning: A tactical success whose heavy practical/reputational costs outweigh its operational gains [1 Mark]."
        ),
        "correct_answer": "An achievement that carries such damaging drawbacks (neighbourhood complaints) that the net benefit is undermined or worthless.",
        "tutor_tip": "When an unfamiliar idiom follows 'yet' or 'however', contrast it directly with the positive claim before it.",
    },
    3: {
        "marks": "2 Marks",
        "question": (
            "Read this clause from a civil engineering tender:<br>"
            "<em>'Contractors must ensure non-friable (tightly bound and unlikely to crumble into airborne fibres) cladding panels remain sealed prior to licensed disposal.'</em><br>"
            "Explain the meaning of <strong>'non-friable'</strong> and state why the author provides this technical clarification."
        ),
        "solution_steps": (
            "1. Meaning: Material that is tightly bound and does not crumble easily into loose dust or hazardous fibres [1 Mark].<br>"
            "2. Purpose: Enables procurement officers without hazardous-materials engineering credentials to apply safe handling criteria [1 Mark]."
        ),
        "correct_answer": "Meaning: Solidly bound so it will not crumble into airborne fibres. | Purpose: Ensures non-specialist tender staff understand safety compliance accurately.",
        "tutor_tip": "Look inside parentheses immediately after high-register technical adjectives — official tenders define safety thresholds inline.",
    },
    4: {
        "marks": "2 Marks",
        "question": (
            "Read this structural extract from a municipal flood resilience bulletin:<br>"
            "<strong>AMBER FLOOD WATCH — SEVERN VALLEY CATCHMENT</strong><br>"
            "<em>&squf; Deploy floodgates before 18:00 today &bull; Relocate ground-floor IT servers &bull; Hotline: 0800 555 0149</em><br>"
            "Explain how <strong>two presentational features</strong> here prioritise immediate reader action over background explanation."
        ),
        "solution_steps": (
            "1. Capitalised bold alert heading ('AMBER FLOOD WATCH'): Immediately flags severity and geographic location before reading body prose [1 Mark].<br>"
            "2. Concise imperative bullet points: Strip away narrative fluff so residents isolate time-critical actions in seconds [1 Mark]."
        ),
        "correct_answer": "Uppercase bold warning banner signals instant emergency triage; concise imperative bullets separate urgent protective actions from descriptive prose.",
        "tutor_tip": "Always connect the formatting device to the time pressure of the situation and the reader's cognitive need.",
    },
    5: {
        "marks": "2 Marks",
        "question": (
            "An annual environmental compliance report features a sticky colour-coded sidebar listing <em>'Non-Compliance Financial Penalties (Up to £250,000)'</em> beside its sustainability pledge paragraphs.<br>"
            "Explain <strong>why the editors placed this financial table in a dedicated sidebar</strong> rather than embedding it mid-paragraph."
        ),
        "solution_steps": (
            "1. Contrast & prominence: Physically separates statutory risk metrics from narrative prose so busy directors cannot overlook liability [1 Mark].<br>"
            "2. Fast retrieval: Enables compliance auditors to verify maximum penalty figures at a glance during board review [1 Mark]."
        ),
        "correct_answer": "It visually isolates statutory liability from general commentary so directors notice severe financial risks immediately and can retrieve figures rapidly.",
        "tutor_tip": "At Level 2, examine why layout splits commercial/risk data into separate spatial zones rather than flowing linearly.",
    },
    6: {
        "marks": "2 Marks",
        "question": (
            "A metropolitan cycling infrastructure campaign includes a wide-angle photograph of gridlocked rush-hour traffic beside an infographic showing <em>'140 cars = 112 commuters; 1 protected lane = 650 cyclists/hour'</em>.<br>"
            "Evaluate how the <strong>juxtaposition of photograph and caption data</strong> strengthens the writer's argument."
        ),
        "solution_steps": (
            "1. Emotional friction from image: The gridlock photo triggers frustration with congested car commuting [1 Mark].<br>"
            "2. Logical proof from caption ratios: The quantitative comparison converts emotional frustration into an objective capacity argument favouring protected cycle lanes [1 Mark]."
        ),
        "correct_answer": "The photo evokes visceral frustration with car gridlock, while the numerical caption validates cycle infrastructure as statistically far more space-efficient.",
        "tutor_tip": "High-mark Level 2 visual analysis pairs emotional impact (image) with logical credibility (caption figures).",
    },
    7: {
        "marks": "2 Marks",
        "question": (
            "Read this closing sentence from an agricultural conservation editorial:<br>"
            "<em>'We have drained our wetlands, silenced our hedgerows, and poisoned our chalk streams — how long before the harvest itself refuses to forgive us?'</em><br>"
            "Identify <strong>two rhetorical devices</strong> used and explain their combined persuasive effect."
        ),
        "solution_steps": (
            "1. Tricolon / Rule of Three ('drained... silenced... poisoned...'): Builds cumulative rhythm of ecological guilt and devastation [1 Mark].<br>"
            "2. Rhetorical question & personification ('harvest itself refuses to forgive us?'): Forces readers to confront irreversible moral and economic consequences [1 Mark]."
        ),
        "correct_answer": "Rule of three ('drained... silenced... poisoned') intensifies ecological damage, culminating in a stark rhetorical question/personification provoking moral urgency.",
        "tutor_tip": "Always name specific techniques precisely, quote short phrases, and state what emotional or ethical response is triggered.",
    },
    8: {
        "marks": "2 Marks",
        "question": (
            "Read this column by a commercial property developer:<br>"
            "<em>'Preservation societies cling nostalgically to crumbling Victorian warehouses, blocking modern logistics hubs that would bring 400 clean apprenticeships to disadvantaged suburbs.'</em><br>"
            "Evaluate the writer's <strong>bias</strong> and identify <strong>two loaded lexical choices</strong> used to discredit opponents."
        ),
        "solution_steps": (
            "1. One-sided framing / vested interest: Presents development purely as civic rescue without acknowledging heritage value or local traffic impacts [1 Mark].<br>"
            "2. Loaded vocabulary ('cling nostalgically', 'crumbling'): Frames conservationists as backward-looking obstructors of youth opportunity [1 Mark]."
        ),
        "correct_answer": "Clearly biased towards commercial development; phrases like 'cling nostalgically' and 'crumbling' dismiss heritage concerns while aligning development with apprenticeships.",
        "tutor_tip": "Examine adjectives attached to opponents ('nostalgically', 'crumbling') versus adjectives attached to the writer's proposal ('modern', 'clean').",
    },
    9: {
        "marks": "2 Marks",
        "question": (
            "Read this customer resolution letter:<br>"
            "<em>'Whilst we acknowledge the intermittent disruption caused during software migration, Service Level Agreements clearly preclude consequential compensation for third-party router incompatibility.'</em><br>"
            "Identify the <strong>register and tone</strong> here and explain <strong>one linguistic choice</strong> that distances the company from blame."
        ),
        "solution_steps": (
            "1. Tone/Register: Formal, legalistic, detached, and politely defensive [1 Mark].<br>"
            "2. Euphemistic/impersonal phrasing ('intermittent disruption', 'clearly preclude consequential compensation'): Downplays customer inconvenience while citing contractual immunity [1 Mark]."
        ),
        "correct_answer": "Formal, detached, and contractually defensive; formal terms ('preclude consequential compensation', 'intermittent disruption') minimise fault and shift risk onto contracts.",
        "tutor_tip": "Notice how corporate letters replace emotional verbs ('we broke it') with abstract noun phrases ('intermittent disruption').",
    },
    10: {
        "marks": "2 Marks",
        "question": (
            "Read this opening excerpt:<br>"
            "<em>'EXECUTIVE BRIEFING: Zero-Emission Fleet Transition (2027–2030) | Prepared for: Finance &amp; Estates Committee | Classification: Commercial-in-Confidence'</em><br>"
            "Identify the <strong>specific text type</strong> and explain how <strong>two header conventions</strong> confirm its audience and restriction level."
        ),
        "solution_steps": (
            "1. Text type: Internal corporate policy/executive briefing report [1 Mark].<br>"
            "2. Audience & confidentiality conventions: 'Prepared for: Finance & Estates Committee' defines decision-making board readers, while 'Commercial-in-Confidence' restricts circulation strictly internally [1 Mark]."
        ),
        "correct_answer": "Internal executive briefing report; 'Prepared for: Finance & Estates Committee' identifies senior budget holders and 'Commercial-in-Confidence' denotes restricted circulation.",
        "tutor_tip": "At Level 2, examine metadata lines ('Classification', 'Prepared for') carefully — they pinpoint readership authority and confidentiality.",
    },
    11: {
        "marks": "3 Marks",
        "question": (
            "Compare these opposing viewpoints on automated self-checkout lanes:<br>"
            "<strong>Text A (Supermarket Operations Director):</strong> <em>'Self-checkouts slash peak queue wait times by 44% and free trained colleagues to restock fresh produce aisles faster.'</em><br>"
            "<strong>Text B (Age-Friendly High Street Campaigner):</strong> <em>'Replacing human cashiers with impatient error screens alienates isolated older residents whose sole daily conversation happens at the till.'</em><br>"
            "Compare how the two texts evaluate self-checkouts."
        ),
        "solution_steps": (
            "1. Opposing priorities: Text A prioritises transactional speed and staffing efficiency ('slash peak queue wait times by 44%'), whereas Text B prioritises social inclusion and human contact ('sole daily conversation') [2 Marks].<br>"
            "2. Contrast in method/tone: Text A uses corporate performance statistics, whereas Text B uses empathetic, personified critique ('impatient error screens', 'alienates') [1 Mark]."
        ),
        "correct_answer": "Text A defends self-checkouts using efficiency metrics (44% shorter queues), whereas Text B criticises them for causing social isolation among older shoppers using emotive imagery ('impatient error screens').",
        "tutor_tip": "Explicitly link what each writer values (operational metrics vs community welfare) and how their evidence style differs.",
    },
    12: {
        "marks": "2 Marks",
        "question": (
            "Read this extract from a municipal water utility leaflet:<br>"
            "<em>'Following record summer demand, fitting a free displacement bag inside older toilet cisterns saves 1,200 litres yearly per household — order yours online in 60 seconds before seasonal tariffs review.'</em><br>"
            "Identify both the <strong>primary purpose</strong> and the <strong>secondary purpose</strong> of this extract, supporting each with evidence."
        ),
        "solution_steps": (
            "1. Primary purpose — To advise/persuade action: Encourages residents to install free water-saving kits via incentive ('saves 1,200 litres', 'in 60 seconds') [1 Mark].<br>"
            "2. Secondary purpose — To inform/warn: Contextualises record demand and upcoming seasonal tariff reviews to justify behaviour change [1 Mark]."
        ),
        "correct_answer": "Primary: To persuade/encourage ordering free displacement bags ('saves 1,200 litres', 'in 60 seconds'). | Secondary: To inform residents of record summer demand and looming tariff reviews.",
        "tutor_tip": "Multi-purpose texts often pair an informational backdrop ('record demand') with a friction-free call to action ('in 60 seconds').",
    },
}
