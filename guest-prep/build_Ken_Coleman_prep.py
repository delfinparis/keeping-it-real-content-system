#!/usr/bin/env python3
# Builds the KIRP interview prep .docx for Ken D. Coleman, author and broker (Branson, MO)
# Built to prompts/06_interview_prep.md + prompts/08_council_pass.md via the kirp-prep skill:
# research -> full draft -> independent stress test + council -> EP polish rewrite
#
# Copy to guest-prep/build_<First>_<Last>_prep.py, then replace every TODO.
# check_prep.py FAILs on any TODO left in the .docx.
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
GUEST = 'Ken D. Coleman'
FIRST = 'Ken'
SUBTITLE = 'Author, Focus on the 5 and Focus on the True 5  |  Broker, Southwest Missouri (Table Rock Lake)  |  Target runtime 43 minutes'
LIVE_TITLE = "How to Spot the 5% of Clients Who Go First, with Ken D. Coleman"
LIVE_BACKUP = "A Buyer Brought a Suitcase of Cash. How to Read Clients Like That (Ken D. Coleman)"
OUT = '/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Ken_Coleman_Interview_Prep.docx'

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

h3('Who he is')
bullet('Name: ', 'Ken D. Coleman. Say "Ken D." on first mention after the intro too. Never say "The Ken Coleman Show" or "career coach." That\'s Ramsey\'s Ken Coleman, a different person.')
bullet('Market: ', 'Table Rock Lake and the Ozark hills of Southwest Missouri. Grew up on Table Rock Lake.')
bullet('Track record (his numbers, not verified): ', 'Bio: nearly 50 years, 10,000+ transaction sides, five offices, 100+ lake developments. His own training page: "40+ years and more than 6,000 closed properties." Use only the number he picks pre-show.')
bullet('Books: ', 'Focus on the 5, Focus on the True 5 (book two of his Legacy Series), Climb to the Top in Real Estate plus workbook, Legends of Table Rock Lake. Co-author Kyle Hanke on Focus on the 5 per one retail listing only. Don\'t say it unless he does.')
bullet('The idea: ', '5%ers, 15%ers, 30%ers, 50%ers. 5%ers = entrepreneurs, risk-takers, early adopters, business owners. "The only way to tell... is by the way they make choices." It\'s about who goes first, not speed.')
bullet('Guest type: ', 'D (author and trainer) built on A (career broker). No prior KIR appearance.')

h3('Pre-show (5 minutes, before you hit record)')
bullet('1. ', '"Which number do you want me to use: 10,000 sides, or 6,000 closed properties?" Fill it into the intro.')
bullet('2. ', '"Is speed of decision one of the tells, or is that the wrong way to say it?"')
bullet('3. ', '"OK if I open on the Boxcar Willie suitcase? Roughly what year?" And "What animal was in that house?"')
bullet('4. ', 'Tell him the books and the training get their own moment at the end. Ask for his Instagram.')

h3('Do not state as verified (let him say it)')
bullet('', 'Every career number (years, sides, $2.5 billion, offices, developments). Say "you tell us."')
bullet('', 'The airport. His site says "first chairman of the Branson Airport Development Board." No public source names him. Skip "privately owned": Taney County owns it. Press says privately built and operated.')
bullet('', 'The 5, 15, 30, 50 percentages. His framework, not research. Q6 asks where they come from.')
bullet('', 'Training plug (Jan. 27-28, 2027). If the episode publishes after 1/28/27, cut it in the edit or ask "When\'s the next one?"')

h3('Episode')
bullet('The Core Topic: ', 'How to spot the 5% of people who go first, and how to talk to them so they list, buy and send you business.')
bullet('Overasked: ', 'None found. "What is a 5%er?" is his stump speech. Never ask it cold. Q1 gets the definition through a real person.')
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q8 only. "I\'ve interviewed hundreds of agents, and almost every one says their best business comes from people who already know them. You went after the people everybody else follows. How?"')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'RF2 ("Don\'t go into real estate," his dad) is the vulnerable beat. Say "Love it, and we\'re coming back to that." Q10 is the callback, never cut. RF4 may pull the suitcase story. If it does: "Love it, and we\'re coming back to that." Q1 still works.')
bullet('Drift guard: ', '(1) War stories: "Bring that to today. What would you do with that client this week?" (2) Theory: "What does that look like at the kitchen table?" (3) Faith and family matter to him. Let him bring them up; don\'t steer either way.')
bullet('Numbers, not stories: ', 'Q2, Q5 and Q8 have a number in the follow-up. Don\'t accept a story instead.')
bullet('Re-hook (about minute 22): ', '"Before we go on, I have to ask about the wild animal." Then Q9.')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'How to Spot the 5% of Clients Who Go First, and What to Say to Them (Ken D. Coleman)', 'Number plus a skill every agent wants. Plain, searchable how-to. Recommended.'],
    ['2', 'A Buyer Brought a Suitcase of Cash. Ken D. Coleman on Reading the 5% Who Do That', 'Story and surprise. Use it if the suitcase story lands on tape.'],
    ['3', 'His Dad Said Don\'t Go Into Real Estate. Ken D. Coleman on the 5% Who Go Anyway', 'Contradiction and the vulnerable beat. Only if Q10 lands.'],
], widths=[0.3, 3.9, 2.6])

h2('2B. Cold Open Hook')
p('"Some sellers take ten months to decide, some show up with a suitcase of cash, and most agents give every one of them the exact same pitch. Today\'s guest spent decades as a broker in the Missouri Ozarks, and he says there\'s one way to tell which client is sitting across from you. We\'re going to talk about that today. Stay tuned."', italic=True)
p('If he won\'t tell the suitcase story on air, cut "some show up with a suitcase of cash."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
rich([('Short (about 20 seconds): ', True), ('"Ken D. Coleman grew up on Table Rock Lake in the Missouri Ozarks and spent his career as an agent and broker there. He tells us he\'s closed more than [10,000 sides / 6,000 properties, whichever he picked pre-show] and managed five offices. He\'s the author of Focus on the 5, Focus on the True 5 and Climb to the Top in Real Estate."', False, True)])
rich([('Longer (show notes): ', True), ('Ken D. Coleman grew up in the Ozarks by Table Rock Lake. Over a real estate career of about 50 years in Southwest Missouri, he says he has closed thousands of transactions, managed five real estate offices and helped develop more than 100 lake developments. His site says he was the first chairman of the Branson Airport Development Board. He says he has trained and mentored hundreds of real estate professionals. He is the author of Focus on the 5, Focus on the True 5, Climb to the Top in Real Estate and Legends of Table Rock Lake, and today he is an author, songwriter, speaker and educator. Find him at focusonthe5.com.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('How to spot the 5% of people who go first, and how to talk to them so they list, buy and send you business.', False)])
rich([('Why this topic: ', True), ('It\'s the book he wants to talk about, and turned practical it\'s a sales skill every agent can use at the next appointment. His career is the proof, not the subject.', False)])
table(['Block', 'Angle', 'Ends on'], [
    ['1', 'Spotting them', 'The one question that sorts a seller'],
    ['2', 'Talking to them', 'The exact words, as a role-play'],
    ['3', 'The people everyone follows', 'The first five names on your list'],
    ['4', 'You, and the advice you ignored', 'The one thing to stop doing this week'],
], widths=[0.6, 2.8, 3.4])

doc.add_page_break()

# =====================================================================
# 3. INTERVIEW QUESTIONS
# =====================================================================
h1('3. Interview Questions')
p('Questions are numbered 1 to 12 across all blocks so you can call one out by number.', italic=True)

h2('Rapid Fire (0:00-2:00, read as written, no follow-ups)')
for i, rq in enumerate([
    "Best real estate advice you've ever received?",
    "Worst real estate advice you've ever received?",
    "One tool or app you can't run your business without?",
    "What would surprise people most about your day-to-day?",
], 1):
    rich([('RF' + str(i) + '. ', True), (rq, False)], space=2)
p('Say "Love it" or "Great answer" and move on. After RF2 ("Don\'t go into real estate," from his dad): "Love it, and we\'re coming back to that."', italic=True)

# ---------------- BLOCK 1
h2('Block 1: Spotting Them (2:00-11:00)')
p('Audience note: producing agents who give the same pitch to every client.', italic=True)
p('Arc: the suitcase, the tell, the sorting question.', italic=True)

q(1, "A buyer shows up Friday at 4 o\'clock to close on Boxcar Willie\'s place with a suitcase of cash in small bills. Was that buyer a 5%er?",
  'What did he do that a 50%er never would?',
  'The 5%er defined through a real person instead of the stump speech. The research-anchored opener and the greatest-hits story by minute 3.',
  'All segments',
  short="The suitcase of cash for Boxcar Willie\'s place. Was that buyer a 5%er?",
  note='From his intake. If RF4 already pulled the story, say "You mentioned the suitcase," and ask only the short version.')

q(2, "Take me to the last listing appointment where you knew in the first ten minutes you were sitting with a 5%er. What did they say or do?",
  'Give me one sentence a 5%er says that a 50%er never would.',
  'Observable signals, anchored to one real appointment. The system question.',
  'Individual agents, new agents',
  short="Last time you knew in ten minutes you had a 5%er. What did they say?")

q(3, "What\'s the one question you ask a seller that sorts them?",
  'Say it exactly how you\'d say it at the kitchen table.',
  'A single diagnostic question listeners can use tomorrow. Block 1 do-it-tomorrow.',
  'Individual agents, new agents',
  short="What's the one question you ask a seller that sorts them?")

bridge("So you can spot them. Now, what do you actually say once you know?")

# ---------------- BLOCK 2
h2('Block 2: Talking to Them (11:00-21:00)')
p('Audience note: agents who over-explain to the risk-takers and rush everybody else.', italic=True)
p('Arc: the lost deal, the presentation, the skeptic, the words.', italic=True)

q(4, "Tell me about a deal you lost because you treated a 5%er like everybody else.",
  'What did it cost you?',
  'His own failure, specific. The mistake question.',
  'Individual agents',
  short="Tell me about a deal you lost by misreading a 5%er.",
  permission="If you don't mind me asking about one that got away,")

q(5, "Walk me through a listing presentation for a 5%er versus a 50%er. What changes?",
  'How many minutes for each? How many pages?',
  'The concrete differences, with numbers. The system question.',
  'Individual agents, team leaders',
  short="5%er versus 50%er at a listing presentation. What changes?")

q(6, "Your site says this group has existed since the beginning of mankind and nobody identified it until now. A skeptic hears that and thinks, personality test. What do you tell them?",
  'Where do 5, 15, 30 and 50 come from? Did you count them in your own deals?',
  'His answer to the skeptic, where the numbers come from, and what he concedes. The objection said out loud, after minute 15.',
  'Individual agents, broker-owners',
  short="A skeptic hears this and thinks personality test. What do you tell them?",
  permission="I want to push on this a little, because skeptics will.",
  note='Read his own line back. Don\'t argue it, and don\'t bring up other research.')

q(7, "Let\'s role-play it. I\'m your seller, and I just said, \"I want to list this week.\" What do you say?",
  'After he answers: "Now I say, \'We want to think about it.\' Go."',
  'Two scripts, word for word, in two turns. Block 2 do-it-tomorrow and the clip.',
  'Individual agents, new agents',
  short="I'm your seller. I want to list this week. What do you say?")

bridge("That\'s one client at a time. Are the 5%ers also the people who send you everyone else?")

# ---------------- BLOCK 3
h2('Block 3: The People Everyone Follows (21:00-29:00)')
p('Audience note: agents who depend on their sphere and have never gone after the people their town listens to.', italic=True)
p('Arc: the method, the count, the list.', italic=True)
p('Re-hook first (about minute 22): "Before we go on, I have to ask about the wild animal." Then Q8.', italic=True)

q(8, "I\'ve interviewed hundreds of agents, and almost every one says their best business comes from people who already know them. You went after the people everybody else follows. How?",
  'How many of them were sending you deals in a typical year?',
  'His method for getting the town\'s decision-makers to send him business, plus a count. His site says he learned early to get "the strongest influencers in town" to send him business.',
  'Individual agents, team leaders',
  short="You went after the people everybody follows. How?")

q(9, "If I do this in my town starting this week, who are the first five names I write down?",
  'What\'s the first sentence you say to one of them?',
  'A short list and an opening line. Block 3 do-it-tomorrow; feeds the homework.',
  'Individual agents, new agents',
  short="Who are the first five names I write down this week?")

bridge("You\'ve told us how to read everybody else. Let\'s talk about you, and the advice you ignored.")

# ---------------- BLOCK 4
h2('Block 4: You, and the Advice You Ignored (29:00-40:00)')
p('Audience note: agents who\'ve been told to be realistic, and newer agents wondering if they\'re cut out for this.', italic=True)
p('Arc: the father, the DNA, the focus.', italic=True)

q(10, "Earlier you told us the worst advice you ever got was from your dad: don\'t go into real estate. Why did he tell you that?",
  'What did it do to you when you went anyway?',
  'The vulnerable beat and the RF2 callback. Let it breathe; don\'t bridge right away.',
  'All segments',
  short="Why did your dad tell you not to go into real estate?",
  permission="Tell me if this is too personal, but",
  note='Hold "Did he ever see you succeed?" in reserve. Use it only if he opens the door.')

q(11, "You told us it\'s in their DNA. So what does a 30%er have to do to beat a 5%er in this business?",
  'What\'s the first thing they should change?',
  'Whether the model is fate or a starting point. The perspective flip for newer agents.',
  'New agents, individual agents',
  short="If it's in the DNA, how does a 30%er beat a 5%er?")

q(12, "You wrote that it\'s hard to shake hands with a database. With AI writing everything now, where are agents wasting their focus?",
  'What\'s the one thing they should stop doing this week?',
  'The current-moment question, tied to his best advice ("Where your focus goes, your energy flows"). Block 4 do-it-tomorrow.',
  'All segments',
  short="With AI writing everything, where are agents wasting their focus?")

# ---------------- CLOSE
h2('The Close (40:00-43:00)')
rich([('Homework (read verbatim): ', True)], space=2)
p('"Here\'s what I want you to do before the next episode: write down the five people in your town everybody else follows. Pick one and ask them to coffee this week. Not next month. This week."', italic=True)
rich([('Guest close: ', True), ('"Ken, where can people find you and the books?" focusonthe5.com and his Amazon author page, Ken D. Coleman. If he wants to plug it: his two-day Climb to the Top training, January 27-28, 2027, in Springfield, Missouri. Let him give the details.', False)])

h3('If you\'re running long, cut these first')
bullet('Q5 ', '(Q7 delivers the scripts)')
bullet('Q11 ', '(Q10 already carries Block 4)')
bullet('Q3 ', '(only if Q2 already gave the tell)')

h3('Never cut')
bullet('Q1 ', '(the suitcase; the hook and the definition)')
bullet('Q2 ', '(the tell; it\'s the episode)')
bullet('Q7 ', '(the role-play; the clip)')
bullet('Q8 ', '(the influencer method)')
bullet('Q10 ', '(you promised the callback in RF2)')

doc.add_page_break()

# =====================================================================
# 4. RESEARCH BRIEF
# =====================================================================
h1('4. Research Brief')
p('Read the morning of, not during the interview.', italic=True)

h2('4A. Background')
p('Ken D. Coleman grew up by Table Rock Lake in the Missouri Ozarks. His father told him not to go into real estate. He did anyway and, by his account, spent about 50 years as an agent and broker in Southwest Missouri, managing five offices and helping develop more than 100 lake developments. His site says he was the first chairman of the Branson Airport Development Board. He now writes, speaks and trains. His books center on relationship selling and on his "5%er" idea of how people make choices.')

h2('4B. Career Timeline')
p('No verified years for his roles. Everything here is from his bio or site.', italic=True)
table(['Year', 'Role / Company', 'Notable'], [
    ['Not given', 'Agent and broker, Southwest Missouri', '10,000+ sides (bio) or 6,000+ closed properties (training page). Self-reported.'],
    ['Not given', 'Co-owner and broker, Coleman & Co., Branson', 'A Ken Coleman is quoted in Springfield Business Journal on Branson\'s housing shortage. Probably him; confirm.'],
    ['Not given', 'First chairman, Branson Airport Development Board (his site)', 'The airport\'s LLC formed in 2002 and it opened May 11, 2009 (ENR, Wikipedia). His role isn\'t in any public source.'],
    ['Jan 27-28, 2027', 'Climb to the Top in Real Estate, live training, Springfield, MO', '20 seats, $500, includes book and workbook (focusonthe5.com).'],
], widths=[1.0, 2.6, 3.2])

h2('4C. What Makes Them Interesting for This Audience')
bullet('A model for reading clients: ', 'He sorts people into 5, 15, 30 and 50%ers by how they make choices. Agents get a way to adjust the pitch to the person.')
bullet('Relationship selling: ', 'His site says he learned early to get "the strongest influencers in town" to send him business. That\'s a referral system that doesn\'t depend on ads.')
bullet('A long career in one region: ', 'About 50 years, by his account. Few guests have seen that many cycles in one market.')
bullet('He went against his father: ', 'His worst advice came from his dad. Agents with doubters at home will feel that.')
bullet('Stories: ', 'A suitcase of cash for Boxcar Willie\'s property and a wild animal at a showing. The first opens the episode; the second is the re-hook.')

h2('4D. Key Data Points')
table(['Stat', 'Source', 'Confidence'], [
    ['10,000+ transaction sides, nearly 50 years', 'Intake bio', 'Self-reported'],
    ['10,000+ transactions, $2.5B+ in sales, 50+ years', 'focusonthe5.com/ken-coleman, 12/16/26', 'Self-reported'],
    ['6,000+ closed properties, 40+ years', 'Same page, training blurb', 'Self-reported, conflicts'],
    ['Five offices managed, 100+ lake developments', 'Intake bio', 'Unverified'],
    ['Focus on the 5 co-author Kyle Hanke', 'Books-A-Million listing only', 'Unverified'],
    ['Branson Airport: LLC formed 2002, opened May 11, 2009, first privately built and operated commercial airport in the US; Taney County owns the land', 'ENR; Airport Improvement; Wikipedia', 'High'],
    ['Boxcar Willie moved to Branson 1985, died there April 12, 1999', 'Wikipedia; Deseret News 4/13/1999', 'High'],
    ['Training Jan 27-28, 2027, 20 seats, $500', 'focusonthe5.com', 'High (his site)'],
], widths=[3.4, 2.2, 1.2])

h2('4E. Previous Media Appearances')
p('None found for Ken D. Coleman. Every podcast result for "Ken Coleman" is the Ramsey career coach, a different person. His site lists a podcast page we didn\'t review. No prior KIR appearance.')

h2('4F. Their Own Words')
table(['Quote', 'Where and when', 'Confidence', 'How D.J. uses it'], [
    ['"This group has existed since the beginning of mankind and yet no one has identified it until now."', 'focusonthe5.com home page, fetched 12/16/26', 'Verbatim', 'Read back to open Q6.'],
    ['"I\'m not technophobic, but it\'s hard to shake hands with a database."', 'focusonthe5.com, Climb to the Top blurb', 'Verbatim', 'Built into Q12.'],
    ['"The only way to tell... is by the way they make choices."', 'focusonthe5.com home page', 'Verbatim', 'Follow-up if Q2 goes vague.'],
    ['"We may not always control what happens to us, but we can choose what we focus on. And that choice can change everything."', 'Intake, Dec. 2026', 'Verbatim', 'Read before Q12 if RF1 was short.'],
    ['"Don\'t go into Real Estate." Also "it\'s in their DNA."', 'Intake (his father; his topic note)', 'Verbatim', 'Q10 callback; Q11 setup.'],
], widths=[2.6, 1.3, 0.9, 2.0])

h2('4G. Audience Relevance')
table(['Segment', 'What they get from this episode'], [
    ['Individual agents', 'How to read a client at the first meeting and change the pitch to match.'],
    ['Team leaders', 'A shared language for coaching agents on different client types.'],
    ['Broker-owners', 'How one broker built a referral base on the town\'s decision-makers.'],
    ['New agents', 'Permission to ignore the people telling them to be realistic, plus a first list to build.'],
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
rich([('Facebook: ', True), ('Some clients take the leap. Some take ten months. Ken D. Coleman, author of Focus on the 5 and a broker in the Missouri Ozarks for decades, says you can tell which one you\'re sitting with. Drop your questions in the comments!', False)])
rich([('Instagram: ', True), ('The client who goes first, or the one who waits? Ken D. Coleman, author of Focus on the 5, shows you how to tell. #KeepingItReal #KenDColeman #FocusOnThe5', False)])
rich([('TikTok: ', True), ('How to spot the client who\'d pay cash on a Friday at 4. #KenDColeman #RealtorTips #KeepingItReal', False)])
rich([('YouTube: ', True), ('Ken D. Coleman, author of Focus on the 5 and a longtime Southwest Missouri broker, joins the Keeping It Real Podcast. We talk about how to spot the 5% of clients who go first, what to say to them, and how to get your town\'s decision-makers to send you business.', False)])
rich([('LinkedIn: ', True), ('Most agents give every client the same pitch. Ken D. Coleman, author of Focus on the 5 and a broker in Southwest Missouri for decades, explains how to read the way a client makes choices and adjust. Live on the Keeping It Real Podcast.', False)])

h2('5C. Hashtags')
bullet('Universal: ', '#KeepingItReal #RealEstatePodcast #DJParis #RealtorLife #RealEstateAgent')
bullet('Episode: ', '#KenDColeman #FocusOnThe5 #ListingAppointment #RealEstateSales #Referrals #TableRockLake')
bullet('Guest tag: ', 'Facebook: facebook.com/kencolemanlive. Instagram: not found, get pre-show.')

# =====================================================================
# 6. CHAPTERS
# =====================================================================
h1('6. YouTube Chapter Markers')
table(['Timestamp', 'Chapter title'], [
    ['0:00', 'Why Some Clients Decide in Minutes and Others Take Months'],
    ['post-ads', 'Rapid Fire: Best and Worst Real Estate Advice'],
    ['~2:00', 'The Buyer Who Paid Cash on a Friday at 4'],
    ['~5:00', 'How to Spot a Risk-Taker at a Listing Appointment'],
    ['~8:30', 'The One Question That Sorts Your Seller'],
    ['~11:00', 'The Deal He Lost by Misreading a Client'],
    ['~14:00', 'Listing Presentation for Risk-Takers vs. Everyone Else'],
    ['~16:30', 'Are the 5%, 15%, 30%, 50% Client Types Real or a Personality Test?'],
    ['~19:00', 'Role-Play: What to Say to "List This Week" and "Think About It"'],
    ['~22:00', 'How to Get Your Town\'s Influencers to Send You Business'],
    ['~26:00', 'The First Five Names on Your Referral List'],
    ['~29:00', 'Ignoring Your Family\'s Advice to Stay Out of Real Estate'],
    ['~33:00', 'Can a Non-Entrepreneur Type Win in Real Estate?'],
    ['~36:00', 'Where Agents Waste Their Focus in the AI Era'],
    ['~40:00', 'Homework and Where to Find ' + GUEST],
], widths=[1.1, 5.7])

doc.add_page_break()

# =====================================================================
# 7. STRESS TEST, COUNCIL, EP POLISH
# =====================================================================
h1('7. Stress Test, Council Review and EP Polish')
p('Pass 1 was a full draft (build script and .docx). Pass 2 was run on that finished draft by a separate reviewer working from prompts/06, prompts/08 and the Interviewer Council, not by the drafter. Pass 3 is this document. Every row below is a change that is in the document now.', italic=True)

h2('7A. Stress Test')
table(['#', 'What broke', 'Fix applied'], [
    ['1', 'The draft framed 5%ers as clients who "decide fast." His site and intake never say speed; they say risk-takers, early adopters, how they choose. He could correct D.J. in minute 3.', 'Reframed everywhere to "the 5% who go first." Live title, Title 1, cold open, Q1 to Q3, homework, chapters and descriptions changed. Pre-show item 2 asks him whether speed is a tell.'],
    ['2', 'Q1 was an open "take me to the moment," an invitation to the stump speech. The best story sat in a story bank.', 'New Q1 opens on the Boxcar Willie suitcase: "Was that buyer a 5%er?" Works even if RF4 spent the story.'],
    ['3', 'RF4 spends the old Q16 (daily routine).', 'Cut Q16. Block 4 now ends on Q12 with "What\'s the one thing they should stop doing this week?"'],
    ['4', 'Old Q2 and Q4 asked the same thing.', 'Q2 anchored to his last real appointment; Q3 is only "the one question you ask a seller that sorts them."'],
    ['5', 'Two skeptic questions (old Q3 and Q7); the first came at minute 8.', 'Merged into Q6 at about minute 16, opened with his own site line read back. The numbers question is now its follow-up.'],
    ['6', 'Airport framed as fact ("you chaired the board when it was being built"); 4B invented 2002-2009 as his years.', 'Cut the airport question. 4B year is "Not given." Long intro says "His site says."'],
    ['7', 'Short intro hard-coded 10,000 sides while pre-show asks which number to use.', 'Intro has a fill-in for the number he picks. Long intro says "thousands" and "about 50 years," phrased as his.'],
    ['8', 'Card stated Kyle Hanke as co-author from one retail listing.', 'Marked unconfirmed; don\'t say it unless he does.'],
    ['9', 'Old Q8 asked for two scripts at once; short version didn\'t stand alone.', 'Q7 is a two-turn role-play.'],
    ['10', 'Old Q12 and Q13 were double-barreled.', 'Q9 asks only for the five names; Q10 asks only why his dad said it. Second halves moved to follow-ups.'],
    ['11', 'Old Q5 was a survey question with no permission clause.', 'Q4: "Tell me about a deal you lost by misreading a 5%er," with a permission clause.'],
    ['12', 'Influencer question accepted a story where a count was the point.', 'Q8 follow-up asks how many were sending deals in a typical year. Old Q10 merged in.'],
    ['13', 'Training plug goes stale after Jan. 28, 2027.', 'Card line: cut it in the edit or ask "When\'s the next one?"'],
    ['14', 'Old Q14 was a yes/no.', 'Q11 uses his own "DNA" line: "How does a 30%er beat a 5%er?"'],
    ['15', '16 questions in 38 minutes would overrun with a storyteller.', 'Cut to 12. New cut list and never-cut list.'],
    ['16', 'Chapters used "He" and "5%er," unsearchable cold.', 'Rewrote chapters as plain-English headlines.'],
    ['17', 'Name collision with Ramsey\'s Ken Coleman not handled in distribution.', 'Added #KenDColeman and "author of Focus on the 5" to the descriptions; card line on what never to say.'],
    ['18', 'Bridge 2 stated the conclusion (influencers are 5%ers) before he said it.', 'Bridge is now a question. Bridge 3 names who "you" is.'],
    ['19', 'Branson residency only Medium confidence; "Veteran agents" isn\'t a segment.', 'Descriptions and subtitle say Southwest Missouri. Serves lines use the four segments.'],
], widths=[0.3, 3.0, 3.5])

h2('7B. Council Review')
h3('Interviewer Council (the questions)')
p('Convened: Ferriss (chair), Cowen, Gross, Glass, Maron, Stern, Oprah (advisory). Witnesses called: Cognitive Interview, Sawatsky, Hart / Brooks and John, Huang et al.', italic=True)
table(['Member', 'Question(s)', 'What they\'d change', 'New wording'], [
    ['Ferriss', 'Q1', 'Plant the greatest-hits story in the first 10 minutes. The suitcase was sitting in a bank.', 'Q1: "Was that buyer a 5%er?"'],
    ['Cowen', 'Q4, Q11, old Q16', 'Questions any agent could get are dead air. Old Q14 was a yes/no.', 'Q4 is his own lost deal. Q11 uses "DNA." Cut old Q16.'],
    ['Gross', 'Q6, Q10', 'Don\'t argue. Read him his own line. Keep Q10\'s permission clause.', 'Q6 opens on "existed since the beginning of mankind."'],
    ['Glass', 'Q2, Q3', 'No scene, just philosophy. Walk it beat by beat.', 'Q2 anchored to his last appointment. Q3 asks for the exact words.'],
    ['Maron', 'Q6', 'The rehearsed version breaks after 20 minutes. Don\'t push at minute 8.', 'Skeptic push moved to about minute 16.'],
    ['Stern', 'Q8, airport', 'Why are you telling me stories? Ask how many. The airport is D.J. showing off.', 'Q8 follow-up asks for a count. Airport question cut.'],
    ['Oprah', 'Q10', 'He has to leave feeling heard on his father.', 'Split; let it breathe before the next question.'],
], widths=[1.1, 0.7, 2.5, 2.5])
rich([('Checks failed and fixed: ', True), ('Greatest hits by minute 10 (Ferriss). Guest-specific questions (Cowen). RF4 spent the routine question (Gross). Overlaps Q2/Q4 and Q3/Q7 (Gross). Double-barrels (Sawatsky). No scene (Glass). Count over story (Stern). Push timing (Maron). Permission on the failure question (Gross). Yes/no conversion (Cowen). Polished claim read back (Gross).', False)])
rich([('The fight: ', True), ('Ferriss and Glass wanted to open on the suitcase scene; Cowen wanted substance, no warm-up anecdotes. Ruling: open on the scene, but as a substance question ("Was that buyer a 5%er?"). It gets the early clip, which reach among producing agents needs, and forces the definition through a real person.', False)])
rich([('Witness rulings: ', True), ('Anchoring Q2 to the last appointment: Cognitive Interview, grade A, upheld. Permission clause on Q4: Hart / Brooks and John, grade A, upheld; not added to ordinary questions. Two-part questions get the safe half answered: Sawatsky, grade B/C, upheld for Q7, Q9, Q10. Silence after Q10: practitioner lore, grade C, used as a tactic only.', False)])
rich([('They\'d all keep: ', True), ('Q7, the role-play. ', False), ('Cut first: ', True), ('old Q16 (already cut).', False)])
rich([('Rejected: ', True), ('Maron\'s suggestion that D.J. share a "my family wasn\'t thrilled" line before Q10. It needs a true story from D.J. that we don\'t have. Use one only if it\'s real.', False)])

h3('Short-Form Council (the packaging)')
p('Convened: Kane, Miller, Hormozi, MrBeast, Eric Simon, Youshaei, Chris Do. Witnesses: Heath, Berger. Goal: reach among producing agents.', italic=True)
h3('Member notes')
table(['Member', 'What they\'d change'], [
    ['Kane', '"Decide fast" is a title Ken never wrote. Test a curiosity title against the how-to.'],
    ['Miller', 'The hero is the agent losing listings by pitching everyone the same. Name their problem.'],
    ['Hormozi', 'Only one question handed over a script. Make the tell questions hand over one too.'],
    ['MrBeast', 'Block 3 sags into "who I knew." Drop the wild animal at about minute 22.'],
    ['Eric Simon', 'The "that\'s me" moment is a 20-page CMA for the guy with a suitcase of cash.'],
    ['Youshaei', 'Half the chapters said "He" or "5%er." Every chapter is its own headline.'],
    ['Chris Do', 'The dad story is the follow. Don\'t bury it behind an airport question.'],
], widths=[1.6, 5.2])
h3('Title (pick one to run, keep the others to A/B)')
table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'How to Spot the 5% of Clients Who Go First, and What to Say to Them (Ken D. Coleman)', 'Insight + stat', 'Knowledge gap: which 5%, what\'s the tell'],
    ['2', 'A Buyer Brought a Suitcase of Cash. Ken D. Coleman on Reading the 5% Who Do That', 'Story', 'Unexpected: Huh before Aha'],
    ['3', 'His Dad Said Don\'t Go Into Real Estate. Ken D. Coleman on the 5% Who Go Anyway', 'Personality', 'Contradiction left open'],
], widths=[0.3, 3.4, 1.2, 1.9])
rich([('Recommended: ', True), ('#1 for the live title and the published title, unless the suitcase story lands on tape; then #2. Reach among producing agents favors a plain, searchable how-to. The reviewer\'s 10,000-deals title was dropped: no unverified number in a title.', False)])
rich([('Cold open (sharpened): ', True), ('"Some sellers take ten months to decide, some show up with a suitcase of cash, and most agents give every one of them the exact same pitch. Today\'s guest spent decades as a broker in the Missouri Ozarks, and he says there\'s one way to tell which client is sitting across from you. We\'re going to talk about that today. Stay tuned." Heath: the old version gave away "by the way they make choices" before the ads. Now the tell stays hidden.', False, True)])
h3('The clip engine')
table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q7', 'I\'m your seller. I want to list this week. What do you say?', 'Excitement + practical value', 'What line closes them?'],
    ['Q1', 'The suitcase of cash for Boxcar Willie\'s place. Was that buyer a 5%er?', 'Awe, amusement', 'Who does that, and how do you spot them?'],
    ['Q10', 'Why did your dad tell you not to go into real estate?', 'High arousal; social currency for agents with doubters', 'What did he say, and was he wrong?'],
], widths=[0.5, 3.3, 1.4, 1.6])
h3('Live-description scrub')
table(['Platform', 'Verdict and fix'], [
    ['Facebook', 'Fixed: "decide in ten minutes" became "take the leap." Added "author of Focus on the 5."'],
    ['Instagram', 'Fixed: "the client who goes first." Added #KenDColeman #FocusOnThe5.'],
    ['TikTok', 'Fixed: the cash-on-a-Friday hook. Added #KenDColeman.'],
    ['YouTube', 'Kept, with "go first" and "Southwest Missouri."'],
    ['LinkedIn', 'Kept, added "author of Focus on the 5" to separate him from Ramsey\'s Ken Coleman.'],
], widths=[1.2, 5.6])
rich([('Arc fix: ', True), ('Block 3 was the sag: influencers plus the airport plus old history. Cut the airport question, merged the count into Q8, turned bridge 2 into a question, and put the wild-animal re-hook at about minute 22.', False)])
h3('Why it should work')
bullet('Curiosity (Heath): ', 'Every hook names a concrete, unexpected detail (the suitcase, the dad) and holds "the one way to tell" until Block 1.')
bullet('Share driver (Berger): ', 'Q7 is a script agents copy; Q10 is "my family doubted me too."')
bullet('Retention (MrBeast): ', 'Greatest-hits story by minute 3, re-hook at 22, vulnerable beat at 29.')
rich([('The dissent: ', True), ('Kane still thinks the how-to title loses to the suitcase title on click-through. Publish with #1, swap to #2 at 72 hours, compare click-through with YouTube\'s title test.', False)])

h2('7C. EP Polish (pass 3)')
for line in [
    'Replaced "decide fast" with "go first" across titles, cold open, questions, homework, chapters and descriptions, because speed isn\'t his framework.',
    'Opened Block 1 on the Boxcar Willie suitcase so the best story lands by minute 3.',
    'Cut from 16 questions to 12: dropped the airport, daily routine, separate count and early skeptic questions.',
    'Moved the skeptic push to about minute 16 and opened it with his own site line.',
    'Turned the scripts question into a two-turn role-play.',
    'Split the father question and the list question into one ask each, with the second half as the follow-up.',
    'Added a permission clause to the lost-deal question.',
    'Rewrote both guest intros so every career number and the airport role is his claim, with a fill-in for the number he picks.',
    'Removed the invented 2002-2009 airport years from the timeline.',
    'Marked the Kyle Hanke co-author credit unconfirmed.',
    'Added the stale-date note for the January training plug.',
    'Added #KenDColeman and "author of Focus on the 5" to the descriptions and a card line on the Ramsey name collision.',
    'Rewrote every chapter title as a standalone headline.',
    'Added the wild-animal re-hook at about minute 22 and rewrote bridges 2 and 3.',
    'Changed "Branson" to "Southwest Missouri" in the subtitle and descriptions.',
]:
    bullet('', line)

doc.save(OUT)
print('saved', OUT, '| live title', len(LIVE_TITLE), '| backup', len(LIVE_BACKUP))
