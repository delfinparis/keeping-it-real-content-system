#!/usr/bin/env python3
# Builds the KIRP interview prep .docx for Matthew Gluck, Founder and Principal Broker, NestEdge Realty (Chappaqua, NY)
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


# =====================================================================
# EPISODE CONSTANTS (fill first; everything below reads these)
# =====================================================================
GUEST = 'Matthew Gluck'
FIRST = 'Matthew'
SUBTITLE = 'Founder and Principal Broker, NestEdge Realty  |  Chappaqua, NY  |  Target runtime 43 minutes'
LIVE_TITLE = "Your Client Knows What It Sold For. Do You Know Why? Matthew Gluck"
LIVE_BACKUP = "Your Buyer Saw the Listing First. So Why Hire You? Matthew Gluck"
OUT = '/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Matthew_Gluck_Interview_Prep.docx'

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
# 1. QUICK REFERENCE CARD (one page, bullets only)
# =====================================================================
h1('1. Quick Reference Card')
p('One page. Glance at this during the interview.', italic=True, space=8)

h3('Who he is')
bullet('Name: ', 'Matthew Gluck, founder and principal broker, NestEdge Realty (founded 2017), about 15 agents')
bullet('Angle: ', 'Lower-commission, full-service brokerage. Still represents buyers and sellers. NY mortgage loan originator.')
bullet('Before real estate: ', '18 years on Wall Street (his bio; not in his intake, firms not public). Intro only, not a question.')
bullet('In the news: ', 'Real Estate News, 12/15/26: his AI "second brain" and listing fact-check')
bullet('KIR connection: ', 'First appearance. Facebook /nestedgerealty, LinkedIn /in/matthew-gluck-64406913. Instagram: get pre-show.')
bullet('Guest type: ', 'B (broker-owner) who still represents buyers and sellers. Ask as an agent; Q7 if-vague flips to broker-owners.')

h3('Do not state as verified (let him say it)')
bullet('', '"$650 million closed" is press-release copy. Off air.')
bullet('', 'Wall Street years, MLO license, mortgage deal count: his words. "He tells us."')
bullet('', '"Every showing" and "lowest commissions": PR copy. Ask, don\'t assert. No commission or rebate %.')

h3('Episode')
bullet('The Core Topic: ', 'Your client already knows what the house down the street sold for. Your job is knowing why.')
bullet('NOT this episode: ', 'Westchester or any local market update. Audience is national.')
bullet('Overasked: ', 'His own podcast already did pricing, cover photos, open houses, rates. Skip those.')
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q12, exact line in the question.')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'RF1 (database), RF2 (skip showings) and maybe RF3 (AI) and RF4 (showings, terrace) all live in blocks. Say "Love it, and we\'re coming back to that." Callbacks: RF1 at Q12, RF2 at Q5, AI at Q14, terrace at the re-hook.')
bullet('Terrace story: ', 'It was a PREVIEW, not a showing. Don\'t call it a showing. Let him tell it.')
bullet('Drift guards: ', 'Local market: "Let\'s keep it national. What would that look like for an agent in Ohio?" Rates or the mortgage platform: "For an agent with no loan license, what\'s the takeaway?"')
bullet('Numbers, not stories: ', 'Q3, Q7, Q9, Q13')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'Your Client Knows What It Sold For. Do You Know Why? (Matthew Gluck)', 'D.J.\'s anchor line. Puts the listener on the spot and holds the answer. Guest name.'],
    ['2', 'The Worst Advice He Ever Got? Skip Your Own Showings. (Matthew Gluck)', 'Contrarian claim against a habit most listeners have. Guest name.'],
    ['3', 'Your Client Brought the Zillow Comp. Here\'s What You Say Next (Matthew Gluck)', 'Names the scene every agent knows, withholds the words.'],
], widths=[0.3, 3.9, 2.6])

h2('2B. Cold Open Hook')
p('"Your buyer saw the new listing before you did, and they already know what the house down the street sold for. Matthew Gluck says that number isn\'t what they\'re paying you for, so what is? We\'re going to talk about that today. Stay tuned."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
rich([('Short (about 20 seconds): ', True), ('"Matthew Gluck is the founder and principal broker of NestEdge Realty, which he started in 2017 after, he tells us, 18 years on Wall Street. He leads about 15 agents and still represents buyers and sellers himself. He\'s also a licensed mortgage loan originator, so he sees the money side of every deal. Matthew, welcome to the show."', False, True)])
rich([('Longer (show notes): ', True), ('Matthew Gluck is the founder and principal broker of NestEdge Realty, a residential brokerage he launched in 2017 after what he describes as 18 years on Wall Street. He leads about 15 agents and stays active in day-to-day sales. He\'s a licensed mortgage loan originator and calls himself an advisor first, even when the advice is "don\'t buy this one." He believes listing agents belong at their own showings.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('When the client has the same data you do, an agent\'s value is judgment: knowing why a house sold, being in the room, telling clients what they don\'t want to hear, and staying close to the people who aren\'t buying yet.', False)])
rich([('Why this topic: ', True), ('It is the question every agent in the country is getting from clients right now, and it is the one thing Matthew asked to talk about. His own podcast only covered local tactics.', False)])
table(['Block', 'Angle', 'Ends on'], [
    ['1', 'Why it sold, not what it sold for', 'The one comp conversation to have at your next appointment'],
    ['2', 'Being in the room (showings)', 'What to do at your next showing instead of the lockbox'],
    ['3', 'Advice that costs you the deal', 'The agent who needs the deal, answered'],
    ['4', 'The database you\'re ignoring', 'The past clients to call this week and what to say first'],
], widths=[0.6, 2.8, 3.4])

doc.add_page_break()

# =====================================================================
# 3. INTERVIEW QUESTIONS
# =====================================================================
h1('3. Interview Questions')
p('Questions are numbered 1 to 15 across all blocks so you can call one out by number. The terrace re-hook is unnumbered.', italic=True)

h2('Rapid Fire (0:00-2:00, read as written, no follow-ups)')
for i, rq in enumerate([
    "Best real estate advice you've ever received?",
    "Worst real estate advice you've ever received?",
    "One tool or app you can't run your business without?",
    "What would surprise people most about your day-to-day?",
], 1):
    rich([('RF' + str(i) + '. ', True), (rq, False)], space=2)
p('After RF1 (database), RF2 (skip your showings), or an AI answer on RF3: "Love it, and we\'re coming back to that." RF1 returns at Q12, RF2 at Q5, AI at Q14. Everything else: "Love it" and move on.', italic=True)

# ---------------- BLOCK 1
h2('Block 1: Why It Sold, Not What It Sold For (2:00-11:00)')
p('Audience note: Every producing agent has a client who shows up with the Zillow comp. This block gives them the answer.', italic=True)
p('Arc: the line, a real comp, the money, the client who was right, the move.', italic=True)

q(1, "You wrote us that a buyer often knows a house hit the market before their agent does, and that there's a tremendous difference between knowing what the house down the street sold for and understanding why. Take one real sale and walk me through the why. What did you know that the number didn't show?",
  'What was the one thing about that house you only knew because you\'d been inside it, or talked to the other agent?',
  'A concrete comp read: condition, layout, the seller\'s situation, the financing, the timing. The method behind the "why."',
  'Individual agents, new agents',
  short="Pick one sale. What did you know about why it sold that the number didn't show?")

q(2, "You're also a licensed loan originator. Give me one deal where the financing explained why a house sold for what it did, or changed what you told the client.",
  'What\'s the one financing question any agent can ask without a license?',
  'How the money side (appraisal, buyer qualification, terms) feeds the "why," as a habit agents can copy without the license.',
  'Individual agents',
  short="Give me one deal where the financing explained the price.")

q(3, "Here's the tension. Sometimes the client did their homework and they're right, and you're the one who's off. Out of your last ten pricing conversations, how often was that true?",
  'And in that moment, what did you actually say to the client?',
  'A number first, then the exact way he handles being wrong without losing the client. Take the number, not an anecdote.',
  'Individual agents',
  short="Out of your last ten pricing talks, how often was the client right?")

q(4, "If an agent listening has a listing appointment this week, what's the one comp conversation they should have that shows the seller they know the why, not just the number?",
  'Say it the way you\'d say it at the kitchen table.',
  'A do-it-tomorrow script for presenting comps with reasons attached.',
  'Individual agents, new agents',
  short="Listing appointment this week. What's the one comp conversation they should have?")

bridge("So the number is free and the why is the job. And you learn the why by being in the house, which brings us to the worst advice you ever got.")

# ---------------- BLOCK 2
h2('Block 2: Being in the Room (11:00-21:00)')
p('Audience note: Listing agents who rely on the lockbox. Also broker-owners, because this is a rule he enforces.', italic=True)
p('Arc: the callback, what you hear, the laugh, the math, the next showing.', italic=True)

q(5, "In Rapid Fire you said the worst advice you ever got was that listing agents don't need to go to their own showings. Plenty of agents believe that. Why are you so sure it's wrong?",
  'What\'s something you learned standing in a showing that you never would have learned from the lockbox?',
  'His full case for attending showings, in his words.',
  'Individual agents',
  short="Worst advice: skip your own showings. Why are you so sure that's wrong?")

q(6, "So what actually happens at that showing? What are you listening for, and what do you send the seller afterward?",
  'What do you send the seller after, and how fast? Same day?',
  'The mechanism: the objections he hears live and the feedback loop back to the seller and to pricing. Builds on Q5, doesn\'t repeat it.',
  'Individual agents',
  short="What are you listening for at a showing?")

rich([('RE-HOOK (about 17:00, no number, no follow-up): ', True), ('"OK, I have to ask. I hear you once needed the police to get out of a house. What happened?"', False, True)], space=2)
p('Laugh, then move on to Q7. It was a preview with one of his agents, not a showing.', italic=True)

q(7, "You've built NestEdge as a lower-commission brokerage, and you've said your listing agents go to their own showings. How does that work for your agents' time and income?",
  'How many showings did your busiest listing agent attend last month? And for the broker-owners listening: how do you get agents to actually do it, and what happens when one doesn\'t?',
  'The economics of lower commission plus high effort, a real number, and how a broker makes a service rule stick.',
  'Broker-owners, team leaders',
  short="Lower commission, and your agents go to showings. How does that math work?",
  permission="Do you mind if we talk money for a second?")

q(8, "For the agent who hasn't been to one of their own showings in a year, what should they do at the next one?",
  'Give me the one question they should ask the buyer before they leave.',
  'A simple first step: show up, one thing to point out, one question to ask, one note to send the seller.',
  'Individual agents, new agents',
  short="If you haven't been to your own showing in a year, what do you do at the next one?")

bridge("Being in the room is also where you find out a house is wrong for your buyer. So let's talk about telling them.")

# ---------------- BLOCK 3
h2('Block 3: Advice That Costs You the Deal (21:00-31:00)')
p('Audience note: Agents who feel pressure to close anything they can. This is where trust and referrals come from.', italic=True)
p('Arc: the last time, the cost, the other side, the hungry agent.', italic=True)

q(9, "You told us you'll talk clients out of buying a house. When's the last time you actually did that, and what did walking away cost you?",
  'Roughly what was the commission on that one? Did they come back? What did you take from it?',
  'A real recent story with a dollar figure, whether it came back as a deal or a referral, and what it meant to him.',
  'Individual agents',
  short="Last time you talked a client out of a house. What did it cost you?",
  permission="Tell me if you'd rather not put a number on this, but...")

q(10, "Now the other side. Walk me through the last house where you told a buyer 'this one's your call,' even though you didn't love it. What made it their call?",
  'What are the two or three things that, if you see them, you always speak up?',
  'His line between a dealbreaker and a preference, through a real house. His blog talks about helping clients sort what they can compromise on.',
  'Individual agents, new agents',
  short="Last time you let a buyer decide on a house you didn't love?")

q(11, "Let me say the objection out loud. There's an agent listening with two deals in the pipeline and a mortgage due. Telling a buyer not to buy sounds great when you're doing fine. What do you say to that agent?",
  'Tell me if this is too personal, but what did you do when you were the one who needed the deal?',
  'Whether advisor-first works when you\'re hungry, and the long-game math: what honest advice brings back over years.',
  'New agents, individual agents',
  short="What about the agent who needs the deal to pay the mortgage?")

bridge("And that buyer you told no is still in your phone. Let's talk about them.")

# ---------------- BLOCK 4
h2('Block 4: The Database You\'re Ignoring (31:00-40:00)')
p('Audience note: Every agent with past clients they haven\'t called. Biggest, cheapest source of business for the largest segment.', italic=True)
p('Arc: the callback, the cadence, the AI brain, this week.', italic=True)

q(12, "Your best advice was to spend as much time on people you already know as on new ones. I've interviewed hundreds of agents, and almost every one tells me their best business comes from people they already know. So why do so many agents still chase strangers?",
  'What share of your own business last year came from past clients, referrals, or people who went quiet?',
  'Why agents neglect the database, plus his own number for repeat and referral business.',
  'Individual agents',
  short="Your best business is people you know. Why do agents still chase strangers?")

q(13, "Walk me through your system. Who do you reach out to, and how often?",
  'How many people is that, and how many touches a month? And what do you say to someone who isn\'t buying for three years?',
  'The cadence and the message for current, past and inactive contacts. Numbers.',
  'Individual agents, team leaders',
  short="Walk me through who you contact and how often.")

q(14, "Real Estate News wrote about the AI second brain you built. They said it watches your notes, texts, emails and calls, and it took a few hours of prompting. What's it built on, and what does it do with the people you haven't talked to in a while?",
  'Give me one thing it caught that you would have missed. And you told them the biggest-ROI move is getting AI to recommend you as the top agent. What\'s step one?',
  'The current-moment piece: a cheap AI setup that keeps relationships from going cold, with the tool named.',
  'Individual agents, team leaders',
  short="What's your AI second brain built on, and what does it catch?",
  note='One question only. If he goes deep on tools: "For someone who\'s never done this, what\'s step one?"')

q(15, "If someone listening does one thing with their database this week, what is it?",
  'How many people, and what do they say in the first sentence?',
  'A this-week action with a number and a script. Sets up the homework.',
  'Individual agents, new agents',
  short="One thing with their database this week. What is it?")

# ---------------- CLOSE
h2('The Close (40:00-43:00)')
rich([('Homework (read verbatim): ', True)], space=2)
p('"Here\'s what I want you to do before the next episode: pull up the last three homes that sold near your best client. For each one, write down one reason it sold for that price, not just the price. Then send one of them to that client with your reason. Not next month. This week."', italic=True)
rich([('Guest close: ', True), ('"Matthew, where can people find you?" Facebook /nestedgerealty, LinkedIn /in/matthew-gluck-64406913, nestedgerealty.com. Ask for his Instagram pre-show.', False)])

h3('If you\'re running long, cut these first')
bullet('Q8 ', '(Q6 already covers what happens at a showing)')
bullet('Q3 ', '(good humility beat, but Block 1 lands without it)')
bullet('Q10 ', '(Q9 and Q11 carry Block 3)')
bullet('Q2 ', '(the money angle is in the intro already)')

h3('Never cut')
bullet('Q1 ', '(the core topic, D.J.\'s anchor line)')
bullet('Q5 ', '(the showings callback)')
bullet('Q9 ', '(the deal he walked away from)')
bullet('Q11 ', '(the objection out loud)')
bullet('Q13 ', '(his best advice, as a system with numbers)')
bullet('Q15 ', '(the database action that sets up the homework)')

doc.add_page_break()

# =====================================================================
# 4. RESEARCH BRIEF
# =====================================================================
h1('4. Research Brief')
p('Read the morning of, not during the interview.', italic=True)

h2('4A. Background')
p('Matthew says he spent 18 years on Wall Street (his bio, firms not named) before founding NestEdge Realty in 2017. He built it as a lower-commission, full-service brokerage with a buyer rebate and a rule that listing agents attend showings. He leads about 15 agents and still represents buyers and sellers. He says he is a licensed NY mortgage loan originator and that NestEdge has done "10 or 15" mortgage deals through East Coast Capital. He started his own podcast in November 2026 and was profiled by Real Estate News in December for his AI use.')

h2('4B. Career Timeline')
table(['Year', 'Role / Company', 'Notable'], [
    ['Before 2017', 'Wall Street, 18 years', 'Firms not public (his bio)'],
    ['2017', 'Founds NestEdge Realty', 'Lower commission, buyer rebate (agent bio, press release)'],
    ['By Jan 2026', 'Mortgage side via East Coast Capital', 'Named in the 1/22/26 press release; "over a year now," 10 to 15 deals (his podcast, 11/10/26)'],
    ['Jan 2026', 'Press release', 'Claims $650M+ closed since 2017 (eznewswire, 1/22/26)'],
    ['Nov 2026', 'Launches NestEdge Realty Podcast', 'Episode 1 with Jamie Fosgate (11/10/26)'],
    ['Dec 2026', 'Real Estate News profile', 'AI second brain and listing fact-check (12/15/26)'],
], widths=[1.0, 2.6, 3.2])

h2('4C. What Makes Them Interesting for This Audience')
bullet('He answers the value question: ', 'He frames an agent\'s worth as judgment, not access. That is the question every listener is getting from clients.')
bullet('He charges less and still shows up: ', 'Lower commission plus listing agents at showings. Agents competing with discounters need to hear how he thinks about effort.')
bullet('He sees the money side: ', 'A loan originator license means he can explain why a house sold in terms of financing, not just finishes.')
bullet('He will say no to a deal: ', 'Talking clients out of buying is a referral strategy listeners rarely hear defended.')
bullet('He built a cheap AI system: ', 'A "second brain" in a few hours of prompting. A practical current-moment example with no big budget.')

h2('4D. Key Data Points')
table(['Stat', 'Source', 'Confidence'], [
    ['Founded 2017', 'Agent bio; press release 1/22/26; his podcast 11/10/26', 'High'],
    ['About 15 agents ("13 to 16")', 'Intake; Jamie Fosgate on his podcast 11/10/26', 'Self-reported'],
    ['$650M+ closed "since 2017" vs "in the past seven years"', 'Press release 1/22/26 vs ipsnews 1/27/26 (both paid wire copy, windows conflict)', 'Unverified'],
    ['18 years on Wall Street', 'nestedgerealty.com agent bio (confirmed verbatim)', 'Self-reported'],
    ['Buyer rebate example: 1% on a $1M home ($10,000)', 'His blog post on rebates (undated)', 'Self-reported example, not a fixed rate'],
    ['10 to 15 mortgage deals', 'His podcast 11/10/26', 'Self-reported'],
    ['AI second brain took "only a few hours of prompting"', 'Real Estate News, 12/15/26 (confirmed)', 'Reported'],
    ['Homes.com: 30 sales, about $51M over 5 years', 'homes.com (search snippet, page blocked)', 'Low. Do not use on air'],
], widths=[3.4, 2.2, 1.2])

h2('4E. Previous Media Appearances')
p('No outside podcast interviews found. His own NestEdge Realty Podcast (episode 1, 11/10/26, with Jamie Fosgate) covered choosing a buyer agent, pricing, cover photos, open houses, local towns and rates. Real Estate News (Dave Gallagher, 12/15/26) profiled his AI use. Overasked: none known, but his own show already did pricing and listing photos, so we stay off those.')

h2('4F. Their Own Words')
table(['Quote', 'Where and when', 'Confidence', 'How D.J. uses it'], [
    ['"there\'s a tremendous difference between knowing what the house down the street sold for and understanding why it sold for that price."', 'Intake, Dec 2026', 'Verbatim', 'Read it back to open Q1'],
    ['"Technology has made information readily available, but it hasn\'t replaced good judgment."', 'Intake, Dec 2026', 'Verbatim', 'Hold for Q1 if he goes generic'],
    ['"If someone is hiring me to sell what is likely their most valuable asset, I should probably be there to sell it."', 'Intake, Dec 2026', 'Verbatim', 'Read back in Q5 if he hedges on showings'],
    ['A low commission should never mean a low effort.', 'ipsnews.net syndicated press release, 1/27/26, indirect speech, not in quotation marks', 'Paraphrase', 'Q7 only as "you\'ve said something like..."'],
    ['"we\'re not salespeople, we\'re in the service business."', 'His podcast, 11/10/26', 'Verbatim', 'Reserve for Q11 (the agent who needs the deal)'],
    ['"It really becomes the best personal assistant you could ever have."', 'Real Estate News, 12/15/26', 'Reported', 'Paraphrase to open Q14 if needed'],
], widths=[2.6, 1.3, 0.9, 2.0])

h2('4G. Audience Relevance')
table(['Segment', 'What they get from this episode'], [
    ['Individual agents', 'An answer to "why do I need you," a showings routine and a database plan.'],
    ['Team leaders', 'How to coach agents to read comps for reasons and follow up with the people who aren\'t buying yet.'],
    ['Broker-owners', 'How a lower-fee brokerage enforces a high-effort service rule (Q7).'],
    ['New agents', 'Proof that judgment beats access, and a homework assignment that builds it.'],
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
rich([('Facebook: ', True), ('Your client saw the listing before you did. So what are they paying you for? Broker Matthew Gluck says the price is the easy part. The why is your job. Drop your questions in the comments!', False)])
rich([('Instagram: ', True), ('Your buyer already knows what it sold for. Do you know why? Live with Matthew Gluck. #KeepingItReal #RealEstateAgent #RealtorTips', False)])
rich([('TikTok: ', True), ('He\'ll tell a buyer not to buy the house. Here\'s why that\'s the job. #RealtorTips #RealEstateAgent', False)])
rich([('YouTube: ', True), ('Matthew Gluck, founder of NestEdge Realty, joins the Keeping It Real Podcast to talk about how real estate agents prove their value when buyers have the same data. We cover how to read comps and explain why a home sold, when to tell a client not to buy, why listing agents should attend their own showings, and how to work your database with AI.', False)])
rich([('LinkedIn: ', True), ('Information used to be a big part of the agent\'s value. Now clients have it too. Broker Matthew Gluck on the judgment that still earns the fee, and how broker-owners get agents to show up for it.', False)])

h2('5C. Hashtags')
bullet('Universal: ', '#KeepingItReal #RealEstatePodcast #DJParis #RealtorLife #RealEstateAgent')
bullet('Episode: ', '#RealtorTips #ListingAgent #RealEstateValue #SphereOfInfluence #RealEstateAI #BrokerOwner')
bullet('Guest tag: ', 'Facebook @nestedgerealty, LinkedIn Matthew Gluck. Instagram not found, get it pre-show.')

# =====================================================================
# 6. CHAPTERS
# =====================================================================
h1('6. YouTube Chapter Markers')
table(['Timestamp', 'Chapter title'], [
    ['0:00', 'Your Buyer Saw the Listing First. What Is the Agent For?'],
    ['post-ads', 'Rapid Fire: Best and Worst Real Estate Advice'],
    ['~2:00', 'Why a Home Sold, Not Just What It Sold For'],
    ['~5:00', 'How Financing Explains a Home\'s Sale Price'],
    ['~7:30', 'When the Client Is Right About the Price'],
    ['~9:30', 'The Comp Conversation for Your Next Listing Appointment'],
    ['~11:00', 'Why Listing Agents Should Attend Their Own Showings'],
    ['~14:00', 'What to Listen For at a Showing'],
    ['~17:00', 'Locked Out on a Third-Floor Terrace (Police Rescue)'],
    ['~18:00', 'Can a Low-Commission Agent Still Go to Every Showing?'],
    ['~20:00', 'What Listing Agents Should Do at Their Own Showings'],
    ['~21:00', 'Talking a Client Out of Buying a House'],
    ['~25:00', 'When to Let the Buyer Decide'],
    ['~28:00', 'Honest Advice When You Need the Deal'],
    ['~31:00', 'Why Agents Ignore Their Database'],
    ['~34:00', 'A Simple Past-Client Follow-Up System'],
    ['~37:00', 'How to Build an AI Second Brain for Your Real Estate Business'],
    ['~39:00', 'One Database Move This Week'],
    ['~40:00', 'Homework and Where to Find ' + GUEST],
], widths=[1.1, 5.7])

doc.add_page_break()

# =====================================================================
# 7. STRESS TEST, COUNCIL, EP POLISH
# =====================================================================
h1('7. Stress Test, Council Review and EP Polish')
p('Pass 1 was a full draft (build script and .docx). Pass 2 was run on that finished draft by a separate reviewer working from prompts/06 and prompts/08, not by the drafter. Pass 3 is this document. Every row below is a change that is in the document now. Question numbers refer to the final numbering.', italic=True)

h2('7A. Stress Test')
table(['#', 'What broke', 'Fix applied'], [
    ['1', 'Draft called the terrace story a showing. It was a preview with one of his agents.', 'Pulled out of the showings question into its own re-hook; card warns "PREVIEW, not a showing."'],
    ['2', '"A low commission should never mean a low effort" listed as his quote. The release uses indirect speech.', '4F marks it Paraphrase with the source note; Q7 no longer calls it his line.'],
    ['3', 'Q7 stated PR copy as fact ("charge less than most," "every showing").', 'Rewritten: "you\'ve built NestEdge as a lower-commission brokerage, and you\'ve said your listing agents go to their own showings."'],
    ['4', 'Guest intro added claims the intake doesn\'t make ("every week," "more than one client") and spent Q9.', 'Short intro rewritten: "still represents buyers and sellers himself," Wall Street attributed ("he tells us"). Card matches.'],
    ['5', 'Show-notes bio carried the family line, PR copy and our own editorializing.', 'Trimmed to founder, Wall Street (attributed), team, MLO, advisor-first, showings belief.'],
    ['6', 'Old Q1 read his intake back and spent Q1 (the why). Block 1 had 5 questions.', 'Cut. Its setup folded into Q1. Block 1 is 4 questions; list is 15.'],
    ['7', 'Old Q3 asked Wall Street and MLO at once, flattered, and touched a former employer with no softener. Wall Street isn\'t in his intake.', 'Q2 is now financing only, anchored to one deal. Wall Street stays in the intro.'],
    ['8', 'Mortgage side could drift into a platform pitch or rates.', 'Second drift guard on the card.'],
    ['9', 'RF3 (tool) will likely pull the AI second brain; RF4 could pull showings or the terrace.', 'Card and RF note: callback lines for AI (Q14) and terrace (re-hook).'],
    ['10', 'Q3 short version accepted a story.', 'Now "Out of your last ten pricing talks, how often was the client right?"'],
    ['11', 'Q6 invented "20 minutes" and asked three things.', 'Now "What are you listening for at a showing?" with the seller follow-up in if-vague.'],
    ['12', 'Q7 did two jobs (agent income and broker enforcement).', 'Broker-owner flip moved to the if-vague with a "prove it" number.'],
    ['13', 'Q13 asked who, how often and what you say.', 'Short version: who and how often. The three-years script moved to if-vague.'],
    ['14', 'Q14 said the second brain works his database; the article says it watches notes, texts, emails, calls. No tool named.', 'Matches the article now; asks what it\'s built on.'],
    ['15', 'Bridges skipped a step (comp why to "don\'t buy") and one had a grammar error.', 'All three bridges rewritten for the new block order.'],
    ['16', 'Title #2 leaned on self-reported Wall Street years and read like a brokerage ad.', 'Replaced with the "worst advice" title; #3 is the Zillow-comp script title.'],
    ['17', 'Live title didn\'t carry D.J.\'s anchor line.', 'Primary and backup swapped (66 and 64 characters).'],
    ['18', 'Cold open overstated his claim and gave away the answer before the ads.', 'Rewritten from his intake; the "why" is held back.'],
    ['19', 'TikTok claimed "it grows his business," unsourced.', 'Rewritten without the claim.'],
    ['20', '4B guessed "2025-26" for the mortgage side; $650M window conflicts.', '4B says "By Jan 2026"; 4D lists both windows, Unverified.'],
    ['21', 'Several chapters weren\'t searchable or were inaccurate.', 'Renamed; terrace chapter added; old Q1 chapter dropped.'],
    ['22', 'Cut and never-cut lists pointed at old numbers and left out the database system.', 'Rebuilt for 1 to 15; Q13 added to never-cut.'],
], widths=[0.3, 3.0, 3.5])

h2('7B. Council Review')
h3('Interviewer Council (the questions)')
p('Convened: Ferriss (chair), Cowen, Swisher, Gross, Raz, Glass, Maron. Witnesses called: Cognitive Interview, Sawatsky, Brooks and John, Hart et al., Huang et al.', italic=True)
table(['Member', 'Question(s)', 'What they\'d change', 'New wording'], [
    ['Ferriss', 'old Q1, Q1', '"Don\'t spend minute two having him read his intake back. Open on the sale."', 'Old Q1 cut; Q1 opens Block 1.'],
    ['Ferriss', 'Q14', '"Name the tool."', '"What\'s it built on, and what does it catch?"'],
    ['Cowen', 'Q2', '"A Wall Street origin question in a costume. Ask for the deal."', '"Give me one deal where the financing explained the price."'],
    ['Cowen', 'Q3', '"Ask for the number up front."', '"Out of your last ten pricing talks, how often was the client right?"'],
    ['Swisher', 'Q7', '"\'Low commission, high effort\' is a press release. Prove it."', 'If-vague: "How many showings did your busiest listing agent attend last month?"'],
    ['Gross', 'Q6', '"Q5 pulls his whole case. Don\'t make him repeat it as a list."', '"What are you listening for at a showing?"'],
    ['Glass', 'Q10', '"\'Where\'s the line\' is philosophy. Give me the house."', '"Last time you let a buyer decide on a house you didn\'t love?"'],
    ['Glass', 'Q9', '"Got the scene. Now get the meaning."', 'If-vague adds "What did you take from it?"'],
    ['Maron', 'Block order', '"The deal he walked away from at minute 12? Put it after 20."', 'Blocks 2 and 3 swapped.'],
], widths=[1.1, 0.7, 2.5, 2.5])
rich([('Checks failed and fixed: ', True), ('Greatest hits by minute 10 (Ferriss, cut old Q1). One question at a time: Q2, Q5, Q6, Q7, Q13 (Sawatsky). Anchored to one event: Q10 (Glass). Number behind the claim: Q3 (Cowen). Hardest questions after minute 20 (Maron, block swap). D.J. not performing: Q5 "Plenty of agents believe that," Q12 "agents," not "us." Builds on the last answer: Q6 (Gross).', False)])
rich([('The fight: ', True), ('Cowen (cut the intake read-back, skip Wall Street) against Raz (no chronology means no stakes). Ruling: Cowen. D.J. asked for what makes an agent successful, not the life story. Wall Street stays in the intro. Raz\'s optional "luck or work" question was not added: the list is at the runtime ceiling.', False)])
rich([('Witness rulings: ', True), ('Cognitive Interview (A): Q1 anchored to one sale beats an abstract value question. Upheld. Sawatsky (B/C): the double question with the police story gets the easy half answered. Split. Brooks and John (A): safe-to-personal order supports the block swap. Hart et al. (A): the Q9 permission clause doesn\'t reduce disclosure. Kept. Rejected: Maron\'s "I\'d guess you never sold a house to make rent" line before Q11, because it asserts something we don\'t know about his finances. The Q11 if-vague asks it with a permission clause instead.', False)])
rich([('They\'d all keep: ', True), ('Q1. ', False), ('Cut first: ', True), ('old Q1 (cut).', False)])

h3('Short-Form Council (the packaging)')
p('Convened: Hormozi, MrBeast, Kane, Miller, Eric Simon, Byron Lazine, Chris Do. Witnesses: Heath, Berger. Goal: reach and clips among producing agents nationwide.', italic=True)
h3('Member notes')
table(['Member', 'What they\'d change'], [
    ['Hormozi', '"Title #2 sells his brokerage, not the listener\'s win. Put the Zillow comp script in a title."'],
    ['MrBeast', '"The terrace story is the best re-hook and it\'s buried in a showings question. Pull it out, drop it mid-episode."'],
    ['Kane', '"The live title doesn\'t use the anchor line. Swap it."'],
    ['Miller', '"The cold open makes Matthew the hero. The agent being asked \'why do I need you\' is the hero. Don\'t solve it before the ads."'],
    ['Eric Simon', '"The \'that\'s me\' moment is the client walking in with the Zillow comp. Name it."'],
    ['Byron Lazine', '"He told Real Estate News the biggest-ROI AI move is getting AI to recommend you. One line in Q14, not a block."'],
    ['Chris Do', '"Q9 is the only question that costs him anything. Protect it."'],
], widths=[1.6, 5.2])
h3('Title (pick one to run, keep the others to A/B)')
table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'Your Client Knows What It Sold For. Do You Know Why? (Matthew Gluck)', 'Insight', 'Knowledge gap: the listener can\'t answer "why" for their own last comp'],
    ['2', 'The Worst Advice He Ever Got? Skip Your Own Showings. (Matthew Gluck)', 'Personality / contrarian', 'Violated expectation: most listeners follow that advice'],
    ['3', 'Your Client Brought the Zillow Comp. Here\'s What You Say Next (Matthew Gluck)', 'Concept-format', 'Scene named, words withheld'],
], widths=[0.3, 3.4, 1.2, 1.9])
rich([('Recommended: ', True), ('#1. D.J.\'s anchor line, puts the listener in the hot seat, one clear takeaway. A/B #3 on clips and the YouTube variant.', False)])
rich([('Cold open (sharpened): ', True), ('"Your buyer saw the new listing before you did, and they already know what the house down the street sold for. Matthew Gluck says that number isn\'t what they\'re paying you for, so what is? We\'re going to talk about that today. Stay tuned."', False, True)])
h3('The clip engine')
table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q1', '"Pick one sale. What did you know about why it sold that the number didn\'t show?"', 'Anxiety (could I answer this?)', '"What\'s in the why?" closed by a real comp read'],
    ['Q9', '"Last time you talked a client out of a house. What did it cost you?"', 'Surprise', 'A dollar figure promised, not yet named'],
    ['Re-hook', '"I hear you once needed the police to get out of a house. What happened?"', 'Amusement', 'Setup told, payoff his. Reach only: pair the caption with the showings point.'],
], widths=[0.5, 3.3, 1.4, 1.6])
h3('Live-description scrub')
table(['Platform', 'Verdict and fix'], [
    ['Facebook', 'Fixed "why knowing why"; now "the price is the easy part. The why is your job."'],
    ['Instagram', 'Kept, anchor line added.'],
    ['TikTok', 'Fixed: removed unsourced "grows his business."'],
    ['YouTube', 'Kept, search terms added (read comps, tell a client not to buy, showings, database, AI).'],
    ['LinkedIn', 'Fixed brokerage-pitch tilt; now about the judgment that earns the fee.'],
], widths=[1.2, 5.6])
rich([('Arc fix: ', True), ('Blocks 2 and 3 swapped: showings at 11 to 21 with the terrace re-hook at about 17, then the costly don\'t-buy block after minute 20. Q9\'s "did they come back?" hands off into the database block.', False)])
h3('Why it should work')
bullet('Curiosity (Heath): ', 'Title and cold open name the number the client already has and hold back the why. Huh before Aha, no need to know the guest.')
bullet('Share driver (Berger): ', 'Social currency. "Know why it sold, not just what" survives a one-sentence retelling to a team.')
bullet('Retention (MrBeast): ', 'Terrace re-hook at the midpoint; the costly block lands after 20 when he\'s off script.')
rich([('The dissent: ', True), ('Chris Do still wants the founder\'s cost: why he left an 18-year career. A/B for the next broker-owner guest: run a "luck or work" founding question uncut and compare that chapter\'s retention against the tactical chapters.', False)])

h2('7C. EP Polish (pass 3)')
for line in [
    'Cut the old opener that read his intake back; Q1 now opens on one real sale and the "why it sold" line.',
    'Swapped Blocks 2 and 3 so the walk-away deal and the hungry-agent objection land after minute 20.',
    'Pulled the terrace story out of the showings question into an unnumbered re-hook, and labeled it a preview.',
    'Rewrote Q2 as one financing deal and moved Wall Street to the intro only.',
    'Rewrote Q7 so PR copy is framed as his claim, and moved the broker-owner flip to its if-vague.',
    'Split Q6, Q13 and the old showings question into single questions.',
    'Made Q3 and Q10 demand a number or a specific house instead of a philosophy.',
    'Matched Q14 to what Real Estate News reported and asked for the tool by name.',
    'Rewrote the short and long guest intros in third person, trimmed to what agents need, with self-reported facts attributed.',
    'Swapped the live title to carry the anchor line, replaced title #2 and #3, sharpened the cold open.',
    'Rewrote the Facebook, Instagram, TikTok, YouTube and LinkedIn descriptions per the scrub.',
    'Rewrote all three bridges, renamed weak chapters, added the terrace chapter, rebuilt the cut and never-cut lists.',
    'Corrected 4F (paraphrase, not quote), 4B (no guessed year) and 4D ($650M window conflict).',
]:
    bullet('', line)

doc.save(OUT)
print('saved', OUT, '| live title', len(LIVE_TITLE), '| backup', len(LIVE_BACKUP))
