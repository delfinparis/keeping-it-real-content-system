#!/usr/bin/env python3
# Builds the KIRP interview prep .docx for Kevelyn Guzman, Christie's International Real Estate New York
# Built to prompts/06_interview_prep.md + prompts/08_council_pass.md via the kirp-prep skill:
# research -> full draft -> independent stress test + council -> EP polish rewrite
#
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
    if permission:
        quoted('First, say this:', '"' + permission + '"')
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
    quoted('If vague, ask:', if_vague)
    quoted('Ideal answer reveals:', reveals)
    quoted('Serves:', serves)
    if note:
        rich([('PRODUCER NOTE: ', True), (note, False, True)], space=2)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def bridge(text):
    rich([('BRIDGE TO NEXT BLOCK (read as written): ', True), ('"' + text + '"', False, True)])


# =====================================================================
# EPISODE CONSTANTS
# =====================================================================
GUEST = 'Kevelyn Guzman'
SUBTITLE = "Regional Vice President, Christie's International Real Estate New York  |  New York, NY  |  Target runtime 43 minutes"
LIVE_TITLE = "Got a Better Split Offer? Say This to Your Broker First. Kevelyn Guzman"
LIVE_BACKUP = "3 Brokerage Names in 1 Summer: What Agents Ask First. Kevelyn Guzman"
OUT = '/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Kevelyn_Guzman_Interview_Prep.docx'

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
r = sub.add_run('Interview Prep: ' + GUEST)
r.bold = True
r.font.size = Pt(20)
sub2 = doc.add_paragraph()
sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run(SUBTITLE)
r.italic = True
r.font.size = Pt(10)

# =====================================================================
# 1. QUICK REFERENCE CARD
# =====================================================================
h1('1. Quick Reference Card')
p('One page. Glance at this during the interview.', italic=True, space=8)

h3('Who she is')
bullet('Name: ', "Kevelyn Guzman, Regional VP, Christie's International Real Estate New York")
bullet('Track record: ', 'At the firm since 2007. COO, then regional VP since January 2024. More than 100 agents.')
bullet('Her 2026: ', "Coldwell Banker Warburg, then \"Warburg at Compass\" (announced July 24), then Christie's (announced September 8)")
bullet('Awards: ', 'Inman Power Player 2025, RISMedia Newsmaker 2024 and 2025, HousingWire Women of Influence 2024')
bullet('KIR connection: ', 'No prior appearance found. Instagram @kevelynguzman, LinkedIn Kevelyn Guzman')
bullet('Guest type: ', 'B (brokerage executive). Ask everything from the agent\'s side of the desk.')

h3('Before you go live')
bullet('', 'Confirm how she says her first name.')
bullet('', 'Ask if she\'s OK with Q9 (who stayed) and Q10 (what she\'d do differently). It\'s live, so nothing can be cut.')

h3('Do not state as verified (let her say it)')
bullet('', 'Agents recruited (published numbers conflict) or agents lost (nothing published).')
bullet('', '"No one\'s left" was about her 30- and 40-year agents, not the whole firm.')
bullet('', "Christie's had a different New York affiliate until spring 2026. That's not her history. Skip it.")

h3('Episode')
bullet('The Core Topic: ', 'How an agent decides whether to stay or go when the brokerage changes or a better split shows up.')
bullet('Overasked: ', 'Wall Street to real estate, the 2021 Coldwell Banker deal, "agents as clients," market outlook')
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q6, exact line in the question')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'RF1 and RF2 are Block 4. Say "Love it, and we\'re coming back to that." RF2 returns at Q12, RF1 at Q14.')
bullet('Drift guard: ', 'Compass news: "I\'ll leave the corporate side alone. What did it mean for one agent?" Don\'t ask what her firm charges or pays.')
bullet('Your seat: ', 'Kale is 100% commission, so you\'re the other offer. Say it once, at Q7. Don\'t pitch.')
bullet('Numbers, not stories: ', 'Q2, Q6, Q9')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'Got a Better Split Offer? Say This to Your Broker First (Kevelyn Guzman)', 'The agent is the hero. Names the moment, holds back the words. Q8 pays it off.'],
    ['2', '3 Brokerage Names in 1 Summer: What Agents Ask First (Kevelyn Guzman)', 'Two numbers, a verified and unusual fact, guest name.'],
    ['3', '"Keep Your Head Down" Is the Worst Advice in Real Estate (Kevelyn Guzman)', 'Contrarian claim from her intake.'],
], widths=[0.3, 3.9, 2.6])

h2('2B. Cold Open Hook')
p('"Another brokerage calls, and the split\'s better than yours. Kevelyn Guzman leads more than 100 agents in New York, her firm announced two new names about six weeks apart, and she says there\'s one conversation to have before you decide to go. We\'re going to talk about that today. Stay tuned."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
rich([('Short (about 20 seconds): ', True), ('"Kevelyn Guzman is regional vice president of Christie\'s International Real Estate New York, where she supports more than 100 agents. She joined the firm in 2007, when it was Warburg Realty. She also launched the New York City chapter of What Moves Her, an initiative for women in real estate, and she writes for Inman. Kevelyn, welcome to the show."', False, True)])
rich([('Longer (show notes): ', True), ('Kevelyn Guzman is regional vice president of Christie\'s International Real Estate New York, where she leads strategy, oversees internal operations and supports more than 100 agents. She joined the firm in 2007, became chief operating officer, and has led it since January 2024. She launched the New York City chapter of What Moves Her, an initiative for women in real estate, contributes to Inman, and was named a 2025 Inman Power Player. She\'s a native New Yorker with roots in Westchester and enjoys outdoor adventures with her two children.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('How an agent decides whether to stay or go when the brokerage changes or a better split shows up, from the leader on the other side of that conversation.', False)])
rich([('Why this topic: ', True), ('It joins the topics she asked for (change, loyalty beyond splits, opportunity) into one decision every agent faces. In the past podcasts we could check, nobody asked what the two name changes were like agent by agent, or when an agent should leave.', False)])
table(['Block', 'Angle', 'Ends on'], [
    ['1', 'The name on the door changes', 'The words to say to a client'],
    ['2', 'The better split', 'The first sentence to say to your broker'],
    ['3', 'Who stays and who goes', 'The clearest sign it\'s time to leave'],
    ['4', 'Don\'t wait to be noticed', 'The one thing to ask for this week'],
], widths=[0.6, 2.8, 3.4])

doc.add_page_break()

# =====================================================================
# 3. INTERVIEW QUESTIONS
# =====================================================================
h1('3. Interview Questions')
p('Questions are numbered 1 to 14 across all blocks so you can call one out by number. The ghosting re-hook and the "if you have time" question are unnumbered.', italic=True)

h2('Rapid Fire (0:00-2:00, read as written, no follow-ups)')
for i, rq in enumerate([
    "Best real estate advice you've ever received?",
    "Worst real estate advice you've ever received?",
    "One tool or app you can't run your business without?",
    "What would surprise people most about your day-to-day?",
], 1):
    rich([('RF' + str(i) + '. ', True), (rq, False)], space=2)
p('After RF1 and RF2: "Love it, and we\'re coming back to that." RF2 returns at Q12, RF1 at Q14. If RF4 pulls the agents who disappear, same line, it returns at the re-hook. Everything else: "Love it" and move on.', italic=True)

# ---------------- BLOCK 1
h2('Block 1: The Name on the Door Changes (2:00-11:00)')
p('Audience note: Any agent whose brokerage has been bought, merged or renamed, or could be.', italic=True)
p('Arc: the first question, the first week, the checklist, the client call.', italic=True)

q(1, "In July 2026 the news came out that Coldwell Banker Warburg was becoming Warburg at Compass. About six weeks later, it's Christie's. Take me to the day of that second announcement. No names. What was the first question an agent asked you?",
  'What did you say back? Give me the actual words.',
  'A real scene: the fear behind the first question, and how a leader answers when she may not have every answer.',
  'Individual agents, team leaders',
  short="The day the name changed again, what did the first agent ask you?",
  note='Read the long version here. The audience doesn\'t know the story yet.')

q(2, "You wrote, 'People aren't necessarily afraid of change. They're afraid of uncertainty.' In the first week after the news, how many agents did you talk to one on one?",
  'Ten? Fifty? And no names, who did you call first?',
  'A number, a pace, and how she chose who came first.',
  'Team leaders, broker-owners',
  short="In that first week, how many agents did you talk to one on one?")

q(3, "Your Inman column has the checklist: email, website, phone number on the listing sites. When it was real, what got missed?",
  'What did it take to fix it?',
  'The thing the published checklist doesn\'t say. A catch agents can use when their own firm changes.',
  'Individual agents',
  short="When your firm's name changed, what did agents actually forget?")

q(4, "You've written that clients should hear it from their agent, not from an announcement. So I'm your seller and I'm nervous. Call me. What do you say?",
  'Now I say, "Should I be worried?" What do you say?',
  'A short script listeners can copy. Play the seller and let her run it.',
  'Individual agents, new agents',
  short="I'm your nervous seller. Call me and tell me your company's name changed.")

bridge("So that's when the change happens to you. Now let's talk about when somebody calls and offers you one.")

# ---------------- BLOCK 2
h2('Block 2: The Better Split (11:00-20:00)')
p('Audience note: Every producing agent who gets recruiting calls.', italic=True)
p('Arc: the one who stayed, the math, the objection, the first sentence.', italic=True)

q(5, "You wrote about an agent who almost left and stayed because of the culture. No names. Take me into that conversation. What did they say was wrong?",
  'What did you change for them after that?',
  'What sits under a split complaint, beat by beat, and whether the firm did anything different.',
  'Broker-owners, team leaders',
  short="No names. The agent who almost left and stayed. What was wrong?")

q(6, "I've interviewed hundreds of agents, and when they talk about switching, the split comes up almost every time. You tell agents to look at what they'd need to replace. Pick one thing on that list. What would it cost an agent to buy it on their own for a year?",
  'Ballpark. Closer to $1,000 or $10,000?',
  'One dollar figure for something agents forget to count. An outside price, not her firm\'s numbers.',
  'Individual agents',
  short="What's one thing agents forget to price, and what does it cost a year?")

q(7, "I should tell you where I sit. I work at a 100 percent commission brokerage, so I'm the other offer. There's an agent listening who says, culture's nice, but culture doesn't pay my mortgage. What do you tell that agent?",
  'Which agent really is better off taking the higher split?',
  'A straight answer to the strongest objection, including who she thinks should take the money.',
  'Individual agents, broker-owners',
  short="I'm at a 100 percent shop. Culture doesn't pay the mortgage. What do you say?")

q(8, "You say have the growth conversation before the departure conversation. An agent's listening, they're frustrated, and their broker has no idea. What's the first sentence they should say?",
  'And if the broker shrugs, what does that tell the agent?',
  'An opening line and how to read the response. This pays off the title.',
  'Individual agents, new agents',
  short="An agent's frustrated and their broker has no idea. What's their first sentence?")

rich([('RE-HOOK (about 19:00, no number): ', True), ('"Before the show you told me about agents who want to meet, share everything, and then disappear. What\'s the text they should send instead?"', False, True)], space=2)
p('Get the actual text, laugh, move on. It\'s about courtesy, not calling anyone out.', italic=True)

bridge("Some agents disappear. Some stay for 30 years. Let's talk about who stays and who goes.")

# ---------------- BLOCK 3
h2('Block 3: Who Stays and Who Goes (20:00-30:00)')
p('Audience note: Agents wondering if it\'s time to go. Leaders who have lost someone.', italic=True)
p('Arc: the number, the miss, the sign to go.', italic=True)

q(9, "In October 2025 you told a podcast that a lot of your agents had been there 30 and 40 years, and you said, 'No one's left.' That's rare. After two name changes, how many of that group are still with you?",
  'Across the whole firm, are you up or down since July 2026?',
  'A number about her most loyal agents, then why they stayed.',
  'Broker-owners, team leaders',
  short="How many of your 30- and 40-year agents are still with you?",
  permission="You can tell me if this one's off limits, but...",
  note='If she can\'t share a number, don\'t push. Ask: "Without the number, what reason did they give you for staying?"')

q(10, "Looking back at the name changes, what's one thing you'd do differently with your agents?",
  'When did you realize it? Did an agent tell you?',
  'A specific miss. The credibility moment.',
  'Team leaders, broker-owners',
  short="If you did the name change over, what would you do differently?",
  permission="Nobody gets something like that perfect, so if you're open to it...")

q(11, "You wrote that if you've changed firms more than once, pause, because a new logo can't solve old behaviors. So that's when to stay put. When should an agent go?",
  'Tell me about an agent you told to go. No names.',
  'A clear test an agent can use tomorrow, from someone whose job is keeping agents.',
  'Individual agents',
  short="What's the clearest sign an agent should leave their brokerage?")

rich([('IF YOU HAVE TIME (no number). ', True), ('First say: "Tell me if this is too personal, but..." ', False), ('"Early on you had to close three offices and lay off 20 people. What did that teach you about giving hard news?"', False, True)], space=2)
p('She hasn\'t said if the 20 were staff or agents, so don\'t assume either.', italic=True)

bridge("That's the leaving side. But a lot of agents never ask for what they need first, and that takes us back to the worst advice you ever got.")

# ---------------- BLOCK 4
h2('Block 4: Don\'t Wait to Be Noticed (30:00-40:00)')
p('Audience note: Agents who work hard and hope somebody notices. Women moving toward leadership.', italic=True)
p('Arc: the wait, the opportunity, the ask.', italic=True)

q(12, "On your form, your worst advice was keep your head down and eventually someone will notice. You also told HousingWire there were moments you stayed longer than you should have. It doesn't have to be about work. What's one time you waited too long?",
  'What were you waiting for? Then, if it fits: "You\'ve written that women leaders get judged differently. Where did you see that?"',
  'The vulnerable beat, and the women-in-leadership topic through a real moment.',
  'Individual agents, team leaders',
  short="What's one time you waited too long to speak up for yourself?",
  permission="Share as much of this as you want, but...")

q(13, "Every brokerage says it has resources. You say agents need opportunities. What's the last one you created for one agent?",
  'What did that turn into, in deals or dollars?',
  'One example that shows the difference, and what a brokerage is still for as agents get more independent.',
  'Broker-owners, individual agents',
  short="What's the last opportunity you created for one specific agent?")

q(14, "Your best advice was don't wait for someone to give you permission. So an agent's listening who's been keeping their head down. What do they ask their broker for this week?",
  'Give me the sentence. What do they actually say?',
  'A this-week action that sets up the homework.',
  'Individual agents, new agents',
  short="Their head's been down. What do they ask their broker for this week?")

# ---------------- CLOSE
h2('The Close (40:00-43:00)')
rich([('Homework (read verbatim): ', True)], space=2)
p('"Here\'s what I want you to do before the next episode. It comes from Kevelyn\'s Inman column. Write down the three things your business needs most over the next 12 months, then text your broker or team leader and ask for 20 minutes to talk about them. Not next month. This week."', italic=True)
rich([('Guest close: ', True), ('"Kevelyn, where can people find you?" Instagram @kevelynguzman, LinkedIn, christiesrealestateny.com, and her Inman column.', False)])

h3('If you\'re running long, cut these first')
bullet('Q13 ', '(good, but the episode lands without it)')
bullet('Q3 ', '(Q4 is the better client moment)')
bullet('Q6 ', '(Q5 and Q7 carry the split. If you cut it, skip the "hundreds" line.)')
bullet('Q9 ', '(cut it if she asked you to skip it pre-show)')

h3('Never cut')
bullet('Q1 ', '(the scene, and it sets up the whole story)')
bullet('Q7 ', '(the objection, and your honest seat in it)')
bullet('Q8 ', '(pays off the title)')
bullet('Q11 ', '(when to leave)')
bullet('Q14 ', '(sets up the homework)')

doc.add_page_break()

# =====================================================================
# 4. RESEARCH BRIEF
# =====================================================================
h1('4. Research Brief')
p('Read the morning of, not during the interview.', italic=True)

h2('4A. Background')
p('Kevelyn worked on Wall Street, then at a small Midtown real estate firm, before joining Warburg Realty in 2007. She says her early job there was closing three offices, laying off 20 people and fixing failing systems. Coldwell Banker bought the firm in 2021. She became chief operating officer, then took over as regional vice president in January 2024 from Frederick Warburg Peters. In 2026 Compass acquired Coldwell Banker\'s parent, and the firm was renamed twice in one summer. She launched the New York City chapter of What Moves Her in 2023 and writes a regular Inman column.')

h2('4B. Career Timeline')
table(['Year', 'Role / Company', 'Notable'], [
    ['Before 2007', 'Wall Street', 'Real estate investment firm (Inman, 12/5/23); "hedge fund analyst" (podcast notes, 2/4/26)'],
    ['About 2006', 'Small Midtown real estate firm', 'Unnamed. She says it closed after the 2008 crash (podcast, 10/31/25).'],
    ['2007', 'Joins Warburg Realty', 'On that podcast she says 2008. Don\'t argue the year.'],
    ['2021', 'Firm becomes Coldwell Banker Warburg', 'Real Estate News, 9/8/26'],
    ['2023', 'What Moves Her, NYC chapter', 'She was COO (Inman, 5/11/23)'],
    ['Jan 2024', 'Regional vice president', 'Succeeds Frederick Warburg Peters (Inman, 12/5/23)'],
    ['Jul 24, 2026', '"Warburg at Compass" announced', 'Inman, 7/24/26'],
    ['Sep 8, 2026', "Christie's International Real Estate New York announced", 'Inman, RISMedia, Real Estate News, 9/8/26'],
    ['Oct 9, 2026', 'Two teams join from The Agency One Rock', '18 people, per Inman'],
], widths=[1.0, 2.6, 3.2])

h2('4C. What Makes Her Interesting for This Audience')
bullet('She just lived it: ', 'Her firm had three names in one summer. Agents at merging brokerages everywhere want to know what to ask.')
bullet('She wrote the advice down: ', 'Her October and November Inman columns are step-by-step guides. The interview gets the stories behind them.')
bullet('She argues against the split: ', 'D.J. works at a 100% commission firm, so the debate is real and friendly.')
bullet('She started with layoffs: ', 'Her first big assignment was bad news. Leaders can learn how she delivers it.')
bullet('She says speak up: ', 'Her best and worst advice are both about not waiting. That\'s the takeaway for every agent.')

h2('4D. Key Data Points')
table(['Stat', 'Source', 'Confidence'], [
    ['Three firm names between July 24 and September 8, 2026 (46 days between announcements)', 'Inman 7/24/26 and 9/8/26', 'High'],
    ['More than 100 agents', 'Intake; 120 in Inman 9/8/26; 125 on a podcast 10/31/25', 'High as "more than 100"'],
    ['About 145 agents 15 years ago, 125 in fall 2025', 'Real Estate Excellence, 10/31/25', 'Self-reported'],
    ['Closed three offices, laid off 20 people', 'Real Estate Excellence, 10/31/25', 'Self-reported. Staff or agents not stated'],
    ['Agents recruited: about 25 in 2024, 30+, or 38 in her first year', 'Inman 1/6/25; City & State 8/17/26; Agent Brew 6/2/26', 'Unverified, conflicting. Off air'],
    ['Agents who left since July 2026', 'Nothing found', 'Unknown. Ask (Q9)'],
    ['16% of U.S. agents switched firms in 2025', 'Courted analysis via HousingWire, 12/11/26', 'Reported. Courted is a KIR sponsor, say so if you use it'],
], widths=[3.4, 2.2, 1.2])

h2('4E. Previous Media Appearances')
p('Real Estate Excellence with Tracy Hayes (10/31/25): Wall Street, Coldwell Banker deal, agents as clients. The Neighborhood Real Estate Agent with Matt Muscat (12/3/25): a penthouse that took 14 months to sell. Entrepreneur, Among Other Things with Alexander Johnson (2/4/26): mergers. Master Leadership (4/1/26): scaling a brokerage. Agent Brew with Eric Zollinger (6/2/26): standing out, the Compass era. Overasked: how she got from Wall Street to real estate, the 2021 deal, her agent-first culture. The Real Deal and Homes.com also covered the 2026 changes, but both pages were blocked and not read.')

h2('4F. Their Own Words')
table(['Quote', 'Where and when', 'Confidence', 'How D.J. uses it'], [
    ['"Keep your head down, work hard, and eventually someone will notice. Hard work alone isn\'t enough."', 'Intake, Dec 2026', 'Verbatim', 'Callback at Q12'],
    ['"People aren\'t necessarily afraid of change. They\'re afraid of uncertainty."', 'Her Inman column, 10/27/26', 'Verbatim', 'Opens Q2'],
    ['"A new logo can\'t solve old behaviors."', 'Her Inman column, 8/4/26', 'Verbatim', 'Opens Q11. It\'s about agents who switch firms, not her firm\'s rebrand. Don\'t connect it to Compass.'],
    ['"Culture has real value, even if you can\'t put a percentage next to it."', 'Her Inman column, 11/30/26', 'Verbatim', 'Read it back in Q7 if she goes general'],
    ['"I\'ve been here 18 years. No one\'s left."', 'Real Estate Excellence transcript, 10/31/25', 'Verbatim', 'Q9. It was about her 30- and 40-year agents, and the question says so.'],
    ['"There were moments I stayed longer than I should have"', 'HousingWire, 5/19/26', 'Reported', 'Q12. She never said stayed where. Let her tell you.'],
], widths=[2.6, 1.3, 0.9, 2.0])

h2('4G. Audience Relevance')
table(['Segment', 'What they get from this episode'], [
    ['Individual agents', 'A way to judge an offer, a client script for a rebrand, and a sign that it\'s time to go.'],
    ['Team leaders', 'How to give bad news and who to talk to first.'],
    ['Broker-owners', 'What agents really want when they bring up the split.'],
    ['New agents', 'What to ask for instead of waiting to be noticed.'],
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
rich([('Facebook: ', True), ('Another brokerage offers you a better split. What do you do first? Kevelyn Guzman leads more than 100 agents in New York, and her firm changed names twice in one summer. We\'re talking about when to stay, when to go, and what to ask. Drop your questions in the comments!', False)])
rich([('Instagram: ', True), ('Better split on the table? Say this first. Live with @kevelynguzman. #KeepingItReal #RealEstateAgent #RealtorTips', False)])
rich([('TikTok: ', True), ('A better split isn\'t always a better deal. Here\'s what to check. #RealtorTips #RealEstateAgent', False)])
rich([('YouTube: ', True), ('Kevelyn Guzman, regional vice president of Christie\'s International Real Estate New York, joins the Keeping It Real Podcast to talk about when real estate agents should switch brokerages and when to stay. We cover how to compare commission splits, what to do when your brokerage rebrands, and what to tell your clients.', False)])
rich([('LinkedIn: ', True), ('Kevelyn Guzman led more than 100 agents through two brokerage name changes in one summer. She joins D.J. Paris to talk about keeping experienced agents through change, and what they\'re really asking for when they bring up the split.', False)])

h2('5C. Hashtags')
bullet('Universal: ', '#KeepingItReal #RealEstatePodcast #DJParis #RealtorLife #RealEstateAgent')
bullet('Episode: ', '#RealtorTips #CommissionSplit #SwitchingBrokerages #RealEstateLeadership #WomenInRealEstate #NYCRealEstate')
bullet('Guest tag: ', 'Instagram @kevelynguzman and @christiesrealestatenewyork, LinkedIn Kevelyn Guzman')

# =====================================================================
# 6. CHAPTERS
# =====================================================================
h1('6. YouTube Chapter Markers')
table(['Timestamp', 'Chapter title'], [
    ['0:00', 'When Your Brokerage Changes Its Name Twice'],
    ['post-ads', 'Rapid Fire: Best and Worst Real Estate Advice'],
    ['~2:00', 'What Agents Ask First When Their Brokerage Rebrands'],
    ['~4:30', 'How a Brokerage Leader Keeps Agents Calm During a Merger'],
    ['~6:30', 'What Agents Forget to Check When a Brokerage Rebrands'],
    ['~8:30', 'What to Tell Clients When Your Brokerage Changes'],
    ['~11:00', 'What Agents Really Want When They Ask for a Better Split'],
    ['~13:30', 'How to Compare Brokerage Offers Beyond the Split'],
    ['~15:30', 'Higher Split or More Support: How Agents Should Decide'],
    ['~17:30', 'What to Say to Your Broker Before You Leave'],
    ['~19:00', 'What to Text After a Brokerage Interview Instead of Ghosting'],
    ['~20:00', 'Why Some Agents Stay at One Brokerage for 30 Years'],
    ['~23:30', 'What a Brokerage Leader Would Do Differently in a Rebrand'],
    ['~26:30', 'When Should You Leave Your Real Estate Brokerage?'],
    ['~30:00', 'Why Keeping Your Head Down Doesn\'t Work'],
    ['~34:00', 'What a Good Brokerage Does for Its Agents'],
    ['~37:30', 'What to Ask Your Broker for This Week'],
    ['~40:00', 'Homework and Where to Find ' + GUEST],
], widths=[1.1, 5.7])

doc.add_page_break()

# =====================================================================
# 7. STRESS TEST, COUNCIL, EP POLISH (filled after pass 2)
# =====================================================================
h1('7. Stress Test, Council Review and EP Polish')
p('Pass 1 was a full draft (build script and .docx). Pass 2 was run on that finished draft by a separate reviewer working from prompts/06 and prompts/08, not by the drafter. Pass 3 is this document. Every row below is a change that is in the document now. Question numbers are the final numbers unless marked "draft."', italic=True)

h2('7A. Stress Test')
table(['#', 'What broke', 'Fix applied'], [
    ['1', '"A new logo can\'t solve old behaviors" was framed as a comment on her own rebrand. She wrote it about agents who switch firms.', 'Checked at the source. 4F corrected, and the quote now opens Q11 in its real context.'],
    ['2', 'The departures question set a quote about 30- and 40-year agents against the whole firm. That\'s an ambush.', 'Q9 asks about that same group. The firm-wide question is the one follow-up.'],
    ['3', 'It\'s live, so a bad moment can\'t be edited out.', 'New card section: clear Q9 and Q10 with her before going live.'],
    ['4', 'Q12 could sound like she regrets staying at her employer.', 'Added "It doesn\'t have to be about work."'],
    ['5', 'Cold open said she looked 100 agents "in the eye." Unverified.', 'Rewritten around the split offer, verified facts only.'],
    ['6', 'Live title and TikTok line asked the public whether to leave her firm.', 'Both now lead with the split decision.'],
    ['7', 'Intro said "through every name on the door." The firm is over 100 years old.', '"She joined the firm in 2007, when it was Warburg Realty."'],
    ['8', 'Intro blurred What Moves Her. She launched the NYC chapter, not the program.', 'Both intros say "the New York City chapter."'],
    ['9', 'Background skipped a job: a small Midtown firm that closed after the 2008 crash.', 'Added to 4A and 4B.'],
    ['10', 'Christie\'s earlier New York affiliate could get mixed up with her firm.', 'Added to "Do not state."'],
    ['11', 'Q3 asked for a checklist she already published.', 'Now asks what got missed when it was real.'],
    ['12', 'Q6 could be dodged with a list, and could push her into her firm\'s pricing.', 'Asks for one outside replacement cost, with a ballpark follow-up. Card guard added.'],
    ['13', 'Q1, Q2, Q11 and Q14 each did two jobs in the draft.', 'Cut to one question each.'],
    ['14', 'The layoffs question broke Block 3 and wasn\'t about choosing a brokerage.', 'Moved to an unnumbered "if you have time" line. List is now 14.'],
    ['15', 'Block 2 opened on math. Arc lines didn\'t match the questions.', 'Block 2 opens on the agent who almost left. All four arc lines rewritten.'],
    ['16', 'Card said RF1 and RF2 both return in one question. Only RF2 did.', 'RF2 returns at Q12, RF1 at Q14.'],
    ['17', 'The bridge into Block 4 stated her answer for her.', 'Now "That\'s the leaving side. But a lot of agents never ask..."'],
    ['18', 'Homework used her idea without credit. "This summer" and "last fall" will go stale.', 'Homework credits her column. Spoken questions use exact dates.'],
    ['19', 'Never-cut list leaned on a question she may decline and left out the title\'s payoff.', 'Q9 out, Q8 in.'],
    ['20', 'Two chapter titles put her on the spot in public.', 'Renamed.'],
], widths=[0.3, 3.0, 3.5])

h2('7B. Council Review')
h3('Interviewer Council (the questions)')
p('Convened: Ferriss (chair), Cowen, Swisher, Gross, Raz, King, Oprah. Witnesses called: Cognitive Interview, Hart et al., Brooks and John, Sawatsky.', italic=True)
table(['Member', 'Question(s)', 'What they\'d change', 'New wording'], [
    ['Ferriss', 'Never-cut, Q8', 'You put a question she can decline on the list and left off the one agents will copy.', 'Never cut: Q1, Q7, Q8, Q11, Q14'],
    ['Cowen', 'Q3, Q6', 'She published both answers. Don\'t ask her to recite them.', '"When your firm\'s name changed, what did agents actually forget?"'],
    ['Gross', 'Q9, Q11, Q12', 'You have her words, so use them for what she meant.', '"So that\'s when to stay put. When should an agent go?"'],
    ['Swisher', 'Q9, Q13', 'Every firm claims opportunities. Make her prove one.', 'If-vague: "What did that turn into, in deals or dollars?"'],
    ['Raz', 'Block 2 order', 'You\'re doing math before I know why anyone cares.', 'The agent who almost left now opens the block (Q5).'],
    ['King', 'Q2, Q7, Q14', 'Too many questions inside the questions. One each.', '"What do they ask their broker for this week?"'],
    ['Oprah', 'Q12', 'The only place it costs her something. Let her choose the story.', '"It doesn\'t have to be about work."'],
], widths=[1.1, 0.7, 2.5, 2.5])
rich([('Checks failed and fixed: ', True), ('Never-cut list (Ferriss). Builds on the last answer (Gross, layoffs benched). Not already answered (Cowen, Q3 and Q6). One question at a time (Sawatsky, Q1, Q2, Q11, Q14). Scene first (Raz, Q5). Prove it (Swisher, Q13).', False)])
rich([('The fight: ', True), ('Swisher wanted the firm-wide departure number as the main question. Raz and Oprah said it costs the relationship and gets a non-answer. Ruling: the long-timers first, the firm-wide number as the one follow-up. Pressure goes on the claim, not the person.', False)])
rich([('Witness rulings: ', True), ('Anchoring Q1 and Q5 to one event gets more correct detail: grade A, upheld. The sensitive number will offend her: grade A evidence says people overestimate that cost, so Q9 stays with its out. Short questions get better answers: grade C only, kept for clarity.', False)])
rich([('They\'d all keep: ', True), ('Q11. ', False), ('Cut first: ', True), ('the layoffs question (benched).', False)])

h3('Short-Form Council (the packaging)')
p('Convened: Kane, Miller, Hormozi, MrBeast, Eric Simon, Youshaei, Chris Do. Witnesses: Heath, Berger. Goal: reach among producing agents nationwide, and a guest who\'s glad she came.', italic=True)
h3('Member notes')
table(['Member', 'What they\'d change'], [
    ['Kane', '"Three names is your strongest pattern break. Don\'t bury it, test it."'],
    ['Miller', '"The draft title is about her firm\'s problem. The hero is the agent with an offer on the table."'],
    ['Hormozi', '"The title makes a promise. Q8 is the reward, so never cut it."'],
    ['MrBeast', '"Math then objection is a money lecture. Open Block 2 on the agent who almost left."'],
    ['Eric Simon', '"The ghosting text is the \'this is us\' moment. Make her say the actual text."'],
    ['Youshaei', '"Agents search for what to say to their broker. They don\'t search for three names in one summer."'],
    ['Chris Do', '"Everyone wants the script. Give me the time she waited too long."'],
], widths=[1.6, 5.2])
h3('Title (pick one to run, keep the others to A/B)')
table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'Got a Better Split Offer? Say This to Your Broker First (Kevelyn Guzman)', 'Text', 'Names the situation, withholds the words'],
    ['2', '3 Brokerage Names in 1 Summer: What Agents Ask First (Kevelyn Guzman)', 'Stat', 'Unexpected event, withholds the question'],
    ['3', '"Keep Your Head Down" Is the Worst Advice in Real Estate (Kevelyn Guzman)', 'Insight', 'Breaks a belief, but gives away the point'],
], widths=[0.3, 3.4, 1.2, 1.9])
rich([('Recommended: ', True), ('#1. It\'s national, it won\'t date, the listener is the hero, and Q8 pays it off. #2 is the live backup.', False)])
rich([('Cold open (sharpened): ', True), ('"Another brokerage calls, and the split\'s better than yours. Kevelyn Guzman leads more than 100 agents in New York, her firm announced two new names about six weeks apart, and she says there\'s one conversation to have before you decide to go. We\'re going to talk about that today. Stay tuned."', False, True)])
h3('The clip engine')
table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q11', '"What\'s the clearest sign an agent should leave their brokerage?"', 'Anxiety', 'A leader whose job is keeping agents says when to go'],
    ['Q7', '"I\'m at a 100 percent shop. Culture doesn\'t pay the mortgage. What do you say?"', 'Anger, amusement', 'Will she concede?'],
    ['Q8', '"An agent\'s frustrated and their broker has no idea. What\'s their first sentence?"', 'Anxiety', 'The exact words'],
], widths=[0.5, 3.3, 1.4, 1.6])
h3('Live-description scrub')
table(['Platform', 'Verdict and fix'], [
    ['Facebook', 'Fixed: leads with the listener\'s offer, not her firm\'s year.'],
    ['Instagram', 'Fixed: "Say this first" matches the title.'],
    ['TikTok', 'Fixed: dropped "Would you have stayed?"'],
    ['YouTube', 'Kept. Clear and searchable.'],
    ['LinkedIn', 'Fixed: opens on her leadership, since her own network will see it.'],
], widths=[1.2, 5.6])
rich([('Arc fix: ', True), ('The sag was minutes 11 to 16, math and objection back to back. Block 2 now opens on a scene, and the layoffs question is out of the Block 3 run.', False)])
h3('Why it should work')
bullet('Curiosity (Heath): ', 'The title opens the gap and holds the answer until Q8. No need to know the guest.')
bullet('Share driver (Berger): ', 'Practical value. "Talk to your broker before you take the split" survives a one-sentence retelling.')
bullet('Retention (MrBeast): ', 'A scene opens Block 2, and the ghosting text resets attention before Block 3.')
rich([('The dissent: ', True), ('Kane. "Better split" is a crowded topic and the odd fact is the edge. Test: run #1 live, then try #2 as the published YouTube title and compare click-through.', False)])

h2('7C. EP Polish (pass 3)')
for line in [
    'Moved the "new logo" quote into Q11, where it means what she wrote.',
    'Rewrote Q9 around her 30- and 40-year agents and added a pre-show check for Q9 and Q10.',
    'Replaced the live title, backup and cold open so the listener\'s split decision leads.',
    'Reordered Block 2 to open on the agent who almost left.',
    'Benched the layoffs question and cut the list from 15 to 14 to protect the runtime.',
    'Rewrote Q3 and Q6 so she can\'t repeat her own columns.',
    'Added "It doesn\'t have to be about work" to Q12 and made the women-in-leadership follow-up open.',
    'Tied RF1 to Q14 so her best advice pays off at the end.',
    'Moved the permission line above the short version so D.J. reads it first.',
    'Rewrote both intros, the Block 2 and Block 3 bridges, the arc lines, the homework, the cut lists, the chapters and four live descriptions.',
    'Added the Midtown firm to her background and the earlier Christie\'s affiliate to the landmines.',
]:
    bullet('', line)

doc.save(OUT)
print('saved', OUT, '| live title', len(LIVE_TITLE), '| backup', len(LIVE_BACKUP))
