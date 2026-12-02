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
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q10 only. "I\'ve interviewed hundreds of agents, and almost all of them say they send a market update. Almost none can tell me who read it."')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'Rapid Fire RF2. Her worst advice, "Your job is to SELL. Nothing else matters," IS the episode. Say "Love it, and we\'re coming back to that." Q2 is the callback. RF4 (day-to-day) will probably spend the winery. That\'s fine. Let it go.')
bullet('Drift guard: ', 'She loves macro data. If it turns into a national economy lecture, say "Bring it down to one Durham seller. What do you tell them?"')
bullet('Story bank (from her intake): ', 'House with zero records (Q11). Dumpster fire that wrecked insurance and lending (Q11 follow-up). Wrong house with a sign AND a lockbox (release valve after Q12). The bong with the helicopter parent (only if the room is loose).')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'Her Worst Advice Ever: "Your Job Is to Sell." Allison Zimmerman on What Works Instead', 'Her own words, a contradiction, guest name. Opens the gap: then what is the job?'],
    ['2', 'One Market Report, 20 Years, a Family Brokerage (Allison Zimmerman)', 'Number plus specific claim. Searchable for "real estate market report."'],
    ['3', 'How to Write a Local Market Report Clients Actually Read (Allison Zimmerman, Cooke Residential)', 'Pure how-to search query. Weakest hook, best long-tail.'],
], widths=[0.3, 3.9, 2.6])

h2('2B. Cold Open Hook')
p('"Allison Zimmerman says the worst advice she ever got was this: your job is to sell, and nothing else matters. Her family has spent close to 20 years doing the opposite, explaining the market to people instead of selling to them, and it built a business she now runs. We\'re going to talk about that today. Stay tuned."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
p('Use the firm name she picks pre-show.', italic=True)
rich([('Short (about 20 seconds): ', True), ('"Allison Zimmerman is the broker in charge and co-owner of Cooke Residential, her family\'s firm in North Carolina\'s Triangle. She\'s been selling real estate for 22 years, she co-authors The Cooke Report, a local market report now in its 20th year, and she\'s a 2025 graduate of Harvard\'s Advanced Management Development Program in Real Estate. Oh, and she helps run a winery."', False, True)])
rich([('Longer (show notes): ', True), ('Allison C. Zimmerman is the broker in charge and co-owner of Cooke Residential, a family-owned brokerage serving Raleigh, Durham, Chapel Hill and the rest of North Carolina\'s Triangle. She has more than two decades in residential real estate, working with first-time buyers, new construction and distinctive homes. Her approach starts with the economy: she believes understanding a market begins with the trends that shape it and the needs of the people in it. She co-authors The Cooke Report, the firm\'s annual market report, and writes a quarterly Triangle market update. She is a 2025 graduate of Harvard\'s Advanced Management Development Program in Real Estate through the Graduate School of Design, and she co-owns her family\'s North Carolina winery.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('Explaining the market instead of selling it: how a local market report built a family brokerage, and how any agent can start one this quarter.', False)])
rich([('Why this topic: ', True), ('It\'s the one thing she has that most agents don\'t (a 20-year publishing habit), it\'s copyable by the largest audience segment, and her own worst-advice answer sets it up. The succession story is great but it\'s a broker-owner topic and HousingWire already told it, so it\'s Block 4, not the episode.', False)])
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
p('Questions are numbered 1 to 15 across all blocks, so you can call one out by number.', italic=True)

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
p('Arc: the report, the callback, the method, the one number.', italic=True)

q(1, "Your family has put out The Cooke Report for close to 20 years. Most agents' market update is a screenshot of a chart on Instagram. Why did your family decide to write an actual report?",
  'Who was the first edition for, and how many people got it?',
  'The origin of the habit and what it was meant to do (win listings, keep the sphere, prove expertise). Sets the stakes for the whole episode.',
  'Individual agents, broker-owners',
  short="Close to 20 years of a market report. Why write one at all?")

q(2, "At the top you said the worst advice you ever got was \"Your job is to sell, nothing else matters.\" Who told you that, and if your job isn't to sell, what is it?",
  'Give me the job description in one sentence.',
  'Her real philosophy in her own words. This is the clip that names the episode.',
  'All segments',
  short="Your worst advice was \"your job is to sell.\" So what's the job?",
  note='The callback from RF2. Don\'t skip it even if Q1 runs long.')

q(3, "Your bio says understanding a market starts with the economic trends that shape it. When a buyer sits down with you, what do you explain that most agents skip?",
  'Give me a real example from this year.',
  'The specific economic story she tells clients (jobs, inventory, rates, new construction) and how she keeps it short.',
  'Individual agents, new agents',
  short="What do you explain to buyers that most agents skip?")

q(4, "An agent's never explained the economy to a client in their life. What's the one number they should be able to explain by Friday?",
  'Where do they find it, and what do they say about it?',
  'One metric (months of inventory, days on market, list-to-sale ratio) plus where to pull it. Sets up the homework.',
  'Individual agents, new agents',
  short="One number every agent should be able to explain by Friday?")

bridge("So the job is explaining, and it starts with one number. Now let's get into how you turn that into something people keep on the counter for 20 years.")

# ---------------- BLOCK 2
h2('Block 2: How the Report Gets Made (12:00-22:00)')
p('Audience note: agents and team leads who want a repeatable piece of marketing that isn\'t a postcard.', italic=True)
p('Arc: the process, the cost, the miss, the first page.', italic=True)

q(5, "Walk me through one edition. Where does the data come from, who writes it, how long does it take, and who gets it?",
  'Is it printed, emailed, or both? How many copies?',
  'The real system: Triangle MLS pulls, county breakdowns, Issuu, print copies at the Durham office, the list it goes to. Push for hours and headcount.',
  'Individual agents, team leaders',
  short="Walk me through one edition, from data to doorstep.")

q(6, "What does it cost you per edition, in dollars and in hours?",
  'Rough number is fine. Hundreds or thousands?',
  'A real number. Don\'t accept "it\'s worth it." Agents need to know if they can afford this.',
  'Individual agents, broker-owners',
  short="What does an edition cost you, dollars and hours?",
  permission="Tell me if this is none of my business, but")

q(7, "You've been putting predictions in print for almost 20 years. What's one you got wrong, and what happened when clients read it?",
  'Did anyone call you on it?',
  'A real miss and how she handled it. Credibility for the whole idea: being wrong in public didn\'t kill the business.',
  'All segments',
  short="What's a call you got wrong in print?",
  permission="Do you mind if I ask about a miss?")

q(8, "An agent wants to start their own version this quarter. No designer, no budget. One page. What goes on it?",
  'Give me the three sections, in order.',
  'A copyable template (one neighborhood, three numbers, a short "what this means for you"). The screenshot moment.',
  'Individual agents, new agents',
  short="One page, no budget. What goes on it?")

bridge("So anybody can make the report. The harder part is using it across the table from a seller who doesn't want to hear it, and your market is giving you that conversation right now.")

# ---------------- BLOCK 3
h2('Block 3: Data in the Room, Right Now (22:00-32:00)')
p('Audience note: listing agents having tough pricing conversations in a slower market.', italic=True)
p('Arc: the market now, the skeptic, the missing data, the exact words.', italic=True)

q(9, "Your Q3 2026 report says the Triangle has steady prices, more inventory, and homes taking longer to sell. How is the pricing conversation with sellers different this fall than it was two years ago?",
  'What does a seller push back on most right now?',
  'The current-moment beat with her real local numbers. Keep it to one market, hers.',
  'Individual agents, team leaders',
  short="Steady prices, more inventory, slower sales. How's the seller conversation different now?")

q(10, "I've interviewed hundreds of agents, and almost all of them say they send a market update. Almost none can tell me who read it. There's an agent listening thinking, \"My clients don't read reports. They want me to sell the house.\" Answer that agent.",
  'How do you know anyone reads yours?',
  'The objection said out loud. How the report actually turns into business: a listing call, a referral, a seller who shows up already convinced.',
  'Individual agents, broker-owners',
  short="\"My clients don't read reports.\" Answer that agent.")

q(11, "You had a house with no records at all. The last thing on file said it was a trailer that burned down in the '70s, and it was a site-built home. You run on data. What do you do when the data doesn't exist?",
  'How did you price it? How did it end?',
  'Her method when MLS and public records fail, and a great story. If she has time, the dumpster fire that wrecked insurance and lending fits here as the follow-up: what the data never warns you about.',
  'Individual agents',
  short="The house with zero records. What do you do when there's no data?")

q(12, "A seller says, \"My neighbor got 600, so I want 650.\" What are your exact words?",
  'Say it like you\'d say it at the kitchen table.',
  'A script agents can steal, built on the report instead of an opinion. The do-it-tomorrow moment for Block 3.',
  'Individual agents, new agents',
  short="\"My neighbor got 600, I want 650.\" Your exact words?",
  note='Release valve if Block 3 feels heavy: "Tell me about the time you tried to get into the wrong house." (Sign and lockbox on the wrong house.)')

bridge("So the report does the arguing for you. Last thing, because you're in the middle of something most agents never plan for: taking over the business.")

# ---------------- BLOCK 4
h2('Block 4: The Hand-Off (32:00-40:00)')
p('Audience note: broker-owners and team leads, but also every agent with a book of business and no plan for it.', italic=True)
p('Arc: the plan, the hard year, the first step.', italic=True)

q(13, "HousingWire wrote about you and your mom building a succession plan over two decades, and you said \"I think, in many ways, I've always succession planned.\" What does that look like on a Tuesday? Which decisions are yours now, and which are still hers?",
  'What\'s the last decision you two disagreed on?',
  'The real division of labor. Push past the warm version HousingWire printed to an actual disagreement.',
  'Broker-owners, team leaders',
  short="Which decisions are yours now, and which are still your mom's?",
  note='Her dad, Cecil, was part owner and passed away in June 2025. Don\'t bring it up. If she does, give it room: "What did he build that you still use?" Then count to three.')

q(14, "In late 2023 you had an injury that kept you off your feet for almost six months. You came out of it and applied to Harvard, and you wrote that you'd been a \"big fish in a small pond.\" What did you realize you didn't know?",
  'What\'s one thing you changed in the business because of it?',
  'The vulnerable beat. Her honest self-assessment, and the line between local expertise and getting comfortable. Ties back to her best advice: always learning.',
  'All segments',
  short="Six months off your feet, then Harvard. What did you realize you didn't know?",
  permission="Tell me if this is too personal, but")

q(15, "For the agent listening who has a book of business and no plan for what happens to it, what's step one this year?",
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
bullet('Q3 ', '(what you explain that agents skip). Q4 makes the same point more usefully.')
bullet('Q11 ', '(the house with no records). Great story, but the block works without it. Save it for a clip if you have to cut.')
bullet('Q7 ', '(a prediction you got wrong). Cut only if Q6 already got a real answer about risk.')
bullet('Q15 ', '(step one of succession). Fold it into Q13 as the follow-up.')

h3('Never cut')
bullet('Q2 ', '(if your job isn\'t to sell, what is it). The callback that names the episode.')
bullet('Q8 ', '(the one-page report). The thing people screenshot.')
bullet('Q10 ', '("my clients don\'t read reports"). The objection said out loud.')
bullet('Q12 ', '(the exact words for the overpriced seller). The script.')
bullet('Q14 ', '(big fish, small pond). The only question that costs her something.')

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
    ['"Your job is to SELL. Nothing else matters." (worst advice)', 'Her intake form', 'Verbatim', 'Callback in Q2. Read it back word for word.'],
    ['"You are always learning - even if you are learning how NOT to do it." (best advice)', 'Her intake form', 'Verbatim', 'Hold for Q14: "You said you\'re always learning. What did you learn how not to do?"'],
    ['"I think, in many ways, I\'ve always succession planned."', 'HousingWire, Oct 2026', 'Verbatim', 'Opens Q13.'],
    ['"For too long, I have been a \'big fish\' in a \'small pond.\'"', 'Harvard GSD page', 'Verbatim', 'Opens Q14.'],
    ['Most certifications "cared more about a yearly fee than an advancement of true knowledge."', 'Harvard GSD page', 'Verbatim', 'Reserve. If Q14 runs short: "Which designations would you tell an agent to skip?"'],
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
rich([('Instagram: ', True), ("Your job isn't to sell. Allison Zimmerman explains what it is. #MarketReport #RealEstateMarketing #KeepingItReal", False)])
rich([('TikTok: ', True), ("Worst real estate advice ever: \"your job is to sell.\" #realtortips #realestate #marketupdate", False)])
rich([('YouTube: ', True), ("How do you write a local real estate market report clients actually read? Allison Zimmerman, broker in charge of a family brokerage in North Carolina's Triangle, joins D.J. Paris on the Keeping It Real Podcast to share 20 years of The Cooke Report, how to talk pricing in a slower market, and how she's taking over the family business.", False)])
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
    ['', 'Why a Family Brokerage Wrote a Market Report for 20 Years'],
    ['', 'If Your Job Isn\'t to Sell, What Is It?'],
    ['', 'What to Explain to Buyers That Most Agents Skip'],
    ['', 'The One Market Number Every Agent Should Know'],
    ['', 'How a Local Market Report Gets Made'],
    ['', 'What a Market Report Costs to Produce'],
    ['', 'When Your Market Prediction Is Wrong'],
    ['', 'A One-Page Market Report With No Budget'],
    ['', 'Pricing Conversations in a Slower Market'],
    ['', '"My Clients Don\'t Read Market Reports"'],
    ['', 'Selling a House With No Records'],
    ['', 'What to Say When a Seller Wants Their Neighbor\'s Price Plus 10%'],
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
    ['2', 'Rapid Fire RF2 spends her worst advice, which is the core topic.', 'Callback line on the card and Q2 built as the callback. Q2 on the never-cut list.'],
    ['3', 'UNC archive and "oldest wine label" come only from her own bio.', 'Moved to "guest supplied." Kept out of the cold open, titles and intro.'],
    ['4', 'Draft cold open tied the report to the 2008 crash. Not verified, and "20th year" points to about 2006.', 'Removed. Card warns not to link them unless she does.'],
    ['5', 'Drift risk: macro economics lecture, or a general market update.', 'Drift guard line on the card. Q9 limited to her one market.'],
    ['6', 'Q6 (cost) dodgeable with "it\'s worth every penny."', 'Follow-up asks hundreds or thousands. Producer guidance says don\'t accept "worth it."'],
    ['7', 'Draft Q14 asked about her dad\'s death and her injury in one question. Two jobs, and grief can\'t be ambushed.', 'Dad moved to a producer note on Q13, only if she raises it. Q14 is the injury and Harvard, with a permission clause.'],
    ['8', 'Gotcha risk on Q7 (a prediction she got wrong).', 'Permission clause added and framed as a credibility point, not a trap.'],
    ['9', 'Overlap with HousingWire on the mother-daughter story.', 'Q13 asks for a real disagreement and the decision split, not "what\'s it like."'],
    ['10', 'Runtime: 15 questions plus Rapid Fire is the ceiling for 43 minutes.', 'Cut list and never-cut list written.'],
], widths=[0.3, 3.2, 3.3])

h2('7B. Council Review')
p('Convened: Hormozi, Miller, Chris Do, Eric Simon, Kane, MrBeast. Witnesses: Heath, Berger.', italic=True)
table(['Member', 'What they\'d change'], [
    ['Alex Hormozi', '"Q8 and Q12 are the value. A template and a script. Make her say them out loud, word for word."'],
    ['Donald Miller', '"The hero is the agent who hates feeling like a salesperson. Succession is a different movie. Keep it to one block."'],
    ['Chris Do', '"Q14 is where she\'s human. Big fish, small pond is a confession. Don\'t rush it."'],
    ['Eric Simon', '"The wrong-house lockbox story is the clip agents send each other. Don\'t let it get cut."'],
    ['Brendan Kane', '"Your strongest title is her own quote. People click on the worst advice. Run Title 1."'],
    ['MrBeast', '"Block 2 is process. Process sags. Q7, the miss, has to land in the middle of it."'],
], widths=[1.4, 5.4])

table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'Her Worst Advice Ever: "Your Job Is to Sell." Allison Zimmerman on What Works Instead', 'Personality + insight', 'Huh (that\'s the advice everyone gets) before the aha (then what?)'],
    ['2', 'One Market Report, 20 Years, a Family Brokerage (Allison Zimmerman)', 'Stat', 'How did one report build a company?'],
    ['3', 'How to Write a Local Market Report Clients Actually Read (Allison Zimmerman, Cooke Residential)', 'Insight', 'Answers a question agents already search'],
], widths=[0.3, 3.4, 0.9, 2.2])
p('Recommended: #1 for the episode and the clips. Use #3 as the YouTube title if the goal is long-tail search.', italic=True)

rich([('Cold open (sharpened): ', True), ('Kept as written in 2B. It leads with her quote, holds back what the job actually is, and uses only verified facts.', False)])

table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q2', 'Your worst advice was "your job is to sell." So what\'s the job?', 'Excitement / mild anger', 'Everyone heard that advice. What\'s the replacement?'],
    ['Q12', '"My neighbor got 600, I want 650." Your exact words?', 'Anxiety', 'Every listing agent has had this seller this month'],
    ['Q11', 'The house with zero records', 'Amusement / awe', 'How do you sell a house that doesn\'t exist on paper?'],
], widths=[0.5, 3.1, 1.3, 1.9])

table(['Platform', 'Verdict + fix'], [
    ['Facebook', 'Keep. Her quote does the work. Ends on the comment ask.'],
    ['Instagram', 'Keep. Short.'],
    ['TikTok', 'Keep. The quote works as a scroll stopper.'],
    ['YouTube', 'Keep. "Market report," "real estate," guest name and the show name all appear.'],
    ['LinkedIn', 'Keep. Leads with the business, not the quote.'],
], widths=[1.2, 5.6])

rich([('Arc fix: ', True), ('Block 2 is the most likely sag (process talk). Q7, the prediction she got wrong, sits between the cost question and the template to put tension in the middle of it.', False)])
rich([('Why it should work: ', True), ('Heath: the cold open quotes the bad advice and holds the replacement until Q2. Berger: Q12 is a high-anxiety, high-recognition moment agents share with each other. MrBeast: every block ends on something to do, so there\'s a payoff every 10 minutes.', False)])
rich([('The dissent: ', True), ('Eric Simon wants the funny stories up front as the cold open. Test it: cut the wrong-house lockbox story as a standalone Short and compare it to the Q2 clip after 7 days.', False)])

h2('7C. EP Polish (pass 3)')
for line in [
    'Made the core topic the market report, not the succession story, because it\'s the copyable part for the biggest audience and HousingWire already told the family story.',
    'Built Q2 as the RF2 callback and added the callback line to the card.',
    'Removed the 2008 crash link from the cold open because it wasn\'t verified.',
    'Moved the UNC archive and the winery claim out of everything said as fact.',
    'Split the grief and injury question. Her dad is now a note on Q13 only if she raises him.',
    'Added permission clauses to Q6 (money), Q7 (a public miss) and Q14 (the injury) and nowhere else.',
    'Turned her intake stories into a story bank on the card, with the no-records house as Q11 and the lockbox story as a release valve.',
    'Made sure every short version is under 20 words and every block ends on an action.',
]:
    bullet('', line)

doc.save("/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Allison_Zimmerman_Interview_Prep.docx")
print('saved', len(LIVE_TITLE), len(LIVE_BACKUP))
