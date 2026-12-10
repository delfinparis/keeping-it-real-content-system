#!/usr/bin/env python
# Builds the KIRP interview prep .docx for Brielle Brown, Agresti Real Estate (Erie, PA) and founder of Preferral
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




LIVE_TITLE = "You Sent the Referral. Then What? Brielle Brown's System for Tracking It to Closing"
LIVE_BACKUP = "Do You Know If Your Referral Client Closed? (Brielle Brown)"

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
r = sub.add_run('Interview Prep: Brielle Brown')
r.bold = True
r.font.size = Pt(20)
sub2 = doc.add_paragraph()
sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run('REALTOR, Agresti Real Estate  |  Founder, Preferral  |  Erie County, PA  |  Target runtime 43 minutes')
r.italic = True
r.font.size = Pt(10)

# =====================================================================
# 1. QUICK REFERENCE CARD
# =====================================================================
h1('1. Quick Reference Card')
p('One page. Glance at this during the interview.', italic=True, space=8)

h3('Who she is')
bullet('Name: ', 'Brielle Brown. REALTOR at Agresti Real Estate, Erie, PA. PA license 347340 (Redfin, AgentPronto).')
bullet('Market: ', 'Erie County: Girard, Edinboro, Millcreek, Fairview, McKean, Summit, City of Erie. Born and raised there. Says she recently added a Florida license for Southwest Florida (her bio, not verified).')
bullet('Track record (third party): ', 'Redfin: 35 homes closed. AgentPronto: 34 transactions all-time. Both profiles look a year or more out of date. Don\'t say a number on air.')
bullet('Background: ', 'Business marketing degree, PennWest Edinboro. Erie\'s Choice agent finalist 2020 and 2022 (self-reported). Started at 22, right before COVID, and paid lead referral platforms (her intake). Twin sister Shayla joined her team this year.')
bullet('Preferral: ', 'preferralapp.com. Referral network and tracker for agents. Find an agent, send the referral, track it from Sent to Accepted to Under Contract to Closed, store your own agreement. Site says "No commissions taken. Ever." Waitlist is open. Founding members get 3 months free.')
bullet('Guest type: ', 'C (founder of a tool) built on A (producing agent). No prior KIR appearance. One product question, in the Close.')

h3('Pre-show (5 minutes, before you hit record)')
bullet('1. ', '"Roughly how many referrals have you sent and received?" If it\'s a handful, lean on Q5 to Q8 and Q16 (method) over Q2, Q9 and Q15 (her stories).')
bullet('2. ', '"Do you have one referral that went badly, and have you ever had to chase a fee?" Q2, Q9 and Q15 each have a fallback if the answer is no.')
bullet('3. ', 'Tell her Preferral gets its own segment at the end, with the waitlist. Guests who know their plug is coming stop pitching in every answer.')
bullet('4. ', 'Get her Instagram and the Preferral handle. Ask when it goes live so you\'re not surprised on air.')

h3('Do not state as verified (let her say it)')
bullet('', 'Launch date. The site said "Targeting Fall 2026" and it\'s still a waitlist on Dec. 10. Don\'t mention fall. Ask only "When does it go live?"')
bullet('', 'Price. The site appears to show a $9.97/month founding rate. We couldn\'t read it cleanly. Let her give the number.')
bullet('', '"Other platforms take 25 to 35%." Preferral\'s line, not a verified number. The common agent-to-agent fee is about 25% (The Close).')
bullet('', '"Multimillion-dollar producer," "more than six years," and the Florida license. Her bio. Say "you told us."')
bullet('', 'The waitlist counter ("1,011 founding spots") and the "latest activity" ticker. Don\'t cite either.')

h3('Episode')
bullet('The Core Topic: ', 'What happens after you send a referral: how to vet the agent, track the client to closing, and become the agent other agents trust with theirs.')
bullet('Overasked: ', 'None found for her. KIR has done plenty of past-client referral episodes, so skip "how do you get referrals from your sphere." Agent to agent only.')
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q14 only. "I\'ve interviewed hundreds of agents, and almost every one gets referrals from other agents. Do you know which markets yours come from?"')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'RF2. Her worst advice ("don\'t pay for leads") sets up Block 4. Say "Love it, and we\'re coming back to that." Q13 is the callback, and it\'s on the never-cut list because you promised it. RF3 may be Preferral. If so: "Love it, we\'ll get to that at the end." RF4 may pull the twin story. If it doesn\'t, say "Wait, tell them the staircase story." 30 seconds, then Q1.')
bullet('Drift guard: ', '(1) Product demo, most likely in Block 3: "Before Preferral existed, what did you use?" (2) Past-client referrals: "Agent to agent, though. Another market." (3) A paid-leads debate in Q13. Real Geeks is a sponsor. Keep it on what she learned, not which lead companies are good or bad.')
bullet('Numbers, not stories: ', 'Q4, Q8, Q9 and Q10 each have a number in the follow-up. Don\'t accept a story instead.')
bullet('Story bank: ', 'Twin at the open house ("How did you beat us up here?" "Secret staircase."). Sellers asleep at a showing, acting like they knew.')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'You\'re Owed 25% on That Referral. Do You Know Where It Stands? (Brielle Brown)', 'Verified stat plus a question about a deal the listener has open right now. Recommended.'],
    ['2', 'You Sent the Referral. Then What? Brielle Brown\'s System for Tracking It to Closing', 'Names the step nobody does. The live stream title and the A/B.'],
    ['3', 'Before You Refer a Client Out of State, Check What a Bio Can\'t Fake (Brielle Brown)', 'How-to search with a hidden-information gap.'],
], widths=[0.3, 3.9, 2.6])

h2('2B. Cold Open Hook')
p('"When you refer a client to another market, you hand over the most trusted relationship you have, and then you wait and hope. Brielle Brown, an agent in Erie, Pennsylvania, stopped waiting, and what she does before and after the handoff is the part nobody taught you. We\'re going to talk about that today. Stay tuned."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
rich([('Short (about 20 seconds): ', True), ('"Brielle Brown is a REALTOR with Agresti Real Estate in Erie County, Pennsylvania, and she recently added a Florida license too. This year her identical twin sister Shayla joined her team. She\'s also the founder of Preferral, a platform for agents who send and receive referrals."', False, True)])
rich([('Longer (show notes): ', True), ('Brielle Brown is a REALTOR with Agresti Real Estate in Erie County, Pennsylvania, and says she recently added a Florida license to serve clients in Southwest Florida. She has a business marketing degree from PennWest Edinboro, and this year her identical twin sister, Shayla, joined her team. She\'s the founder of Preferral, a referral networking and tracking platform built for real estate agents.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('What happens after you send a referral: how to vet the agent, track the client to closing, and become the agent other agents trust with theirs.', False)])
rich([('Why this topic: ', True), ('Every agent sends referrals and almost none have a system for them, so it\'s actionable for the biggest segment. It\'s new ground for KIR, which has covered past-client referrals a lot and agent-to-agent handoffs very little. Preferral is the proof she\'s thought about it, not the subject.', False)])
table(['Block', 'Angle', 'Ends on'], [
    ['1', 'The referral that went dark', 'What to agree on before you send'],
    ['2', 'Vetting beyond the bio', 'Tonight\'s steps for a market where you know nobody'],
    ['3', 'When the money doesn\'t show up', 'The check-in text for a referral you have out now'],
    ['4', 'Being the agent they send to', 'The under-contract update to the referring agent'],
], widths=[0.6, 2.8, 3.4])

doc.add_page_break()

# =====================================================================
# 3. INTERVIEW QUESTIONS
# =====================================================================
h1('3. Interview Questions')
p('Questions are numbered 1 to 16 across all blocks, plus one product question in the Close, so you can call one out by number.', italic=True)

h2('Rapid Fire (0:00-2:00, read as written, no follow-ups)')
for i, rq in enumerate([
    "Best real estate advice you've ever received?",
    "Worst real estate advice you've ever received?",
    "One tool or app you can't run your business without?",
    "What would surprise people most about your day-to-day?",
], 1):
    rich([('RF' + str(i) + '. ', True), (rq, False)], space=2)
p('Say "Love it" or "Great answer" and move on. After RF2 ("don\'t pay for leads"): "Love it, and we\'re coming back to that."', italic=True)

# ---------------- BLOCK 1
h2('Block 1: The Referral That Went Dark (2:00-11:00)')
p('Audience note: every agent who has sent a client out of state and then quietly lost track of them.', italic=True)
p('Arc: the group text, the cost, the fee question, the fix.', italic=True)

q(1, "Your website opens with a line every agent has seen in a group text: \"Anyone know a great agent in Scottsdale?\" What was the referral that made you decide that system is broken?",
  'Where was the client moving, and how did you find out something was wrong?',
  'The founding story as one specific scene: the client, the market, what went wrong. Sets the stakes for the whole episode.',
  'All segments',
  short="What was the referral that made you say, this is broken?",
  note='The Scottsdale line is verbatim from the Preferral site\'s problem section (4F). Q2 is about the cost, so let Q1 stay on the scene.')

q(2, "What did that one cost you? The fee, the client, the relationship with that agent. And what did you say to the client when you found out?",
  'Did you ever tell the client you\'d sent them to the wrong agent? What did you say?',
  'The real cost, in dollars if she\'ll share it, and the human moment of facing the client. The mistake question and the vulnerable beat.',
  'Individual agents',
  short="What did losing that one cost you? And what did you tell the client?",
  permission="Tell me if this is too personal, but",
  note='Fallback if Q1 was a pattern, not one referral: "When a referral goes dark, what does it cost the agent who sent it?"')

q(3, "Referral fees took heat this year. A consumer group report in February went after portal referral fees. Set the portals aside. When you refer a client, do you tell them a fee is coming out of their agent's side, and how do you say it?",
  'Yes or no: should every client be told?',
  'Her position on transparency, and the actual words she uses. The current-moment question, framed as a shared problem, not a charge.',
  'All segments, broker-owners',
  short="Do you tell the client about the referral fee? How do you say it?",
  note='Source: Real Estate News, Feb. 24, 2026, on the Consumer Policy Center report. Zillow disputed it. Don\'t say more than that on air.')

q(4, "Before you send the next referral, what do you now agree on with the receiving agent that you used to skip?",
  'What percent, and is it signed before you make the intro?',
  'The upfront terms: fee, agreement signed before the intro, update cadence. The do-it-tomorrow for Block 1.',
  'Individual agents, new agents',
  short="What do you agree on up front now that you used to skip?")

bridge("So the fix starts before the referral goes out. And that starts with who you pick.")

# ---------------- BLOCK 2
h2('Block 2: Vetting Beyond the Bio (11:00-20:00)')
p('Audience note: agents with clients moving to markets where they don\'t know a single agent.', italic=True)
p('Arc: the bio, the call, the handshake objection, tonight\'s steps.', italic=True)

q(5, "Every agent bio says client-focused, local expert, top producer. When you\'re picking someone in a market you don\'t know, what do you look at that the bio can\'t fake?",
  'Walk me through the last agent you vetted. What did you pull up first?',
  'Concrete sources: recent sales in the client\'s price range, reviews, how fast they answer. A checklist listeners can copy.',
  'Individual agents',
  short="What do you check that a bio can't fake?",
  note='Her intake line fits here if you need it: "How do you know your referral is going to a good agent?" (4F).')

q(6, "Do you actually get them on the phone? What do you ask on that call, and how long does it take?",
  'Give me the exact first question.',
  'The vetting script and the red flags. The system question.',
  'Individual agents, team leaders',
  short="What do you ask on the vetting call?")

q(7, "There\'s an agent listening who\'s thinking: I\'ve sent referrals for 20 years with a phone call and a handshake. I know who\'s good. I don\'t need a checklist. What do you say to that agent?",
  'Where does the handshake break down?',
  'Where gut-feel referrals fail: new markets, agents who left the business, the friend who isn\'t the right fit. And what she concedes. The objection said out loud.',
  'Veteran agents, broker-owners',
  short="What do you say to the 20-year agent who says a handshake works fine?")

q(8, "Say I\'ve got a buyer moving to Scottsdale next spring and I don\'t know a single agent there. What do I do tonight, how many agents make my shortlist, and when do I tell the client who I picked?",
  'How many agents do you call, and by what day does the client have a name?',
  'A step-by-step for an unknown market, with numbers, and no tool required. The do-it-tomorrow for Block 2.',
  'Individual agents, new agents',
  short="I know nobody in Scottsdale. What do I do tonight, and how many calls?")

bridge("So now you\'ve picked the right agent. Let\'s talk about what happens when the money doesn\'t show up.")

# ---------------- BLOCK 3
h2('Block 3: When the Money Doesn\'t Show Up (20:00-29:00)')
p('Audience note: agents with referral fees outstanding right now who don\'t know where those deals stand.', italic=True)
p('Arc: the chase, the cadence, the line, the check-in text.', italic=True)

q(9, "Have you ever had to chase a referral fee? What happened?",
  'How much was it, and how many months did it take to get paid?',
  'The money failure and the lesson. Opens Block 3 on stakes instead of process.',
  'Individual agents, broker-owners',
  short="Have you ever had to chase a referral fee?",
  permission="Tell me if this one\'s touchy, but",
  note='If she says no: "Why not? What do you do that the agents who chase fees don\'t?" Perspective flip for broker-owners, after her answer: "Should that agreement go broker to broker, so the brokerage sees every referral?"')

q(10, "Once you hand off the client, how do you keep track? Walk me through what you check and how often, from the intro to closing.",
  'How many days between check-ins? Give me the number.',
  'Her cadence and milestones: accepted, first contact, showings, under contract, closed. The system question.',
  'Individual agents',
  short="After the intro, what do you check and how often?",
  note='Drift guard. If she starts describing the app: "Before Preferral existed, what did you use?"')

q(11, "Where\'s the line between checking in and micromanaging another agent\'s deal?",
  'What\'s the most a receiving agent has ever pushed back on?',
  'What receiving agents resent, and how to stay informed without being a pest. The tension.',
  'Individual agents',
  short="When does checking in turn into micromanaging?")

q(12, "Say you\'ve got a referral out and you haven\'t heard a word in a month. What do you text that agent tomorrow morning? Give me the actual words.",
  'And if they don\'t answer in a week?',
  'A copyable check-in text. The do-it-tomorrow for Block 3, and it sets up the homework.',
  'Individual agents, new agents',
  short="A month with no update. What do you text that agent tomorrow?")

bridge("That\'s the sending side. You told us the agent who keeps the referrer in the loop is the one who gets the next client, so let\'s flip it.")

# ---------------- BLOCK 4
h2('Block 4: Being the Agent They Send To (29:00-38:00)')
p('Audience note: agents who want more inbound referrals from agents in other markets.', italic=True)
p('Arc: the callback, the markets, the partner she lost, the update.', italic=True)

q(13, "You told us the worst advice you got was don\'t pay for leads, just work your sphere. At 22 you paid lead referral companies anyway, and they took a big piece of your commission. What did being on that receiving end teach you about what the sending side wants?",
  'Preferral\'s site says other platforms take 25 to 35%. You paid that, and it built your sphere. Was it worth it?',
  'The contrarian take on paid leads, turned into what the receiving agent owes the referrer. The RF2 callback.',
  'New agents, individual agents',
  short="You paid for leads at 22. What did that teach you about receiving referrals?",
  note='The RF2 callback. Go here first in Block 4. If RF2 gave a different answer, open with "You told us..." and read the 4F quote. The follow-up is the real tension: she built her start on the platforms Preferral is pitched against. Ask it as curiosity, not a catch.')

q(14, "I\'ve interviewed hundreds of agents, and almost every one gets referrals from other agents. Do you know which markets yours come from, and what percent of your business it is?",
  'You told us you added a Florida license. Was that about a referral market?',
  'Feeder-market strategy: where Erie clients move to and from, and how she builds those agent relationships on purpose. The one "hundreds" line this episode.',
  'Individual agents, team leaders',
  short="Which markets send you referrals, and what percent of your business is it?")

q(15, "Tell me about a referral partner who stopped sending you clients. What did you do wrong?",
  'What would you do differently with that agent now?',
  'The receiving-side failure: the missed update, the slow response, the client who felt dropped. The tension for Block 4.',
  'Individual agents',
  short="Who stopped sending you referrals, and why?",
  permission="Do you mind if I ask about one that went sideways?",
  note='Fallback if she has none: "What do you do so that never happens?"')

q(16, "When a referred client goes under contract, what do you send the referring agent? Word for word.",
  'And at closing?',
  'The update that earns the next referral. The do-it-tomorrow for Block 4.',
  'Individual agents, new agents',
  short="Client goes under contract. What do you text the referrer?",
  note='Her intake line sets this up: "How you handle that move and keep the referring agent in the loop is what earns you the next referral." (4F)')

# ---------------- CLOSE
h2('The Close (38:00-43:00)')
rich([('Product question (the only one): ', True)], space=2)
q('C', "Tell us what Preferral is. And for the agent who never signs up, what\'s the part of it they could copy with a spreadsheet tomorrow?",
  'When does it go live, and what does it cost?',
  'The product in plain words, plus a version that works without it. Launch date and price, in her words.',
  'All segments',
  short="What's Preferral, and what can an agent copy without it?",
  note='Don\'t mention fall or read the price off the site. If she under-explains, read the hero line: "Your next referral shouldn\'t live in a text thread."')
rich([('Homework (read verbatim): ', True)], space=2)
p('"Here\'s what I want you to do before the next episode. Pull up the last three clients you referred to another agent. For each one, write down whether it closed and the last time that agent updated you. If you don\'t know, text that agent and ask. Not next month. This week."', italic=True)
rich([('Guest close: ', True), ('"Brielle, where can people find you, and how do they get on the Preferral waitlist?" (preferralapp.com. The site\'s waitlist offer is 3 months free for founding members.) Get her Instagram handle pre-show.', False)])

h3('If you\'re running long, cut these first')
bullet('Q11 ', '(micromanaging). Fold it into Q10: "And where\'s the line?"')
bullet('Q6 ', '(the vetting call). Fold it into Q5 as the follow-up.')
bullet('Q3 ', '(referral-fee heat). Strong, but it can turn into a policy talk.')
bullet('Q15 ', '(the partner she lost). Fold into Q14: "Have you ever lost one?"')

h3('Never cut')
bullet('Q1 ', '(the referral that broke it). The founding scene.')
bullet('Q2 ', '(what it cost, and what she told the client). The clip and the human beat.')
bullet('Q8 ', '(Scottsdale, starting tonight). The thing people screenshot.')
bullet('Q12 ', '(the month-of-silence text). The best script clip, and it sets up the homework.')
bullet('Q13 ', '(the RF2 callback). You promised it in minute one.')

doc.add_page_break()

# =====================================================================
# 4. RESEARCH BRIEF
# =====================================================================
h1('4. Research Brief')
p('Read the morning of, not during the interview.', italic=True)

h2('4A. Background')
p('Brielle grew up in Erie County and earned a business marketing degree from PennWest Edinboro. She says she started at 22, right before COVID, with a sphere that couldn\'t buy houses yet, so she paid for her first leads. She\'s with Agresti Real Estate and says she\'s been in the business more than six years. She taught herself drone, HDR photo and video, and AI marketing, says she recently added a Florida license, and this year brought her identical twin Shayla onto her team. Preferral grew out of her own referrals that disappeared into text threads.')

h2('4B. Career Timeline')
table(['Year', 'Role / Company', 'Notable'], [
    ['2020', 'Agresti Real Estate', 'Erie\'s Choice Real Estate Agent finalist (Redfin profile)'],
    ['2022', 'Agresti Real Estate', 'Erie\'s Choice finalist again (Redfin profile)'],
    ['2026', 'Team with twin Shayla', 'Her bio'],
    ['By 2026', 'Founder, Preferral', 'Waitlist open; site said "targeting Fall 2026"'],
], widths=[1.0, 2.6, 3.2])
p('Undated: the Florida license (her bio says "recently"). Start year left out: she says she started at 22, right before COVID, but we couldn\'t confirm the year.', italic=True)

h2('4C. What Makes Her Interesting for This Audience')
bullet('She started with no sphere: ', 'At 22 her friends couldn\'t buy and her parents weren\'t well connected. That\'s most new agents, and she says paid leads built the sphere.')
bullet('She sends and receives: ', 'An Erie agent with a Florida license is on both ends of the snowbird referral. Listeners get both sides from one person.')
bullet('She built a fix, not a complaint: ', 'Preferral is a bet that agents want a system for referrals. Even skeptics can steal the system.')
bullet('Referral fees are in the news: ', 'A February 2026 consumer report went after portal referral fees. Agents are being asked about them.')
bullet('Twin team: ', 'Not the topic, but it\'s the hook people remember. Use it in the intro and let RF4 carry it.')

h2('4D. Key Data Points')
table(['Stat', 'Source', 'Confidence'], [
    ['PA license 347340, Agresti Real Estate, 2635 W 26th St, Erie', 'AgentPronto, Redfin', 'High'],
    ['35 homes closed (Redfin) / 34 transactions all-time (AgentPronto)', 'Third-party profiles, look dated', 'Medium'],
    ['Erie\'s Choice finalist 2020 and 2022', 'Her Redfin profile', 'Medium (self-reported)'],
    ['Florida license, Southwest Florida', 'Her bio', 'Unverified'],
    ['"Multimillion-dollar producer," 6+ years', 'Her bio', 'Unverified'],
    ['Typical agent-to-agent fee about 25%, negotiated 20 to 40%', 'The Close; listwithclever (2026 guides)', 'High'],
    ['Typical referral closes about 50% of the time', 'ReferralExchange survey, 2017, self-reported', 'Low (old)'],
    ['Preferral: no percentage of referral fees, flat subscription', 'preferralapp.com', 'High (their claim)'],
    ['Preferral founding rate $9.97/month, 3 months free', 'preferralapp.com, partly unreadable', 'Medium'],
    ['Preferral launch "targeting Fall 2026"', 'preferralapp.com FAQ', 'Medium, still a waitlist Dec. 10'],
    ['Consumer Policy Center report: portal referral fees raise costs; Zillow disputes', 'Real Estate News, Feb. 24, 2026', 'High'],
], widths=[3.4, 2.2, 1.2])

h2('4E. Previous Media Appearances')
p('None found. No podcast, press, or news coverage of Brielle or Preferral turned up. Her own words come from her intake form and the Preferral site.')

h2('4F. Their Own Words')
table(['Quote', 'Where and when', 'Confidence', 'How D.J. uses it'], [
    ['"How do you know your referral is going to a good agent and your client is being taken care of?"', 'KIR intake, Dec. 2026', 'Verbatim', 'Q5 follow-up if she goes general.'],
    ['"Paying a little bit for leads helped me build the very sphere everyone told me to work."', 'KIR intake', 'Verbatim', 'Q13. Read it if RF2 came out differently.'],
    ['"Now don\'t go broke doing it, but just a little bit might get you 1 or 2 leads that could possibly turn into more."', 'KIR intake', 'Verbatim', 'Hold in reserve. Ask: what\'s "a little bit"?'],
    ['"How you handle that move and keep the referring agent in the loop is what earns you the next referral."', 'KIR intake', 'Verbatim', 'Read it back to set up Q16.'],
    ['"Your next referral shouldn\'t live in a text thread."', 'preferralapp.com hero', 'Verbatim', 'Use in the Close if she under-explains the product.'],
    ['"Anyone know a great agent in Scottsdale?"', 'preferralapp.com problem section (example group text)', 'Verbatim', 'Q1 opener. It\'s her site\'s example, not something she said.'],
], widths=[2.6, 1.3, 0.9, 2.0])

h2('4G. Audience Relevance')
table(['Segment', 'What they get from this episode'], [
    ['Individual agents', 'A vetting checklist, a tracking cadence, and the exact messages for both sides of a referral.'],
    ['Team leaders', 'A way to see where team referrals stand and which markets feed the team.'],
    ['Broker-owners', 'Whether referral relationships belong to the agent or the brokerage, and the fee-disclosure question.'],
    ['New agents', 'How to get referrals from agents when your own sphere can\'t buy yet.'],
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
rich([('Facebook: ', True), ('You send a client to an agent in another state. Then you wait, and hope it closes. Brielle Brown, a REALTOR in Erie, PA, joins us live to talk about picking the right agent and tracking that client all the way to closing. Drop your questions in the comments!', False)])
rich([('Instagram: ', True), ('Where do your referrals go after you hit send? Live now with Brielle Brown. #RealEstateReferrals #RealtorLife [add her handle and the Preferral handle]', False)])
rich([('TikTok: ', True), ('You referred the client. Do you know if they closed? #RealEstateTok #RealtorTips', False)])
rich([('YouTube: ', True), ('How do you vet an agent before you refer a client, and how do you track that real estate referral to closing? Brielle Brown, a REALTOR with Agresti Real Estate in Erie, PA and founder of Preferral, covers both sides of agent-to-agent referrals live on the Keeping It Real Podcast with D.J. Paris.', False)])
rich([('LinkedIn: ', True), ('The typical agent-to-agent referral fee is about 25% of the commission. That\'s real money riding on a client you can\'t see. Brielle Brown, a REALTOR in Erie, PA and the founder of Preferral, joins the Keeping It Real Podcast to cover how to vet the receiving agent, track the deal to closing, and build relationships with agents in the markets your clients move to.', False)])

h2('5C. Hashtags')
bullet('Universal: ', '#KeepingItReal #RealEstatePodcast #DJParis #RealtorLife #RealEstateAgent')
bullet('Episode: ', '#RealEstateReferrals #AgentReferrals #RelocationRealEstate #ErieRealEstate #ReferralNetwork #Preferral')
bullet('Guest tag: ', 'Not found. Get her Instagram and the Preferral handle before going live.')

# =====================================================================
# 6. CHAPTERS
# =====================================================================
h1('6. YouTube Chapter Markers')
table(['Timestamp', 'Chapter title'], [
    ['0:00', 'Do You Know If Your Referral Client Closed?'],
    ['post-ads', 'Rapid Fire: Best and Worst Real Estate Advice'],
    ['~2:00', '"Anyone Know a Great Agent in Scottsdale?" Why Agent Referrals Break'],
    ['~4:30', 'Real Estate Referral Gone Wrong: What It Cost'],
    ['~6:30', 'Do You Tell Clients About the Referral Fee?'],
    ['~9:00', 'What to Agree On Before You Send a Referral'],
    ['~11:00', 'How to Vet an Agent Beyond Their Bio'],
    ['~13:30', 'Questions to Ask a Receiving Agent'],
    ['~15:30', '"I Just Use a Handshake": The Case for a Referral Checklist'],
    ['~17:30', 'Referring a Client to a Market Where You Know Nobody'],
    ['~20:00', 'Chasing an Unpaid Referral Fee'],
    ['~22:30', 'How to Track a Referral From Intro to Closing'],
    ['~25:00', 'Checking In vs Micromanaging the Receiving Agent'],
    ['~27:00', 'The Check-In Text to Send on Every Open Referral'],
    ['~29:00', 'Should New Agents Pay for Leads?'],
    ['~31:30', 'Which Markets Send You Agent Referrals?'],
    ['~34:00', 'Why Agents Stop Sending You Referrals'],
    ['~36:00', 'The Under-Contract Update That Earns the Next Referral'],
    ['~38:00', 'Preferral: A Referral Tracker Built by a Working Agent'],
    ['~40:30', 'Homework and Where to Find Brielle Brown'],
], widths=[1.1, 5.7])

doc.add_page_break()

# =====================================================================
# 7. STRESS TEST, COUNCIL, EP POLISH
# =====================================================================
h1('7. Stress Test, Council Review and EP Polish')
p('Pass 1 was a full draft (build script and .docx). Pass 2 was run on that finished draft by a separate reviewer working from prompts/06 and prompts/08, not by the drafter. Pass 3 is this document. Every row below is a change that is in the document now.', italic=True)

h2('7A. Stress Test')
table(['#', 'What broke', 'Fix applied'], [
    ['1', 'Quick Reference said "Q13 is the callback." It was Q14.', 'Renumbered. The callback is now Q13, and the card matches.'],
    ['2', 'Reviewer flagged the Q1 Scottsdale line as unsourced.', 'Checked. It\'s verbatim from the Preferral site\'s problem section. Kept Q1 and added the line to 4F with its source, plus a producer note.'],
    ['3', 'Q1 and Q2 would pull the same story.', 'Q2 now asks what it cost and what she told the client, with a permission clause.'],
    ['4', 'Guest intros stated the Florida license and "six years" as fact.', '"She tells us she\'s now licensed in Florida." "Six years" dropped from the intro.'],
    ['5', 'The intro spent the twin open-house story before RF4.', 'Cut the clause. Card tells D.J. to ask for the staircase story if RF4 doesn\'t pull it.'],
    ['6', '4A and 4B stated guesses: "six years at Agresti," a guessed 2019 start, a 2026 Florida license.', 'Rewrote 4A as her claims. Deleted the 2019 row. Florida license moved to an undated note.'],
    ['7', 'Q14 assumed her paid leads were referral-company leads.', 'Q13 (new number) now asks whether they were, before asking what it taught her.'],
    ['8', 'The RF2 callback wasn\'t on the never-cut list.', 'Added Q13 to never-cut.'],
    ['9', '18 questions vs. a ceiling of about 16.', 'Down to 16 plus one product question in the Close. Brokerage flip folded into Q9 as a note. Content question (old Q15) cut.'],
    ['10', 'Block 4 had no failure question.', 'Added Q15: the referral partner who stopped sending clients, with a permission clause.'],
    ['11', 'Old Q13 (the intro message) went back in time and repeated Q4.', 'Replaced with Q12: the check-in text for a referral that\'s out right now. Matches the homework.'],
    ['12', 'The "hundreds" question did two jobs, and its Florida half used an unverified fact.', 'Q14 asks one thing (markets and percent). Florida moved to the follow-up as "you told us."'],
    ['13', '"Almost none can tell me which markets" made a claim D.J. may not be able to back.', 'Replaced with "almost every one gets referrals from other agents."'],
    ['14', 'Q4, Q8, Q9, Q10 were answerable with a story.', 'Each follow-up now asks for the number. Card line: don\'t accept the story.'],
    ['15', 'Q3 could read as an ambush on a referral founder, and did two jobs.', 'Reframed: set the portals aside, do you tell the client and how.'],
    ['16', 'Q8 would replay Q5 and Q6.', 'Q8 now asks for tonight\'s steps, the shortlist size, and when the client hears a name.'],
    ['17', 'Product-demo drift risk sat in Block 3, unguarded.', 'Drift-guard note on Q10 and on the card: "Before Preferral existed, what did you use?"'],
    ['18', 'Cold open ran 3 sentences, stated an unverified pattern, and gave away the answer.', 'Replaced with the council\'s 2-sentence version, fee direction corrected (see 7B).'],
    ['19', 'Bridge 1 stated her conclusion before she said it.', '"So the fix starts before the referral goes out. And that starts with who you pick."'],
    ['20', 'LinkedIn said "very little follow-up" as fact.', 'Rewritten in 5B.'],
    ['21', 'Four chapter titles weren\'t searchable on their own.', 'Rewritten and re-timed to the new order.'],
    ['22', 'Homework was unclear about who to text.', '"Text that agent and ask."'],
    ['23', 'The site\'s "Fall 2026" launch date has passed.', 'Card and product question say: don\'t mention fall, ask "When does it go live?"'],
], widths=[0.3, 3.0, 3.5])

h2('7B. Council Review')
p('Convened: Donald Miller, Byron Lazine, Alex Hormozi, Brendan Kane, MrBeast, Eric Simon, Chris Do. Witnesses: Heath, Berger. Goal: reach among producing agents, without the episode turning into a Preferral ad.', italic=True)
h3('Member notes')
table(['Member', 'What they\'d change'], [
    ['Donald Miller', '"The listener\'s client is the hero, not Brielle and not her app. Lose \'she\'s building the fix\' from the cold open."'],
    ['Byron Lazine', '"A February report is a citation, not a take. Make her pick a side in Q3: does the client get told, yes or no?"'],
    ['Alex Hormozi', '"Q4, Q9 and Q11 get you stories. I want the percent, the days between check-ins, the dollar figure. Cut the content question."'],
    ['Brendan Kane', '"Nobody knows her name yet. The verified 25% is your only stat. Put it in the title and test a version without it."'],
    ['MrBeast', '"Block 3 is five process questions at minute 21. Open it on the fee she had to chase."'],
    ['Eric Simon', '"Everyone has sent \'anyone know a good agent in Scottsdale?\' and forgot about it. That\'s the this-is-us moment."'],
    ['Chris Do', '"Don\'t just ask what happened. Ask what she said to the client when she found out."'],
], widths=[1.4, 5.4])
rich([('Heath: ', True), ('The question-format title opens the gap before answering it. The draft cold open gave the answer away ("she\'s building the fix"). Guest name goes last in every title, since listeners don\'t know her yet.', False)])
rich([('Berger: ', True), ('"Do you know if your client closed?" triggers anxiety, which is high-arousal, and the point survives a one-line retelling. The under-contract text (Q16) is practical value, more likely saved than shared.', False)])
rich([('The disagreement: ', True), ('Kane wanted the 25% to lead the title. Miller said a money-first title makes the fee the hero. Decision: keep the 25%, but frame it around the listener\'s client and ask it as a question.', False)])
rich([('Correction to the council: ', True), ('The council\'s title and cold open said "You paid a 25% referral fee" and "hand over 25% of the commission." The referring agent receives the fee, not pays it. Fixed to "You referred a client for 25%" and "for about a 25% fee."', False)])

h3('Title (run #1, keep the others to A/B)')
table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'You Referred a Client for 25%. Do You Know If They Closed? (Brielle Brown)', 'Stat', 'An uncomfortable question about the listener\'s own client, answer held back'],
    ['2', 'You Sent the Referral. Then What? Brielle Brown\'s System for Tracking It to Closing', 'Insight', 'Names the step after the handoff that nobody does'],
    ['3', 'Before You Refer a Client Out of State, Check What a Bio Can\'t Fake (Brielle Brown)', 'How-to', 'Hidden-information gap: what can\'t a bio fake?'],
], widths=[0.3, 3.3, 0.9, 2.3])
p('Recommended: #1. Only option with a verified stat, the client is at the center, and it survives retelling. #2 is the live stream title. (Title #1 was rewritten again in the round 2 stress test, 7D.)', italic=True)

rich([('Cold open (sharpened, now in 2B): ', True), ('"When you refer a client to another market, you hand over the most trusted relationship you have for about a 25% fee, and then most of us just wait and hope. Brielle Brown, an agent in Erie, Pennsylvania, stopped waiting, and what she does before and after the handoff is the part nobody taught you. We\'re going to talk about that today. Stay tuned."', False, True)])

h3('The Clip Engine')
table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q2', 'What did losing that one cost you? And what did you tell the client?', 'Anxiety: that could be my client right now', 'The cost and the client conversation are unknown until she says them'],
    ['Q7', 'What do you say to the 20-year agent who says a handshake works fine?', 'Amusement and mild anger; agents tag the veteran they know', 'Does she back down or push back?'],
    ['Q12', 'A month with no update. What do you text that agent tomorrow?', 'Excitement plus practical value', 'The actual words only come in the clip'],
], widths=[0.5, 2.8, 1.8, 1.7])

h3('Live-description scrub')
table(['Platform', 'Verdict + fix'], [
    ['Facebook', 'Fixed. Dropped the three-item list.'],
    ['Instagram', 'Kept. Add her handle and the Preferral handle before going live.'],
    ['TikTok', 'Kept as is.'],
    ['YouTube', 'Fixed. Opens on the search phrase.'],
    ['LinkedIn', 'Fixed. Removed the unverified "very little follow-up."'],
], widths=[1.2, 5.6])

rich([('Arc fix: ', True), ('Block 3 was the sag: five process questions mid-episode on the product\'s home turf. It now opens on the fee she had to chase (Q9), then cadence with a drift guard, then the line, then the check-in text. The brokerage flip is a note on Q9.', False)])
h3('Why it should work')
bullet('Curiosity (Heath): ', 'every piece of packaging asks the listener a question about their own referral and holds the answer.')
bullet('Share driver (Berger): ', 'anxiety about a live referral plus a copyable check-in text.')
bullet('Retention (MrBeast): ', 'Block 3 opens on money, and the RF2 promise pays off as Block 4 starts.')
rich([('The dissent: ', True), ('Byron still says a 10-month-old report isn\'t owning the news cycle. Next episode: write the current-moment question within 48 hours of recording from that week\'s headline, then compare that chapter\'s retention against this Q3.', False)])

h2('7C. EP Polish (pass 3)')
for line in [
    'Changed the recommended title to "You Referred a Client for 25%. Do You Know If They Closed?" and made the old #1 the live stream title. New live backup.',
    'Replaced the cold open with the council version, after correcting which way the fee goes.',
    'Cut from 18 questions to 16, plus one product question moved into the Close.',
    'Rewrote Q2 (cost and what she told the client), Q3 (set the portals aside), Q8 (shortlist size and timing), Q13 (were they referral-company leads), Q14 (one ask, safe "hundreds" line).',
    'Reordered Block 3 to open on the fee chase, renamed it "When the Money Doesn\'t Show Up," and replaced the intro-message question with the check-in text.',
    'Added Q15 (the referral partner who stopped sending) as Block 4\'s failure question.',
    'Added a number to the follow-ups on Q4, Q8, Q9 and Q10, and a "numbers, not stories" line to the card.',
    'Took the Florida license, "six years," and the twin story out of the intro as stated fact. Rewrote 4A and 4B the same way.',
    'Added the Scottsdale group-text line to 4F with its source.',
    'Rewrote Bridge 1 and Bridge 2, the homework, the Facebook, YouTube and LinkedIn descriptions, and four chapter titles. Re-timed every chapter.',
    'Updated the cut list and never-cut list to the new numbers, with Q13 protected because D.J. promises it in Rapid Fire.',
]:
    bullet('', line)




h2('7D. Round 2 Stress Test (final document, Dec. 10)')
p('Run on the finished pass 3 document, attacking it as D.J. would say it on air. Every fix is in the document now.', italic=True)
table(['#', 'What broke', 'Fix applied'], [
    ['1', 'Q2, Q9 and Q15 each assume a story she may not have: a lost referral, a fee chase, a partner who left. With about 35 career sides in public data, her referral count may be small.', 'Pre-show box on the card asks her referral volume and whether those stories exist. Each question got a fallback line.'],
    ['2', 'Title #1 had a logic hole: "You referred a client for 25%. Do you know if they closed?" Any agent would answer "I\'d know, I\'d get a check."', 'Now "You\'re Owed 25% on That Referral. Do You Know Where It Stands?" The fee is still open, so the gap is real.'],
    ['3', 'The cold open said "most of us just wait and hope." D.J. doesn\'t send referrals, and "for a 25% fee" made the handoff sound like a sale.', '"You hand over the most trusted relationship you have, and then you wait and hope."'],
    ['4', 'Q4\'s follow-up (update cadence) spent Q10. Q9\'s follow-up (signed agreement) repeated Q4.', 'Q4 owns percent and signed-before-intro. Q9 owns dollars and months. Q10 owns cadence.'],
    ['5', 'Q12 asked about a referral she has out "right now." She may have none, which would end the question.', 'Made it a scenario: a month with no update, what do you text tomorrow. Higher anxiety, so a better clip.'],
    ['6', 'Q13 asked "were those referral-company leads?" Her intake already says they were, which wasted a clause.', 'Uses her own words. Added the real tension as the follow-up: she paid the 25 to 35% that Preferral\'s site pitches against. Was it worth it?'],
    ['7', 'Q13 can slide into a paid-leads debate, and Real Geeks is a sponsor.', 'Drift guard (3) on the card: stay on what she learned, not which lead companies are good.'],
    ['8', 'The guest intro hedged her own bio ("she tells us"). Read aloud, that undercuts her in the first 20 seconds. Her submitted bio is fine to read as written.', 'Says "she recently added a Florida license too." The hedging stays in titles, the cold open and live copy.'],
    ['9', 'The Q16 producer note quoted her wrong (broken grammar, not verbatim).', 'Replaced with the exact intake sentence.'],
    ['10', 'Bridge 3 stated her conclusion as D.J.\'s fact.', 'Attributed to her: "You told us the agent who keeps the referrer in the loop..."'],
    ['11', 'She came to talk about Preferral and only gets it at minute 38. Founders who don\'t know when their plug is coming pitch in every answer.', 'Pre-show item 3: tell her the segment is coming.'],
    ['12', 'The Quick Reference Card ran well past one page.', 'Merged four bio lines into one, shortened the overasked, story bank and drift lines. Pre-show box added.'],
], widths=[0.3, 3.3, 3.2])

doc.save("/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Brielle_Brown_Interview_Prep.docx")
print('saved', len(LIVE_TITLE), len(LIVE_BACKUP))
