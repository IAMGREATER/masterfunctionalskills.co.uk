/**
 * Master Functional Skills - Video Solution Modal Controller
 * Author: Master Functional Skills / DarkNight
 */

(function () {
  'use strict';

  var _modalScript = document.currentScript || document.querySelector('script[src*="mfs-video-modal.js"]');
  var MODAL_ROOT = (_modalScript && _modalScript.getAttribute('src'))
    ? _modalScript.getAttribute('src').replace(/assets\/js\/mfs-video-modal\.js.*$/, '')
    : '';

  function ensureModalChecksAssets() {
    if (!document.querySelector('link[href*="mfs-video-checks.css"]')) {
      var lk = document.createElement('link');
      lk.rel = 'stylesheet';
      lk.href = MODAL_ROOT + 'assets/css/mfs-video-checks.css?v=20261208a';
      document.head.appendChild(lk);
    }
    if (!window.MfsVideoChecks && !document.querySelector('script[src*="mfs-video-checks.js"]')) {
      var sc = document.createElement('script');
      sc.src = MODAL_ROOT + 'assets/js/mfs-video-checks.js?v=20261208b';
      sc.defer = true;
      document.body.appendChild(sc);
    }
  }

  // Available videos dictionary (slug/topic -> video details)
  // Available videos dictionary (slug/topic -> video details)
  const KNOWN_VIDEOS = {
    'b01-turning-on-mouse-keyboard': {
      ytId: 'Kt2JRjS2Kg4',
      title: "Turning On, Mouse, Touchpad & Keyboard Basics \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-b01-turning-on-mouse-keyboard-poster.jpg"
    },
    'b02-logging-in-forgotten-passwords': {
      ytId: 'vNvcU6ZUlSI',
      title: "Logging In & Forgotten Password Recovery \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-b02-logging-in-forgotten-passwords-poster.jpg"
    },
    'b03-windows-desktop-basic-programmes': {
      ytId: 'oA_lc_5nhHA',
      title: "Windows Desktop, Taskbar & Basic Programmes \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-b03-windows-desktop-basic-programmes-poster.jpg"
    },
    'b04-files-folders-and-file-search': {
      ytId: '0fRH3yEWlY0',
      title: "Creating Folders, Saving Properly & File Search \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-b04-files-folders-and-file-search-poster.jpg"
    },
    'b05-universal-app-functions-shortcuts': {
      ytId: '03mlhu0INp8',
      title: "Universal Shortcuts: Copy, Paste, Undo & Saving PDFs \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-b05-universal-app-functions-shortcuts-poster.jpg"
    },
    'b06-web-search-browsers-online-forms': {
      ytId: 'm_n4R0tZt1M',
      title: "Web Browsers, Safe Searching & Online Forms \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-b06-web-search-browsers-online-forms-poster.jpg"
    },
    'b07-email-attachments-and-everyday-help': {
      ytId: 'IEAQAsoK3Qk',
      title: "Everyday Email, Attachments & Video Calls \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-b07-email-attachments-and-everyday-help-poster.jpg"
    },
    'b08-word-and-libreoffice-writer': {
      ytId: 'WGlWq_pvIyU',
      title: "Word & LibreOffice Writer Practical Guide \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-b08-word-and-libreoffice-writer-poster.jpg"
    },
    'b09-powerpoint-and-libreoffice-impress': {
      ytId: 'aJkvSDxfC8I',
      title: "PowerPoint & LibreOffice Impress Practical Guide \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-b09-powerpoint-and-libreoffice-impress-poster.jpg"
    },
    'b10-excel-and-libreoffice-calc': {
      ytId: '1tcGXTaMCsM',
      title: "Excel & LibreOffice Calc Formulas & Charts Guide \u2022 Masterclass Walkthrough",
      series: "Digital Skills Basics",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-b10-excel-and-libreoffice-calc-poster.jpg"
    },
    'e3-accessibility-display-settings': {
      ytId: 'QNqavChiZrg',
      title: "Display and Accessibility Settings \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-e3-accessibility-display-settings-poster.jpg"
    },
    'e3-combining-images-text': {
      ytId: 'o7oidzEYCRM',
      title: "Inserting and Resizing Images \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-e3-combining-images-text-poster.jpg"
    },
    'e3-connecting-wifi-bluetooth': {
      ytId: 'tQ2t0oGl93g',
      title: "Connecting to Wi-Fi and Bluetooth Networks \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-e3-connecting-wifi-bluetooth-poster.jpg"
    },
    'e3-device-controls-navigation': {
      ytId: '_SLlKR6MQ9o',
      title: "Power, Login and Desktop Navigation \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-e3-device-controls-navigation-poster.jpg"
    },
    'e3-digital-wellbeing-posture': {
      ytId: 'jtS3gJmTfMw',
      title: "Digital Wellbeing, Screen Breaks and Footprints \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-e3-digital-wellbeing-posture-poster.jpg"
    },
    'e3-email-attachments-contacts': {
      ytId: 'QU3YEBrBjQU',
      title: "Email Attachments and Contacts List \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-e3-email-attachments-contacts-poster.jpg"
    },
    'e3-email-compose-reply-forward': {
      ytId: 'GK_Hf3U2sis',
      title: "Composing, Replying and Forwarding Emails \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-e3-email-compose-reply-forward-poster.jpg"
    },
    'e3-formatting-aligning-bullets': {
      ytId: '2uTSL-YfyqQ',
      title: "Document Formatting and Bullet Lists \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-e3-formatting-aligning-bullets-poster.jpg"
    },
    'e3-hardware-software-devices': {
      ytId: 'QOQcsCkN3Zo',
      title: "Hardware, Software and Digital Devices \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-e3-hardware-software-devices-poster.jpg"
    },
    'e3-messaging-video-calls': {
      ytId: '-byAr8-39zI',
      title: "Video Calling and Digital Messaging \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-e3-messaging-video-calls-poster.jpg"
    },
    'e3-online-forms-account-setup': {
      ytId: 'QzcMhulm7kc',
      title: "Filling Online Forms and Account Setup \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-e3-online-forms-account-setup-poster.jpg"
    },
    'e3-online-shopping-booking': {
      ytId: 'QDTSj8ssj4Q',
      title: "Searching, Buying and Booking Services Online \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-e3-online-shopping-booking-poster.jpg"
    },
    'e3-organising-files-folders': {
      ytId: 'nJorII9lHV4',
      title: "Organising Files and Folders \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-e3-organising-files-folders-poster.jpg"
    },
    'e3-passwords-privacy-scams': {
      ytId: 'bOEyf4ArK9U',
      title: "Strong Passwords, Personal Privacy and Scams \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-e3-passwords-privacy-scams-poster.jpg"
    },
    'e3-searching-files-local-cloud': {
      ytId: 'j2Yd9JDf5NA',
      title: "Searching Files and Local vs Cloud Storage \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-e3-searching-files-local-cloud-poster.jpg"
    },
    'e3-spellcheck-proofing-saving': {
      ytId: 'qjha3goU-6o',
      title: "Spellcheck, Proofreading and Saving Files \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-e3-spellcheck-proofing-saving-poster.jpg"
    },
    'e3-spreadsheets-simple-data': {
      ytId: 'VznF64K8Oig',
      title: "Entering Data into Simple Spreadsheets \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-e3-spreadsheets-simple-data-poster.jpg"
    },
    'e3-word-processing-basics': {
      ytId: 'vHvvx-FXTmo',
      title: "Word Processing: Entering Text and Fonts \u2022 Masterclass Walkthrough",
      series: "Digital Skills Entry 3",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-e3-word-processing-basics-poster.jpg"
    },
    'l1-calendar-meeting-scheduling': {
      ytId: 'hOPNC1ms7qI',
      title: "Calendar Management & Meeting Scheduling \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-l1-calendar-meeting-scheduling-poster.jpg"
    },
    'l1-collaborative-tools-cloud-sharing': {
      ytId: 'HGulBsQjqxQ',
      title: "Cloud Sharing, Permissions & Collaboration \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-l1-collaborative-tools-cloud-sharing-poster.jpg"
    },
    'l1-combining-software-pdf-export': {
      ytId: 'laO42uT1Jxw',
      title: "Integrating Applications & PDF Export \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-l1-combining-software-pdf-export-poster.jpg"
    },
    'l1-copyright-plagiarism-dse': {
      ytId: 'ZUYFKIJ4Yl4',
      title: "Copyright, Fair Use, DSE & Ergonomics \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-l1-copyright-plagiarism-dse-poster.jpg"
    },
    'l1-cybersecurity-malware-defence': {
      ytId: 'ULnKQmohkCA',
      title: "Cybersecurity, Malware & Antivirus Defence \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-l1-cybersecurity-malware-defence-poster.jpg"
    },
    'l1-data-visualisation-charts': {
      ytId: '0fGreTlTKeg',
      title: "Charts & Data Visualisation \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-l1-data-visualisation-charts-poster.jpg"
    },
    'l1-evaluating-online-services': {
      ytId: 'em3yWuS736M',
      title: "Evaluating Online Services & Information \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-l1-evaluating-online-services-poster.jpg"
    },
    'l1-file-compression-zipping': {
      ytId: 'pf_hVP_vzlA',
      title: "File Compression & Archiving (ZIP) \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-l1-file-compression-zipping-poster.jpg"
    },
    'l1-multi-factor-authentication-banking': {
      ytId: 'yrdq8eEhKJw',
      title: "Multi-Factor Authentication & Online Banking \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-l1-multi-factor-authentication-banking-poster.jpg"
    },
    'l1-network-connections-security': {
      ytId: 'ef0AThP4xJw',
      title: "Network Security & Public Wi-Fi Risks \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-l1-network-connections-security-poster.jpg"
    },
    'l1-portal-uploads-customer-support': {
      ytId: 'rs48DUaanWM',
      title: "Document Uploads & Digital Support Portals \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Emma",
      poster: "assets/img/posters/dfs-l1-portal-uploads-customer-support-poster.jpg"
    },
    'l1-presentations-multimedia': {
      ytId: 'JRe91tIvpKg',
      title: "Designing Digital Presentations & Slide Design \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Subi",
      poster: "assets/img/posters/dfs-l1-presentations-multimedia-poster.jpg"
    },
    'l1-uk-gdpr-data-protection-privacy': {
      ytId: 'e7ckC6NhGxI',
      title: "UK GDPR, Privacy & Digital Footprints \u2022 Masterclass Walkthrough",
      series: "Digital Skills Level 1",
      tutor: "Tutor Sonya",
      poster: "assets/img/posters/dfs-l1-uk-gdpr-data-protection-privacy-poster.jpg"
    },
    'dfs-spreadsheet-formatting-charts-if-logic': {
      ytId: 'glg4XJU6dVg',
      title: "Conditional Formatting, Charts & =IF Logic \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/dfs-spreadsheet-formatting-charts-if-logic-poster.jpg'
    },
    'dfs-file-hierarchies-search-cloud-backups': {
      ytId: 'C60EI5sFyqU',
      title: "Folders, File Search & Cloud Backups \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/dfs-file-hierarchies-search-cloud-backups-poster.jpg'
    },
    'dfs-accessibility-troubleshooting-software': {
      ytId: 'Re2-34Nk_JQ',
      title: "Accessibility, Troubleshooting & Software \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/dfs-accessibility-troubleshooting-software-poster.jpg'
    },
    'dfs-phishing-mfa-passwords-gdpr': {
      ytId: 'VAm6Mz8n5AE',
      title: "Phishing, MFA, Passwords & UK GDPR \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/dfs-phishing-mfa-passwords-gdpr-poster.jpg'
    },
    'dfs-email-etiquette-cc-bcc-attachments': {
      ytId: 'SYNaaP0fAOY',
      title: "Email Etiquette, CC, BCC & Attachments \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/dfs-email-etiquette-cc-bcc-attachments-poster.jpg'
    },
    'lists-tally-charts-and-line-graphs': {
      ytId: 'xN0ngd3-A6s',
      title: "Lists, Tally Charts & Line Graphs \u2022 Masterclass Walkthrough",
      series: 'Open Awards, Edexcel & City & Guilds Maths Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/lists-tally-charts-and-line-graphs-poster.jpg'
    },
    'multiplying-dividing-10-100-1000': {
      ytId: 'FjfHnx6M__A',
      title: "Multiplying & Dividing by 10, 100, 1,000 \u2022 Masterclass Walkthrough",
      series: 'Open Awards, Edexcel & City & Guilds Maths Level 1',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/multiplying-dividing-10-100-1000-sonya-poster.jpg'
    },
    'square-numbers': {
      ytId: '_ZiEICir0YE',
      title: "Square Numbers \u2022 Masterclass Walkthrough",
      series: 'Open Awards, Edexcel & City & Guilds Maths Level 1',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/square-numbers-emma-poster.jpg'
    },
    'everyday-scales-thermometers-and-timetables': {
      ytId: '8hIgzw9Q2xQ',
      title: "Scales, Thermometers & Timetables \u2022 Masterclass Walkthrough",
      series: 'Open Awards, Edexcel & City & Guilds Maths Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/everyday-scales-thermometers-and-timetables-poster.jpg'
    },
    'number-patterns-and-sequences': {
      ytId: 'IvQtp2pQcqo',
      title: "Number Patterns & Sequences \u2022 Masterclass Walkthrough",
      series: 'Open Awards, Edexcel & City & Guilds Maths Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/number-patterns-and-sequences-poster.jpg'
    },
    'dfs-onscreen-exam-strategy': {
      ytId: 'v_EoBPGRnKA',
      title: "Digital Skills Onscreen Exam Tips: Part A & Part B \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/dfs-onscreen-exam-strategy-poster.jpg'
    },
    'dfs-files-folders-cloud-security': {
      ytId: 'XytycIGeOdg',
      title: "Files, Folders, Cloud Storage & Cybersecurity \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/dfs-files-folders-cloud-security-poster.jpg'
    },
    'dfs-word-processing-layout-formatting': {
      ytId: 'z_GFG2NbtSE',
      title: "Word Processing, Document Layout & Formatting \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/dfs-word-processing-layout-formatting-poster.jpg'
    },
    'dfs-spreadsheets-formulas-charts': {
      ytId: '6hTVV6GgayQ',
      title: "Spreadsheets, Formulas (=SUM, =AVERAGE) & Charts \u2022 Masterclass Walkthrough",
      series: 'Digital Skills (Entry 3 & Level 1)',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/dfs-spreadsheets-formulas-charts-poster.jpg'
    },
    'english-slc-exam-checklist': {
      ytId: 'Zw-0pR_aTR8',
      title: "Speaking & Listening Exam Guide \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/slc-the-exam-poster.jpg'
    },
    'english-slc-discussion': {
      ytId: 'rHXKI7uGb6M',
      title: "Speaking Task 2: Group Discussion & Taking Turns \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/slc-discussion-poster.jpg'
    },
    'english-slc-presentation': {
      ytId: '7HIEJWngLVg',
      title: "Speaking Task 1: Giving a Talk & Answering Questions \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/slc-presentation-poster.jpg'
    },
    'english-proofreading-exam': {
      ytId: '2prD1I9I32U',
      title: "Proofreading, Finalising & Writing Exam Tips \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/writing-fantastic-finalising-poster.jpg'
    },
    'english-spelling-homophones': {
      ytId: '0vWBiLcl8VY',
      title: "Tricky Spelling Rules & Homophone Traps \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/writing-spelling-poster.jpg'
    },
    'english-tenses-voice': {
      ytId: 'mNxrOOFoM8Y',
      title: "Tense Consistency & Active vs Passive Voice \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/writing-tenses-poster.jpg'
    },
    'english-grammar-sentences': {
      ytId: 'kAsBOzSxLCM',
      title: "Grammar, Complex Sentences & Agreement \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/writing-grammar-poster.jpg'
    },
    'english-paragraphing-cohesion': {
      ytId: 'NBVRDZXLLN0',
      title: "Paragraphs & Linking Words \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/writing-organisational-markers-poster.jpg'
    },
    'english-formal-reports-reviews': {
      ytId: 'eOAiwz11h1U',
      title: "Formal Reports & Balanced Reviews \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/reports-and-reviews-poster.jpg'
    },
    'english-articles-blogs': {
      ytId: 'j5v-cS-pmWo',
      title: "Articles & Blogs: Headlines, Hooks & Persuasion \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/articles-and-blogs-poster.jpg'
    },
    'english-workplace-emails': {
      ytId: 'lH37b3G_60Y',
      title: "Workplace Emails, Clarity & Professional Tone \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/writing-communicating-poster.jpg'
    },
    'english-formal-letters': {
      ytId: '29IHuQnA1nQ',
      title: "Formal Letters: Layout & Sign-Offs \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/formal-letters-poster.jpg'
    },
    'english-planning-paf-audience': {
      ytId: 'jMcU-HTuScU',
      title: "Planning Your Answer: Audience, Purpose & Context \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/writing-planning-your-answer-poster.jpg'
    },
    'english-reading-exam-strategy': {
      ytId: 'R095wFbfCh4',
      title: "Level 2 Reading Exam Tips & Timing \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/reading-the-exam-poster.jpg'
    },
    'english-point-of-view-argument': {
      ytId: 't36ZXYZAYxE',
      title: "Point of View & Line of Argument \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/reading-point-of-view-and-line-of-argument-poster.jpg'
    },
    'english-styles-tone-voice': {
      ytId: 'FpXxApOdFqA',
      title: "Styles of Writing, Tone & Voice \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/reading-styles-of-writing-and-voice-poster.jpg'
    },
    'english-fact-opinion-bias': {
      ytId: 'UyRmjiROkK4',
      title: "Fact, Opinion & Detecting Bias \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/reading-fact-or-opinion-poster.jpg'
    },
    'english-language-rhetorical': {
      ytId: '4Gj0L4fm29o',
      title: "Language Features & Rhetorical Devices \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/reading-language-features-poster.jpg'
    },
    'english-presentational-layout': {
      ytId: 'IsSN7y4u70s',
      title: "Presentational Features, Layout & Images \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/reading-presentational-features-poster.jpg'
    },
    'english-implied-meaning-vocab': {
      ytId: 'Ef0p2AkL2mk',
      title: "Implied Meaning & Specialist Vocabulary \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/reading-meaning-poster.jpg'
    },
    'english-writers-purpose-text-types': {
      ytId: 'mOhRbMKOhZA',
      title: "Main Purpose & Text Types \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/reading-why-do-writers-write-poster.jpg'
    },
    'english-navigating-sources': {
      ytId: 'pbXVaLg--Lw',
      title: "Skimming, Scanning & Navigating Sources \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/types-of-and-navigating-sources-poster.jpg'
    },
    'english-punctuation-semicolons': {
      ytId: 'j1_sSwvWslU',
      title: "Punctuation, Semicolons & Apostrophes \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/writing-perfecting-your-punctuation-poster.jpg'
    },
    'english-writing-formats': {
      ytId: 'JcOhdydyQ5U',
      title: "Writing Formats & PAF Method \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/writing-formats-poster.jpg'
    },
    'english-comparing-texts': {
      ytId: '5BPKR3eNEzU',
      title: "Comparing Texts & Perspectives \u2022 Masterclass Walkthrough",
      series: 'Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/comparing-texts-poster.jpg'
    },
    // Topic Masterclasses (Level 2 Maths)
    'numbers-and-place-value': {
      ytId: '7OxoAc_Vo2M',
      title: 'Numbers and Place Value • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Sonya',
      localVideo: 'assets/video/sonya-numbers-and-place-value-walkthrough.mp4',
      poster: 'assets/img/numbers-place-value-sonya-poster.png',
      companionSlug: 'ordering-numbers',
      companionLabel: 'Next: Ordering Numbers (Subi)'
    },
    'numbers and place value': {
      ytId: 'C9_AJBjEngY',
      title: 'Numbers and Place Value • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Sonya',
      localVideo: 'assets/video/sonya-numbers-and-place-value-walkthrough.mp4',
      poster: 'assets/img/numbers-place-value-sonya-poster.png',
      companionSlug: 'ordering-numbers',
      companionLabel: 'Next: Ordering Numbers (Subi)'
    },
    'ordering-numbers': {
      ytId: 'C9_AJBjEngY',
      title: 'Ordering Numbers • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      localVideo: 'assets/video/subi-ordering-numbers-walkthrough.mp4',
      poster: 'assets/img/ordering-numbers-subi-poster.png',
      companionSlug: 'addition-and-subtraction',
      companionLabel: 'Next: Addition & Subtraction (Emma)'
    },
    'ordering numbers': {
      ytId: 'MLaOIS6g8nA',
      title: 'Ordering Numbers • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      localVideo: 'assets/video/subi-ordering-numbers-walkthrough.mp4',
      poster: 'assets/img/ordering-numbers-subi-poster.png',
      companionSlug: 'addition-and-subtraction',
      companionLabel: 'Next: Addition & Subtraction (Emma)'
    },
    'addition-and-subtraction': {
      ytId: 'MLaOIS6g8nA',
      title: 'Addition and Subtraction • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Emma',
      localVideo: 'assets/video/emma-addition-subtraction-walkthrough.mp4',
      poster: 'assets/img/addition-subtraction-emma-poster.png',
      companionSlug: 'multiplication',
      companionLabel: 'Next: Multiplication (Sonya)'
    },
    'addition and subtraction': {
      ytId: 'fSvI3tcbuFM',
      title: 'Addition and Subtraction • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Emma',
      localVideo: 'assets/video/emma-addition-subtraction-walkthrough.mp4',
      poster: 'assets/img/addition-subtraction-emma-poster.png',
      companionSlug: 'multiplication',
      companionLabel: 'Next: Multiplication (Sonya)'
    },
    'multiplication': {
      ytId: 'fSvI3tcbuFM',
      title: 'Multiplication (Whole Numbers & Decimals) • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Sonya',
      localVideo: 'assets/video/sonya-multiplication-walkthrough.mp4',
      poster: 'assets/img/multiplication-sonya-poster.png',
      companionSlug: 'division',
      companionLabel: 'Next: Division (Subi)'
    },
    'functional-skills-multiplication': {
      ytId: 'fSvI3tcbuFM',
      title: 'Multiplication (Whole Numbers & Decimals) • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Sonya',
      localVideo: 'assets/video/sonya-multiplication-walkthrough.mp4',
      poster: 'assets/img/multiplication-sonya-poster.png',
      companionSlug: 'division',
      companionLabel: 'Next: Division (Subi)'
    },
    'division': {
      ytId: 'KgmLOcQFO7o',
      title: 'Division & Remainders • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      localVideo: 'assets/video/subi-division-and-remainders-walkthrough.mp4',
      poster: 'assets/img/division-subi-poster.png',
      companionSlug: 'bidmas',
      companionLabel: 'Next: BIDMAS (Emma)'
    },
    'functional-skills-division': {
      ytId: 'KgmLOcQFO7o',
      title: 'Division & Remainders • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      localVideo: 'assets/video/subi-division-and-remainders-walkthrough.mp4',
      poster: 'assets/img/division-subi-poster.png',
      companionSlug: 'bidmas',
      companionLabel: 'Next: BIDMAS (Emma)'
    },
    'bidmas': {
      ytId: 'M8xby9pIgKI',
      title: 'Order of Operations (BIDMAS) • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Emma',
      localVideo: 'assets/video/emma-bidmas-walkthrough.mp4',
      poster: 'assets/img/bidmas-emma-poster.png',
      companionSlug: 'division',
      companionLabel: 'Prev: Division (Subi)'
    },
    'functional-skills-bidmas': {
      ytId: 'M8xby9pIgKI',
      title: 'Order of Operations (BIDMAS) • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Emma',
      localVideo: 'assets/video/emma-bidmas-walkthrough.mp4',
      poster: 'assets/img/bidmas-emma-poster.png',
      companionSlug: 'division',
      companionLabel: 'Prev: Division (Subi)'
    },
    'order of operations': {
      ytId: 'M8xby9pIgKI',
      title: 'Order of Operations (BIDMAS) • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Emma',
      localVideo: 'assets/video/emma-bidmas-walkthrough.mp4',
      poster: 'assets/img/bidmas-emma-poster.png',
      companionSlug: 'division',
      companionLabel: 'Prev: Division (Subi)'
    },

    
    // --- 33 NEW LEVEL 2 MATHS TOPIC MASTERCLASSES ---
    '3d-shapes-and-nets': {
      ytId: 'rWreCK8LeV0',
      title: "3D Shapes, Nets and Plans \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-3d-shapes-and-nets-walkthrough.mp4',
      poster: 'assets/img/3d-shapes-and-nets-sonya-poster.png',
      companionSlug: '3d-shapes-and-nets',
      companionLabel: "3D Shapes and Nets"
    },
    "3d shapes and nets": {
      ytId: 'rWreCK8LeV0',
      title: "3D Shapes, Nets and Plans \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-3d-shapes-and-nets-walkthrough.mp4',
      poster: 'assets/img/3d-shapes-and-nets-sonya-poster.png',
      companionSlug: '3d-shapes-and-nets',
      companionLabel: "3D Shapes and Nets"
    },
    'angles-and-parallel-lines': {
      ytId: '_AMWPPsjdxk',
      title: "Angles in 2D Shapes & Parallel Lines \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-angles-and-parallel-lines-walkthrough.mp4',
      poster: 'assets/img/angles-and-parallel-lines-subi-poster.png',
      companionSlug: 'angles-and-parallel-lines',
      companionLabel: "Angles in 2D Shapes & Parallel Lines"
    },
    "angles, bearings and pythagoras": {
      ytId: '_AMWPPsjdxk',
      title: "Angles in 2D Shapes & Parallel Lines \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-angles-and-parallel-lines-walkthrough.mp4',
      poster: 'assets/img/angles-and-parallel-lines-subi-poster.png',
      companionSlug: 'angles-and-parallel-lines',
      companionLabel: "Angles in 2D Shapes & Parallel Lines"
    },
    'area': {
      ytId: 'HRkH4sw-G5o',
      title: "Area of 2D and Compound Shapes \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-area-walkthrough.mp4',
      poster: 'assets/img/area-subi-poster.png',
      companionSlug: 'area',
      companionLabel: "Area of 2D and Compound Shapes"
    },
    "area of 2d and compound shapes": {
      ytId: 'HRkH4sw-G5o',
      title: "Area of 2D and Compound Shapes \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-area-walkthrough.mp4',
      poster: 'assets/img/area-subi-poster.png',
      companionSlug: 'area',
      companionLabel: "Area of 2D and Compound Shapes"
    },
    'averages-and-spread': {
      ytId: 'HfkWe1vFavs',
      title: "Averages and Spread \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-averages-and-spread-walkthrough.mp4',
      poster: 'assets/img/averages-and-spread-sonya-poster.png',
      companionSlug: 'averages-and-spread',
      companionLabel: "Averages and Spread (Mean, Median, Mode, Range)"
    },
    "averages and spread (mean, median, mode, range)": {
      ytId: 'HfkWe1vFavs',
      title: "Averages and Spread \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-averages-and-spread-walkthrough.mp4',
      poster: 'assets/img/averages-and-spread-sonya-poster.png',
      companionSlug: 'averages-and-spread',
      companionLabel: "Averages and Spread (Mean, Median, Mode, Range)"
    },
    'bar-charts-and-pie-charts': {
      ytId: '7WK6zIj-whI',
      title: "Bar Charts and Pie Charts \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-bar-charts-and-pie-charts-walkthrough.mp4',
      poster: 'assets/img/bar-charts-and-pie-charts-emma-poster.png',
      companionSlug: 'bar-charts-and-pie-charts',
      companionLabel: "Bar Charts and Pie Charts"
    },
    "bar charts and pie charts": {
      ytId: '7WK6zIj-whI',
      title: "Bar Charts and Pie Charts \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-bar-charts-and-pie-charts-walkthrough.mp4',
      poster: 'assets/img/bar-charts-and-pie-charts-emma-poster.png',
      companionSlug: 'bar-charts-and-pie-charts',
      companionLabel: "Bar Charts and Pie Charts"
    },
    'bearings': {
      ytId: 'a4u1toEYPMs',
      title: "Bearings and 3-Figure Directions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-bearings-walkthrough.mp4',
      poster: 'assets/img/bearings-emma-poster.png',
      companionSlug: 'bearings',
      companionLabel: "Bearings and Navigation"
    },
    "bearings and navigation": {
      ytId: 'a4u1toEYPMs',
      title: "Bearings and 3-Figure Directions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-bearings-walkthrough.mp4',
      poster: 'assets/img/bearings-emma-poster.png',
      companionSlug: 'bearings',
      companionLabel: "Bearings and Navigation"
    },
    'coordinates-and-midpoints': {
      ytId: 'jmqLi2rAec0',
      title: "2D Coordinates & Midpoints \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-coordinates-and-midpoints-walkthrough.mp4',
      poster: 'assets/img/coordinates-and-midpoints-sonya-poster.png',
      companionSlug: 'coordinates-and-midpoints',
      companionLabel: "2D Coordinates & Midpoints"
    },
    "coordinates and transformations": {
      ytId: 'jmqLi2rAec0',
      title: "2D Coordinates & Midpoints \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-coordinates-and-midpoints-walkthrough.mp4',
      poster: 'assets/img/coordinates-and-midpoints-sonya-poster.png',
      companionSlug: 'coordinates-and-midpoints',
      companionLabel: "2D Coordinates & Midpoints"
    },
    'currency-conversion': {
      ytId: 'm52PBfFXbtY',
      title: "Currency Conversion & Exchange Rates \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-currency-conversion-walkthrough.mp4',
      poster: 'assets/img/currency-conversion-subi-poster.png',
      companionSlug: 'currency-conversion',
      companionLabel: "Currency Conversion & Exchange Rates"
    },
    "currency conversion and exchange rates": {
      ytId: 'm52PBfFXbtY',
      title: "Currency Conversion & Exchange Rates \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-currency-conversion-walkthrough.mp4',
      poster: 'assets/img/currency-conversion-subi-poster.png',
      companionSlug: 'currency-conversion',
      companionLabel: "Currency Conversion & Exchange Rates"
    },
    'decimals': {
      ytId: 'tbo7GceKRP0',
      title: "Decimals Guide \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-decimals-walkthrough.mp4',
      poster: 'assets/img/decimals-subi-poster.png',
      companionSlug: 'decimals',
      companionLabel: "Decimals (Arithmetic & Place Value)"
    },
    "decimals (arithmetic and place value)": {
      ytId: 'tbo7GceKRP0',
      title: "Decimals Guide \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-decimals-walkthrough.mp4',
      poster: 'assets/img/decimals-subi-poster.png',
      companionSlug: 'decimals',
      companionLabel: "Decimals (Arithmetic & Place Value)"
    },
    'density-mass-and-volume': {
      ytId: 'NBOOPBtb1qI',
      title: "Density, Mass and Volume \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-density-mass-and-volume-walkthrough.mp4',
      poster: 'assets/img/density-mass-and-volume-sonya-poster.png',
      companionSlug: 'density-mass-and-volume',
      companionLabel: "Density, Mass and Volume"
    },
    "density, mass and volume": {
      ytId: 'NBOOPBtb1qI',
      title: "Density, Mass and Volume \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-density-mass-and-volume-walkthrough.mp4',
      poster: 'assets/img/density-mass-and-volume-sonya-poster.png',
      companionSlug: 'density-mass-and-volume',
      companionLabel: "Density, Mass and Volume"
    },
    'fdp-conversions': {
      ytId: 'TSJztzuKyDw',
      title: "FDP Conversions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-fdp-conversions-walkthrough.mp4',
      poster: 'assets/img/fdp-conversions-subi-poster.png',
      companionSlug: 'fdp-conversions',
      companionLabel: "FDP Conversions (Fractions, Decimals, Percentages)"
    },
    "fdp conversions (fractions, decimals, percentages)": {
      ytId: 'TSJztzuKyDw',
      title: "FDP Conversions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-fdp-conversions-walkthrough.mp4',
      poster: 'assets/img/fdp-conversions-subi-poster.png',
      companionSlug: 'fdp-conversions',
      companionLabel: "FDP Conversions (Fractions, Decimals, Percentages)"
    },
    'formulas': {
      ytId: 'wuYqkW29YGs',
      title: "Formulas and Substitution \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-formulas-walkthrough.mp4',
      poster: 'assets/img/formulas-subi-poster.png',
      companionSlug: 'formulas',
      companionLabel: "Formulas and Substitution"
    },
    "formulas and substitution": {
      ytId: 'wuYqkW29YGs',
      title: "Formulas and Substitution \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-formulas-walkthrough.mp4',
      poster: 'assets/img/formulas-subi-poster.png',
      companionSlug: 'formulas',
      companionLabel: "Formulas and Substitution"
    },
    'fractions': {
      ytId: 'CB2CJkT-VvQ',
      title: "Fractions Arithmetic & Word Problems \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-fractions-walkthrough.mp4',
      poster: 'assets/img/fractions-sonya-poster.png',
      companionSlug: 'fractions',
      companionLabel: "Fractions (Arithmetic & Simplifying)"
    },
    "fractions (arithmetic and simplifying)": {
      ytId: 'CB2CJkT-VvQ',
      title: "Fractions Arithmetic & Word Problems \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-fractions-walkthrough.mp4',
      poster: 'assets/img/fractions-sonya-poster.png',
      companionSlug: 'fractions',
      companionLabel: "Fractions (Arithmetic & Simplifying)"
    },
    'fractions-of-amounts': {
      ytId: '_fNCpPwCBJ4',
      title: "Fractions of Amounts & Reverse Fractions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-fractions-of-amounts-walkthrough.mp4',
      poster: 'assets/img/fractions-of-amounts-emma-poster.png',
      companionSlug: 'fractions-of-amounts',
      companionLabel: "Fractions of Amounts and Reverse Fractions"
    },
    "fractions of amounts and reverse fractions": {
      ytId: '_fNCpPwCBJ4',
      title: "Fractions of Amounts & Reverse Fractions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-fractions-of-amounts-walkthrough.mp4',
      poster: 'assets/img/fractions-of-amounts-emma-poster.png',
      companionSlug: 'fractions-of-amounts',
      companionLabel: "Fractions of Amounts and Reverse Fractions"
    },
    'frequency-and-two-way-tables': {
      ytId: '-WAcWo14nmE',
      title: "Frequency & Two-Way Tables \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-frequency-and-two-way-tables-walkthrough.mp4',
      poster: 'assets/img/frequency-and-two-way-tables-subi-poster.png',
      companionSlug: 'frequency-and-two-way-tables',
      companionLabel: "Frequency & Two-Way Tables"
    },
    "frequency and two-way tables": {
      ytId: '-WAcWo14nmE',
      title: "Frequency & Two-Way Tables \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-frequency-and-two-way-tables-walkthrough.mp4',
      poster: 'assets/img/frequency-and-two-way-tables-subi-poster.png',
      companionSlug: 'frequency-and-two-way-tables',
      companionLabel: "Frequency & Two-Way Tables"
    },
    'percentages': {
      ytId: 'X6IBIuuwOB8',
      title: "Percentages of Amounts \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-percentages-walkthrough.mp4',
      poster: 'assets/img/percentages-sonya-poster.png',
      companionSlug: 'percentages',
      companionLabel: "Percentages of Amounts"
    },
    "percentages of amounts": {
      ytId: 'X6IBIuuwOB8',
      title: "Percentages of Amounts \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-percentages-walkthrough.mp4',
      poster: 'assets/img/percentages-sonya-poster.png',
      companionSlug: 'percentages',
      companionLabel: "Percentages of Amounts"
    },
    'percentages-and-percentage-change': {
      ytId: 'CVKJ1u0fX7g',
      title: "Percentages & Percentage Change \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-percentages-and-percentage-change-walkthrough.mp4',
      poster: 'assets/img/percentages-and-percentage-change-sonya-poster.png',
      companionSlug: 'percentages-and-percentage-change',
      companionLabel: "Percentages & Percentage Change"
    },
    "percentages and percentage change": {
      ytId: 'CVKJ1u0fX7g',
      title: "Percentages & Percentage Change \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-percentages-and-percentage-change-walkthrough.mp4',
      poster: 'assets/img/percentages-and-percentage-change-sonya-poster.png',
      companionSlug: 'percentages-and-percentage-change',
      companionLabel: "Percentages & Percentage Change"
    },
    'perimeter-area-and-composite-plans': {
      ytId: 'tvwssr-6ovc',
      title: "Perimeter, Area & Composite Plans \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-perimeter-area-and-composite-plans-walkthrough.mp4',
      poster: 'assets/img/perimeter-area-and-composite-plans-emma-poster.png',
      companionSlug: 'perimeter-area-and-composite-plans',
      companionLabel: "Perimeter, Area & Composite Plans"
    },
    "perimeter, area and composite plans": {
      ytId: 'tvwssr-6ovc',
      title: "Perimeter, Area & Composite Plans \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-perimeter-area-and-composite-plans-walkthrough.mp4',
      poster: 'assets/img/perimeter-area-and-composite-plans-emma-poster.png',
      companionSlug: 'perimeter-area-and-composite-plans',
      companionLabel: "Perimeter, Area & Composite Plans"
    },
    'perimeter': {
      ytId: 'kS_VICCQmts',
      title: "Perimeter & Circumference \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-perimeter-walkthrough.mp4',
      poster: 'assets/img/perimeter-sonya-poster.png',
      companionSlug: 'perimeter',
      companionLabel: "Perimeter of 2D Shapes & Circumference"
    },
    "perimeter of 2d shapes and circumference": {
      ytId: 'kS_VICCQmts',
      title: "Perimeter & Circumference \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-perimeter-walkthrough.mp4',
      poster: 'assets/img/perimeter-sonya-poster.png',
      companionSlug: 'perimeter',
      companionLabel: "Perimeter of 2D Shapes & Circumference"
    },
    'probability-trees': {
      ytId: 'SBbXGn8pbRQ',
      title: "Probability Trees & Combined Events \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-probability-trees-walkthrough.mp4',
      poster: 'assets/img/probability-trees-emma-poster.png',
      companionSlug: 'probability-trees',
      companionLabel: "Probability Trees & Combined Events"
    },
    "probability trees and combined events": {
      ytId: 'SBbXGn8pbRQ',
      title: "Probability Trees & Combined Events \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-probability-trees-walkthrough.mp4',
      poster: 'assets/img/probability-trees-emma-poster.png',
      companionSlug: 'probability-trees',
      companionLabel: "Probability Trees & Combined Events"
    },
    'probability-and-expected-frequency': {
      ytId: 'EXYn4IiqfyI',
      title: "Probability & Expected Frequency \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-probability-and-expected-frequency-walkthrough.mp4',
      poster: 'assets/img/probability-and-expected-frequency-subi-poster.png',
      companionSlug: 'probability-and-expected-frequency',
      companionLabel: "Probability & Expected Frequency"
    },
    "probability and expected frequency": {
      ytId: 'EXYn4IiqfyI',
      title: "Probability & Expected Frequency \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-probability-and-expected-frequency-walkthrough.mp4',
      poster: 'assets/img/probability-and-expected-frequency-subi-poster.png',
      companionSlug: 'probability-and-expected-frequency',
      companionLabel: "Probability & Expected Frequency"
    },
    'proportion': {
      ytId: 'wtcxrEzrmf0',
      title: "Direct & Inverse Proportion \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-proportion-walkthrough.mp4',
      poster: 'assets/img/proportion-sonya-poster.png',
      companionSlug: 'proportion',
      companionLabel: "Direct & Inverse Proportion"
    },
    "direct and inverse proportion": {
      ytId: 'wtcxrEzrmf0',
      title: "Direct & Inverse Proportion \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-proportion-walkthrough.mp4',
      poster: 'assets/img/proportion-sonya-poster.png',
      companionSlug: 'proportion',
      companionLabel: "Direct & Inverse Proportion"
    },
    'ratio': {
      ytId: 'vz4jL-nXXLM',
      title: "Ratio Guide \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-ratio-walkthrough.mp4',
      poster: 'assets/img/ratio-emma-poster.png',
      companionSlug: 'ratio',
      companionLabel: "Ratio (Sharing & Simplifying)"
    },
    "ratio (sharing and simplifying)": {
      ytId: 'vz4jL-nXXLM',
      title: "Ratio Guide \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-ratio-walkthrough.mp4',
      poster: 'assets/img/ratio-emma-poster.png',
      companionSlug: 'ratio',
      companionLabel: "Ratio (Sharing & Simplifying)"
    },
    'ratio-and-direct-proportion': {
      ytId: 'rhP7I4BDrig',
      title: "Ratio & Direct Proportion \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-ratio-and-direct-proportion-walkthrough.mp4',
      poster: 'assets/img/ratio-and-direct-proportion-sonya-poster.png',
      companionSlug: 'ratio-and-direct-proportion',
      companionLabel: "Ratio and Direct Proportion Applications"
    },
    "ratio and direct proportion applications": {
      ytId: 'rhP7I4BDrig',
      title: "Ratio & Direct Proportion \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-ratio-and-direct-proportion-walkthrough.mp4',
      poster: 'assets/img/ratio-and-direct-proportion-sonya-poster.png',
      companionSlug: 'ratio-and-direct-proportion',
      companionLabel: "Ratio and Direct Proportion Applications"
    },
    'rounding-and-estimating': {
      ytId: 'mr4j0ce6JEI',
      title: "Rounding and Estimating \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-rounding-and-estimating-walkthrough.mp4',
      poster: 'assets/img/rounding-and-estimating-emma-poster.png',
      companionSlug: 'rounding-and-estimating',
      companionLabel: "Rounding and Estimating"
    },
    "rounding and estimating": {
      ytId: 'mr4j0ce6JEI',
      title: "Rounding and Estimating \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-rounding-and-estimating-walkthrough.mp4',
      poster: 'assets/img/rounding-and-estimating-emma-poster.png',
      companionSlug: 'rounding-and-estimating',
      companionLabel: "Rounding and Estimating"
    },
    'scale-drawings': {
      ytId: 'd0VHR7jSo8s',
      title: "Maps and Scale Drawings \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-scale-drawings-walkthrough.mp4',
      poster: 'assets/img/scale-drawings-subi-poster.png',
      companionSlug: 'scale-drawings',
      companionLabel: "Maps and Scale Drawings"
    },
    "maps and scale drawings": {
      ytId: 'd0VHR7jSo8s',
      title: "Maps and Scale Drawings \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-scale-drawings-walkthrough.mp4',
      poster: 'assets/img/scale-drawings-subi-poster.png',
      companionSlug: 'scale-drawings',
      companionLabel: "Maps and Scale Drawings"
    },
    'scatter-graphs-and-correlation': {
      ytId: '7Bji70KoGxY',
      title: "Scatter Graphs and Correlation \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-scatter-graphs-and-correlation-walkthrough.mp4',
      poster: 'assets/img/scatter-graphs-and-correlation-sonya-poster.png',
      companionSlug: 'scatter-graphs-and-correlation',
      companionLabel: "Scatter Graphs and Correlation"
    },
    "scatter graphs and correlation": {
      ytId: '7Bji70KoGxY',
      title: "Scatter Graphs and Correlation \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Sonya",
      localVideo: 'assets/video/sonya-scatter-graphs-and-correlation-walkthrough.mp4',
      poster: 'assets/img/scatter-graphs-and-correlation-sonya-poster.png',
      companionSlug: 'scatter-graphs-and-correlation',
      companionLabel: "Scatter Graphs and Correlation"
    },
    'simple-and-compound-interest': {
      ytId: 'WloQQO_USZ4',
      title: "Simple and Compound Interest \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-simple-and-compound-interest-walkthrough.mp4',
      poster: 'assets/img/simple-and-compound-interest-subi-poster.png',
      companionSlug: 'simple-and-compound-interest',
      companionLabel: "Simple and Compound Interest"
    },
    "simple and compound interest": {
      ytId: 'WloQQO_USZ4',
      title: "Simple and Compound Interest \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-simple-and-compound-interest-walkthrough.mp4',
      poster: 'assets/img/simple-and-compound-interest-subi-poster.png',
      companionSlug: 'simple-and-compound-interest',
      companionLabel: "Simple and Compound Interest"
    },
    'speed-distance-and-time': {
      ytId: '22vPXUstgdc',
      title: "Speed, Distance and Time \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-speed-distance-and-time-walkthrough.mp4',
      poster: 'assets/img/speed-distance-and-time-emma-poster.png',
      companionSlug: 'speed-distance-and-time',
      companionLabel: "Speed, Distance and Time"
    },
    "speed, distance and time": {
      ytId: '22vPXUstgdc',
      title: "Speed, Distance and Time \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-speed-distance-and-time-walkthrough.mp4',
      poster: 'assets/img/speed-distance-and-time-emma-poster.png',
      companionSlug: 'speed-distance-and-time',
      companionLabel: "Speed, Distance and Time"
    },
    'symmetry-tessellation-and-2d-properties': {
      ytId: 'mRDm2oKG1tQ',
      title: "Symmetry, Tessellation & 2D Properties \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-symmetry-tessellation-and-2d-properties-walkthrough.mp4',
      poster: 'assets/img/symmetry-tessellation-and-2d-properties-emma-poster.png',
      companionSlug: 'symmetry-tessellation-and-2d-properties',
      companionLabel: "Symmetry, Tessellation & 2D Properties"
    },
    "symmetry, tessellation and 2d properties": {
      ytId: 'mRDm2oKG1tQ',
      title: "Symmetry, Tessellation & 2D Properties \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-symmetry-tessellation-and-2d-properties-walkthrough.mp4',
      poster: 'assets/img/symmetry-tessellation-and-2d-properties-emma-poster.png',
      companionSlug: 'symmetry-tessellation-and-2d-properties',
      companionLabel: "Symmetry, Tessellation & 2D Properties"
    },
    'unit-conversions': {
      ytId: 'nBlq8LRn8e0',
      title: "Unit Conversions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-unit-conversions-walkthrough.mp4',
      poster: 'assets/img/unit-conversions-emma-poster.png',
      companionSlug: 'unit-conversions',
      companionLabel: "Unit Conversions (Metric & Imperial)"
    },
    "unit conversions (metric and imperial)": {
      ytId: 'nBlq8LRn8e0',
      title: "Unit Conversions \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-unit-conversions-walkthrough.mp4',
      poster: 'assets/img/unit-conversions-emma-poster.png',
      companionSlug: 'unit-conversions',
      companionLabel: "Unit Conversions (Metric & Imperial)"
    },
    'volume': {
      ytId: 'gTwPw5DbUuA',
      title: "Volume of Prisms and Cylinders \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-volume-walkthrough.mp4',
      poster: 'assets/img/volume-emma-poster.png',
      companionSlug: 'volume',
      companionLabel: "Volume of Prisms and Cylinders"
    },
    "volume of prisms and cylinders": {
      ytId: 'gTwPw5DbUuA',
      title: "Volume of Prisms and Cylinders \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Emma",
      localVideo: 'assets/video/emma-volume-walkthrough.mp4',
      poster: 'assets/img/volume-emma-poster.png',
      companionSlug: 'volume',
      companionLabel: "Volume of Prisms and Cylinders"
    },
    'volume-and-surface-area': {
      ytId: 'bp5-mfp7eJI',
      title: "Surface Area & 3D Volumes \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-volume-and-surface-area-walkthrough.mp4',
      poster: 'assets/img/volume-and-surface-area-subi-poster.png',
      companionSlug: 'volume-and-surface-area',
      companionLabel: "Surface Area & Advanced 3D Volumes"
    },
    "surface area and advanced 3d volumes": {
      ytId: 'bp5-mfp7eJI',
      title: "Surface Area & 3D Volumes \u2022 Masterclass Walkthrough",
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: "Tutor Subi",
      localVideo: 'assets/video/subi-volume-and-surface-area-walkthrough.mp4',
      poster: 'assets/img/volume-and-surface-area-subi-poster.png',
      companionSlug: 'volume-and-surface-area',
      companionLabel: "Surface Area & Advanced 3D Volumes"
    },

// Past Paper 10
    'edexcel-maths-l2-past-paper-10-section-a': {
      ytId: 'muSRa0fEsSs',
      title: 'Past Paper 10 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp10',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-10-section-b',
      companionLabel: 'Section B: Calculator (18m 59s)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-10-sec-a-poster.jpg'
    },
    'past paper 10 • section a: non-calculator': {
      ytId: 'muSRa0fEsSs',
      title: 'Past Paper 10 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp10',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-10-section-b',
      companionLabel: 'Section B: Calculator (18m 59s)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-10-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-10-section-b': {
      ytId: 'QC1eJkY2GL4',
      title: 'Past Paper 10 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp10',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-10-section-a',
      companionLabel: 'Section A: Non-Calculator (13m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-10-sec-b-poster.jpg'
    },
    'past paper 10 • section b: calculator': {
      ytId: 'QC1eJkY2GL4',
      title: 'Past Paper 10 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp10',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-10-section-a',
      companionLabel: 'Section A: Non-Calculator (13m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-10-sec-b-poster.jpg'
    },

    // Past Paper 9
    'edexcel-maths-l2-past-paper-9-section-a': {
      ytId: '61c6xSMBz0I',
      title: 'Past Paper 9 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp9',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-9-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-9-sec-a-poster.jpg'
    },
    'past paper 9 • section a: non-calculator': {
      ytId: '61c6xSMBz0I',
      title: 'Past Paper 9 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp9',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-9-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-9-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-9-section-b': {
      ytId: 'how7uhzmyIQ',
      title: 'Past Paper 9 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp9',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-9-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-9-sec-b-poster.jpg'
    },
    'past paper 9 • section b: calculator': {
      ytId: 'how7uhzmyIQ',
      title: 'Past Paper 9 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp9',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-9-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-9-sec-b-poster.jpg'
    },

    // Past Paper 8
    'edexcel-maths-l2-past-paper-8-section-a': {
      ytId: 'nr8dqv5KIkI',
      title: 'Past Paper 8 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp8',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-8-section-b',
      companionLabel: 'Section B: Calculator (18m 42s)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-8-sec-a-poster.jpg'
    },
    'past paper 8 • section a: non-calculator': {
      ytId: 'nr8dqv5KIkI',
      title: 'Past Paper 8 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp8',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-8-section-b',
      companionLabel: 'Section B: Calculator (18m 42s)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-8-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-8-section-b': {
      ytId: '_5xyl3BlR3g',
      title: 'Past Paper 8 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp8',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-8-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-8-sec-b-poster.jpg'
    },
    'past paper 8 • section b: calculator': {
      ytId: '_5xyl3BlR3g',
      title: 'Past Paper 8 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp8',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-8-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-8-sec-b-poster.jpg'
    },

    // Past Paper 7
    'edexcel-maths-l2-past-paper-7-section-a': {
      ytId: 'bnxoprdRACk',
      title: 'Past Paper 7 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp7',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-7-section-b',
      companionLabel: 'Section B: Calculator (25m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-7-sec-a-poster.jpg'
    },
    'past paper 7 • section a: non-calculator': {
      ytId: 'bnxoprdRACk',
      title: 'Past Paper 7 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp7',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-7-section-b',
      companionLabel: 'Section B: Calculator (25m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-7-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-7-section-b': {
      ytId: 'IY2EjScrw4Y',
      title: 'Past Paper 7 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp7',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-7-section-a',
      companionLabel: 'Section A: Non-Calculator (12m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-7-sec-b-poster.jpg'
    },
    'past paper 7 • section b: calculator': {
      ytId: 'IY2EjScrw4Y',
      title: 'Past Paper 7 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp7',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-7-section-a',
      companionLabel: 'Section A: Non-Calculator (12m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-7-sec-b-poster.jpg'
    },
    // Past Paper 6
    'edexcel-maths-l2-past-paper-6-section-a': {
      ytId: 'TCwy_FiZ1eA',
      title: 'Past Paper 6 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp6',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-6-section-b',
      companionLabel: 'Section B: Calculator (22m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-6-sec-a-poster.jpg'
    },
    'past paper 6 • section a: non-calculator': {
      ytId: 'TCwy_FiZ1eA',
      title: 'Past Paper 6 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp6',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-6-section-b',
      companionLabel: 'Section B: Calculator (22m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-6-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-6-section-b': {
      ytId: 'r4bU8USCWvs',
      title: 'Past Paper 6 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp6',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-6-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-6-sec-b-poster.jpg'
    },
    'past paper 6 • section b: calculator': {
      ytId: 'r4bU8USCWvs',
      title: 'Past Paper 6 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp6',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-6-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-6-sec-b-poster.jpg'
    },

    // Past Paper 5
    'edexcel-maths-l2-past-paper-5-section-a': {
      ytId: 'MtTl_qjpdIg',
      title: 'Past Paper 5 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp5',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-5-section-b',
      companionLabel: 'Section B: Calculator (18m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-5-sec-a-poster.jpg'
    },
    'past paper 5 • section a: non-calculator': {
      ytId: 'MtTl_qjpdIg',
      title: 'Past Paper 5 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp5',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-5-section-b',
      companionLabel: 'Section B: Calculator (18m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-5-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-5-section-b': {
      ytId: '5CqunL_1Pcw',
      title: 'Past Paper 5 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp5',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-5-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-5-sec-b-poster.jpg'
    },
    'past paper 5 • section b: calculator': {
      ytId: '5CqunL_1Pcw',
      title: 'Past Paper 5 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp5',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-5-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-5-sec-b-poster.jpg'
    },

    // Past Paper 4
    'edexcel-maths-l2-past-paper-4-section-a': {
      ytId: 'ixCjmEKRQn8',
      title: 'Past Paper 4 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp4',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-4-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-4-sec-a-poster.jpg'
    },
    'past paper 4 • section a: non-calculator': {
      ytId: 'ixCjmEKRQn8',
      title: 'Past Paper 4 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp4',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-4-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-4-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-4-section-b': {
      ytId: '13x1Lj32Tlc',
      title: 'Past Paper 4 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp4',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-4-section-a',
      companionLabel: 'Section A: Non-Calculator (9m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-4-sec-b-poster.jpg'
    },
    'past paper 4 • section b: calculator': {
      ytId: '13x1Lj32Tlc',
      title: 'Past Paper 4 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp4',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-4-section-a',
      companionLabel: 'Section A: Non-Calculator (9m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-4-sec-b-poster.jpg'
    },

    // Past Paper 3
    'edexcel-maths-l2-past-paper-3-section-a': {
      ytId: 'bEyhd5trbb8',
      title: 'Past Paper 3 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp3',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-3-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-3-sec-a-poster.jpg'
    },
    'past paper 3 • section a: non-calculator': {
      ytId: 'bEyhd5trbb8',
      title: 'Past Paper 3 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp3',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-3-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-3-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-3-section-b': {
      ytId: 'wPXjWtO0OL0',
      title: 'Past Paper 3 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp3',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-3-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-3-sec-b-poster.jpg'
    },
    'past paper 3 • section b: calculator': {
      ytId: 'wPXjWtO0OL0',
      title: 'Past Paper 3 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp3',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-3-section-a',
      companionLabel: 'Section A: Non-Calculator (10m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-3-sec-b-poster.jpg'
    },

    // Past Paper 2
    'edexcel-maths-l2-past-paper-2-section-a': {
      ytId: '4uMstnMVIG0',
      title: 'Past Paper 2 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp2',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-2-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-2-sec-a-poster.jpg'
    },
    'past paper 2 • section a: non-calculator': {
      ytId: '4uMstnMVIG0',
      title: 'Past Paper 2 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp2',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-2-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-2-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-2-section-b': {
      ytId: 'EJ75RYeZPd4',
      title: 'Past Paper 2 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp2',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-2-section-a',
      companionLabel: 'Section A: Non-Calculator (9m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-2-sec-b-poster.jpg'
    },
    'past paper 2 • section b: calculator': {
      ytId: 'EJ75RYeZPd4',
      title: 'Past Paper 2 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp2',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-2-section-a',
      companionLabel: 'Section A: Non-Calculator (9m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-2-sec-b-poster.jpg'
    },

    // Past Paper 1
    'edexcel-maths-l2-past-paper-1-section-a': {
      ytId: 'zqaut1_Ad5E',
      title: 'Past Paper 1 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp1',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-1-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-1-sec-a-poster.jpg'
    },
    'past paper 1 • section a: non-calculator': {
      ytId: 'zqaut1_Ad5E',
      title: 'Past Paper 1 • Section A: Non-Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp1',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l2-past-paper-1-section-b',
      companionLabel: 'Section B: Calculator (20m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-1-sec-a-poster.jpg'
    },
    'edexcel-maths-l2-past-paper-1-section-b': {
      ytId: 'lS9M4R1ujEE',
      title: 'Past Paper 1 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp1',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-1-section-a',
      companionLabel: 'Section A: Non-Calculator (9m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-1-sec-b-poster.jpg'
    },
    'past paper 1 • section b: calculator': {
      ytId: 'lS9M4R1ujEE',
      title: 'Past Paper 1 • Section B: Calculator (Full Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      paperGroup: 'edexcel-maths-l2-pp1',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l2-past-paper-1-section-a',
      companionLabel: 'Section A: Non-Calculator (9m)',
      poster: 'assets/img/posters/edexcel-maths-l2-paper-1-sec-b-poster.jpg'
    },

    // Edexcel Maths Level 1 Past Paper 10
    'edexcel-maths-l1-past-paper-10-section-a': {
      ytId: 'Ox1oPub9MKI',
      title: 'Maths L1 Past Paper 10 • Section A: Non-Calculator (Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 1',
      tutor: 'Tutor Emma',
      paperGroup: 'edexcel-maths-l1-pp10',
      activeSection: 'A',
      companionSlug: 'edexcel-maths-l1-past-paper-10-section-b',
      companionLabel: 'Section B: Calculator (10m 16s)',
      poster: 'assets/img/posters/edexcel-maths-l1-paper-10-sec-a-poster.jpg'
    },
    'edexcel-maths-l1-past-paper-10-section-b': {
      ytId: 'zC4311nxKY0',
      title: 'Maths L1 Past Paper 10 • Section B: Calculator (Walkthrough)',
      series: 'Pearson Edexcel Functional Skills Maths Level 1',
      tutor: 'Tutor Emma',
      paperGroup: 'edexcel-maths-l1-pp10',
      activeSection: 'B',
      companionSlug: 'edexcel-maths-l1-past-paper-10-section-a',
      companionLabel: 'Section A: Non-Calculator (4m 38s)',
      poster: 'assets/img/posters/edexcel-maths-l1-paper-10-sec-b-poster.jpg'
    },

    // Edexcel English Level 1 & 2 Past Paper 10
    'edexcel-english-l2-past-paper-10-reading': {
      ytId: 'TB5P-v8xPQs',
      title: 'English L2 Past Paper 10 • Reading Walkthrough',
      series: 'Pearson Edexcel Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      companionSlug: 'edexcel-english-l2-past-paper-10-writing',
      companionLabel: 'Writing Past Paper 10 (5m 08s)',
      poster: 'assets/img/posters/eng-l2-p10-reading-poster.jpg'
    },
    'edexcel-english-l2-past-paper-10-writing': {
      ytId: 'LKgvYd8trbQ',
      title: 'English L2 Past Paper 10 • Writing Walkthrough',
      series: 'Pearson Edexcel Functional Skills English Level 2',
      tutor: 'Tutor Sonya',
      companionSlug: 'edexcel-english-l2-past-paper-10-reading',
      companionLabel: 'Reading Past Paper 10 (15m 58s)',
      poster: 'assets/img/posters/eng-l2-p10-writing-poster.jpg'
    },
    'edexcel-english-l1-past-paper-10-reading': {
      ytId: 'RUxoh9ToTv4',
      title: 'English L1 Past Paper 10 • Reading Walkthrough',
      series: 'Pearson Edexcel Functional Skills English Level 1',
      tutor: 'Tutor Sonya',
      companionSlug: 'edexcel-english-l1-past-paper-10-writing',
      companionLabel: 'Writing Past Paper 10 (5m 12s)',
      poster: 'assets/img/posters/eng-l1-p10-reading-poster.jpg'
    },
    'edexcel-english-l1-past-paper-10-writing': {
      ytId: 'WDqJT9cLBmQ',
      title: 'English L1 Past Paper 10 • Writing Walkthrough',
      series: 'Pearson Edexcel Functional Skills English Level 1',
      tutor: 'Tutor Subi',
      companionSlug: 'edexcel-english-l1-past-paper-10-reading',
      companionLabel: 'Reading Past Paper 10 (16m 47s)',
      poster: 'assets/img/posters/eng-l1-p10-writing-poster.jpg'
    },

    // Open Awards Real-Paper & Sample Assessment Walkthroughs
    'open-awards-english-l2-reading-sam': {
      ytId: '07mJUVixZ10',
      title: 'Open Awards English L2 • Reading SAM Walkthrough',
      series: 'Open Awards Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      companionSlug: 'open-awards-english-l2-writing-sam',
      companionLabel: 'Writing SAM (6m 10s)',
      poster: 'assets/img/posters/oa-eng-l2-reading-sam-poster.jpg'
    },
    'open-awards-english-l2-writing-sam': {
      ytId: 'Uk4yDZ9GDNM',
      title: 'Open Awards English L2 • Writing SAM Walkthrough',
      series: 'Open Awards Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      companionSlug: 'open-awards-english-l2-reading-sam',
      companionLabel: 'Reading SAM (11m 58s)',
      poster: 'assets/img/posters/oa-eng-l2-writing-sam-poster.jpg'
    },
    'open-awards-english-l1-reading-sam': {
      ytId: 'ge0u2x69O5M',
      title: 'Open Awards English L1 • Reading SAM Walkthrough',
      series: 'Open Awards Functional Skills English Level 1',
      tutor: 'Tutor Subi',
      companionSlug: 'open-awards-english-l1-writing-sam',
      companionLabel: 'Writing SAM (5m 11s)',
      poster: 'assets/img/posters/oa-eng-l1-reading-sam-poster.jpg'
    },
    'negative-numbers': {
      ytId: '9NDmYpf0qoI',
      title: 'Negative Numbers & Financial Balances • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/negative-numbers-subi-poster.jpg',
      companionSlug: 'negative-numbers',
      companionLabel: 'Negative Numbers & Financial Balances'
    },
    'two-way-tables': {
      ytId: '9d2YKeNR4wk',
      title: 'Two-Way Tables & Conditional Totals • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/two-way-tables-subi-poster.jpg',
      companionSlug: 'two-way-tables',
      companionLabel: 'Two-Way Tables & Conditional Totals'
    },
    'pressure': {
      ytId: 'MionHHj8-UM',
      title: 'Pressure, Force & Area • Masterclass Walkthrough',
      series: 'Pearson Edexcel Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/pressure-subi-poster.jpg',
      companionSlug: 'pressure',
      companionLabel: 'Pressure, Force & Area'
    },
    'cg-english-l1-writing': {
      ytId: 'G72vbVw1P4k',
      title: 'C&G English L1 • Writing Walkthrough',
      series: 'City & Guilds Functional Skills English Level 1',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/cg-english-l1-writing-v6-poster.jpg',
      companionSlug: 'cg-english-l1-sample-1-reading',
      companionLabel: 'Reading Sample 1'
    },
    'cg-english-l2-writing': {
      ytId: 'ULL2lwYn8w0',
      title: 'C&G English L2 • Writing Walkthrough',
      series: 'City & Guilds Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/cg-english-l2-writing-v6-poster.jpg',
      companionSlug: 'cg-english-l2-practice-paper-reading',
      companionLabel: 'Reading Practice Paper'
    },
    'ncfe-english-l1-writing': {
      ytId: 'AGs96cYKHX8',
      title: 'NCFE English L1 • Writing Walkthrough',
      series: 'NCFE Functional Skills English Level 1',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/ncfe-english-l1-writing-v6-poster.jpg',
      companionSlug: '',
      companionLabel: 'Reading walkthrough'
    },
    'ncfe-english-l2-writing': {
      ytId: 'gIc1ohelBcs',
      title: 'NCFE English L2 • Writing Walkthrough',
      series: 'NCFE Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/ncfe-english-l2-writing-v6-poster.jpg',
      companionSlug: '',
      companionLabel: 'Reading walkthrough'
    },
    'aqa-english-l1-writing': {
      ytId: 'i9FtdrTgiPE',
      title: 'AQA English L1 • Writing Walkthrough',
      series: 'AQA Functional Skills English Level 1',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/aqa-english-l1-writing-v6-poster.jpg',
      companionSlug: '',
      companionLabel: 'Reading walkthrough'
    },
    'aqa-english-l2-writing': {
      ytId: 'Fyv7XhL13tA',
      title: 'AQA English L2 • Writing Walkthrough',
      series: 'AQA Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/aqa-english-l2-writing-v6-poster.jpg',
      companionSlug: '',
      companionLabel: 'Reading walkthrough'
    },
    'nocn-english-l1-writing': {
      ytId: 'Hg9EeWD5KMs',
      title: 'NOCN English L1 • Writing Walkthrough',
      series: 'NOCN Functional Skills English Level 1',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/nocn-english-l1-writing-v6-poster.jpg',
      companionSlug: 'nocn-english-l1-reading-sample-1',
      companionLabel: 'Reading Sample 1'
    },
    'nocn-english-l2-writing': {
      ytId: 'JCZ7Hxfkces',
      title: 'NOCN English L2 • Writing Walkthrough',
      series: 'NOCN Functional Skills English Level 2',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/nocn-english-l2-writing-v6-poster.jpg',
      companionSlug: 'nocn-english-l2-reading-sample-1',
      companionLabel: 'Reading Sample 1'
    },
    'tquk-english-l1-writing': {
      ytId: 'itIXV0C4VpI',
      title: 'TQUK English L1 • Writing Walkthrough',
      series: 'TQUK Functional Skills English Level 1',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/tquk-english-l1-writing-v6-poster.jpg',
      companionSlug: 'tquk-english-l1-reading-sample-1',
      companionLabel: 'Reading Sample 1'
    },
    'tquk-english-l2-writing': {
      ytId: 'Gl_K36soMCE',
      title: 'TQUK English L2 • Writing Walkthrough',
      series: 'TQUK Functional Skills English Level 2',
      tutor: 'Tutor Subi',
      poster: 'assets/img/posters/tquk-english-l2-writing-v6-poster.jpg',
      companionSlug: 'tquk-english-l2-reading-sample-1',
      companionLabel: 'Reading Sample 1'
    },
    'open-awards-english-l1-writing-sam': {
      ytId: 'Mhqo4JbUezg',
      title: 'Open Awards English L1 • Writing SAM Walkthrough',
      series: 'Open Awards Functional Skills English Level 1',
      tutor: 'Tutor Sonya',
      companionSlug: 'open-awards-english-l1-reading-sam',
      companionLabel: 'Reading SAM (11m 40s)',
      poster: 'assets/img/posters/oa-eng-l1-writing-sam-poster.jpg'
    },
    'open-awards-maths-l1-mock-3-section-a': {
      ytId: 'hPYY2Wt3Ey4',
      title: 'Open Awards Maths L1 Mock 3 • Section A (Non-Calc)',
      series: 'Open Awards Functional Skills Maths Level 1',
      tutor: 'Tutor Emma',
      activeSection: 'A',
      companionSlug: 'open-awards-maths-l1-mock-3-section-b',
      companionLabel: 'Section B: Calculator (10m 24s)',
      poster: 'assets/img/posters/oa-maths-l1-mock-3-sec-a-poster.jpg'
    },
    'open-awards-maths-l1-mock-3-section-b': {
      ytId: 'LRMd1ZSxKXw',
      title: 'Open Awards Maths L1 Mock 3 • Section B (Calculator)',
      series: 'Open Awards Functional Skills Maths Level 1',
      tutor: 'Tutor Subi',
      activeSection: 'B',
      companionSlug: 'open-awards-maths-l1-mock-3-section-a',
      companionLabel: 'Section A: Non-Calc (5m 57s)',
      poster: 'assets/img/posters/oa-maths-l1-mock-3-sec-b-poster.jpg'
    },
    'open-awards-maths-l2-mock-3-section-a': {
      ytId: 'UD0Xnv3erwo',
      title: 'Open Awards Maths L2 Mock 3 • Section A (Non-Calc)',
      series: 'Open Awards Functional Skills Maths Level 2',
      tutor: 'Tutor Subi',
      activeSection: 'A',
      companionSlug: 'open-awards-maths-l2-mock-3-section-b',
      companionLabel: 'Section B: Calculator (13m 08s)',
      poster: 'assets/img/posters/oa-maths-l2-mock-3-sec-a-poster.jpg'
    },
    'open-awards-maths-l2-mock-3-section-b': {
      ytId: '-y0HH8bCfww',
      title: 'Open Awards Maths L2 Mock 3 • Section B (Calculator)',
      series: 'Open Awards Functional Skills Maths Level 2',
      tutor: 'Tutor Sonya',
      activeSection: 'B',
      companionSlug: 'open-awards-maths-l2-mock-3-section-a',
      companionLabel: 'Section A: Non-Calc (7m 38s)',
      poster: 'assets/img/posters/oa-maths-l2-mock-3-sec-b-poster.jpg'
    },

    // Digital Skills Sample Assessment Walkthroughs
    'dfs-level-1-sam-walkthrough': {
      ytId: 'VlpLrSET4j4',
      title: 'Digital Skills Level 1 SAM • Full Real-Screen Walkthrough',
      series: 'Pearson Edexcel Digital Skills Level 1',
      tutor: 'Tutor Emma',
      poster: 'assets/img/posters/dfs-l1-mock-1-poster.jpg'
    },
    'open-awards-dfs-e3-sam-walkthrough': {
      ytId: 'D4V1QMQY_9I',
      title: 'Open Awards Digital Skills Entry 3 • SAM Walkthrough',
      series: 'Open Awards Digital Skills Entry 3',
      tutor: 'Tutor Sonya',
      poster: 'assets/img/posters/oa-dfs-e3-sam-poster.jpg'
    },

    // SLC Task 1 & Task 2 Exemplar Walkthroughs
    'slc-task1-presentation-model': {
      ytId: 'l7VRzidsFno',
      localVideo: 'assets/video/slc-task1-presentation-model.mp4',
      title: 'Speaking Task 1: Example Pass Talk',
      series: 'Pearson Edexcel English Level 2 SLC',
      paperGroup: 'edexcel-english-l2-slc',
      activeSection: 'Task 1',
      companionSlug: 'slc-task2-discussion-model',
      companionLabel: 'Task 2: Discussion Model (4m)',
      poster: 'assets/img/posters/slc-task1-model-poster.jpg'
    },
    'slc task 1 • presentation model': {
      ytId: 'l7VRzidsFno',
      localVideo: 'assets/video/slc-task1-presentation-model.mp4',
      title: 'Speaking Task 1: Example Pass Talk',
      series: 'Pearson Edexcel English Level 2 SLC',
      paperGroup: 'edexcel-english-l2-slc',
      activeSection: 'Task 1',
      companionSlug: 'slc-task2-discussion-model',
      companionLabel: 'Task 2: Discussion Model (4m)',
      poster: 'assets/img/posters/slc-task1-model-poster.jpg'
    },
    'slc-task2-discussion-model': {
      ytId: 'labg8nxHII0',
      localVideo: 'assets/video/slc-task2-discussion-model.mp4',
      title: 'Speaking Task 2: Example Pass Discussion',
      series: 'Pearson Edexcel English Level 2 SLC',
      paperGroup: 'edexcel-english-l2-slc',
      activeSection: 'Task 2',
      companionSlug: 'slc-task1-presentation-model',
      companionLabel: 'Task 1: Presentation Model (4m)',
      poster: 'assets/img/posters/slc-task2-model-poster.jpg'
    },
    'slc task 2 • discussion model': {
      ytId: 'labg8nxHII0',
      localVideo: 'assets/video/slc-task2-discussion-model.mp4',
      title: 'Speaking Task 2: Example Pass Discussion',
      series: 'Pearson Edexcel English Level 2 SLC',
      paperGroup: 'edexcel-english-l2-slc',
      activeSection: 'Task 2',
      companionSlug: 'slc-task1-presentation-model',
      companionLabel: 'Task 1: Presentation Model (4m)',
      poster: 'assets/img/posters/slc-task2-model-poster.jpg'
    },
    // === E3_MODAL_START ===
    'e3-numbers-to-1000-and-patterns': {
      ytId: '_I-yA5f93Kg',
      localVideo: 'assets/video/sonya-e3-numbers-to-1000-and-patterns-walkthrough.mp4',
      poster: 'assets/img/posters/e3-numbers-to-1000-and-patterns-poster.jpg',
      title: 'E3 Maths: Numbers up to 1,000 & Patterns (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-addition-and-subtraction': {
      ytId: 'gTdqIWhHBQs',
      localVideo: 'assets/video/emma-e3-addition-and-subtraction-walkthrough.mp4',
      poster: 'assets/img/posters/e3-addition-and-subtraction-poster.jpg',
      title: 'E3 Maths: 3-Digit Addition & Subtraction (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-multiplication-and-division': {
      ytId: '7GCWKG_pSzw',
      localVideo: 'assets/video/subi-e3-multiplication-and-division-walkthrough.mp4',
      poster: 'assets/img/posters/e3-multiplication-and-division-poster.jpg',
      title: 'E3 Maths: Multiplication & Division with Remainders (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-rounding-and-estimating': {
      ytId: 'kRvgYUIZixY',
      localVideo: 'assets/video/sonya-e3-rounding-and-estimating-walkthrough.mp4',
      poster: 'assets/img/posters/e3-rounding-and-estimating-poster.jpg',
      title: 'E3 Maths: Rounding to Nearest 10 & 100 (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-everyday-fractions': {
      ytId: '-FCvw_Tv5FM',
      localVideo: 'assets/video/emma-e3-everyday-fractions-walkthrough.mp4',
      poster: 'assets/img/posters/e3-everyday-fractions-poster.jpg',
      title: 'E3 Maths: Everyday Fractions (1/2, 1/4, 3/4, 1/10) (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-money-and-decimals': {
      ytId: 'TxGrwFLVVE8',
      localVideo: 'assets/video/subi-e3-money-and-decimals-walkthrough.mp4',
      poster: 'assets/img/posters/e3-money-and-decimals-poster.jpg',
      title: 'E3 Maths: Money, Change & Decimal Basics (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-time-clocks-and-calendars': {
      ytId: 'LbOD8LDZUyo',
      localVideo: 'assets/video/sonya-e3-time-clocks-and-calendars-walkthrough.mp4',
      poster: 'assets/img/posters/e3-time-clocks-and-calendars-poster.jpg',
      title: 'E3 Maths: Telling the Time, Clocks & Calendars (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-everyday-measures-and-scales': {
      ytId: 'nLt3nEc3URs',
      localVideo: 'assets/video/emma-e3-everyday-measures-and-scales-walkthrough.mp4',
      poster: 'assets/img/posters/e3-everyday-measures-and-scales-poster.jpg',
      title: 'E3 Maths: Length, Weight, Capacity & Reading Scales (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-shapes-angles-and-directions': {
      ytId: '2DFypm6MqWI',
      localVideo: 'assets/video/subi-e3-shapes-angles-and-directions-walkthrough.mp4',
      poster: 'assets/img/posters/e3-shapes-angles-and-directions-poster.jpg',
      title: 'E3 Maths: Shapes, Right Angles & Directions (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-lists-tallies-tables-and-charts': {
      ytId: 'OgrJzBZVR24',
      localVideo: 'assets/video/sonya-e3-lists-tallies-tables-and-charts-walkthrough.mp4',
      poster: 'assets/img/posters/e3-lists-tallies-tables-and-charts-poster.jpg',
      title: 'E3 Maths: Lists, Tally Charts, Tables & Bar Charts (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-grid-references': {
      ytId: 'UYaMB7gR5xo',
      poster: 'assets/img/posters/e3-grid-references-sonya-poster.jpg',
      title: 'E3 Maths: Grid References on Maps (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-perimeter': {
      ytId: 'SxjL3uMf1Gc',
      poster: 'assets/img/posters/e3-perimeter-emma-poster.jpg',
      title: 'E3 Maths: Perimeter Around Flat Shapes (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-venn-and-carroll-diagrams': {
      ytId: 'dyq7igf2ZbI',
      poster: 'assets/img/posters/e3-venn-and-carroll-diagrams-sonya-poster.jpg',
      title: 'E3 Maths: Venn & Carroll Diagrams (Foundation Lesson)',
      series: 'Entry 3 Maths Foundation'
    },
    'e3-english-reading-everyday-texts': {
      ytId: '7abZ7FcL6n8',
      localVideo: 'assets/video/sonya-e3-english-reading-everyday-texts-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-reading-everyday-texts-poster.jpg',
      title: "E3 English: Reading Signs, Emails & Instructions (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-main-points': {
      ytId: '-bXW5vhP240',
      localVideo: 'assets/video/emma-e3-english-main-points-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-main-points-poster.jpg',
      title: "E3 English: Finding Main Points & Overall Ideas (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-specific-details': {
      ytId: 'BAwL1buQrhg',
      localVideo: 'assets/video/subi-e3-english-specific-details-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-specific-details-poster.jpg',
      title: "E3 English: Extracting Specific Details, Dates & Instructions (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-text-purpose': {
      ytId: 'aBFVb2bRb3A',
      localVideo: 'assets/video/sonya-e3-english-text-purpose-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-text-purpose-poster.jpg',
      title: "E3 English: Identifying Purpose of Straightforward Texts (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-layout-and-dictionary': {
      ytId: 'X_eeJNHqNnU',
      localVideo: 'assets/video/emma-e3-english-layout-and-dictionary-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-layout-and-dictionary-poster.jpg',
      title: "E3 English: Alphabetical Order, Dictionaries & Layout Features (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-writing-emails-and-forms': {
      ytId: 'h60SvDd-fuA',
      localVideo: 'assets/video/emma-e3-english-writing-emails-and-forms-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-writing-emails-and-forms-poster.jpg',
      title: "E3 English: Writing Short Emails, Notes & Forms (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-formal-letters': {
      ytId: 'f_c7VwdtmVg',
      localVideo: 'assets/video/subi-e3-english-formal-letters-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-formal-letters-poster.jpg',
      title: "E3 English: Simple Formal Letters & Polite Requests (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-notices-and-forms': {
      ytId: '_rHy-gyr0yc',
      localVideo: 'assets/video/sonya-e3-english-notices-and-forms-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-notices-and-forms-poster.jpg',
      title: "E3 English: Notices, Headings, Bullet Points & Forms (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-planning-and-sequencing': {
      ytId: 'siPThAi1SMg',
      localVideo: 'assets/video/subi-e3-english-planning-and-sequencing-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-planning-and-sequencing-poster.jpg',
      title: "E3 English: 2-Minute Planning & Logical Sequencing (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-compound-sentences': {
      ytId: 'Q7CT7JvwYYM',
      localVideo: 'assets/video/emma-e3-english-compound-sentences-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-compound-sentences-poster.jpg',
      title: "E3 English: Compound Sentences ('And, But, So') & Paragraphs (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-sentence-basics': {
      ytId: 'fobT_DEnKvI',
      localVideo: 'assets/video/emma-e3-english-sentence-basics-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-sentence-basics-poster.jpg',
      title: "E3 English: Capitals, Full Stops & Joining Words (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-commas-in-lists': {
      ytId: 'JXy-v6OpIeI',
      localVideo: 'assets/video/sonya-e3-english-commas-in-lists-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-commas-in-lists-poster.jpg',
      title: "E3 English: Using Commas in Lists Accurately (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-grammar-and-tenses': {
      ytId: 'AI1YWPe366c',
      localVideo: 'assets/video/subi-e3-english-grammar-and-tenses-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-grammar-and-tenses-poster.jpg',
      title: "E3 English: Subject-Verb Agreement, Past/Present Tense & 'A/An' (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-everyday-spellings': {
      ytId: 'rC3eBmHbbyc',
      localVideo: 'assets/video/subi-e3-english-everyday-spellings-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-everyday-spellings-poster.jpg',
      title: "E3 English: Everyday Spellings, Plurals & Homophones (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-listening-for-details': {
      ytId: 'rg9K8g8X20Q',
      localVideo: 'assets/video/sonya-e3-english-listening-for-details-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-listening-for-details-poster.jpg',
      title: "E3 English: Listening for Key Details in Explanations (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-asking-questions': {
      ytId: 'L-Dn60RvNiM',
      localVideo: 'assets/video/emma-e3-english-asking-questions-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-asking-questions-poster.jpg',
      title: "E3 English: Asking Clear Questions & Making Polite Requests (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-expressing-opinions': {
      ytId: 'fcNfd7hllqI',
      localVideo: 'assets/video/subi-e3-english-expressing-opinions-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-expressing-opinions-poster.jpg',
      title: "E3 English: Expressing Opinions & Answering Questions (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    },
    'e3-english-group-discussions': {
      ytId: 'HpWd1lmOvQc',
      localVideo: 'assets/video/sonya-e3-english-group-discussions-walkthrough.mp4',
      poster: 'assets/img/posters/e3-english-group-discussions-poster.jpg',
      title: "E3 English: Group Discussions & Polite Turn-Taking (Foundation Lesson)",
      series: 'Entry 3 English Foundation'
    }
    // === E3_MODAL_END ===
  };

  let modalOverlay = null;

  function initModalDom() {
    if (document.getElementById('mfsVideoModalOverlay')) {
      modalOverlay = document.getElementById('mfsVideoModalOverlay');
      return;
    }

    const overlay = document.createElement('div');
    overlay.id = 'mfsVideoModalOverlay';
    overlay.className = 'mfs-video-modal-overlay';
    overlay.setAttribute('role', 'dialog');
    overlay.setAttribute('aria-modal', 'true');
    overlay.setAttribute('aria-label', 'Video Solution Walkthrough');

    overlay.innerHTML = `
      <div class="mfs-video-modal-container" id="mfsModalContainer">
        <!-- Head -->
        <div class="mfs-video-modal-head">
          <div class="mfs-modal-branding">
            <div class="mfs-modal-logo-icon">
              <i class="fa-solid fa-play"></i>
            </div>
            <div class="mfs-modal-title-wrap">
              <span class="mfs-modal-series" id="mfsModalSeries">Pearson Edexcel Functional Skills</span>
              <h3 class="mfs-modal-title" id="mfsModalTitle">Topic Video Solution</h3>
            </div>
          </div>
          <button type="button" class="mfs-modal-close-btn" id="mfsModalCloseBtn" aria-label="Close modal">
            <i class="fa-solid fa-xmark"></i>
          </button>
        </div>

        <!-- Body -->
        <div class="mfs-video-modal-body">
          <div id="mfsModalSectionSwitcher" style="display:none; gap:10px; margin-bottom:12px; flex-wrap:wrap;"></div>
          <!-- Video Player Box -->
          <div class="mfs-player-ratio-box" id="mfsPlayerBox">
            <!-- Dynamic Content Injected Here -->
          </div>

          <!-- Metadata & Action Bar -->
          <div class="mfs-modal-meta-bar">
            <div class="mfs-meta-tutor-badge">
              <div class="mfs-tutor-avatar"><i class="fa-solid fa-graduation-cap"></i></div>
              <div class="mfs-tutor-details">
                <span class="mfs-tutor-name" id="mfsModalTutor">Your Functional Skills Tutor</span>
              </div>
            </div>

            <div class="mfs-modal-actions">
              <a href="#" target="_blank" rel="noopener" class="btn-modal-sheet" id="mfsModalSheetBtn">
                <i class="fa-regular fa-file-pdf"></i> Worksheet
              </a>
              <a href="#" target="_blank" rel="noopener" class="btn-modal-answers" id="mfsModalAnswersBtn">
                <i class="fa-solid fa-circle-check"></i> Worked Answers
              </a>
              <a href="https://www.youtube.com/@MasterFunctionalSkills" target="_blank" rel="noopener" class="btn-modal-yt" id="mfsModalYtBtn">
                <i class="fa-brands fa-youtube"></i> YouTube
              </a>
            </div>
          </div>

          <div id="mfsModalConceptCheck"></div>
        </div>
      </div>
    `;

    document.body.appendChild(overlay);
    modalOverlay = overlay;

    // Attach Close Listeners
    document.getElementById('mfsModalCloseBtn').addEventListener('click', closeModal);
    overlay.addEventListener('click', function (e) {
      if (e.target === overlay) {
        closeModal();
      }
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && modalOverlay && modalOverlay.classList.contains('active')) {
        closeModal();
      }
    });
  }

  function openModal(options) {
    initModalDom();
    ensureModalChecksAssets();

    const topic = options.topic || 'Video Solution Walkthrough';
    const series = options.series || 'Pearson Edexcel Functional Skills';
    const sheetUrl = options.sheetUrl || '#';
    const answersUrl = options.answersUrl || '#';
    
    // Detect YouTube ID from options or known dictionary
    let ytId = options.ytId || '';
    if (!ytId && options.videoSrc) {
      const m = options.videoSrc.match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/))([a-zA-Z0-9_-]{11})/);
      if (m) ytId = m[1];
    }

    const normTopic = topic.trim().toLowerCase();
    const knownItem = KNOWN_VIDEOS[normTopic] || (options.slug && KNOWN_VIDEOS[options.slug]);
    if (!ytId && knownItem && knownItem.ytId) {
      ytId = knownItem.ytId;
    }
    const tutor = options.tutor || (knownItem && knownItem.tutor) || 'Subi';

    // Set Header
    document.getElementById('mfsModalTitle').textContent = topic;
    document.getElementById('mfsModalSeries').textContent = series;
    document.getElementById('mfsModalTutor').textContent = tutor;

    // Section Switcher for Multi-Section Past Papers
    const switcherEl = document.getElementById('mfsModalSectionSwitcher');
    if (switcherEl) {
      if (knownItem && knownItem.companionSlug && KNOWN_VIDEOS[knownItem.companionSlug]) {
        const companion = KNOWN_VIDEOS[knownItem.companionSlug];
        const isSecB = knownItem.activeSection === 'B';
        const secA = isSecB ? companion : knownItem;
        const secB = isSecB ? knownItem : companion;
        switcherEl.style.display = 'flex';
        switcherEl.innerHTML = `
          <button type="button" id="mfsSwitchSecA" style="cursor:pointer; padding:8px 14px; border-radius:8px; font-weight:800; font-size:0.86rem; display:inline-flex; align-items:center; gap:6px; border:1.5px solid ${!isSecB ? '#3b82f6' : '#334155'}; background:${!isSecB ? '#2563eb' : '#1e293b'}; color:#ffffff;">
            <i class="fa-solid fa-circle-play"></i> Section A: Non-Calculator
          </button>
          <button type="button" id="mfsSwitchSecB" style="cursor:pointer; padding:8px 14px; border-radius:8px; font-weight:800; font-size:0.86rem; display:inline-flex; align-items:center; gap:6px; border:1.5px solid ${isSecB ? '#3b82f6' : '#334155'}; background:${isSecB ? '#2563eb' : '#1e293b'}; color:#ffffff;">
            <i class="fa-solid fa-calculator"></i> Section B: Calculator
          </button>
        `;
        document.getElementById('mfsSwitchSecA').onclick = function () {
          openModal({
            topic: secA.title,
            series: secA.series,
            tutor: tutor,
            sheetUrl: sheetUrl,
            answersUrl: answersUrl,
            ytId: secA.ytId,
            slug: secA.companionSlug ? secA.companionSlug : undefined
          });
        };
        document.getElementById('mfsSwitchSecB').onclick = function () {
          openModal({
            topic: secB.title,
            series: secB.series,
            tutor: tutor,
            sheetUrl: sheetUrl,
            answersUrl: answersUrl,
            ytId: secB.ytId,
            slug: secB.companionSlug ? secB.companionSlug : undefined
          });
        };
      } else {
        switcherEl.style.display = 'none';
        switcherEl.innerHTML = '';
      }
    }

    // Set Action Links
    const sheetBtn = document.getElementById('mfsModalSheetBtn');
    const answersBtn = document.getElementById('mfsModalAnswersBtn');
    const ytBtn = document.getElementById('mfsModalYtBtn');
    
    if (sheetUrl && sheetUrl !== '#') {
      sheetBtn.href = sheetUrl;
      sheetBtn.style.display = 'inline-flex';
    } else {
      sheetBtn.style.display = 'none';
    }

    if (answersUrl && answersUrl !== '#') {
      answersBtn.href = answersUrl;
      answersBtn.style.display = 'inline-flex';
    } else {
      answersBtn.style.display = 'none';
    }

    if (ytBtn) {
      if (ytId) {
        ytBtn.href = `https://youtu.be/${ytId}`;
        ytBtn.innerHTML = '<i class="fa-brands fa-youtube"></i> YouTube';
      } else {
        ytBtn.href = 'https://www.youtube.com/@MasterFunctionalSkills';
        ytBtn.innerHTML = '<i class="fa-brands fa-youtube"></i> YouTube Channel';
      }
    }

    // Set Player Box
    const playerBox = document.getElementById('mfsPlayerBox');
    playerBox.innerHTML = '';

    const localVideoUrl = options.localVideo || '';
    const subtitlesUrl = options.subtitles || '';
    const posterUrl = options.poster || '';
    if (ytId) {
      // Clean YouTube Embed (Never crashes mobile browsers with MIME type error)
      const originParam = (window.location.protocol === 'http:' || window.location.protocol === 'https:')
        ? `&origin=${encodeURIComponent(window.location.origin)}`
        : '';
      playerBox.innerHTML = `
        <iframe id="mfsModalYtPlayer" style="width:100%; height:100%; border:0; display:block;" src="https://www.youtube-nocookie.com/embed/${ytId}?autoplay=1&rel=0&playsinline=1&enablejsapi=1${originParam}" title="${escapeHtml(topic)}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" allowfullscreen referrerpolicy="strict-origin-when-cross-origin"></iframe>
      `;
    } else if (localVideoUrl) {
      const subTrack = subtitlesUrl
        ? `<track kind="subtitles" srclang="en" label="English (CC)" src="${escapeHtml(subtitlesUrl)}">`
        : '';
      playerBox.innerHTML = `
        <video controls autoplay playsinline poster="${escapeHtml(posterUrl)}" style="width:100%; height:100%; object-fit:contain; background:#000; display:block;">
          <source src="${escapeHtml(localVideoUrl)}" type="video/mp4">
          ${subTrack}
        </video>
      `;
    } else {
      // In Production State / Channel Fallback
      playerBox.innerHTML = `
        <div class="mfs-video-placeholder-card">
          <div class="mfs-placeholder-icon-wrap" style="color:#ef4444; border-color:#ef4444; background:rgba(239,68,68,0.15);">
            <i class="fa-brands fa-youtube"></i>
          </div>
          <span class="mfs-placeholder-badge">
            <i class="fa-solid fa-circle-play"></i> Video Walkthrough on Master Functional Skills
          </span>
          <h4 class="mfs-placeholder-heading">${escapeHtml(topic)}</h4>
          <p class="mfs-placeholder-text">
            Watch our step-by-step video solutions with Pearson Edexcel method marks [M1/A1], common mistake alerts, and reverse sanity checks directly on our YouTube channel.
          </p>
          <div style="display:flex; gap:12px; flex-wrap:wrap; justify-content:center; margin-top:8px;">
            <a href="https://www.youtube.com/@MasterFunctionalSkills" target="_blank" rel="noopener" class="btn-modal-yt" style="padding:10px 18px; font-size:0.92rem; background:#dc2626; color:#fff; border-radius:8px; text-decoration:none; font-weight:700; display:inline-flex; align-items:center; gap:8px;">
              <i class="fa-brands fa-youtube"></i> Open YouTube Channel
            </a>
            ${answersUrl && answersUrl !== '#' ? `<a href="${answersUrl}" target="_blank" rel="noopener" class="btn-modal-answers" style="padding:10px 18px; font-size:0.92rem;"><i class="fa-solid fa-circle-check"></i> Open Step-by-Step Worked Answers</a>` : ''}
            ${sheetUrl && sheetUrl !== '#' ? `<a href="${sheetUrl}" target="_blank" rel="noopener" class="btn-modal-sheet" style="padding:10px 18px; font-size:0.92rem;"><i class="fa-regular fa-file-pdf"></i> Open Question Worksheet</a>` : ''}
          </div>
        </div>
      `;
    }

    // Mount Concept Check / Common Mistake Drawer inside modal
    const modalCheckEl = document.getElementById('mfsModalConceptCheck');
    const modalCheckSlug = options.slug || normTopic;
    const tryMountModalChecks = function (attempt) {
      if (!modalOverlay || !modalOverlay.classList.contains('active')) return;
      if (window.MfsVideoChecks && typeof window.MfsVideoChecks.mountModal === 'function') {
        window.MfsVideoChecks.mountModal(modalCheckEl, { slug: modalCheckSlug, ytId: ytId });
      } else if (attempt < 20) {
        setTimeout(function () { tryMountModalChecks(attempt + 1); }, 100);
      }
    };
    if (modalCheckEl) {
      modalCheckEl.innerHTML = '';
      setTimeout(function () { tryMountModalChecks(0); }, 0);
    }

    // Show Overlay
    modalOverlay.classList.add('active');
    document.body.style.overflow = 'hidden';
  }

  function closeModal() {
    if (!modalOverlay) return;

    if (window.MfsVideoChecks && typeof window.MfsVideoChecks.unmountModal === 'function') {
      window.MfsVideoChecks.unmountModal();
    }

    // Immediately stop iframe video/audio
    const playerBox = document.getElementById('mfsPlayerBox');
    if (playerBox) {
      playerBox.innerHTML = '';
    }

    modalOverlay.classList.remove('active');
    document.body.style.overflow = '';
  }

  function escapeHtml(str) {
    return (str || '').replace(/[&<>"']/g, function (m) {
      return {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#39;'
      }[m];
    });
  }

  // Intercept all video buttons on page load
  function bindVideoButtons() {
    initModalDom();

    const videoButtons = document.querySelectorAll('.btn-mfs-video, .open-video-modal, .btn-paper-video');
    videoButtons.forEach(btn => {
      // Prevent double binding
      if (btn.getAttribute('data-mfs-video-bound') === 'true') return;
      btn.setAttribute('data-mfs-video-bound', 'true');

      btn.addEventListener('click', function (e) {
        const href = this.getAttribute('href') || '';
        // If link is a placeholder, do not open modal or navigate
        if (!href || href === '#' || href.startsWith('javascript:')) {
          e.preventDefault();
          return;
        }

        // If link points to video-solution.html, let browser navigate directly to the dedicated video app
        if (href.indexOf('video-solution.html') !== -1) {
          return;
        }

        // Check if link is an external non-YouTube URL
        if (/^https?:\/\//i.test(href) && !/(?:youtu\.be|youtube\.com)/i.test(href)) {
          return;
        }

        e.preventDefault();

        // Extract topic metadata from attributes or DOM context
        let topic = this.getAttribute('data-topic');
        let sheetUrl = this.getAttribute('data-sheet');
        let answersUrl = this.getAttribute('data-answers');
        let ytId = this.getAttribute('data-yt-id') || this.getAttribute('data-ytid') || '';
        let localVideo = this.getAttribute('data-local-video') || '';
        let subtitles = this.getAttribute('data-subtitles') || '';
        let poster = this.getAttribute('data-poster') || '';
        let series = this.getAttribute('data-series') || 'Pearson Edexcel Functional Skills';

        if (!ytId && href) {
          const m = href.match(/(?:youtu\.be\/|youtube\.com\/(?:watch\?v=|embed\/))([a-zA-Z0-9_-]{11})/);
          if (m) ytId = m[1];
        }

        // Auto-detect topic from parent row if missing
        if (!topic) {
          const row = this.closest('.topic-row, .past-paper-row, .revision-topic-card');
          if (row) {
            const titleEl = row.querySelector('.topic-title, .past-paper-title, h3, h4');
            if (titleEl) {
              topic = titleEl.textContent.trim();
            }
            if (!sheetUrl) {
              const sheetEl = row.querySelector('.btn-mfs-sheet, .btn-paper-qp');
              if (sheetEl) sheetUrl = sheetEl.getAttribute('href');
            }
            if (!answersUrl) {
              const answersEl = row.querySelector('a[href*="-answers.html"], .btn-paper-ms, .btn-paper-model');
              if (answersEl) answersUrl = answersEl.getAttribute('href');
            }
          }
        }

        openModal({
          topic: topic || 'Video Solution Walkthrough',
          sheetUrl: sheetUrl,
          answersUrl: answersUrl,
          ytId: ytId,
          localVideo: localVideo,
          subtitles: subtitles,
          poster: poster,
          series: series,
          tutor: this.getAttribute('data-tutor') || ''
        });
      });
    });
  }

  // Expose global API
  window.MfsVideoModal = {
    open: openModal,
    close: closeModal,
    registerVideo: function (topicSlug, details) {
      KNOWN_VIDEOS[topicSlug.trim().toLowerCase()] = details;
    }
  };

  // Run on DOM ready
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', bindVideoButtons);
  } else {
    bindVideoButtons();
  }
})();
