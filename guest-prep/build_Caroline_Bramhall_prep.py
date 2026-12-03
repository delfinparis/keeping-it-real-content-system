#!/usr/bin/env python
# Builds the KIRP interview prep .docx for Caroline Bramhall, co-founder, The Bramhall Team at Churchill Properties (Lynnfield, MA)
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



LIVE_TITLE = "Her Dad Said Skip Instagram. Her Listing Videos Proved Him Wrong | Caroline Bramhall"
LIVE_BACKUP = "How to Make a Listing Video Sellers Want (Caroline Bramhall)"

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
r = sub.add_run('Interview Prep: Caroline Bramhall')
r.bold = True
r.font.size = Pt(20)
sub2 = doc.add_paragraph()
sub2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub2.add_run('Co-Founder, The Bramhall Team at Churchill Properties  |  Lynnfield, MA / North Shore  |  Target runtime 43 minutes')
r.italic = True
r.font.size = Pt(10)

# =====================================================================
# 1. QUICK REFERENCE CARD
# =====================================================================
h1('1. Quick Reference Card')
p('One page. Glance at this during the interview.', italic=True, space=8)

h3('Who she is')
bullet('Name: ', 'Caroline Bramhall. Co-founder of The Bramhall Team with her husband, Jared. Boston Agent Magazine lists her title as "Luxury Real Estate Advisor."')
bullet('Brokerage: ', 'Churchill Properties (Danvers office). Her parents founded it (Boston Agent Magazine). LeadingRE and Luxury Portfolio affiliate.')
bullet('Market: ', 'Boston, the North Shore and MetroWest. Lives in Lynnfield. Lived in the North End, Seaport, Medford and Somerville first. Lots of city-to-suburb movers.')
bullet('Timeline: ', 'Licensed 2014. Executive software sales career. Went full time in 2023. Team formed March 2026 with founding agent Olivia Conlon.')
bullet('Volume (verified): ', 'RealTrends: $23.05M on 24 sides in 2025, average price about $960K. Boston Agent Magazine: "more than $26 million" in the past year.')
bullet('Awards: ', 'Boston Agent Who\'s Who 2026. RealTrends Verified. Churchill International President Elite Award. Best of Zillow.')
bullet('Family: ', 'Second-generation. Mom is a North Shore top producer for 30+ years, $2M to $5M listings (her intake). Mom\'s and dad\'s names not found. Ask pre-show.')
bullet('Find her: ', 'Instagram @carolinebramhall_realtor. Jared: @jaredbramhall_realtor. bramhallteam.com.')
bullet('KIR connection: ', 'No prior appearance. No sponsor tie.')
bullet('Guest type: ', 'A (producing agent and team co-leader). Push for the system and the numbers.')

h3('Guest supplied, do not state as verified')
bullet('', '"$60 million through Instagram alone in just two years." Public numbers show $23M to $26M a year, so ask how she counts it (Q10). Not in the titles or cold open until she says it on air.')
bullet('', '"20x more views than the average Zillow listing," "20,000 to 80,000 views in 24 hours," "about 1,700 views" on a typical Zillow listing, "5 to 10 showings" booked through Instagram. Let her say every one of these.')
bullet('', '"Never paid for a lead, sent a mailer." Her claim. Fine to say "you\'ve told us you\'ve never paid for a lead."')

h3('Episode')
bullet('The Core Topic: ', 'The listing video as the marketing engine: how a phone, a local business and Instagram out-pull Zillow for sellers, and turn into the agent\'s own business.')
bullet('Overasked questions to avoid: ', 'No past podcasts found, so nothing is overasked for her. But KIR has done 10+ AI episodes. Skip "how are you using ChatGPT." Ask only about the work AI does.')
bullet('The "I\'ve interviewed hundreds" moment: ', 'Q12 only. "I\'ve interviewed hundreds of agents, and the ones who skip Instagram all say the same thing: my clients aren\'t on it."')
bullet('Live stream title: ', LIVE_TITLE + ' (' + str(len(LIVE_TITLE)) + ' characters)')
bullet('Watch out for: ', 'RF2. Her worst advice (Dad said don\'t build on Instagram) IS the episode. Say "Love it, and we\'re coming back to that." Q1 is the callback. RF1 will spend "You can if you want to" and Mom\'s $300K condo story. Let both go. RF3 may be an AI tool. If it is, "Love it, we\'re coming back to that too." Block 4 picks it up.')
bullet('Drift guard: ', 'Social media talk slides into "be authentic, post consistently." If it does: "Give me the exact listing. What did you shoot first?"')
bullet('Story bank (from her intake): ', 'The cat in the ceiling in Tewksbury (scripted Story Break before Block 4). Turning on the lights for a dollar a house. The intro teases it. If she bites, let her tell it, including the line about negotiating a better comp structure. 30 seconds, then Q1.')
rich([('ASK THE SHORT VERSION.  COUNT TO THREE BEFORE YOU RESPOND.', True)], space=4)

doc.add_page_break()

# =====================================================================
# 2. EPISODE FRAMEWORK
# =====================================================================
h1('2. Episode Framework')
h2('2A. Title Options')
table(['#', 'Title', 'Why it works'], [
    ['1', 'Her Dad Said Skip Instagram. Her Listing Videos Proved Him Wrong. (Caroline Bramhall)', 'Family conflict plus the core topic. Specific claim plus guest name. Opens the gap: what\'s in the videos?'],
    ['2', 'Your Broker Says Skip Instagram. Caroline Bramhall Never Paid for a Lead.', 'The listener gets the bad advice. Lead-gen framing. The A/B against #1.'],
    ['3', 'How to Make a Listing Video Sellers Actually Want (Caroline Bramhall)', 'Pure how-to search. Weakest hook, best long-tail.'],
], widths=[0.3, 3.9, 2.6])
p('If she confirms the $60 million on air and explains how she counts it, you can test it in #2 at publish. Not before.', italic=True)

h2('2B. Cold Open Hook')
p('"Caroline Bramhall works at the brokerage her parents founded, and her dad told her not to build her business on Instagram. She did it anyway, with listing videos that spend half their time on the local businesses down the street, and she says she has never paid for a lead. So what did she see that her dad didn\'t? We\'re going to talk about that today. Stay tuned."', italic=True)

h2('2B-2. Guest Intro (read after the cold open)')
rich([('Short (about 20 seconds): ', True), ('"Caroline Bramhall co-founded The Bramhall Team with her husband, Jared, at Churchill Properties, serving Boston, the North Shore and MetroWest. She\'s a second-generation Realtor who left an executive software sales career to sell real estate full time, and she\'ll tell you her first real estate job paid a dollar a house."', False, True)])
rich([('Longer (show notes): ', True), ('Caroline Bramhall co-founded and runs The Bramhall Team with her husband, Jared, at Churchill Properties in Massachusetts, serving Boston, the North Shore and MetroWest. A second-generation Realtor and North Shore native, she left a corporate software sales career to go full time in real estate and built her business on Instagram, using listing videos that feature local businesses to give sellers more exposure. She was named to Boston Agent Magazine\'s 2026 Who\'s Who in Boston Real Estate.', False)])

h2('2C. Episode Arc')
rich([('Core Topic: ', True), ('The listing video as the marketing engine: how a phone, a local business and Instagram out-pull Zillow for sellers, and turn into the agent\'s own business.', False)])
rich([('Why this topic: ', True), ('It\'s the thing she does that most agents don\'t, it\'s copyable by the biggest audience segment with a phone, and her worst-advice answer sets it up. Growing up in real estate is the frame, not a block. AI is her third topic, but KIR has covered it heavily, so it gets one short block tied to real tasks.', False)])
table(['Block', 'Angle', 'Ends on'], [
    ['1', 'The bet against Dad', 'How to test Instagram without betting your business'],
    ['2', 'Anatomy of a listing video', 'The phone-only shot list for the next listing'],
    ['3', 'From views to offers', 'The exact words in a listing presentation'],
    ['4', 'AI as the assistant, not the writer', 'One task to hand AI this week'],
], widths=[0.6, 2.8, 3.4])

doc.add_page_break()

# =====================================================================
# 3. INTERVIEW QUESTIONS
# =====================================================================
h1('3. Interview Questions')
p('Questions are numbered 1 to 16 across all blocks, plus one scripted Story Break, so you can call one out by number.', italic=True)

h2('Rapid Fire (0:00-2:00, read as written, no follow-ups)')
for i, rq in enumerate([
    "Best real estate advice you've ever received?",
    "Worst real estate advice you've ever received?",
    "One tool or app you can't run your business without?",
    "What would surprise people most about your day-to-day?",
], 1):
    rich([('RF' + str(i) + '. ', True), (rq, False)], space=2)
p('Say "Love it" or "Great answer" and move on. After RF2 (Dad and Instagram): "Love it, and we\'re coming back to that."', italic=True)

# ---------------- BLOCK 1
h2('Block 1: The Bet Against Dad (2:00-11:00)')
p('Audience note: agents who\'ve been told social media isn\'t real lead gen by someone they respect. Which is most of them.', italic=True)
p('Arc: the callback, the leap, the brokerage, the safe test.', italic=True)

q(1, "A minute ago you said the worst advice you ever got came from your dad: don't make Instagram your main lead source. And your parents founded the brokerage you work at. Why did you ignore him?",
  'What did he say, exactly? And what did you see that he didn\'t?',
  'Her read on why the old guard dismisses Instagram, and what she saw that made her bet on it. The clip that names the episode.',
  'All segments',
  short="Your dad said don't build on Instagram. Why'd you ignore him?",
  note='The callback from RF2. Go straight here while the line is still in the air.')

q(2, "You left an executive software sales job with great benefits, and you've said it was half your household income. That's a big leap to make on a strategy your own dad didn't believe in. What was the moment you decided to do it?",
  'Was there a month you thought your dad might be right?',
  'The real risk, the doubt, and what the first months looked like. The vulnerable beat. If she answers fast, count to three.',
  'Individual agents, new agents',
  short="You walked away from half your household income. What was the moment?",
  permission="Tell me if this is too personal, but")

q(3, "So what does your dad say now? And has anything changed at Churchill because of what you did?",
  'Has anyone else at Churchill copied your approach?',
  'The payoff of the family story, and the broker-owner flip: what happens when a brokerage watches one team out-market the old playbook.',
  'Broker-owners, team leaders',
  short="What does your dad say now?")

q(4, "There's an agent listening whose broker or mentor says Instagram is a waste of time. They can't quit their mailers tomorrow. How do they test it without betting the business?",
  'How many posts, over how long, before they know?',
  'A low-risk test: how many videos, what to measure, how long to give it. The do-it-tomorrow for Block 1.',
  'Individual agents, new agents',
  short="How does an agent test Instagram without betting the business?")

bridge("So the bet paid off and you can test it small. Now I want to take your listing videos apart, starting with the ones that blow up.")

# ---------------- BLOCK 2
h2('Block 2: Anatomy of a Listing Video (11:00-21:00)')
p('Audience note: listing agents who post a slideshow of the MLS photos and wonder why nobody watches.', italic=True)
p('Arc: the 80K video, the process, the local business, the shot list.', italic=True)

q(5, "You've told us your listing videos usually get 20,000 to 80,000 views in the first day. What's the difference between the one that gets 80,000 and the one that gets 20,000?",
  'Show me the first three seconds of the 80K one. What happens?',
  'The hook, the house type, the price point, the caption. Don\'t accept "the algorithm." Then: "And one that flopped?"',
  'Individual agents',
  short="What separates the 80,000-view video from the 20,000 one?")

q(6, "Walk me through one listing video, from the moment you get the listing to the moment it posts. Who films it, how long is it, what does it cost, and when does it go up?",
  'Phone or videographer? How many hours from shoot to post?',
  'The real system: who does the work, the cost per video, the length, posting timing relative to MLS. Push for hours and dollars.',
  'Individual agents, team leaders',
  short="Walk me through one listing video, from listing to post.")

q(7, "You feature local businesses in your listing videos. A seller is paying you to sell their house. Why spend airtime on the coffee shop down the street?",
  'Do the businesses share it? Has a business ever sent you a client?',
  'How the local feature sells the lifestyle, gets reshared by the business, and builds her own community brand. The mechanism behind the reach.',
  'Individual agents',
  short="Why put the coffee shop in a listing video?")

q(8, "An agent has a listing going live next week and only a phone. Give me the shot list, in order.",
  'How long should it run?',
  'A copyable shot list: the opening shot, the local spot, the rooms, the ending. The screenshot moment.',
  'Individual agents, new agents',
  short="Next listing, phone only. What's the shot list?")

bridge("So that's how the video gets made. The question every seller and every skeptic asks next is whether views ever turn into an offer.")

# ---------------- BLOCK 3
h2('Block 3: From Views to Offers (21:00-31:00)')
p('Audience note: listing agents who need to win the listing appointment against someone promising Zillow.', italic=True)
p('Arc: the DM, the number, the skeptic, the exact words.', italic=True)

q(9, "You've said you book five to ten showings straight from Instagram, and sometimes one of them writes the winning offer. Walk me through how a DM becomes a showing.",
  'Who answers the DMs? How fast?',
  'The handoff from comment to DM to showing: who replies, what they say, how they qualify, and where it sits with MLS showing rules.',
  'Individual agents, team leaders',
  short="How does a DM become a showing?")

q(10, "You've told us Instagram has generated over $60 million in sales in about two years. Help me say that right. How do you count it?",
  'Is that team volume? Both sides? Do referrals that saw your Instagram count?',
  'How she attributes business to Instagram. Public numbers show $23M to $26M a year, so this is about method, not a gotcha. Don\'t accept "a lot of it." Ask for one deal that started in a DM.',
  'All segments',
  short="Help me say the $60 million right. How do you count it?",
  permission="So I get this right on air,")

q(11, "The industry has spent the last couple of years fighting about who controls listing exposure: Zillow, Compass, private listings, Clear Cooperation. You built your own channel that out-pulls Zillow. Does that fight matter to you?",
  'Does a listing ever hit Instagram before the MLS?',
  'The current-moment take from someone who owns her audience. If she posts before MLS, let her explain her process. Don\'t argue policy.',
  'Individual agents, broker-owners',
  short="Zillow vs. Compass vs. private listings. Does that fight matter to you?",
  note='D.J. is on record on Zillow v. MRED. Keep your own position out of it. This question is about her channel, not the lawsuit.')

q(12, "I've interviewed hundreds of agents, and the ones who skip Instagram all say the same thing: my clients aren't on it. They're 65, they're on Zillow. Answer that agent.",
  'What about a $3 million seller? Your mom\'s clients?',
  'The objection said out loud. Who\'s actually watching (buyers, neighbors, the seller\'s friends) and whether it works at her mom\'s price point.',
  'Individual agents, broker-owners',
  short="\"My clients aren't on Instagram.\" Answer that agent.")

q(13, "You're sitting at a seller's kitchen table against an agent who's promising Zillow. What are your exact words about the video?",
  'Do you show them a past video, or the view counts?',
  'A script agents can steal. The do-it-tomorrow for Block 3.',
  'Individual agents, new agents',
  short="Kitchen table, competing agent. Your exact words about the video?")

bridge("So the video wins the listing and the DMs book the showings. Before we get to how you run all this, I have to ask about the house that came with a bonus.")

# ---------------- STORY BREAK
h2('Story Break (31:00-32:00)')
p('Sixty seconds. A laugh and a re-hook where attention usually dips. Don\'t follow up. Laugh, then read the bridge. Same slot as last episode, so it doubles as the retention test from the Allison Zimmerman council.', italic=True)
rich([('SAY THIS: ', True), ('"Tell me about the cat in the ceiling."', True)], space=4)
quoted('What happened:', 'Tewksbury. Smooth closing, then the seller thought she\'d left her cat. It was in the ceiling, peeing on the new owner\'s house. Firefighters, animal control, and the buyer was a pest control pro who couldn\'t get it out. Days later it came out on its own. Let her tell it.')
bridge("So not everything goes in the video. Last thing, because you told us you don't use AI the way most agents do.")

# ---------------- BLOCK 4
h2('Block 4: AI as the Assistant, Not the Writer (32:00-40:00)')
p('Audience note: agents who\'ve tried ChatGPT for listing descriptions and stopped there.', italic=True)
p('Arc: the real task, the line, the first hand-off.', italic=True)

q(14, "You said you don't use AI to write listing descriptions, you use it as an assistant. Walk me through one thing it did for you this week.",
  'Which tool, and what did you type?',
  'One specific task, the tool, and the time saved. If she starts listing tools, ask for one task.',
  'Individual agents, team leaders',
  short="One thing AI did for you this week. Walk me through it.",
  note='If RF3 was an AI tool, open with: "You said [tool] in rapid fire. Walk me through one thing it did this week."')

q(15, "What did you hand to AI and then take back, because it got it wrong?",
  'What\'s the one thing you\'ll never let it touch?',
  'The line between assistant and agent. Credibility for the whole idea.',
  'All segments',
  short="What did you hand to AI and then take back?")

q(16, "An agent wants to hand AI one task this week. Not a description. What should it be, and what do they type?",
  'Give me the first sentence of the prompt.',
  'A copyable first hand-off with the actual prompt. The do-it-tomorrow for Block 4.',
  'Individual agents, new agents',
  short="One task to hand AI this week. What do they type?")

# ---------------- CLOSE
h2('The Close (40:00-43:00)')
rich([('Homework (read verbatim): ', True)], space=2)
p('"Here\'s what I want you to do before the next episode. Find the view count on your most recent listing, wherever you can see it: Zillow, Realtor.com, your MLS stats. Then pick one local business near your next listing, or near your own house, and shoot a 30-second phone video there. Post it and tag the business. In 24 hours, compare your views to that number. Not next month. This week."', italic=True)
rich([('Guest close: ', True), ('"Caroline, where can people follow you and see these videos?" (Instagram @carolinebramhall_realtor, bramhallteam.com.) Ask pre-show if she\'ll let us link one of her best listing videos in the show notes.', False)])

h3('If you\'re running long, cut these first')
bullet('Q11 ', '(the listing-exposure fight). Great for Byron-style newsjacking, but the block works without it.')
bullet('Q15 ', '(what she took back from AI). Fold it into Q14 as the follow-up.')
bullet('Q3 ', '(what Dad says now). Fold it into Q1: "And what does he say now?"')
bullet('Q7 ', '(the coffee shop). Fold it into Q6 as the follow-up.')
p('The Story Break goes only after all four. It\'s 60 seconds and the likeliest clip.', italic=True)

h3('Never cut')
bullet('Q1 ', '(why she ignored her dad). The callback that names the episode.')
bullet('Q2 ', '(half her household income). The only question that costs her something.')
bullet('Q8 ', '(the phone-only shot list). The thing people screenshot.')
bullet('Q10 ', '(how she counts the $60M). Turns a claim into a method, and tells you if the title number is usable.')
bullet('Q12 ', '("my clients aren\'t on Instagram"). The objection said out loud.')

doc.add_page_break()

# =====================================================================
# 4. RESEARCH BRIEF
# =====================================================================
h1('4. Research Brief')
p('Read the morning of, not during the interview.', italic=True)

h2('4A. Background')
p("Caroline grew up on showings. Her mom has been a North Shore top producer for 30+ years, and her parents founded Churchill Properties. She got licensed in 2014 but built a career in executive software sales first, then went full time in real estate in 2023. She built the business on Instagram listing videos, against her dad's advice, and in March 2026 she and her husband, Jared, launched The Bramhall Team at Churchill. She lives in Lynnfield after years in Boston and its inner suburbs, which is a lot of her client base: city people moving north.")

h2('4B. Career Timeline')
table(['Year', 'Role / Company', 'Notable'], [
    ['2014', 'Licensed (Jared in 2015)', 'Boston Agent Magazine, March 2026'],
    ['Not dated', 'Executive software sales', 'Employer not found. Ask pre-show if she\'ll name it.'],
    ['2023', 'Full time in real estate', 'Boston Agent Who\'s Who 2026'],
    ['2025', '$23.05M, 24 sides', 'RealTrends'],
    ['Mar 2026', 'The Bramhall Team launches at Churchill Properties', 'With founding agent Olivia Conlon'],
    ['2026', 'Boston Agent Who\'s Who; Fast Expert top Lynnfield agent', 'Who\'s Who profile'],
], widths=[1.0, 2.8, 3.0])

h2('4C. What Makes Her Interesting for This Audience')
bullet('Instagram is the whole engine: ', 'no paid leads, no mailers by her account. Proof a phone can replace a lead budget.')
bullet('Listing videos as seller marketing: ', 'she sells the exposure to sellers, not just herself to buyers. That\'s a listing-appointment weapon.')
bullet('She went against the family business: ', 'her parents founded her brokerage and her dad told her no. Every agent with a skeptical broker will relate.')
bullet('She left real money: ', 'half the household income. The new-agent segment needs to hear what that took.')
bullet('Fast growth: ', 'full time since 2023 and already $23M to $26M a year by public numbers.')

h2('4D. Key Data Points')
table(['Stat', 'Source', 'Confidence'], [
    ['$23.05M volume, 24 sides, about $960K average (2025)', 'RealTrends', 'High'],
    ['"More than $26 million" in the past year', 'Boston Agent Who\'s Who 2026', 'Medium (reported)'],
    ['$60M through Instagram in two years', 'Her intake', 'Unverified'],
    ['20,000 to 80,000 views in 24 hours; 20x a Zillow listing; Zillow about 1,700', 'Her intake', 'Unverified'],
    ['5 to 10 showings booked through Instagram', 'Her intake', 'Unverified'],
    ['Licensed 2014; full time 2023', 'Boston Agent Magazine (two articles)', 'High'],
    ['"14 years in the industry"', 'Who\'s Who. Conflicts with 2014 licensing (12) and Agent Pronto (11).', 'Low. Say "licensed since 2014."'],
    ['Top 3% of Massachusetts agents and teams', 'Team profile, self-reported', 'Unverified'],
], widths=[3.0, 2.5, 1.3])

h2('4E. Previous Media Appearances')
bullet('Boston Agent Magazine, March 17, 2026: ', '"Making Moves" item on The Bramhall Team launch.')
bullet('Boston Agent Magazine, 2026 Who\'s Who: ', 'Profile. Software sales background, Instagram and referrals, full time 2023.')
bullet('Podcasts: ', 'None found. Probably her first long-form interview. Fresh ground, but go past the Who\'s Who summary.')

h2('4F. Their Own Words')
table(['Quote', 'Where and when', 'Confidence', 'How D.J. uses it'], [
    ['"You can if you want to." (her dad\'s best advice)', 'Her intake', 'Verbatim', 'RF1 will spend it. Reserve for Q2: "Your dad said you can if you want to. Then he said not on Instagram."'],
    ['"I\'ve never paid for a lead, sent out a mailer, or invested in traditional lead generation."', 'Her intake', 'Verbatim', 'Read back to set up Q10.'],
    ['"You can take advice from someone you incredibly admire and respect, but that doesn\'t mean their advice is always right for you."', 'Her intake', 'Verbatim', 'Reserve for Q4: "So how does that agent tell the difference?"'],
    ['"Jared says it\'s because I take real estate too seriously."', 'Her intake', 'Verbatim', 'Reserve. A laugh if the room gets stiff, or the Story Break setup.'],
    ['"Much of her business is generated through Instagram and referrals."', 'Boston Agent Who\'s Who 2026', 'Reported', 'Paraphrase only. Useful if Q10 needs a second angle: "How much is Instagram and how much is referrals?"'],
], widths=[2.4, 1.4, 0.9, 2.1])

h2('4G. Audience Relevance')
table(['Segment', 'What they get'], [
    ['Individual agents', 'A phone-only listing video shot list and the exact words to win a listing with it.'],
    ['Team leaders', 'How a two-person team runs video and DMs without a marketing hire.'],
    ['Broker-owners', 'What happens when one team out-markets the brokerage\'s own playbook, from the founders\' daughter.'],
    ['New agents', 'A way to build a business with no lead budget, and a low-risk way to test it.'],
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
rich([('Facebook: ', True), ("Caroline Bramhall's dad told her not to build her business on Instagram. She did it anyway, and she says she's never paid for a lead. We're going live to find out how. Drop your questions in the comments!", False)])
rich([('Instagram: ', True), ("Did anyone ever tell you Instagram isn't real lead gen? Caroline Bramhall's dad did. Tell us who told you. #RealEstateMarketing #ListingVideo #KeepingItReal", False)])
rich([('TikTok: ', True), ("Her dad said skip Instagram. She built her business on it. #realtortips #realestate #listingvideo", False)])
rich([('YouTube: ', True), ("How do you make a real estate listing video that gets more views than Zillow? Caroline Bramhall of The Bramhall Team in Massachusetts joins D.J. Paris on the Keeping It Real Podcast to break down her listing videos, how Instagram DMs turn into showings, and how she uses AI as an assistant.", False)])
rich([('LinkedIn: ', True), ("Caroline Bramhall left an executive software sales career and built a real estate business on Instagram listing videos instead of paid leads. We talk about listing video as seller marketing, turning views into showings, and using AI for real work.", False)])

h2('5C. Hashtags')
bullet('Universal: ', '#KeepingItReal #RealEstatePodcast #DJParis #RealtorLife #RealEstateAgent')
bullet('Episode: ', '#ListingVideo #RealEstateMarketing #InstagramForRealtors #NorthShoreMA #BostonRealEstate #RealtorTips #AIforRealtors')
bullet('Guest tag: ', '@carolinebramhall_realtor @jaredbramhall_realtor')

# =====================================================================
# 6. CHAPTERS
# =====================================================================
h1('6. YouTube Chapter Markers')
table(['Timestamp', 'Chapter'], [
    ['0:00', 'Her Dad Said Skip Instagram. She Never Paid for a Lead.'],
    ['[post-ads]', 'Rapid Fire: Best and Worst Advice'],
    ['', 'Why She Ignored Her Dad\'s Advice on Instagram'],
    ['', 'Leaving a Software Sales Career for Real Estate'],
    ['', 'What Her Dad Says Now'],
    ['', 'How to Test Instagram Without Betting Your Business'],
    ['', 'What Makes a Listing Video Get 80,000 Views'],
    ['', 'How a Real Estate Listing Video Gets Made'],
    ['', 'Why Feature Local Businesses in Listing Videos'],
    ['', 'Phone-Only Listing Video Shot List'],
    ['', 'Turning Instagram DMs Into Showings'],
    ['', 'How to Track Business From Instagram'],
    ['', 'Zillow, Compass and Who Controls Listing Exposure'],
    ['', '"My Clients Aren\'t on Instagram"'],
    ['', 'How to Pitch Listing Video to a Seller'],
    ['', 'The Cat in the Ceiling'],
    ['', 'Using AI as an Assistant, Not a Writer'],
    ['', 'What Not to Hand to AI'],
    ['', 'The First Task to Hand AI'],
    ['', 'Homework + Where to Find Caroline Bramhall'],
], widths=[1.2, 5.6])

doc.add_page_break()

# =====================================================================
# 7. STRESS TEST, COUNCIL, POLISH
# =====================================================================
h1('7. Stress Test, Council Review and EP Polish')
h2('7A. Stress Test')
table(['#', 'What broke', 'Fix applied'], [
    ['1', 'Draft title #1 and the cold open led with "$60M in 2 years." Her intake only. RealTrends shows $23.05M for 2025 and Who\'s Who says $26M+.', 'Pulled from titles, cold open, live title and descriptions. Q10 asks how she counts it, with a permission clause. Note under 2A to swap it in only if she confirms on air.'],
    ['2', 'Draft title #2 used "20x more views than Zillow." Also intake only.', 'Removed. Q5 has her say the view numbers herself ("you\'ve told us").'],
    ['3', 'RF2 spends her worst advice (Dad and Instagram), which is the core topic. Draft Block 1 started on the lights-for-a-dollar story instead.', 'Callback on the card. Q1 is now the callback. Lights story moved to the guest intro.'],
    ['4', 'RF1 spends "You can if you want to" and the Mom story. RF3 may spend AI.', 'Card tells D.J. to let RF1 go and use the callback line on RF3. Q14 has a note to open from her RF3 tool.'],
    ['5', '"14 years in the industry" (Who\'s Who) vs licensed 2014 vs 11 years (Agent Pronto).', 'Card and intro say "licensed 2014, full time 2023." No year count on air.'],
    ['6', 'Draft Q4 ("advice for an agent afraid to leave their day job") drifted into career advice.', 'Replaced with the low-risk Instagram test, which stays on the core topic.'],
    ['7', 'Draft Q7 ("a video that flopped") was dodgeable with "every video teaches you something."', 'Rewritten as the 80K vs 20K comparison, which forces specifics. The flop is the follow-up. Now Q5.'],
    ['8', 'Drift risk: generic "be authentic, post consistently" social media talk.', 'Drift guard line on the card.'],
    ['9', 'No current-moment question in the draft.', 'Added Q11 on the listing-exposure fight, with a note to keep D.J.\'s own Zillow v. MRED position out of it.'],
    ['10', 'Gotcha risk on Q10 ($60M) and Q11 (posting before MLS).', 'Q10 framed as "help me say it right." Q11 asks if the fight matters to her, with pre-MLS only as the follow-up.'],
    ['11', 'Runtime: draft was 15 questions plus an optional story, with no cut list.', 'Now 16 questions plus a fixed 60-second Story Break. Four fold-in cuts listed.'],
], widths=[0.3, 3.2, 3.3])

h2('7B. Council Review')
p('Two rounds. Round 1 ran on the pass 1 outline. Round 2 ran on the finished document, after D.J. asked whether the council had seen the full draft (it hadn\'t). The title, cold open, clip engine and scrub below are the round 2 results.', italic=True)

h3('Round 1, on the pass 1 outline')
p('Convened: MrBeast, Hormozi, Kane, Miller, Eric Simon, Byron Lazine, Chris Do, GaryVee. Witnesses: Heath, Berger. Goal: clips and reach.', italic=True)
table(['Member', 'What they\'d change'], [
    ['MrBeast', '"You opened Block 1 on turning on lights for a dollar. Origin story at minute two. Her dad just said no to Instagram in rapid fire. Go there."'],
    ['Alex Hormozi', '"Four questions about her life before a single system. Cut the day-job question, it\'s a different episode."'],
    ['Brendan Kane', '"$60M is a great stat hook, but it\'s her number, not a verified one. Use a claim you can stand on."'],
    ['Byron Lazine', '"She out-pulls Zillow on exposure in the years Zillow and Compass are suing over it, and you didn\'t ask."'],
    ['Eric Simon', '"The cat in the ceiling is the share. Don\'t leave it as \'if time.\'"'],
    ['Chris Do', '"Half the household income on a bet her dad doubted. Give her the permission line."'],
    ['Gary Vaynerchuk', '"Every live description leads with $60M, and this is the 11th AI episode on the feed. Make AI about real tasks."'],
], widths=[1.4, 5.4])
rich([('Round 1 disagreement: ', True), ('GaryVee and Hormozi wanted the AI block cut to one question. Chris Do argued to keep it because she asked for it and it\'s her first podcast. Decision: three questions, each asking for a real task or prompt, placed last, first to fold if long.', False)])

h3('Round 2, on the finished document')
p('Convened: Miller, Kane, Heath (witness), MrBeast, Chris Do, Eric Simon, Byron Lazine, GaryVee, Berger (witness), Hormozi, Welsh. Goal: clips and reach, with the guest relationship close behind (first podcast).', italic=True)
table(['Member', 'What they\'d change'], [
    ['Donald Miller', '"Your core topic is the listing video for sellers. All three titles sell \'never paid for a lead.\' That\'s a different promise. Pick one."'],
    ['Brendan Kane', '"The lead-gen title is a commodity. KIR already has Instagram lead-gen episodes. The family fight plus the listing video is the version only she has."'],
    ['Heath (witness)', '"The cold open asks \'which one of them was right?\' after telling you she did it anyway and never paid for a lead. You answered it. Ask what she saw that he didn\'t."'],
    ['MrBeast', '"Block 2 opens on \'walk me through one listing video.\' That\'s a four-minute monologue at minute 11. Open on 80K versus 20K. That\'s the hook."'],
    ['Chris Do', '"Q2\'s follow-up asks for a deadline. Ask if there was a month she thought her dad was right. That\'s the honest answer."'],
    ['Eric Simon', '"Your intro tells her dollar-a-house story for her. That\'s her joke. Tease it and let her land it."'],
    ['Byron Lazine', '"\'The last year\' is wrong. Compass and Zillow have been at it since 2025. Say the last couple of years or someone in the comments will."'],
    ['Gary Vaynerchuk', '"TikTok copy is good. \'She never paid for a lead\' as a flat fact is punchy."'],
    ['Berger (witness)', '"Overruled on TikTok. It\'s her claim, and the house rule says don\'t state guest claims as fact. \'She built her business on it\' retells just as well."'],
    ['Hormozi', '"Homework says pull Zillow views on your last listing. If it sold, a lot of agents can\'t see that. Make it any view count they can actually find."'],
    ['Justin Welsh', '"Block 3 has five questions and every other block has three or four. Fine, as long as Q11 stays first on the cut list."'],
], widths=[1.4, 5.4])
rich([('Round 2 disagreement: ', True), ('Kane and Miller wanted the listing video in the title. Berger argued "never paid for a lead" is the more retellable sentence and gives the sharing agent Social Currency. Decision, tied to clips and reach: the title has to promise what the episode delivers, and a listener who clicks for lead gen gets 20 minutes of video production. Title #1 is now the family fight plus the listing videos. "Never paid for a lead" stays as the A/B in #2. Berger\'s point lives in the cold open, which keeps the claim.', False)])

h3('Round 2 results')
table(['#', 'Title', 'Ingredient', 'Curiosity mechanism'], [
    ['1', 'Her Dad Said Skip Instagram. Her Listing Videos Proved Him Wrong. (Caroline Bramhall)', 'Personality + concept', 'Family conflict, verdict given, method withheld: what\'s in the videos?'],
    ['2', 'Your Broker Says Skip Instagram. Caroline Bramhall Never Paid for a Lead.', 'Insight + personality', 'The listener\'s own bad advice, then: how?'],
    ['3', 'How to Make a Listing Video Sellers Actually Want (Caroline Bramhall)', 'Insight', 'Answers a search agents already make'],
], widths=[0.3, 3.4, 0.9, 2.2])
p('Recommended: #1. It\'s the only title that promises the episode\'s core topic, and "proved him wrong" is her own framing from the intake. Test #2 against it at publish. If she confirms the $60M on air, try it in #2.', italic=True)

rich([('Cold open (sharpened): ', True), ('"Caroline Bramhall works at the brokerage her parents founded, and her dad told her not to build her business on Instagram. She did it anyway, with listing videos that spend half their time on the local businesses down the street, and she says she has never paid for a lead. So what did she see that her dad didn\'t? We\'re going to talk about that today. Stay tuned."', False, True)])
p('Producer check: "half their time on the local businesses" is a guess at the ratio. Confirm pre-show or say "that feature the local businesses down the street."', italic=True)

table(['Q#', 'Question', 'Berger emotion', 'Heath gap'], [
    ['Q5', 'What separates the 80,000-view video from the 20,000 one?', 'Awe + Practical Value', 'Same agent, same phone, 4x the views. Why?'],
    ['Q12', '"My clients aren\'t on Instagram." Answer that agent.', 'Anger / anxiety', 'Every skeptic\'s excuse, answered by someone who proved it wrong'],
    ['Story Break', 'The cat in the ceiling', 'Amusement', 'How does a cat end up as part of a closing?'],
], widths=[0.9, 2.9, 1.2, 1.8])

table(['Platform', 'Verdict + fix'], [
    ['Facebook', 'Fixed. "She\'s never paid for a lead" became "she says she\'s never paid for a lead."'],
    ['Instagram', 'Keep. Asks who told them Instagram isn\'t lead gen, which drives comments.'],
    ['TikTok', 'Fixed. "She never paid for a lead" became "She built her business on it."'],
    ['YouTube', 'Keep. Built on the search phrase.'],
    ['LinkedIn', 'Fixed. "No paid leads" became "Instagram listing videos instead of paid leads," so it says what the episode is about.'],
], widths=[1.2, 5.6])

rich([('Arc fix: ', True), ('Minute 11. Block 2 opened on a process monologue. Now it opens on the 80K versus 20K question, and the walk-through follows once the listener wants it.', False)])
rich([('Why it should work: ', True), ('Heath: the cold open now ends on a question the episode answers in Q1 and Block 2. Berger: Q5 hands the listener something to copy and a number to brag about, and the cat story is the retell. MrBeast: every block now opens on its sharpest question.', False)])
rich([('The dissent: ', True), ('Hormozi still thinks Block 4 is the 11th AI episode and will sag. Test it: check YouTube retention at the Block 4 start. If the drop there is steeper than at the Story Break, cut AI blocks to one question on future episodes unless the guest has a tool nobody\'s covered.', False)])

h2('7C. EP Polish (pass 3)')
p('Two lists. The first is outline to first full draft. The second is the real pass 3 rewrite of the finished document after round 2.', italic=True)
h3('Outline to first full draft')
for line in [
    'Pulled every unverified number ($60M, 20x, 80K views) out of the titles, cold open, live title and live descriptions.',
    'Replaced Block 1\'s origin-story opener with the RF2 callback.',
    'Cut the "afraid to leave your day job" question and replaced it with the low-risk Instagram test.',
    'Rewrote the flop question as the 80K vs 20K comparison, with the flop as the follow-up.',
    'Added Q10 (how she counts the $60M) with a permission clause, and Q11 (the listing-exposure fight).',
    'Made the cat story a scripted 60-second Story Break in the same slot as the Allison Zimmerman episode.',
    'Rewrote each AI question to ask for a real task or the actual prompt.',
]:
    bullet('', line)
h3('Pass 3 rewrite after round 2')
for line in [
    'Replaced Title #1 with "Her Dad Said Skip Instagram. Her Listing Videos Proved Him Wrong." and moved "Never Paid for a Lead" to #2. Changed the live stream title and backup to match.',
    'Rewrote the cold open\'s last line from "which one of them was right?" to "what did she see that her dad didn\'t?" and added the local-business detail.',
    'Moved the 80K vs 20K question to open Block 2 (now Q5). The walk-through is Q6 and the coffee shop is Q7. Updated the block arc, the bridge into Block 2, the cut list and the chapter order.',
    'Took "he\'s been in this business a long time" out of Q1 and the assumption that her dad runs the brokerage out of Q3. Neither is verified.',
    'Changed Q11 from "the last year" to "the last couple of years."',
    'Changed Q2\'s follow-up to "Was there a month you thought your dad might be right?"',
    'Rewrote the guest intro to tease the dollar-a-house story instead of telling it, and added it to the story bank with her punchline.',
    'Rewrote the Facebook, TikTok and LinkedIn descriptions so no guest claim reads as verified fact.',
    'Changed the homework to use any view count the agent can actually see, not just Zillow on a past listing.',
]:
    bullet('', line)

doc.save("/Users/djparis/GitHub Projects/keeping-it-real-content-system/guest-prep/Caroline_Bramhall_Interview_Prep.docx")
print('saved', len(LIVE_TITLE), len(LIVE_BACKUP))
