#!/usr/bin/env python
# Builds the KIRP interview prep .docx for Allison C. Zimmerman, broker in charge and co-owner, Cooke Residential (Durham, NC)
# Built to prompts/06_interview_prep.md v5: research -> draft -> stress test + council -> EP polish
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# ---- base styles ----
normal = doc.styles['Normal']
normal.font.name = 'Calibri'
normal.font.size = Pt(10.5)
normal.paragraph_format.space_after = Pt(6)

for name, size, color in (('Heading 1', 18, 0x1F3864), ('Heading 2', 14, 0x2E5496), ('Heading 3', 11.5, 0x2E5496)):
    st = doc.styles[name]
    st.font.name = 'Calibri'
    st.font.size = Pt(size)
    st.font.color.rgb = RGBColor((color >> 16) & 255, (color >> 8) & 255, color & 255)
    st.font.bold = True

for s in doc.sections:
    s.top_margin = s.bottom_margin = Inches(0.7)
    s.left_margin = s.right_margin = Inches(0.8)


def h1(t): doc.add_heading(t, level=1)
def h2(t): doc.add_heading(t, level=2)
def h3(t): doc.add_heading(t, level=3)


def p(text='', bold=False, italic=False, size=None, space=6):
    par = doc.add_paragraph()
    par.paragraph_format.space_after = Pt(space)
    r = par.add_run(text)
    r.bold, r.italic = bold, italic
    if size:
        r.font.size = Pt(size)
    return par


def rich(segments, style=None, space=6):
    par = doc.add_paragraph(style=style)
    par.paragraph_format.space_after = Pt(space)
    for seg in segments:
        text = seg[0]
        b = seg[1] if len(seg) > 1 else False
        i = seg[2] if len(seg) > 2 else False
        r = par.add_run(text)
        r.bold, r.italic = b, i
    return par


def bullet(text_bold, text_rest=''):
    par = doc.add_paragraph(style='List Bullet')
    par.paragraph_format.space_after = Pt(2)
    if text_bold:
        par.add_run(text_bold).bold = True
    if text_rest:
        par.add_run(text_rest)
    return par


def quoted(label, text):
    par = doc.add_paragraph(style='Intense Quote')
    par.paragraph_format.space_after = Pt(3)
    par.paragraph_format.space_before = Pt(3)
    r = par.add_run(label + ' ')
    r.bold = True
    r.italic = True
    r2 = par.add_run(text)
    r2.italic = True
    return par


def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Light Grid Accent 1'
    hdr = t.rows[0].cells
    for i, htxt in enumerate(headers):
        hdr[i].text = ''
        run = hdr[i].paragraphs[0].add_run(htxt)
        run.bold = True
        run.font.size = Pt(9.5)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ''
            par = cells[i].paragraphs[0]
            run = par.add_run(str(val))
            run.font.size = Pt(9.5)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths):
                r.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def q(num, question, if_vague, reveals, serves, note=None, short=None, permission=None):
    rich([(str(num) + '. ', True), (question, True)], space=2)
    if short:
        par = doc.add_paragraph()
        par.paragraph_format.space_after = Pt(3)
        par.paragraph_format.left_indent = Inches(0.25)
        r = par.add_run('SAY THIS: ')
        r.bold = True
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
        r2 = par.add_run('"' + short + '"')
        r2.bold = True
        r2.font.size = Pt(10.5)
    if permission:
        quoted('First, say this:', '"' + permission + '"')
    quoted('If vague, ask:', if_vague)
    quoted('Ideal answer reveals:', reveals)
    quoted('Serves:', serves)
    if note:
        rich([('PRODUCER NOTE: ', True), (note, False, True)], space=2)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def bridge(text):
    rich([('BRIDGE TO NEXT BLOCK (read as written): ', True), ('"' + text + '"', False, True)])



LIVE_TITLE = "Your Job Isn't to Sell: Allison Zimmerman on 20 Years of a Local Market Report"
LIVE_BACKUP = "How One Market Report Built a Family Brokerage (Allison Zimmerman)"

# =====================================================================
# TITLE
# =====================================================================
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title.add_run('KEEPING IT REAL WITH D.J. PARIS')
r.bold = True
r.font.size = Pt(13)
r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('Interview Prep: Allison C. Zimmerman')
r.bold = True
r.font.size = Pt(20)
sub2 = doc.add_paragraph()
sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run('Broker in Charge and Co-Owner, Cooke Residential  |  Durham / NC Triangle  |  Target runtime 43 minutes')
r.italic = True
r.font.size = Pt(10)

# =====================================================================
# 1. QUICK REFERENCE CARD
# =====================================================================
h1('1. Quick Reference Card')
p('One page. Glance at this during the interview.', italic=True, space=8)

h3('Who she is')
bullet('Name: ', 'Allison C. Zimmerman. Broker in charge and co-owner of her family\'s firm, with her mom, Lucia Cooke.')
bullet('Firm name: ', 'Sources disagree. Her bio and Harvard say "Cooke Property Inc." The website and HousingWire say "Cooke Residential." Ask pre-show which name she wants said on air.')
bullet('Market: ', 'The Triangle: Raleigh, Durham, Chapel Hill, Cary. Office in Durham. First-time buyers, new construction, distinctive homes.')
bullet('Experience: ', '22 years. "I jumped into this business 22 years ago" (HousingWire, Oct 2026). Has watched her mom sell "since I was five."')
bullet('Volume: ', 'About $32 million in 2025 (HousingWire, reported). No agent count found.')
bullet('The Cooke Report: ', 'Annual local market report, now in its 20th year (their site). She also writes a quarterly Triangle market report under her own name. Pulls from Triangle MLS, county by county.')
bullet('Harvard: ', 'Advanced Management Development Program in Real Estate (AMDP), Graduate School of Design, Class of 2025.')
bullet('Family: ', 'Mom Lucia Cooke went independent in 2014 after RE/MAX and Prudential. Dad, Cecil Cooke Jr., was part owner and passed away in June 2025. Allison ran a local RE/MAX office as broker in charge "while waiting her turn."')
bullet('Personal: ', 'Part owner of a family North Carolina winery and helps run the production winery in Durham. Winery name not found. Ask pre-show.')
bullet('Find her: ', 'cookeresidential.com. Instagram @cookeresidential.')
bullet('KIR connection: ', 'No prior appearance. No sponsor tie.')
bullet('Guest type: ', 'B (broker-owner) who still sells. Flip most questions to the individual agent.')

h3('Guest supplied, do not state as verified')
bullet('', '"Archived by the University of North Carolina." Her bio and the Harvard page say it. No library record found. Say "your report is in the UNC library system, I\'m told" or let her say it.')
bullet('', '"North Carolina\'s oldest wine label." Unnamed, unconfirmed. Let her say it.')
bullet('', 'When the Cooke Report started. "20 years" implies about 2006. Don\'t tie it to the 2008 crash unless she does.')

h3('Episode')
bullet('The Core Topic: ', 'Explaining the market instead of selling it: how a local market report built a family brokerage, and how any agent can start one.')
bullet('Overasked questions to avoid: ', '"What\'s it like working with your mom?" (HousingWire covered the warm version). "Is now a good time to buy?" (market-update drift). "How did you get started?" (she was five).')
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q9 only. "I\'ve interviewed hundreds of agents, and almost all of them say they send a market update. Almost none can tell me who read it."')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'Rapid Fire RF2. Her worst advice, "Your job is to SELL. Nothing else matters," IS the episode. Say "Love it, and we\'re coming back to that." Q1 is the callback. RF4 (day-to-day) will probably spend the winery. That\'s fine. Let it go.')
bullet('Drift guard: ', 'She loves macro data. If it turns into a national economy lecture, say "Bring it down to one Durham seller. What do you tell them?"')
bullet('Story bank (from her intake): ', 'Wrong house with a sign AND a lockbox (scripted Story Break before Block 4). House with zero records (Q10). Dumpster fire that wrecked insurance and lending (Q10 follow-up). The bong with the helicopter parent (only if the room is loose).')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'The Worst Advice Every Agent Gets: "Your Job Is to Sell" (Allison Zimmerman)', 'Her quote, but the listener\'s problem. Guest name. Opens the gap: then what is the job?'],
    ['2', 'Her Worst Advice Ever: "Your Job Is to Sell." What Allison Zimmerman Does Instead', 'Same quote, guest as the hero. The A/B against #1.'],
    ['3', 'How to Write a Local Market Report Clients Actually Read (Allison Zimmerman)', 'Pure how-to search query. Weakest hook, best long-tail.'],
], widths=[0.3, 3.9, 2.6])

h2('2B. Cold Open Hook')
p('"Allison Zimmerman says the worst advice she ever got was this: your job is to sell, and nothing else matters. Her family\'s firm has spent almost 20 years ignoring it, and what they do instead is something any agent can start this week. We\'re going to talk about that today. Stay tuned."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
p('Use the firm name she picks pre-show.', italic=True)
rich([('Short (about 20 seconds): ', True), ('"Allison Zimmerman is the broker in charge and co-owner of Cooke Residential, her family\'s firm in North Carolina\'s Triangle. She\'s been selling real estate for 22 years, she co-authors The Cooke Report, a local market report now in its 20th year, and she\'s a 2025 graduate of Harvard\'s Advanced Management Development Program in Real Estate. Oh, and she helps run a winery."', False, True)])
rich([('Longer (show notes): ', True), ('Allison C. Zimmerman is the broker in charge and co-owner of Cooke Residential, a family-owned brokerage serving Raleigh, Durham, Chapel Hill and the rest of North Carolina\'s Triangle. She has more than two decades in residential real estate, working with first-time buyers, new construction and distinctive homes. Her approach starts with the economy: she believes understanding a market begins with the trends that shape it and the needs of the people in it. She co-authors The Cooke Report, the firm\'s annual market report, and writes a quarterly Triangle market update. She is a 2025 graduate of Harvard\'s Advanced Management Development Program in Real Estate through the Graduate School of Design, and she co-owns her family\'s North Carolina winery.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('Explaining the market instead of selling it: how a local market report built a family brokerage, and how any agent can start one this quarter.', False)])
rich([('Why this topic: ', True), ('It\'s the one thing she has that most agents don\'t (a 20-year publishing habit), it\'s copyable by the largest audience segment, and her own worst-advice answer sets it up. The succession story is great but it\'s a broker-owner topic and HousingWire already told it, so it\'s Block 4, not the episode. The lockbox story runs as a 60-second Story Break before Block 4.', False)])
table(['Block', 'Angle', 'Ends on'], [
    ['1', 'Explaining, not selling', 'The one number to learn by Friday'],
    ['2', 'How the report gets made', 'A one-page report with no budget'],
    ['3', 'Data in the room, right now', 'The exact words for an overpriced seller'],
    ['4', 'The hand-off', 'Step one of a succession plan'],
], widths=[0.6, 2.8, 3.4])

doc.add_page_break()

# =====================================================================
# 3. INTERVIEW QUESTIONS
# =====================================================================
h1('3. Interview Questions')
p('Questions are numbered 1 to 14 across all blocks, plus one scripted Story Break, so you can call one out by number.', italic=True)

h2('Rapid Fire (0:00-2:00, read as written, no follow-ups)')
for i, rq in enumerate([
    "Best real estate advice you've ever received?",
    "Worst real estate advice you've ever received?",
    "One tool or app you can't run your business without?",
    "What would surprise people most about your day-to-day?",
], 1):
    rich([('RF' + str(i) + '. ', True), (rq, False)], space=2)
p('Say "Love it" or "Great answer" and move on. After RF2 ("your job is to SELL"): "Love it, and we\'re coming back to that."', italic=True)

# ---------------- BLOCK 1
h2('Block 1: Explaining, Not Selling (2:00-12:00)')
p('Audience note: individual agents who feel like salespeople and hate it. This block gives them a different job description.', italic=True)
p('Arc: the callback, the report, the one number.', italic=True)

q(1, "A minute ago you said the worst advice you ever got was \"Your job is to sell, nothing else matters.\" Who told you that, and if your job isn't to sell, what is it?",
  'Give me the job description in one sentence.',
  'Her real philosophy in her own words. This is the clip that names the episode.',
  'All segments',
  short="Your worst advice was \"your job is to sell.\" So what's the job?",
  note='The callback from RF2. Go straight here from Rapid Fire while the line is still in the air.')

q(2, "Your family has put out The Cooke Report for close to 20 years. Most agents' market update is a screenshot of a chart on Instagram. Why did your family decide to write an actual report?",
  'Who was the first edition for, and how many people got it?',
  'The origin of the habit and what it was meant to do (win listings, keep the sphere, prove expertise). Sets the stakes for the episode.',
  'Individual agents, broker-owners',
  short="Close to 20 years of a market report. Why write one at all?")

q(3, "An agent's never explained the economy to a client in their life. What's the one number they should be able to explain by Friday?",
  'Where do they find it, and what do they say about it to a buyer?',
  'One metric (months of inventory, days on market, list-to-sale ratio), where to pull it, and the one sentence she says about it. Sets up the homework.',
  'Individual agents, new agents',
  short="One number every agent should be able to explain by Friday?")

bridge("So the job is explaining, and it starts with one number. Now let's get into how you turn that into something people keep on the counter for 20 years.")

# ---------------- BLOCK 2
h2('Block 2: How the Report Gets Made (12:00-22:00)')
p('Audience note: agents and team leads who want a repeatable piece of marketing that isn\'t a postcard.', italic=True)
p('Arc: the process, the cost, the miss, the first page.', italic=True)

q(4, "Walk me through one edition. Where does the data come from, who writes it, how long does it take, and who gets it?",
  'Is it printed, emailed, or both? How many copies?',
  'The real system: Triangle MLS pulls, county breakdowns, Issuu, print copies at the Durham office, the list it goes to. Push for hours and headcount.',
  'Individual agents, team leaders',
  short="Walk me through one edition, from data to doorstep.")

q(5, "What does it cost you per edition, in dollars and in hours?",
  'Rough number is fine. Hundreds or thousands?',
  'A real number. Don\'t accept "it\'s worth it." Agents need to know if they can afford this.',
  'Individual agents, broker-owners',
  short="What does an edition cost you, dollars and hours?",
  permission="Tell me if this is none of my business, but")

q(6, "You've been putting predictions in print for almost 20 years. What's one you got wrong, and what happened when clients read it?",
  'Did anyone call you on it?',
  'A real miss and how she handled it. Credibility for the whole idea: being wrong in public didn\'t kill the business.',
  'All segments',
  short="What's a call you got wrong in print?",
  permission="Do you mind if I ask about a miss?")

q(7, "An agent wants to start their own version this quarter. No designer, no budget. One page. What goes on it?",
  'Give me the three sections, in order.',
  'A copyable template (one neighborhood, three numbers, a short "what this means for you"). The screenshot moment.',
  'Individual agents, new agents',
  short="One page, no budget. What goes on it?")

bridge("So anybody can make the report. The harder part is using it across the table from a seller who doesn't want to hear it, and your market is giving you that conversation right now.")

# ---------------- BLOCK 3
h2('Block 3: Data in the Room, Right Now (22:00-31:00)')
p('Audience note: listing agents having tough pricing conversations in a slower market.', italic=True)
p('Arc: the market now, the skeptic, the missing data, the exact words.', italic=True)

q(8, "Your Q3 2026 report says the Triangle has steady prices, more inventory, and homes taking longer to sell. How is the pricing conversation with sellers different this fall than it was two years ago?",
  'What does a seller push back on most right now?',
  'The current-moment beat with her real local numbers. Keep it to one market, hers.',
  'Individual agents, team leaders',
  short="Steady prices, more inventory, slower sales. How's the seller conversation different now?")

q(9, "I've interviewed hundreds of agents, and almost all of them say they send a market update. Almost none can tell me who read it. There's an agent listening thinking, \"My clients don't read reports. They want me to sell the house.\" Answer that agent.",
  'How do you know anyone reads yours?',
  'The objection said out loud. How the report actually turns into business: a listing call, a referral, a seller who shows up already convinced.',
  'Individual agents, broker-owners',
  short="\"My clients don't read reports.\" Answer that agent.")

q(10, "You had a house with no records at all. The last thing on file said it was a trailer that burned down in the '70s, and it was a site-built home. You run on data. What do you do when the data doesn't exist?",
  'How did you price it? How did it end?',
  'Her method when MLS and public records fail, and a great story. Follow-up if there\'s time: the dumpster fire that wrecked insurance and lending. What does the data never warn you about?',
  'Individual agents',
  short="The house with zero records. What do you do when there's no data?")

q(11, "A seller says, \"My neighbor got 600, so I want 650.\" What are your exact words?",
  'Say it like you\'d say it at the kitchen table.',
  'A script agents can steal, built on the report instead of an opinion. The do-it-tomorrow moment for Block 3.',
  'Individual agents, new agents',
  short="\"My neighbor got 600, I want 650.\" Your exact words?")

bridge("So the report does the arguing for you. Before we get to the business side, I have to ask about the time you tried to break into the wrong house.")

# ---------------- STORY BREAK
h2('Story Break (31:00-32:00)')
p('Sixty seconds. A laugh before the heaviest block, and a re-hook at the spot where attention usually dips. Don\'t follow up. Laugh, then read the bridge.', italic=True)
rich([('SAY THIS: ', True), ('"Tell me about the house you tried to get into that wasn\'t even for sale."', True)], space=4)
quoted('What happened:', 'The listing agent put the sign AND the lockbox on the wrong house. Let her tell it.')
bridge("So even the best data can't save you from a lockbox on the wrong house. Last thing, because you're in the middle of something most agents never plan for: taking over the family business.")

# ---------------- BLOCK 4
h2('Block 4: The Hand-Off (32:00-40:00)')
p('Audience note: broker-owners and team leads, but also every agent with a book of business and no plan for it.', italic=True)
p('Arc: the plan, the hard year, the first step.', italic=True)

q(12, "HousingWire wrote about you and your mom building a succession plan over two decades, and you said \"I think, in many ways, I've always succession planned.\" What does that look like on a Tuesday? Which decisions are yours now, and which are still hers?",
  'What\'s the last decision you two disagreed on?',
  'The real division of labor. Push past the warm version HousingWire printed to an actual disagreement.',
  'Broker-owners, team leaders',
  short="Which decisions are yours now, and which are still your mom's?",
  note='Her dad, Cecil, was part owner and passed away in June 2025. Don\'t bring it up. If she does, give it room: "What did he build that you still use?" Then count to three.')

q(13, "In late 2023 you had an injury that kept you off your feet for almost six months. You came out of it and applied to Harvard, and you wrote that you'd been a \"big fish in a small pond.\" What did you realize you didn't know?",
  'What\'s one thing you changed in the business because of it?',
  'The vulnerable beat. Her honest self-assessment, and the line between local expertise and getting comfortable. Ties back to her best advice: always learning.',
  'All segments',
  short="Six months off your feet, then Harvard. What did you realize you didn't know?",
  permission="Tell me if this is too personal, but")

q(14, "For the agent listening who has a book of business and no plan for what happens to it, what's step one this year?",
  'What happens to their clients if they don\'t do it?',
  'A concrete first step (write down who your clients go to, bring someone in early, overlap for years, not months). The perspective flip to the individual agent.',
  'Individual agents, broker-owners',
  short="Book of business, no plan. What's step one this year?")

# ---------------- CLOSE
h2('The Close (40:00-43:00)')
rich([('Homework (read verbatim): ', True)], space=2)
p('"Here\'s what I want you to do before the next episode. Pick one neighborhood. Pull three numbers from your MLS for last quarter: homes sold, median price, and days on market, and the same three from a year ago. Write three sentences on what changed and what it means for a homeowner there. Send it to ten people who live there. Not next month. This week."', italic=True)
rich([('Guest close: ', True), ('"Allison, where can people find you and read The Cooke Report?" (cookeresidential.com, Instagram @cookeresidential.) Ask pre-show if she\'ll let us link the current edition in the show notes. If the winery came up in RF4, let her plug it here.', False)])

h3('If you\'re running long, cut these first')
bullet('Q10 ', '(the house with no records). Great story, but Block 3 works without it, and the Story Break already gives you one story.')
bullet('Q6 ', '(a prediction you got wrong). Cut only if Q5 already got a real answer.')
bullet('Q14 ', '(step one of succession). Fold it into Q12 as the follow-up.')
bullet('Q5 ', '(cost). Fold it into Q4: "and what does that cost you?"')
p('The Story Break goes only after all four of these. It\'s 60 seconds and it\'s the likeliest clip.', italic=True)

h3('Never cut')
bullet('Q1 ', '(if your job isn\'t to sell, what is it). The callback that names the episode.')
bullet('Q7 ', '(the one-page report). The thing people screenshot.')
bullet('Q9 ', '("my clients don\'t read reports"). The objection said out loud.')
bullet('Q11 ', '(the exact words for the overpriced seller). The script.')
bullet('Q13 ', '(big fish, small pond). The only question that costs her something.')

doc.add_page_break()

# =====================================================================
# 4. RESEARCH BRIEF
# =====================================================================
h1('4. Research Brief')
p('Read the morning of, not during the interview.', italic=True)

h2('4A. Background')
p("Allison grew up in the business. Her mom, Lucia Cooke, got into real estate part time after a master's in education, worked at RE/MAX and Prudential, and opened her own firm in 2014. Her dad, Cecil Cooke Jr., a former mortgage officer, was part owner until he passed away in June 2025. Allison started selling about 22 years ago and ran a local RE/MAX office as broker in charge before joining the family firm. Today she and Lucia are co-owners, with Allison as broker in charge. After an injury in late 2023 she went to Harvard's Advanced Management Development Program in Real Estate.")

h2('4B. Career Timeline')
table(['Year', 'Role / Company', 'Notable'], [
    ['About 2004', 'Starts in real estate', '"22 years ago" (HousingWire, Oct 2026). Year is arithmetic, not stated.'],
    ['Not dated', 'Broker in charge, local RE/MAX office', '"For several years while waiting her turn"'],
    ['2014', 'Cooke Residential goes independent under its own brand', 'Lucia: "a great move... quite a successful year, our very first year out"'],
    ['Nov 2023', 'Injury', 'Immobile for nearly six months (Harvard page)'],
    ['2025', 'Harvard GSD, AMDP in Real Estate, Class 25', 'Plus elective "Story Building" with Steve Tatham'],
    ['Jun 2025', 'Father, Cecil Cooke Jr., passes away', 'He was part owner'],
    ['Oct 2026', 'HousingWire succession feature', 'Co-owner and broker in charge'],
    ['Oct 2026', 'Q3 2026 Triangle market report published', 'Stable prices, more inventory, longer selling times'],
], widths=[1.0, 2.8, 3.0])

h2('4C. What Makes Her Interesting for This Audience')
bullet('A 20-year publishing habit: ', 'almost no agent sticks with one piece of content that long. Proof that consistency, not polish, is the moat.')
bullet('She rejects "just sell": ', 'her worst-advice answer is the opposite of what most sales training says. That\'s the contrarian hook.')
bullet('She\'s in a slowing market now: ', 'more inventory and longer days on market in the Triangle. Her pricing conversations are the ones a lot of listeners are about to have.')
bullet('Succession in progress: ', 'not a finished story. Broker-owners and team leads get a live look at a two-decade handoff.')
bullet('Skeptic of designations: ', 'she wrote that most certifications "cared more about a yearly fee than an advancement of true knowledge." Listeners paying for letters after their name will want to hear that.')

h2('4D. Key Data Points')
table(['Stat', 'Source', 'Confidence'], [
    ['About $32M transaction volume, 2025', 'HousingWire, Oct 8, 2026 ("last year")', 'Medium (reported)'],
    ['Independent under own brand since 2014', 'HousingWire', 'High'],
    ['22 years in the business', 'HousingWire quote; site says "more than 22 years"', 'High'],
    ['The Cooke Report in its 20th year', 'cookeresidential.com/publications', 'Medium (self-reported)'],
    ['Cooke Report "on file" in the UNC library system', 'Harvard GSD page, her bio', 'Unverified'],
    ['Q3 2026: stable prices, growing inventory, longer selling times', 'Her Q3 2026 market report post', 'High'],
    ['Family firm "for over 30 years"', 'Site tagline (counts Lucia\'s career before 2014)', 'Medium'],
    ['Agent count', 'Not found', 'n/a'],
], widths=[3.0, 2.5, 1.3])

h2('4E. Previous Media Appearances')
bullet('HousingWire, Oct 8, 2026 (Jonathan Delozier): ', '"A real estate succession plan built over two decades." Covered the mother-daughter handoff, trust, the 2014 move, her dad. Don\'t re-ask the warm version.')
bullet('Harvard GSD participant story (around late 2024): ', 'Written Q&A on why she applied (the injury, "big fish in a small pond") and leadership.')
bullet('Podcasts: ', 'None found. This may be her first long-form audio interview, so the obvious questions are still fresh, but avoid repeating HousingWire.')

h2('4F. Their Own Words')
table(['Quote', 'Where and when', 'Confidence', 'How D.J. uses it'], [
    ['"Your job is to SELL. Nothing else matters." (worst advice)', 'Her intake form', 'Verbatim', 'Callback in Q1. Read it back word for word.'],
    ['"You are always learning - even if you are learning how NOT to do it." (best advice)', 'Her intake form', 'Verbatim', 'Hold for Q13: "You said you\'re always learning. What did you learn how not to do?"'],
    ['"I think, in many ways, I\'ve always succession planned."', 'HousingWire, Oct 2026', 'Verbatim', 'Opens Q12.'],
    ['"For too long, I have been a \'big fish\' in a \'small pond.\'"', 'Harvard GSD page', 'Verbatim', 'Opens Q13.'],
    ['Most certifications "cared more about a yearly fee than an advancement of true knowledge."', 'Harvard GSD page', 'Verbatim', 'Reserve. If Q13 runs short: "Which designations would you tell an agent to skip?"'],
    ['"Do not answer questions the way you think others want to hear."', 'Harvard GSD page', 'Verbatim', 'Reserve. If she hedges anywhere: "You said not to answer the way people want to hear. So what\'s the real answer?"'],
], widths=[2.4, 1.4, 0.9, 2.1])

h2('4G. Audience Relevance')
table(['Segment', 'What they get'], [
    ['Individual agents', 'A one-page market report template and the exact words for an overpriced seller.'],
    ['Team leaders', 'A piece of content the whole team can send every quarter.'],
    ['Broker-owners', 'How a two-decade succession actually splits decisions, from inside one.'],
    ['New agents', 'One number to learn by Friday, so they sound like an expert before they have deals.'],
], widths=[1.5, 5.3])

doc.add_page_break()

# =====================================================================
# 5. LIVE STREAM
# =====================================================================
h1('5. Live Stream Title, Descriptions and Hashtags')
h2('5A. Live Stream Title')
rich([('Live stream title: ', True), (LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)', False)])
rich([('Backup: ', True), (LIVE_BACKUP + ' (' + str(len(LIVE_BACKUP)) + ' characters)', False)])
p('This doesn\'t have to match the published episode title. Pick that after the interview.', italic=True)

h2('5B. Platform Descriptions')
rich([('Facebook: ', True), ("Allison Zimmerman's worst advice ever was \"your job is to sell.\" Her family has spent almost 20 years explaining the market instead, and it built their brokerage. Drop your questions in the comments!", False)])
rich([('Instagram: ', True), ("What's the worst real estate advice you ever got? Allison Zimmerman's was \"your job is to sell.\" Tell us yours. #MarketReport #RealEstateMarketing #KeepingItReal", False)])
rich([('TikTok: ', True), ("Worst real estate advice ever: \"your job is to sell.\" #realtortips #realestate #marketupdate", False)])
rich([('YouTube: ', True), ("How do you write a local real estate market report clients actually read? Allison Zimmerman, broker in charge of a family brokerage in North Carolina's Triangle, joins D.J. Paris on the Keeping It Real Podcast to share how her family's 20-year market report built their business, how to talk pricing in a slower market, and how she's taking over the family business.", False)])
rich([('LinkedIn: ', True), ("Allison Zimmerman co-owns a family brokerage in Raleigh-Durham that has published its own market report for almost 20 years. We talk about turning market data into business, pricing conversations in a slowing market, and a succession plan built over two decades.", False)])

h2('5C. Hashtags')
bullet('Universal: ', '#KeepingItReal #RealEstatePodcast #DJParis #RealtorLife #RealEstateAgent')
bullet('Episode: ', '#MarketReport #TriangleRealEstate #RaleighRealEstate #DurhamNC #SuccessionPlanning #FamilyBusiness #RealtorTips')
bullet('Guest tag: ', '@cookeresidential (confirm a personal handle pre-show; none found)')

# =====================================================================
# 6. CHAPTERS
# =====================================================================
h1('6. YouTube Chapter Markers')
table(['Timestamp', 'Chapter'], [
    ['0:00', 'The Worst Real Estate Advice: "Your Job Is to Sell"'],
    ['[post-ads]', 'Rapid Fire: Best and Worst Advice'],
    ['', 'If Your Job Isn\'t to Sell, What Is It?'],
    ['', 'Why a Family Brokerage Wrote a Market Report for 20 Years'],
    ['', 'The One Market Number Every Agent Should Know'],
    ['', 'How a Local Market Report Gets Made'],
    ['', 'What a Market Report Costs to Produce'],
    ['', 'When Your Market Prediction Is Wrong'],
    ['', 'A One-Page Market Report With No Budget'],
    ['', 'Pricing Conversations in a Slower Market'],
    ['', '"My Clients Don\'t Read Market Reports"'],
    ['', 'Selling a House With No Records'],
    ['', 'What to Say When a Seller Wants $50K Over Their Neighbor'],
    ['', 'The Wrong House With a Lockbox'],
    ['', 'Taking Over the Family Brokerage'],
    ['', 'Big Fish, Small Pond: Why She Went to Harvard'],
    ['', 'Step One of a Real Estate Succession Plan'],
    ['', 'Homework + Where to Find Allison Zimmerman'],
], widths=[1.2, 5.6])

doc.add_page_break()

# =====================================================================
# 7. STRESS TEST, COUNCIL, POLISH
# =====================================================================
h1('7. Stress Test, Council Review and EP Polish')
h2('7A. Stress Test')
table(['#', 'What broke', 'Fix applied'], [
    ['1', 'Firm name conflict: "Cooke Property Inc." (bio, Harvard) vs. "Cooke Residential" (site, HousingWire).', 'Pre-show check on the card. Intro uses Cooke Residential with a note to swap.'],
    ['2', 'Rapid Fire RF2 spends her worst advice, which is the core topic.', 'Callback line on the card. Q1 is now the callback, asked right out of Rapid Fire.'],
    ['3', 'UNC archive and "oldest wine label" come only from her own bio.', 'Moved to "guest supplied." Kept out of the cold open, titles and intro.'],
    ['4', 'First draft tied the report to the 2008 crash. Not verified, and "20th year" points to about 2006.', 'Removed. Card warns not to link them unless she does.'],
    ['5', 'Drift risk: macro economics lecture, or a general market update.', 'Drift guard line on the card. Q8 limited to her one market.'],
    ['6', 'Q5 (cost) dodgeable with "it\'s worth every penny."', 'Follow-up asks hundreds or thousands. Guidance says don\'t accept "worth it."'],
    ['7', 'First draft asked about her dad\'s death and her injury in one question. Two jobs, and grief can\'t be ambushed.', 'Dad is a note on Q12, only if she raises it. Q13 is the injury and Harvard, with a permission clause.'],
    ['8', 'Gotcha risk on Q6 (a prediction she got wrong).', 'Permission clause added and framed as a credibility point, not a trap.'],
    ['9', 'Overlap with HousingWire on the mother-daughter story.', 'Q12 asks for a real disagreement and the decision split, not "what\'s it like."'],
    ['10', 'Draft Q3 ("what do you explain that agents skip") and Q4 ("one number by Friday") asked the same thing.', 'Cut the weaker one. Block 1 is three questions.'],
    ['11', 'A chapter title said "Plus 10%." $600K to $650K is about 8%.', 'Chapter now says "$50K Over Their Neighbor."'],
    ['12', 'Runtime: 15 questions plus Rapid Fire was at the 43-minute ceiling with no room for a story.', 'Now 14 questions plus a 60-second Story Break. Cut list and never-cut list rewritten.'],
], widths=[0.3, 3.2, 3.3])

h2('7B. Council Review')
p('Run as a separate pass on the finished draft. Convened: MrBeast, Hormozi, Eric Simon, Kane, Miller, Welsh, Youshaei, GaryVee. Witnesses: Heath, Berger. Goal: clips and reach.', italic=True)
table(['Member', 'What they\'d change'], [
    ['MrBeast', '"Your Block 1 opened on an origin question right after Rapid Fire. That\'s a dip at minute two. Lead with the worst-advice callback while it\'s still hot."'],
    ['Alex Hormozi', '"Q3 and Q4 were the same question, and Q4 was the better one. Kill Q3. And skip the stories. Spend the minutes on the template."'],
    ['Eric Simon', '"The wrong-house lockbox is the one agents will send each other, and you buried it as a maybe. Guarantee it."'],
    ['Brendan Kane', '"Her quote is the hook. Keep it in the title. But test two framings of it, not one."'],
    ['Donald Miller', '"\'Her worst advice\' makes her the hero. Make it the advice every agent got. The listener is the hero."'],
    ['Justin Welsh', '"Fine, add the story. But a numbered story break bends the block format. Don\'t make it a habit."'],
    ['Jon Youshaei', '"Your chapter says plus 10%, and 600 to 650 isn\'t 10%. A wrong number in a headline gets corrected in the comments."'],
    ['Gary Vaynerchuk', '"Instagram is the Facebook copy cut shorter. Instagram lives on comments. Ask them something."'],
], widths=[1.4, 5.4])

rich([('The disagreement: ', True), ('Hormozi wants the story minutes spent on the template. Eric wants the lockbox story guaranteed. The goal is clips and reach, so Berger rules for Eric: a funny "this is us" story is high-arousal and gives the sharing agent Social Currency. Decision: the lockbox becomes a scripted 60-second Story Break before Block 4, which also re-hooks the dip MrBeast flagged around minute 32. Cutting the old Q3 pays for the time, so Hormozi still gets his cut.', False)])

table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'The Worst Advice Every Agent Gets: "Your Job Is to Sell" (Allison Zimmerman)', 'Personality + insight', 'Huh (everyone got this advice) before the aha (so what\'s the job?)'],
    ['2', 'Her Worst Advice Ever: "Your Job Is to Sell." What Allison Zimmerman Does Instead', 'Personality', 'Same gap, guest as the hero. The A/B variant.'],
    ['3', 'How to Write a Local Market Report Clients Actually Read (Allison Zimmerman)', 'Insight', 'Answers a question agents already search'],
], widths=[0.3, 3.4, 0.9, 2.2])
p('Recommended: #1. Miller and Kane both get what they wanted: her quote stays, and the listener is the one who got the bad advice. Use #3 as the YouTube title only if the goal shifts to long-tail search.', italic=True)

rich([('Cold open (sharpened): ', True), ('"Allison Zimmerman says the worst advice she ever got was this: your job is to sell, and nothing else matters. Her family\'s firm has spent almost 20 years ignoring it, and what they do instead is something any agent can start this week. We\'re going to talk about that today. Stay tuned."', False, True)])
p('Heath: the first draft said "explaining the market instead," which answered Q1 before the ads. The new version holds the answer back.', italic=True)

table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q1', 'Your worst advice was "your job is to sell." So what\'s the job?', 'Excitement / mild anger', 'Everyone heard that advice. What replaces it?'],
    ['Story Break', 'The house you tried to get into that wasn\'t for sale', 'Amusement', 'How does a lockbox end up on the wrong house?'],
    ['Q11', '"My neighbor got 600, I want 650." Your exact words?', 'Anxiety', 'Every listing agent has this seller this month'],
], widths=[0.9, 2.9, 1.2, 1.8])

table(['Platform', 'Verdict + fix'], [
    ['Facebook', 'Keep. Her quote does the work. Ends on the comment ask.'],
    ['Instagram', 'Fixed. Was the Facebook copy shortened. Now asks followers for their worst advice, which drives comments.'],
    ['TikTok', 'Keep. The quote works as a scroll stopper.'],
    ['YouTube', 'Fixed. "The Cooke Report" assumed people know it (Curse of Knowledge). Now "her family\'s 20-year market report."'],
    ['LinkedIn', 'Keep. Leads with the business, not the quote.'],
], widths=[1.2, 5.6])

rich([('Arc fix: ', True), ('Two sag points. Minute two: fixed by opening Block 1 on the callback instead of the origin question. Minute 32: fixed by the Story Break between the pricing script and the succession block.', False)])
rich([('Why it should work: ', True), ('Heath: the cold open quotes the bad advice and holds the replacement until Q1. Berger: the lockbox story is high-arousal and easy to retell, and Q11 is the anxiety every listing agent is living this month. MrBeast: every block ends on something to do, and the two weakest minutes now have re-hooks.', False)])
rich([('The dissent: ', True), ('Welsh still objects to the Story Break bending the block format. Test it: after this episode publishes, check YouTube audience retention at the Story Break timestamp. If retention holds or rises there, make a 60-second story break a standard slot. If it dips, go back to pure blocks.', False)])

h2('7C. EP Polish (pass 3)')
for line in [
    'Moved the worst-advice callback to Q1 so Block 1 opens on the episode\'s hottest line instead of an origin question.',
    'Cut the old Q3 because it repeated the "one number by Friday" question.',
    'Promoted the wrong-house lockbox story from a maybe to a scripted 60-second Story Break before Block 4, with its own bridge lines in and out.',
    'Renumbered every question (now 1 to 14) and updated the card, 4F, the cut lists and the never-cut list to match.',
    'Rewrote the cold open so it holds back what the firm does instead of selling.',
    'Replaced Title 1 with a version where the listener got the bad advice, and kept the guest-as-hero version as the A/B.',
    'Fixed the "Plus 10%" chapter math to "$50K Over Their Neighbor" and added a chapter for the lockbox story.',
    'Rewrote the Instagram description as a comment prompt and removed "The Cooke Report" from the YouTube description.',
    'Rewrote the cut list so the Story Break goes only after four other questions.',
]:
    bullet('', line)

doc.save("/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Allison_Zimmerman_Interview_Prep.docx")
print('saved', len(LIVE_TITLE), len(LIVE_BACKUP))
