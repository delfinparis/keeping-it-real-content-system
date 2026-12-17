#!/usr/bin/env python3
# Builds the KIRP interview prep .docx for Anne Burkin, Anne Burkin Group at Compass (Los Angeles)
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
# EPISODE CONSTANTS
# =====================================================================
GUEST = 'Anne Burkin'
FIRST = 'Anne'
SUBTITLE = 'Founder, Anne Burkin Group at Compass  |  Los Angeles, CA  |  Target runtime 43 minutes'
LIVE_TITLE = "Anne Burkin: Why the Worst Real Estate Advice Is Learning to Close"
LIVE_BACKUP = "LA Agent Anne Burkin on When to Tell a Client Not to Buy"
OUT = '/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Anne_Burkin_Interview_Prep.docx'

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

h3('Who they are')
bullet('Name: ', 'Anne Burkin, founder of the Anne Burkin Group at Compass (launched March 2026). Teammate: Ati Shirazi.')
bullet('Market: ', 'LA Westside and Valley: Palisades, Santa Monica, Brentwood, Malibu, Venice, Calabasas. Licensed CA and NY.')
bullet('Track record (verified only): ', 'Selling LA since 2007, started as the market fell. Kentucky native, about 8 years in NYC first.')
bullet('Awards: ', 'BHHS Chairman\'s Circle Gold 2013. Elliman Ellie 2022. LA Magazine Real Estate All-Star 2023 and 2026.')
bullet('Brokerages: ', 'BHHS (2013) > The Agency (2014) > Douglas Elliman (thin sourcing) > Compass. 2007-13 unknown. Ask "Did I miss any?"')
bullet('KIR connection: ', 'First appearance. No other podcasts found. IG @anneburkin. LinkedIn anne-burkin-a8690711.')
bullet('Guest type: ', 'A. Producing agent, solo turned small team. Push for the exact words and the numbers.')

h3('Do not state as verified (let them say it)')
bullet('', '"Top 1.5% nationwide": say "you tell us you\'re in the top one and a half percent."')
bullet('', 'The $50K/month beachfront lease: let her say the number. Never say it first.')
bullet('', 'Her age ("my 50s"): she offered it. Let her say it.')
bullet('', 'New York year (site says 2025, older page and IG say 2026): say "you\'re now licensed in New York." No year.')
bullet('', 'Share of business from repeat and referral: no number exists. Ask for it (Q9).')

h3('Episode')
bullet('The Core Topic: ', 'Helping clients make good decisions, including talking them out of deals, is how Anne built a referral business.')
bullet('Overasked questions to avoid: ', '"How did you get started?" "What\'s the LA luxury market doing?" "Best celebrity story?"')
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q4: "I\'ve interviewed hundreds of agents who got handed a closing script early on."')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'RF1 (long game) and RF2 (closing people) ARE the episode. Say "Love it, and we\'re coming back to that." RF2 > Q4. RF1 > Q9.')
bullet('Drift guard: ', 'LA luxury market, the January 2025 fires (let her lead), Compass vs. Zillow private listings. Pull-back: "Let\'s keep it on what\'s right for the client."')
bullet('Numbers, not stories: ', 'Q3, Q9, Q11.')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'The Worst Advice in Real Estate Is How to "Close" People (Anne Burkin)', 'Her own intake answer. Contrarian claim + name. Every agent sat through a closing seminar.'],
    ['2', 'What to Say Instead of a Close: LA Agent Anne Burkin on Telling Clients No', 'Insight title + name. Opens a gap for the replacement words.'],
    ['3', 'Nearly 20 Years Selling LA by Telling Clients When Not to Buy (Anne Burkin)', 'Number + paradox + name. Selling by not selling.'],
], widths=[0.3, 3.9, 2.6])

h2('2B. Cold Open Hook')
p('"Anne Burkin has sold Los Angeles real estate since 2007, and she calls the whole idea of closing a client absurd. So what does she actually say when a client is about to buy the wrong house? We\'re going to talk about that today. Stay tuned."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
rich([('Short (about 20 seconds): ', True), ('"My guest today is Anne Burkin. She\'s been selling Los Angeles real estate since 2007, she\'s licensed in California and New York, and in March of 2026 she launched the Anne Burkin Group at Compass. She tells us she\'s in the top one and a half percent of agents nationwide, and that she built that business largely on repeat clients and referrals. Anne, welcome to the show."', False, True)])
rich([('Longer (show notes): ', True), ('Anne Burkin is the founder of the Anne Burkin Group at Compass and has sold Los Angeles real estate since 2007, starting just as the market fell. A Kentucky native, she spent close to a decade in New York City before making LA home, and she\'s now licensed in both California and New York. She says she ranks among the top 1.5% of agents nationwide, and she\'s been named a Los Angeles Magazine Real Estate All-Star. She says her business runs largely on repeat clients and referrals, and her philosophy is simple: help people make good decisions, even when the right decision is to walk away.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('Helping clients make good decisions, including talking them out of deals, is how Anne built a referral business over nearly 20 years.', False)])
rich([('Why this topic: ', True), ('It\'s the one thing in her intake most guests won\'t say out loud, it ties every topic she offered together, and every producing agent has pushed a deal they shouldn\'t have.', False)])
table(['Block', 'Angle', 'Ends on'], [
    ['1', 'The walk-away: telling clients not to buy', 'What to say when a client hesitates, instead of a close'],
    ['2', 'Reading people: emotional intelligence in the deal', 'One thing a natural talker can do at the next appointment'],
    ['3', 'The long game: relationships that take years', 'The first out-of-market agent to call this month'],
    ['4', 'Reinvention: more ambitious nearly 20 years in', 'What she did the first week of the group that another agent can copy'],
], widths=[0.6, 2.8, 3.4])

doc.add_page_break()

# =====================================================================
# 3. INTERVIEW QUESTIONS
# =====================================================================
h1('3. Interview Questions')
p('Questions are numbered 1 to N across all blocks so you can call one out by number.', italic=True)

h2('Rapid Fire (0:00-2:00, read as written, no follow-ups)')
for i, rq in enumerate([
    "Best real estate advice you've ever received?",
    "Worst real estate advice you've ever received?",
    "One tool or app you can't run your business without?",
    "What would surprise people most about your day-to-day?",
], 1):
    rich([('RF' + str(i) + '. ', True), (rq, False)], space=2)
p('Say "Love it" or "Great answer" and move on. After RF1 (play the long game) and RF2 (closing people): "Love it, and we\'re coming back to that." RF2 comes back in Q4. RF1 comes back in Q9.', italic=True)

# ---------------- BLOCK 1
h2('Block 1: The Walk-Away (2:00-11:00)')
p('Audience note: Individual agents. Every one of them has pushed a deal they had doubts about.', italic=True)
p('Arc: the last no, the red flags, the objection, the words.', italic=True)

q(1, "You wrote that sometimes the most valuable advice an agent can give is to walk away from a deal. Take me to the last time you told a client not to buy. Don't tell me the address. What was wrong with it, and what did you say?",
  '"Could you give me an example? Real or hypothetical. What were the exact words?"',
  'A specific scene and the actual sentence she used, not the principle.',
  'Individual agents',
  short="Last time you told a client not to buy: what was wrong, and what did you say?",
  note='If she answers with a principle and no scene, pull Q5 (the Thailand email) forward right away.')

q(2, "How do you know it's a walk-away and not just cold feet?",
  '"Give me your top three red flags."',
  'Her actual filter: the signals that separate nerves from a bad decision.',
  'Individual agents, new agents',
  short="How do you tell a real walk-away from cold feet?")

q(3, "There's an agent listening right now with a mortgage and maybe ten deals a year who's thinking: easy for a Westside luxury agent to talk people out of houses. I need every closing. What do you say to her?",
  '"Ballpark\'s fine. How many clients did you walk away from in the last twelve months?"',
  'Whether the walk-away holds at lower volume, and a real number.',
  'Individual agents, new agents',
  short="What do you say to the agent who says, 'I can't afford to walk away'?",
  note='Objection said out loud. Get the number. Don\'t accept "it always comes back to you" without one.')

q(4, "You said the worst advice was how to close people, and I've interviewed hundreds of agents who got handed a closing script early on. So the client hesitates. What do you actually say instead?",
  '"Give me the exact sentence. Pretend I\'m the client."',
  'Her replacement for the close: the questions or words she uses at the decision point. Steal-able.',
  'Individual agents, new agents',
  short="The client hesitates. Instead of a close, what do you actually say?",
  note='RF2 callback and the episode\'s main clip. Count to three after she answers.')

bridge("You've told us what you say when a client hesitates. Knowing when to say it means reading the person, so let's go there.")

# ---------------- BLOCK 2
h2('Block 2: Reading People (11:00-21:00)')
p('Audience note: Individual and new agents. Emotional intelligence gets talked about and never taught.', italic=True)
p('Arc: the stranger, the tells, the miss, the habit.', italic=True)

q(5, "You got an email from a woman in Thailand looking for a rental, and you said everything about it screamed scam. You answered anyway. Walk me through the day you drove to that motel in Brentwood to pick her up.",
  '"What had you seen in those emails that made you take the drive?"',
  'How she reads a stranger, and the payoff. Let her tell the ending.',
  'Individual agents',
  short="Walk me through the day you picked her up at that Brentwood motel.",
  note='Let her say the $50,000 a month. Don\'t say the number first. Count to three after.')

q(6, "You wanted to talk about emotional intelligence. First meeting with a couple: what are you reading in the first fifteen minutes that a newer agent misses?",
  '"Give me one tell. Something you saw last month."',
  'Concrete signals: who really decides, what they aren\'t saying, money vs. fear.',
  'Individual agents, new agents',
  short="First meeting with a couple. What are you reading that newer agents miss?")

q(7, "Who's a client you read completely wrong? Walk me through the moment you realized it.",
  '"What did it cost you, and what do you do differently now?"',
  'The failure that makes her credible, and the fix she still uses.',
  'Individual agents',
  short="Who's a client you read completely wrong? When did you realize it?",
  permission="Do you mind if I ask about one that went sideways?")

q(8, "I'm a natural talker. I used to give 200-word speeches between questions on this show. For agents like me, what's one thing to do at the next appointment to read the room better?",
  '"What should we stop doing?"',
  'A do-it-tomorrow habit: a listen-first move, a question to ask, when to shut up.',
  'New agents, individual agents',
  short="For natural talkers like me, what's one thing to do at the next appointment?",
  note='Host-shares-first beat. Say the admission, then the question. Keep it to those two sentences.')

bridge("Reading a stranger gets you one client. Keeping them for twenty years is a different skill.")

# ---------------- BLOCK 3
h2('Block 3: The Long Game (21:00-31:00)')
p('Audience note: Individual agents and team leaders building referral businesses, plus anyone ignoring agent-to-agent referrals.', italic=True)
p('Arc: the system, the screamer, the network.', italic=True)

q(9, "Your best advice was play the long game, and you said some of your most valuable relationships took years to build. What does staying connected actually look like? Who did you reach out to last week, and how?",
  '"What share of your business is repeat clients and referrals? Ballpark."',
  'The actual system (cadence, channel, how many people) and a percentage for repeat and referral business.',
  'Individual agents, team leaders',
  short="Who did you reach out to last week, and how?",
  note='RF1 callback. Don\'t leave this question without the percentage.')

q(10, "You told us about a listing agent who kept calling you late at night, seemingly three sheets to the wind, screaming at you for no reason. What did you do about it?",
  '"What did you tell your client? Did the deal close?"',
  'How she protects the client from the other agent without blowing up the deal, and whether she burns the bridge or keeps it.',
  'Individual agents',
  short="The late-night screaming agent. What did you do about it?",
  note='Clip #2. Make sure the answer includes what she did for her client, so the clip carries a point and not just a laugh.')

q(11, "You wanted to talk about relationships with agents across the country. Most of the agents I talk to never call anyone outside their market. How much of your business last year came from agents outside LA?",
  '"Rough percentage. One in ten deals? One in three?"',
  'A number for agent-to-agent referrals.',
  'Team leaders, broker-owners, individual agents',
  short="How much of your business last year came from agents outside LA?",
  note='Before you leave it, ask the do-it-tomorrow: "Who\'s the first out-of-market agent a listener should call this month, and what do they say?"')

bridge("That's how you've played the long game for nearly 20 years. And now you're starting something new.")

# ---------------- BLOCK 4
h2('Block 4: Reinvention (31:00-40:00)')
p('Audience note: Mid-career agents who think the growth years are behind them, and broker-owners who need to keep them.', italic=True)
p('Arc: the hunger, the move, the copyable first week.', italic=True)

q(12, "You started in 2007, right as the market was falling apart. When you joined The Agency in 2014, the announcement quoted you saying you'd never been more excited about your career. Now you say you're more ambitious than ever. What's different?",
  '"What made you decide to start the group? Where did that come from?"',
  'The turning point behind the group, and what she is chasing now.',
  'Individual agents',
  short="Nearly 20 years in, you're more ambitious than ever. Why now?",
  note='If she drifts into inspiration, tie it back: "Has telling clients no gotten easier or harder?"')

q(13, "Most agents lose a few clients when they switch brokerages. Did you?",
  '"How many?"',
  'Whether clients follow the agent or the brand, from someone who has moved several times.',
  'Broker-owners, individual agents',
  short="Most agents lose a few clients when they switch brokerages. Did you?",
  permission="Is it too personal to ask about switching brokerages? I have you at Berkshire Hathaway, The Agency, Elliman, and now Compass. Did I miss any?",
  note='Perspective flip for broker-owners. Wait for her answer to "Did I miss any?" before you ask. Don\'t pitch Kale.')

q(14, "When you decided to build the group, what did you do that first week that another agent could copy?",
  '"Who was the first call? What did you hand off first?"',
  'A concrete, copyable first step from solo to team.',
  'Individual agents, team leaders',
  short="What did you do the first week of building the group that someone could copy?")

h2('The Close (40:00-43:00)')
rich([('Homework (read verbatim): ', True)], space=2)
p('"Here\'s what I want you to do before the next episode: before your next showing or listing appointment, write down the one reason this could be the wrong move for your client, and say it to them before they ask. Not next month. This week."', italic=True)
rich([('Guest close: ', True), ('"Anne, where can people find you?" anneburkin.com, Instagram @anneburkin, LinkedIn. Ask if she wants agent referrals in LA or New York.', False)])

h3('If you\'re running long, cut these first')
bullet('Q7 ', '(Q6 usually pulls a usable tell)')
bullet('Q2 ', '(Q1 often names the red flag on its own)')
bullet('Q12 ', '(open Block 4 straight into Q13 with the bridge)')

h3('Never cut')
bullet('Q1 ', '(the scene that proves the core topic)')
bullet('Q3 ', '(the objection, and the number)')
bullet('Q4 ', '(the steal-able words and the RF2 callback)')
bullet('Q5 ', '(the best story in the episode, the mid-episode re-hook)')
bullet('Q9 ', '(the long-game system and the referral percentage)')

doc.add_page_break()

# =====================================================================
# 4. RESEARCH BRIEF
# =====================================================================
h1('4. Research Brief')
p('Read the morning of, not during the interview.', italic=True)

h2('4A. Background')
p('Kentucky native. Lived about eight years in New York City, then started selling Los Angeles real estate in 2007, in a falling market, with an infant at home (2014 press; don\'t raise family on air). Worked the Westside: Santa Monica, the Palisades, Malibu, Brentwood. Won Chairman\'s Circle Gold at Berkshire Hathaway in 2013, joined The Agency in 2014, later Douglas Elliman (Ellie award 2022, LA Magazine All-Star 2023), now Compass. Launched the Anne Burkin Group in March 2026 with teammate Ati Shirazi and is now licensed in New York. She says she ranks in the top 1.5% nationally.')

h2('4B. Career Timeline')
table(['Year', 'Role / Company', 'Notable'], [
    ['Before 2007', 'Lived in New York (about 8 years)', 'Agency blog, 4/9/2014'],
    ['2007', 'Starts selling LA real estate', '"Difficult market" (Agency blog 2014). Brokerage 2007-2013 unknown'],
    ['2013', 'Berkshire Hathaway HomeServices', 'Chairman\'s Circle Gold (Agency blog 2014)'],
    ['2014', 'Joins The Agency, Brentwood office', 'Agency blog, 4/9/2014'],
    ['2022-2023', 'Douglas Elliman', 'Ellie award 2022; LA Magazine All-Star 2023 (anneburkin.com/press; HomeLight). Thin sourcing'],
    ['2025', 'Compass', 'RealTrends Verified top 1.5% post, 10/2025 (anneburkin.com/press)'],
    ['2025 or 2026', 'New York license', 'Site says 2025; older page and IG say 2026. Conflict'],
    ['March 2026', 'Anne Burkin Group at Compass launches', 'anneburkin.com/about; LA Magazine All-Star 2026'],
], widths=[1.0, 2.6, 3.2])

h2('4C. What Makes Them Interesting for This Audience')
bullet('She sells against her own paycheck: ', 'She says the best advice is sometimes to walk away. Agents under quota pressure need to hear how that pays.')
bullet('She started in the crash: ', '2007, as the market fell. New agents in a slow market get proof it can be done.')
bullet('Several brokerages, one book of business: ', 'She has moved more than once. Every agent weighing a move wants to know if their clients will follow.')
bullet('Reinvention, nearly 20 years in: ', 'A new team and a New York license. Mid-career agents see the ceiling isn\'t fixed.')
bullet('No closing scripts: ', 'She thinks "closing" people is absurd. That\'s a direct challenge to how most agents were trained.')

h2('4D. Key Data Points')
table(['Stat', 'Source', 'Confidence'], [
    ['Selling LA real estate since 2007', 'Agency blog 4/9/2014; anneburkin.com/about', 'High'],
    ['Anne Burkin Group launched March 2026', 'anneburkin.com/about', 'High'],
    ['Top 1.5% of agents nationwide', 'Her IG via anneburkin.com/press (RealTrends Verified 2025); intake', 'Medium, phrase as hers'],
    ['Chairman\'s Circle Gold, BHHS 2013', 'Agency blog 4/9/2014', 'High'],
    ['LA Magazine Real Estate All-Star 2023, 2026', 'anneburkin.com/press', 'Medium'],
    ['Top notable sale $11.45M, Pacific Palisades (undated)', 'anneburkin.com/notable-sales', 'Medium, don\'t cite as recent'],
    ['RealTrends 2025: 5 sides, $12.6M, avg $2.52M', 'realtrends.com profile', 'Medium. Third-party, don\'t say on air'],
    ['$50K/month beachfront lease', 'Intake (self-reported)', 'Unverified. Let her say it'],
    ['Business largely repeat and referral', 'Intake (self-reported)', 'Unverified. Ask for the number'],
], widths=[3.4, 2.2, 1.2])

h2('4E. Previous Media Appearances')
p('None found. Searched podcast directories, Google, Inman, The Real Deal, RealTrends, and keepingitrealpod.com. Her press page is award posts and an LA Magazine listing only. No prior KIR appearance. That means nothing is overasked. Avoid the generic three: how she got started, the LA luxury market, celebrity clients.')

h2('4F. Their Own Words')
table(['Quote', 'Where and when', 'Confidence', 'How D.J. uses it'], [
    ['"Play the long game. Hands down."', 'Intake, 12/2026', 'Verbatim', 'RF1 answer; read it back to open Q9'],
    ['"I find the whole concept absurd."', 'Intake, 12/2026 (on "closing" people)', 'Verbatim', 'Cold open; back pocket for Q4'],
    ['"The idea that I should be employing some clever sales technique to get someone to make that decision is, frankly, offensive to me."', 'Intake, 12/2026', 'Verbatim', 'Read back if Q4 gets a soft answer'],
    ['"Sometimes that means buying the house. Sometimes that means talking them out of it. I\'m equally comfortable doing either."', 'Intake, 12/2026', 'Verbatim', 'Hold in reserve for Q3 if she hedges'],
    ['"I\'ve never been more excited about my career and what lies ahead."', 'The Agency press post, 4/9/2014', 'Reported', 'Paraphrase in Q12 as "the announcement quoted you"'],
    ['"Nearly 20 years into my career, I\'m more ambitious than I\'ve ever been."', 'Intake, 12/2026', 'Verbatim', 'Read back in Q12'],
], widths=[2.6, 1.3, 0.9, 2.0])

h2('4G. Audience Relevance')
table(['Segment', 'What they get from this episode'], [
    ['Individual agents', 'The exact words to use instead of a close, and permission to tell a client no.'],
    ['Team leaders', 'How a referral system and a first week of team-building actually look.'],
    ['Broker-owners', 'A straight answer on whether clients follow the agent or the brand.'],
    ['New agents', 'Someone who started in the 2007 crash, and how to read a client in the first meeting.'],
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
rich([('Facebook: ', True), ('Anne Burkin has sold LA real estate since 2007, and sometimes her best advice is to walk away. We\'re asking what she says instead of a close. Drop your questions in the comments!', False)])
rich([('Instagram: ', True), ('The worst advice she ever got? Learn how to close people. Live now with @anneburkin. #KeepingItReal #RealEstatePodcast #RealtorLife #ReferralBusiness #LARealEstate', False)])
rich([('TikTok: ', True), ('She thinks closing clients is absurd. #RealtorTok #RealEstateAgent #KeepingItReal #RealtorLife', False)])
rich([('YouTube: ', True), ('Los Angeles agent Anne Burkin joins D.J. Paris on the Keeping It Real Podcast. We cover what to say instead of a closing script, how to tell a buyer not to buy, and how playing the long game built her Los Angeles referral business.', False)])
rich([('LinkedIn: ', True), ('Anne Burkin has sold Los Angeles real estate for nearly 20 years, in a business she says runs largely on repeat clients and referrals. We dig into why she refuses to "close" anyone, how she reads clients, and what she\'s building next. Join us live.', False)])

h2('5C. Hashtags')
bullet('Universal: ', '#KeepingItReal #RealEstatePodcast #DJParis #RealtorLife #RealEstateAgent')
bullet('Episode: ', '#LARealEstate #ReferralBusiness #RealEstateSales #LongGame #RealtorTips #EmotionalIntelligence')
bullet('Guest tag: ', 'Instagram @anneburkin. LinkedIn: Anne Burkin. Facebook: Anne Burkin Luxury Realtor at Compass.')

# =====================================================================
# 6. CHAPTERS
# =====================================================================
h1('6. YouTube Chapter Markers')
table(['Timestamp', 'Chapter title'], [
    ['0:00', 'Why "Closing" a Real Estate Client Is Bad Advice'],
    ['post-ads', 'Rapid Fire: Best and Worst Real Estate Advice'],
    ['~2:00', 'When to Tell a Buyer Not to Buy the House'],
    ['~4:30', 'Walk-Away or Cold Feet? The Red Flags'],
    ['~6:30', '"I Can\'t Afford to Walk Away From a Deal"'],
    ['~8:30', 'What to Say Instead of a Closing Script'],
    ['~11:00', 'How a Scam-Looking Email Became a Beachfront Lease Client'],
    ['~14:00', 'What to Read in the First 15 Minutes With Buyers'],
    ['~17:00', 'When You Read a Client Completely Wrong'],
    ['~19:00', 'How a Natural Talker Learns to Read the Room'],
    ['~21:00', 'How to Stay Connected With Past Clients for Years'],
    ['~25:00', 'When the Other Agent Screams at You at Midnight'],
    ['~28:00', 'Getting Referrals From Agents in Other Markets'],
    ['~31:00', 'Getting More Ambitious 20 Years Into a Real Estate Career'],
    ['~34:00', 'Do Clients Follow You When You Switch Brokerages?'],
    ['~37:00', 'The First Week of Going From Solo Agent to Team'],
    ['~40:00', 'Homework and Where to Find ' + GUEST],
], widths=[1.1, 5.7])

doc.add_page_break()

# =====================================================================
# 7. STRESS TEST, COUNCIL, EP POLISH
# =====================================================================
h1('7. Stress Test, Council Review and EP Polish')
p('Pass 1 was a full draft (build script and .docx). Pass 2 was run on that finished draft by a separate reviewer working from prompts/06 and prompts/08, not by the drafter. Pass 3 is this document. Every row below is a change that is in the document now.', italic=True)

h2('7A. Stress Test')
table(['#', 'What broke', 'Fix applied'], [
    ['1', 'Intro said she built her business "almost entirely" on referrals. Her intake says "largely."', 'Intro and LinkedIn now say "largely" and attribute it to her.'],
    ['2', 'New York year contradicted itself: card said no year, Q15 and 4C said "this year." Site says 2025, older page and IG say 2026.', '"You\'re now licensed in New York" everywhere. Conflict logged in 4B.'],
    ['3', '"This year" and "19 years" go stale once the episode airs in 2027.', 'Intro says "in March of 2026." Every "19 years" is now "nearly 20."'],
    ['4', '"Four brokerages" asserted. 2007-2013 is unsourced and Elliman has thin sourcing.', 'Q13 asks "Did I miss any?" Card and 4B flag the gap. 4C says "several."'],
    ['5', 'Title 2 and the live backup put quotes in her mouth ("Closing Is Offensive," "No Closing Scripts").', 'Titles rebuilt from her actual intake words. Live title and backup replaced.'],
    ['6', 'Q14 and the card used the 2014 "infant at home" detail, against the notes\' own family landmine.', 'Removed from Q12 and the card. Kept only in 4A with a do-not-raise note.'],
    ['7', 'Q5 (off-market) was an ambush risk for a Compass agent given D.J.\'s public Zillow stance, and it left Block 1 ending on a debate.', 'Cut. Compass/Zillow added to the drift guard. Block 1 ends on Q4.'],
    ['8', '17 questions plus Rapid Fire was over the 43-minute ceiling. Block 1 had five in ten minutes.', 'Cut old Q5, Q12, Q15. Now 14 questions, 4-4-3-3.'],
    ['9', 'Q10 asked why she answered the Thailand email. Her intake says she "can\'t entirely explain" it. It also didn\'t fit "relationships that take years."', 'Rewritten as the motel scene (now Q5) and moved to open Block 2, Reading People.'],
    ['10', 'The screamer story was misfiled under reading clients, the chapter called the agent drunk, and "the next morning" assumed facts.', 'Moved to Block 3 as Q10. Ends "What did you do about it?" Chapter retitled.'],
    ['11', 'Q13 asked for a percentage and a first step at once. Q3\'s follow-up stacked two questions.', 'Q11 asks only the percentage; the first step is a separate note. Q3 follow-up is one number.'],
    ['12', 'Q13 stated "Most agents ignore anyone outside their market" as fact.', 'Now "Most of the agents I talk to never call anyone outside their market."'],
    ['13', 'Q7 said "You said emotional intelligence is the skill." She listed it as a topic.', 'Q6 opens "You wanted to talk about emotional intelligence."'],
    ['14', 'Q16 did two jobs, and "brand or you" has an obvious answer.', 'The brokerage check moved into the permission line. Q13 asks "Most agents lose a few clients. Did you?"'],
    ['15', 'Q1 asked a discretion-branded agent "What was the house?"', 'Now "Don\'t tell me the address. What was wrong with it?"'],
    ['16', 'Q14 presented a 2014 press-release quote as "you said."', 'Q12 now says "the announcement quoted you."'],
    ['17', 'Bridges 1 and 3 stated her conclusion before she said it.', 'Both rewritten as handoffs that don\'t pre-answer.'],
    ['18', 'Q4\'s long form plus the callback note ran past three sentences.', 'Folded into three sentences with the callback built in.'],
    ['19', 'RF1 would spend Q12 ("without keeping score").', 'Q12 cut.'],
    ['20', 'Chapters used "she" and "the email" and weren\'t searchable.', 'Chapters rewritten and retimed to the new order.'],
    ['21', 'Facebook put "don\'t buy it" in quotes. TikTok and Instagram stated unverified claims.', 'All three rewritten from her verbatim intake words.'],
], widths=[0.3, 3.0, 3.5])

h2('7B. Council Review')
h3('Interviewer Council (the questions)')
p('Convened: Ferriss (chair), Glass, Maron, Stern, Parrish, Gross, Cowen. Witnesses called: Cognitive Interview, Hart/Brooks-John, Minson, Sawatsky, Huang et al.', italic=True)
table(['Member', 'Question(s)', 'What they\'d change', 'New wording'], [
    ['Ferriss', 'old Q10, Q1', 'The greatest-hits story sat at 21:00. Plant it near minute 10. Q1 needs a fallback.', 'Thailand opens Block 2 (~11:00). Q1 if-vague: "Real or hypothetical."'],
    ['Glass', 'Q7, Q9', 'Both asked for meaning with no scene. Get the beat-by-beat first.', 'Q7: "Walk me through the moment you realized it." Q9: "Who did you reach out to last week?"'],
    ['Maron', 'Q8', 'No room for D.J. to admit something first.', '"I used to give 200-word speeches between questions on this show."'],
    ['Stern', 'Q3, Q11', 'The money questions didn\'t ask for the number.', '"How many clients did you walk away from in the last twelve months?" "How much... came from agents outside LA?"'],
    ['Parrish', 'Q12', 'A what (ambitious) with no why.', 'If-vague: "What made you decide to start the group?"'],
    ['Gross', 'Q1, Q13', 'Discretion is her brand. The brokerage question needs a real permission line, not a recruiter one.', '"Don\'t tell me the address." "Is it too personal to ask about switching brokerages?"'],
    ['Cowen', 'old Q17, old Q12', 'Generic closer any guest could answer. Yes/no scorekeeping question.', 'Q14: "What did you do that first week that another agent could copy?" Old Q12 cut.'],
], widths=[1.1, 0.7, 2.5, 2.5])
rich([('Checks failed and fixed: ', True), ('Ferriss: story after minute 10 (moved). Cowen: generic Q8/Q17 (rewritten). Gross: Thailand asked what she can\'t explain (now a scene). King: compound Q11/Q13/Q15 (split or cut). Sawatsky: yes/no Q12 (cut). Stern: Q3 accepted a story (one number now). Stern/King: "almost every one" overclaimed (Q4 reworded). Hart: Q3 money ask had no out ("Ballpark\'s fine" added).', False)])
rich([('The fight: ', True), ('Ferriss wanted Thailand in Block 1. Welsh/Raz wanted Block 1 kept as the walk-away arc. Ruling: Thailand opens Block 2 at about 11:00. The goal is reach among producing agents, and Q4\'s steal-able words have to land first. If Q1 comes back abstract, D.J. pulls Q5 forward.', False)])
rich([('Witness rulings: ', True), ('Anchoring Q1 and Q7 to one event: A (Cognitive Interview), upheld. Permission clauses on Q7/Q13: A (Hart 2021; Brooks and John 2018), upheld. Pessimistic closed Q13: A for guarded guests, used only on the brokerage question. Count to three after Q5: C, practitioner lore, kept as a tactic.', False)])
rich([('They\'d all keep: ', True), ('Q4. ', False), ('Cut first: ', True), ('the off-market question (cut).', False)])

h3('Short-Form Council (the packaging)')
p('Convened: Eric Simon, Chris Do, Hormozi, MrBeast, Kane, Miller, Youshaei. Witnesses: Heath, Berger. Goal: reach among producing agents.', italic=True)
h3('Member notes')
table(['Member', 'What they\'d change'], [
    ['Eric Simon', 'The screamer is the "that\'s literally me" clip. Make it Block 3\'s tension beat and title the chapter so agents tag their co-op nightmare.'],
    ['Chris Do', 'The only honest-cost question was "tell me about a time." Make her walk into the moment she was wrong.'],
    ['Hormozi', 'Q4 is the whole episode. Everything else is setup. Cut the pep-talk questions.'],
    ['MrBeast', 'Block 4 is where it sags. Three questions max, and re-hook with the brokerage-loss question.'],
    ['Kane', 'The quote title is fake, so it\'s dead. Test the contrarian statement against the insight version.'],
    ['Miller', 'The hero is the agent who was told to close. Title the pain, not Anne.'],
    ['Youshaei', 'Half the chapters say "she" and "the email." Nobody searches that.'],
], widths=[1.6, 5.2])
h3('Title (pick one to run, keep the others to A/B)')
table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'The Worst Advice in Real Estate Is How to "Close" People (Anne Burkin)', 'Personality / contrarian', 'Violated expectation: every agent was taught to close'],
    ['2', 'What to Say Instead of a Close: LA Agent Anne Burkin on Telling Clients No', 'Insight', 'Missing information: the replacement line'],
    ['3', 'Nearly 20 Years Selling LA by Telling Clients When Not to Buy (Anne Burkin)', 'Stat', 'Paradox: selling by not selling'],
], widths=[0.3, 3.4, 1.2, 1.9])
rich([('Recommended: ', True), ('#1. It\'s her own position from the intake, it\'s high-arousal, and it pulls in every producing agent who sat through a closing seminar.', False)])
rich([('Cold open (sharpened): ', True), ('"Anne Burkin has sold Los Angeles real estate since 2007, and she calls the whole idea of closing a client absurd. So what does she actually say when a client is about to buy the wrong house? We\'re going to talk about that today. Stay tuned."', False, True)])
h3('The clip engine')
table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q4', 'The client hesitates. Instead of a close, what do you actually say?', 'Anger at sales training, plus practical value', 'What replaces the close?'],
    ['Q10', 'The late-night screaming agent. What did you do about it?', 'Amusement', 'What do you do with a co-op agent like that? Pair with what she did for her client.'],
    ['Q5', 'Walk me through the day you picked her up at that Brentwood motel.', 'Awe / surprise', 'Scam or real? Hold the $50K.'],
], widths=[0.5, 3.3, 1.4, 1.6])
h3('Live-description scrub')
table(['Platform', 'Verdict and fix'], [
    ['Facebook', 'Fixed: removed the made-up "don\'t buy it" quote. Now "sometimes her best advice is to walk away."'],
    ['Instagram', 'Fixed: "top LA agent" was self-reported. Now leads with her worst-advice answer.'],
    ['TikTok', 'Fixed: "they keep coming back" was unverified. Now "She thinks closing clients is absurd."'],
    ['YouTube', 'Kept, with search phrases added: "what to say instead of a closing script," "how to tell a buyer not to buy."'],
    ['LinkedIn', 'Fixed: "19-year" now "nearly 20 years," and the referral claim is attributed to her.'],
], widths=[1.2, 5.6])
rich([('Arc fix: ', True), ('Block 4 blurred past the core topic. Cut to three questions, with a tie-back line in Q12 ("Has telling clients no gotten easier or harder?").', False)])
h3('Why it should work')
bullet('Curiosity (Heath): ', 'The title breaks the closing dogma, and the cold open holds back the replacement words until Q4.')
bullet('Share driver (Berger): ', 'Agents share "the worst advice is how to close" as a dig at their old trainer. The anger survives the retelling.')
bullet('Retention (MrBeast): ', 'Thailand re-hooks at about 11:00, and the screamer re-hooks Block 3.')
rich([('The dissent: ', True), ('Eric Simon still wants the screamer as the cold open. A/B: run the next story-heavy guest with a story-first cold open and compare 30-second retention against this claim-first open.', False)])

h2('7C. EP Polish (pass 3)')
for line in [
    'Resequenced to 14 questions (4-4-3-3): Thailand opens Block 2, the screamer moved to Block 3, and the off-market, scorekeeping and team-mechanics questions were cut, to fit 43 minutes and end every block on an implementation question.',
    'Dropped the current-moment slot on purpose. The only candidate (off-market) was an ambush risk with a Compass guest and D.J.\'s public Zillow position.',
    'Replaced the titles, live title and backup with wording built from her verbatim intake ("absurd," the worst-advice answer), so no title quotes something she never said.',
    'Rewrote the cold open so it opens the gap (what she says instead) without answering it.',
    'Changed "almost entirely" to "largely" and attributed the referral claim to her in the intro, LinkedIn and 4C.',
    'Took every year off the New York license, and changed "this year" to "March of 2026" and "19 years" to "nearly 20" so the episode reads right in 2027.',
    'Turned the brokerage-count assertion into "Did I miss any?" and wrote a real permission line for Q13.',
    'Removed the infant detail from Q12 and the card.',
    'Rewrote Q1, Q5, Q6, Q7, Q9, Q11, Q12, Q13 and Q14 so each asks for a scene or a number in one question.',
    'Added D.J.\'s own admission before Q8 as the episode\'s one host-shares-first beat.',
    'Rewrote bridges 1 and 3 so they hand off without stating her conclusion, and wrote a new bridge 2 for the new order.',
    'Rewrote and retimed every chapter so each is searchable on its own.',
    'Rewrote the Facebook, Instagram and TikTok descriptions from her verbatim words, and added search phrases to YouTube.',
    'Changed "Do not" to "Don\'t" throughout the notes and tables.',
]:
    bullet('', line)

doc.save(OUT)
print('saved', OUT, '| live title', len(LIVE_TITLE), '| backup', len(LIVE_BACKUP))
