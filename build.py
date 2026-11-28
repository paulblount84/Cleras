#!/usr/bin/env python3
"""Generates the static site. Edit CONFIG, run `python3 build.py`, publish the folder."""
import html, json, datetime, pathlib

# ---------------- CONFIG: edit these ----------------
CFG = dict(
    domain="https://www.paulblountlcsw.com",   # your real domain, no trailing slash
    name="Paul Blount, LCSW",
    phone="(555) 555-0100",                     # replace
    phone_tel="+15555550100",                   # replace
    email="hello@example.com",                  # replace
    booking_url="",                             # e.g. your SimplePractice / Jane / Calendly link. Leave "" to use the request form.
    license_line="Licensed Clinical Social Worker, State of California",
    # license_no="LCSW 12345",                  # uncomment + add; shown in footer & schema
    region="California",
)
# -----------------------------------------------------

OUT = pathlib.Path(__file__).parent
BOOK = CFG["booking_url"] or "book.html"
TODAY = datetime.date.today().isoformat()

NAV = [("Home", "index.html"), ("Who I Help", None), ("Second Opinion", "second-opinion.html"), ("About", "about.html"), ("FAQ & Fees", "faq.html")]
SPECS = [
    ("military.html", "Military & Veterans", "🎖️", "Active duty, Guard, Reserve, veterans and military families."),
    ("law-enforcement.html", "Police & Law Enforcement", "🛡️", "Officers, deputies, agents and corrections staff."),
    ("dispatchers.html", "911 Dispatchers", "🎧", "Public safety telecommunicators carrying every call home."),
    ("fire-ems.html", "Fire, EMS & First Responders", "🚒", "Firefighters, paramedics, EMTs and rescue personnel."),
]

def e(s): return html.escape(s, quote=True)

def head(title, desc, path, extra=""):
    url = CFG["domain"] + path
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:site_name" content="{e(CFG['name'])}"><meta name="twitter:card" content="summary">
<meta name="theme-color" content="#14263d">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%2314263d'/%3E%3Ctext x='32' y='43' font-size='30' text-anchor='middle' fill='%23e8b17a' font-family='Georgia'%3EPB%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="assets/style.css">
{extra}</head>"""

def header(cur):
    items = []
    for label, href in NAV:
        if href is None:
            subs = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if cur==h else ""}>{e(t)}</a></li>' for h, t, _, _ in SPECS)
            items.append(f'<li class="has-sub"><a href="military.html" aria-haspopup="true">{label} ▾</a><ul class="sub">{subs}</ul></li>')
        else:
            c = ' aria-current="page"' if (cur == href.strip("/") or (href == "/" and cur == "index.html") or href.endswith(cur)) else ""
            items.append(f'<li><a href="{href}"{c}>{label}</a></li>')
    items.append(f'<li><a class="btn" href="{BOOK}">Book a Free Consult</a></li>')
    return f"""<body>
<a class="skip" href="#main">Skip to content</a>
<div class="crisis">In crisis? Call or text <a href="tel:988">988</a> (Veterans &amp; military: press 1) or call <a href="tel:911">911</a>. This site is not for emergencies.</div>
<header class="site"><div class="wrap bar">
<a class="brand" href="index.html">Paul Blount, LCSW<small>Therapy for those who serve</small></a>
<button class="menu-btn" aria-expanded="false" aria-controls="nav">Menu</button>
<nav id="nav" aria-label="Main"><ul>{''.join(items)}</ul></nav></div></header>
<main id="main">"""

def footer():
    lic = CFG.get("license_no", "")
    return f"""</main>
<footer class="site"><div class="wrap fgrid">
<div><h3>{e(CFG['name'])}</h3><p>{e(CFG['license_line'])}{(' · '+e(lic)) if lic else ''}<br>Telehealth for adults located in {CFG['region']}.</p></div>
<div><h3>Who I help</h3><ul>{''.join(f'<li><a href="{h}">{e(t)}</a></li>' for h,t,_,_ in SPECS)}</ul></div>
<div><h3>Contact</h3><ul><li><a href="tel:{CFG['phone_tel']}">{e(CFG['phone'])}</a></li><li><a href="mailto:{CFG['email']}">{e(CFG['email'])}</a></li><li><a href="{BOOK}">Book a free consultation</a></li></ul></div>
<div><h3>Good to know</h3><ul><li><a href="second-opinion.html">Second opinion</a></li><li><a href="about.html">About</a></li><li><a href="faq.html">FAQ &amp; fees</a></li><li><a href="privacy.html">Privacy &amp; notices</a></li></ul>
<p class="note">If you are in crisis call or text 988 (Veterans: press 1) or call 911.</p></div>
</div><div class="wrap note" style="margin-top:28px">© {datetime.date.today().year} {e(CFG['name'])}. Content is educational and not a substitute for treatment.</div></footer>
<div class="sticky"><a class="btn" href="{BOOK}">Book a Free Consult</a></div>
<script src="assets/site.js" defer></script></body></html>"""

def jsonld(*objs):
    return "".join(f'<script type="application/ld+json">{json.dumps(o, separators=(",",":"))}</script>\n' for o in objs)

def business():
    o = {"@context": "https://schema.org", "@type": ["Psychotherapist", "ProfessionalService"],
         "name": CFG["name"], "url": CFG["domain"] + "/", "telephone": CFG["phone_tel"], "email": CFG["email"],
         "description": "Telehealth psychotherapy in California for military members, veterans, police officers, 911 dispatchers, firefighters, EMS and other first responders.",
         "areaServed": {"@type": "State", "name": "California"},
         "medicalSpecialty": "Psychiatric",
         "knowsAbout": ["PTSD", "Trauma", "Occupational stress", "Moral injury", "Burnout", "Sleep problems", "Relationship stress"],
         "availableService": [{"@type": "MedicalTherapy", "name": "Individual psychotherapy"}]}
    if CFG.get("license_no"):
        o["identifier"] = CFG["license_no"]
    return o

def crumbs(title, path):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": CFG["domain"] + "/"},
        {"@type": "ListItem", "position": 2, "name": title, "item": CFG["domain"] + path}]}

def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}

def cta_band(h="Ready to talk? The first call is free."):
    return f"""<section class="band"><div class="wrap narrow"><h2>{h}</h2>
<p>A 15-minute, no-pressure consultation to see if we are a good fit. No paperwork, no pitch.</p>
<div class="cta" style="justify-content:center"><a class="btn" href="{BOOK}">Book a Free Consult</a>
<a class="btn ghost" href="tel:{CFG['phone_tel']}">Call {e(CFG['phone'])}</a></div></div></section>"""

def write(fn, content): (OUT / fn).write_text(content, encoding="utf-8")

pages = []  # for sitemap

# ---------- HOME ----------
cards = "".join(f'<article class="card"><div class="ico" aria-hidden="true">{i}</div><h3><a href="{h}">{e(t)}</a></h3><p>{e(d)}</p><a class="more" href="{h}">Learn more →</a></article>' for h, t, i, d in SPECS)
home_faq = [
 ("Do you only work with first responders and military?", "My practice is focused on military members, veterans, police and corrections officers, 911 dispatchers, firefighters, EMS and other first responders, and their families' concerns that come up around the job."),
 ("Is therapy confidential?", "Yes. Therapy is confidential within the limits of California law, which I explain clearly before we begin. Seeing a therapist does not automatically go to your agency or command."),
 ("How do I get started?", "Book a free 15-minute consultation. If it feels like a fit we schedule a first session, usually within a week or two."),
]
write("index.html", head("Therapist for First Responders & Military in California | Paul Blount, LCSW",
    "Confidential online therapy in California for military, veterans, police officers, 911 dispatchers, firefighters and EMS. Paul Blount, LCSW. Book a free consult.", "/",
    jsonld(business(), faq_ld(home_faq))) + header("index.html") + f"""
<section class="hero"><div class="wrap">
<p class="eyebrow">Licensed Clinical Social Worker · California</p>
<h1>Therapy that understands the job, and what it costs you.</h1>
<p>Confidential, judgment-free psychotherapy for military members, veterans, police officers, 911 dispatchers, firefighters and EMS. You carry everyone else's worst day. Let's make room for yours.</p>
<div class="cta"><a class="btn" href="{BOOK}">Book a Free Consult</a><a class="btn ghost" href="tel:{CFG['phone_tel']}">Call {e(CFG['phone'])}</a></div>
</div></section>
<section class="s"><div class="wrap"><p class="eyebrow">Who I help</p><h2>Specialized care for those who serve</h2>
<div class="grid">{cards}</div></div></section>
<section class="s alt"><div class="wrap two"><div>
<p class="eyebrow">Why it's different</p><h2>You shouldn't have to explain the culture first</h2>
<p>Generic therapy often stalls because you spend sessions translating your world. Here, the focus is on the realities of shift work, chain of command, hypervigilance, dark humor, and the pressure to never look shaken.</p>
<ul class="check"><li>Evidence-based approaches for trauma, PTSD, anxiety, depression and sleep</li>
<li>Support for moral injury, critical incidents, burnout and career transitions</li>
<li>Relationship and family stress that follows you home</li>
<li>Flexible telehealth sessions that fit around shifts and deployments</li></ul>
<p><a class="btn" href="about.html">About Paul</a></p></div>
<div class="card"><h3>What we might work on</h3><ul class="check">
<li>Nightmares, flashbacks, startle response</li><li>Anger, irritability, feeling numb</li><li>Insomnia and shift-work exhaustion</li>
<li>Grief and critical incident stress</li><li>Alcohol or substance use as coping</li><li>Reintegration after deployment or retirement</li></ul></div></div></section>
<section class="s"><div class="wrap"><p class="eyebrow">Getting started</p><h2>Booking is simple</h2>
<ol class="steps"><li><h3>Book a free consult</h3><p>Pick a time or send a request. It takes about a minute.</p></li>
<li><h3>Talk for 15 minutes</h3><p>Tell me what's going on and ask me anything. No obligation.</p></li>
<li><h3>Start sessions</h3><p>Secure video sessions from wherever you are in California.</p></li></ol></div></section>
<section class="s alt"><div class="wrap narrow"><h2>Common questions</h2>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in home_faq)}<p><a href="faq.html">See all FAQs and fees →</a></p></div></section>
{cta_band()}""" + footer())
pages.append(("/", "1.0"))

# ---------- SPECIALTY PAGES ----------
SP = {
"military.html": dict(
  title="Therapy for Military Members & Veterans in California | Paul Blount, LCSW",
  desc="Confidential online therapy in California for active duty, Guard, Reserve, veterans and military families. PTSD, moral injury, transition and relationship stress.",
  h1="Therapy for military members, veterans and their families",
  lead="Whether you're still in uniform, newly separated, or years out, what you carried doesn't have to be carried alone.",
  struggles=["PTSD, nightmares and hypervigilance","Moral injury, guilt and shame","Anger, irritability and emotional numbness","Sleep problems and chronic stress","Transition out of the military and loss of identity","Relationship and family strain after deployment","Alcohol or other substance use as a way to cope"],
  body="Military culture teaches resilience, and it is a strength. It can also make asking for help feel like failure. Therapy here is practical, respectful and at your pace. We work on what is actually getting in your way, and you stay in control of what you share and when.",
  faq=[("Will seeing a therapist affect my clearance or career?","Private therapy is separate from your command and is confidential within legal limits. Many people seek care without it affecting a clearance, and I'm happy to talk through your specific concerns. I can't give legal or command-specific advice, so check with the relevant authority for your situation."),
       ("Do I need to be a veteran to work with you?","No. Active duty, Guard, Reserve, veterans, and family members are all welcome."),
       ("Do you work with the VA?","Many veterans use private therapy alongside or instead of VA care. Ask me about your situation during the free consult.")]),
"law-enforcement.html": dict(
  title="Therapist for Police Officers & Law Enforcement in California | Paul Blount, LCSW",
  desc="Confidential therapy in California for police officers, deputies, and corrections staff. Critical incidents, PTSD, burnout, and stress that follows you home.",
  h1="Confidential therapy for police officers and law enforcement",
  lead="You're expected to be the calm one on the worst day of everyone's life. Here, you can be the one who gets support.",
  struggles=["Critical incidents and officer-involved events","PTSD, intrusive images and sleep disruption","Burnout, cynicism and compassion fatigue","Anger, hypervigilance and trouble switching off","Marriage and family stress from shifts and the job","Alcohol use and other unhealthy coping","Peer loss, grief and retirement transition"],
  body="Trust is earned, especially in this profession. Sessions are private, direct and free of jargon. I understand why many officers hesitate to seek help, including fear of how it looks, and I'll explain exactly how confidentiality works before you decide anything.",
  faq=[("Will my department find out I'm in therapy?","Therapy is confidential within the limits of California law, and private sessions are not reported to your department. I'll walk you through the exceptions (such as imminent danger) at the start."),
       ("Do you work with spouses and family?","I can discuss how job stress affects relationships. Ask about the best format during the consult."),
       ("Can I be seen outside work hours?","Yes. Telehealth makes it easier to fit sessions around shift work. Ask about available times.")]),
"dispatchers.html": dict(
  title="Therapy for 911 Dispatchers & Public Safety Telecommunicators | Paul Blount, LCSW",
  desc="Therapy in California for 911 dispatchers and public safety telecommunicators. Support for secondary trauma, burnout, sleep, and the calls you can't forget.",
  h1="Therapy for 911 dispatchers and public safety telecommunicators",
  lead="You hear it all, never see how it ends, and are often left out of the conversation about trauma. Your experience counts.",
  struggles=["Lingering calls you can't stop replaying","Secondary and cumulative trauma","Burnout, exhaustion and emotional numbness","Sleep problems from rotating or night shifts","Anxiety, irritability and trouble decompressing","Feeling unseen or unappreciated","Strain on relationships and family life"],
  body="Dispatchers experience trauma through sound, with no scene to see and no closure. That's real, and it adds up. Therapy gives you a place to process what you've absorbed and to build habits that protect your sleep, mood and relationships.",
  faq=[("I wasn't on scene. Does what I feel count?","Absolutely. Repeated exposure through calls can affect you as much as being there. Your reactions are common and treatable."),
       ("Can we meet around my shift schedule?","I offer telehealth sessions, which can make scheduling around shifts easier. Ask about current availability."),
       ("What if I only need a few sessions?","That's fine. Some people come for a particular call, others for ongoing support. We'll decide together.")]),
"fire-ems.html": dict(
  title="Therapist for Firefighters, Paramedics & EMS in California | Paul Blount, LCSW",
  desc="Confidential therapy in California for firefighters, paramedics, EMTs and first responders. Trauma, cumulative stress, sleep, grief, and burnout support.",
  h1="Therapy for firefighters, paramedics, EMTs and first responders",
  lead="The firehouse is a family, but you don't always say what's weighing on you there. This is a space for it.",
  struggles=["Cumulative trauma from years of calls","Pediatric, suicide or line-of-duty death calls","PTSD, nightmares and startle responses","Sleep disruption from 24-hour shifts","Alcohol use and other coping habits","Burnout, injury and career change","Relationship strain and family stress"],
  body="Most first responders are used to helping, not asking. Therapy is confidential and practical, built around what you actually need, from processing a specific call to untangling years of stress.",
  faq=[("Is this the same as a peer support program?","Peer support is valuable, and therapy is different: private, one-on-one clinical care. Many people use both."),
       ("Do you work with wildland, volunteer or retired responders?","Yes. All first responders are welcome, including those who are retired, injured or between roles."),
       ("What if I'm not sure I need therapy?","The free consult is a low-pressure way to find out.")]),
}
for fn, p in SP.items():
    path = "/" + fn
    others = "".join(f'<li><a href="{h}">{e(t)}</a></li>' for h, t, _, _ in SPECS if h != fn)
    write(fn, head(p["title"], p["desc"], path, jsonld(business(), crumbs(p["h1"], path), faq_ld(p["faq"]))) + header(fn) + f"""
<section class="hero sm"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> › {e(p['h1'])}</div>
<h1>{e(p['h1'])}</h1><p>{e(p['lead'])}</p>
<div class="cta"><a class="btn" href="{BOOK}">Book a Free Consult</a><a class="btn ghost" href="tel:{CFG['phone_tel']}">Call {e(CFG['phone'])}</a></div></div></section>
<section class="s"><div class="wrap two"><div><h2>What brings people in</h2>
<ul class="check">{''.join(f'<li>{e(s)}</li>' for s in p['struggles'])}</ul>
<h2 style="margin-top:1.4em">How therapy works here</h2><p>{e(p['body'])}</p>
<p>I use evidence-based approaches for trauma and stress, tailored to you. Sessions are secure video, from home or anywhere private in California.</p></div>
<aside class="card"><h3>Start with a free consult</h3><p>15 minutes, no obligation. Ask anything.</p><a class="btn" href="{BOOK}">Book Now</a>
<h3 style="margin-top:1.6em">Also serving</h3><ul>{others}</ul></aside></div></section>
<section class="s alt"><div class="wrap narrow"><h2>Questions</h2>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in p['faq'])}</div></section>
{cta_band()}""" + footer())
    pages.append((path, "0.9"))

# ---------- ABOUT ----------
write("about.html", head(f"About Paul Blount, LCSW | Therapist for First Responders", "Meet Paul Blount, LCSW: 15 years as a clinician, with VA, law enforcement crisis co-response, the LA County Sheriff's Department and paramedic resilience training experience.", "/about.html",
    jsonld(business(), crumbs("About", "/about.html"))) + header("about.html") + f"""
<section class="hero sm"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> › About</div><h1>About Paul Blount, LCSW</h1>
<p>A therapist who gets why you don't just "talk it out."</p></div></section>
<section class="s"><div class="wrap two"><div>
<h2>15 years working with people who serve</h2>
<p>I'm a licensed clinical social worker (LCSW) in California, and I've been a clinician for 15 years. I've spent much of that time with the people who run toward, stand watch over, and answer the call for everyone else: military members and veterans, police officers, 911 dispatchers, firefighters, EMS and other first responders.</p>
<h2>Experience you can trust</h2>
<ul class="check"><li><strong>Veterans:</strong> I worked for the VA, treating veterans</li>
<li><strong>Law enforcement:</strong> I've worked with law enforcement in crisis co-response, and I've worked with the Los Angeles County Sheriff's Department as a clinician</li>
<li><strong>Paramedics and EMS:</strong> I've provided resilience training for paramedics</li></ul>
<p>That experience means I understand the culture, the humor, the pressure to never look shaken, and why most people in your line of work wait too long to ask for help.</p>
<h2>My approach</h2>
<p>My style is warm, direct and collaborative. You won't be lectured or handed worksheets for the sake of it. We figure out what's hurting, what's helped before, and what would make the next few months noticeably better.</p>
<h2>What to expect</h2>
<ul class="check"><li>Confidential, judgment-free space</li><li>Clear explanation of privacy and its limits up front</li><li>Evidence-based tools for trauma, stress, sleep and mood</li><li>Pacing that you control</li><li>Secure telehealth across California</li></ul>
<!-- TODO(Paul): optionally add training/modalities (EMDR, CPT, etc.) and any personal background. -->
<p><a class="btn" href="{BOOK}">Book a Free Consult</a></p></div>
<div class="portrait" role="img" aria-label="Photo of Paul Blount, LCSW (to be added)">Add your professional photo:<br>assets/paul.jpg</div></div></section>
{cta_band()}""" + footer())
pages.append(("/about.html", "0.7"))


# ---------- SECOND OPINION ----------
SO_FAQ = [
 ("Who is a second-opinion consultation for?", "Anyone already in treatment, or who has received a diagnosis or treatment recommendation, and wants an independent, fresh perspective. That includes people who feel stuck, aren't improving, or want to be sure the plan fits them."),
 ("What do I receive?", "A full written clinical report and a care plan with recommendations. We'll also go over it together so you can ask questions."),
 ("Does this mean I'm switching therapists?", "No. A second opinion is a one-time consultation. You're free to take the report back to your current provider, use it to explore new options, or continue with me if you choose."),
 ("How much does it cost?", "The second-opinion consultation, including the full clinical report and care plan, is $750."),
 ("How do I get started?", "Book a free 15-minute consult. We'll confirm it's a good fit and talk through what information to share."),
]
write("second-opinion.html", head("Psychotherapy Second Opinion & Care Plan | Paul Blount, LCSW", "Get an independent second opinion from a California LCSW: a full clinical report and care plan for military, police, dispatchers, fire and EMS. $750.", "/second-opinion.html",
    jsonld(business(), crumbs("Second Opinion", "/second-opinion.html"), faq_ld(SO_FAQ),
      {"@context":"https://schema.org","@type":"Service","name":"Psychotherapy second-opinion consultation","provider":{"@type":"Psychotherapist","name":CFG["name"]},"areaServed":{"@type":"State","name":"California"},"description":"Independent clinical review with a full written clinical report and care plan.","offers":{"@type":"Offer","price":"750","priceCurrency":"USD"}})) + header("second-opinion.html") + f"""
<section class="hero sm"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> › Second opinion</div>
<h1>Second-opinion consultation with a full clinical report and care plan</h1>
<p>Not sure your current treatment is the right fit? Get a clear, independent assessment and a written plan you can act on.</p>
<div class="cta"><a class="btn" href="{BOOK}">Book a Free Consult</a><a class="btn ghost" href="tel:{CFG['phone_tel']}">Call {e(CFG['phone'])}</a></div></div></section>
<section class="s"><div class="wrap two"><div>
<h2>When a second opinion helps</h2>
<ul class="check"><li>You've been in therapy a while and don't feel you're improving</li><li>You were given a diagnosis and want to be sure it fits</li><li>You're weighing a treatment recommendation or a change in approach</li><li>You want an expert view of how work, trauma or service history is affecting you</li><li>You want a written plan to bring to your therapist, doctor or other provider</li></ul>
<h2 style="margin-top:1.4em">What you receive</h2>
<ul class="check"><li>An independent clinical review of your history and current concerns</li><li>A full written clinical report</li><li>A care plan with clear recommendations</li><li>A conversation to walk through it and answer your questions</li></ul>
<p>Military members, veterans, police officers, 911 dispatchers, firefighters and EMS are all welcome, and so is anyone else who wants a careful second look. Sessions are by secure video for adults located in California.</p></div>
<aside class="card"><h3>Second-opinion consultation</h3><p style="font-size:2rem;margin:.1em 0"><strong>$750</strong></p><p>Includes full clinical report and care plan.</p><a class="btn" href="{BOOK}">Book Now</a>
<p class="note" style="margin-top:14px">Start with a free 15-minute consult. See also <a href="faq.html">fees &amp; FAQ</a>.</p></aside></div></section>
<section class="s alt"><div class="wrap narrow"><h2>Questions</h2>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in SO_FAQ)}</div></section>
{cta_band("Want a fresh set of eyes on your care?")}""" + footer())
pages.append(("/second-opinion.html", "0.8"))

# ---------- FAQ ----------
FAQ = [
 ("Where do you see clients?", "Sessions are held by secure telehealth video for adults who are physically located in California at the time of the session."),
 ("How much does therapy cost?", "Individual therapy sessions are $200 for a 50-minute session. The initial assessment is $275. A second-opinion consultation with a full clinical report and care plan is $750."),
 ("Can I use insurance?", "I can provide a superbill (an itemized receipt) after each session that you can submit to your insurance company for possible out-of-network reimbursement. Reimbursement depends on your plan, so it's worth calling your insurer to ask about out-of-network mental health benefits. Some clients also have confidential support through an employee assistance program (EAP) or Military OneSource."),
 ("What is a second-opinion consultation?", "If you're in treatment or have a diagnosis and want a fresh, independent look, I'll review your history and provide a full clinical report with a recommended care plan for $750."),
 ("Is what I say confidential?", "Yes, within the limits of the law. In California, exceptions include imminent risk of serious harm to yourself or others, and suspected abuse of a child, elder or dependent adult. I explain all of this before we begin."),
 ("Will my employer or command know?", "Private therapy is not reported to your employer or command by me. I don't share information without your written consent, except where the law requires it."),
 ("How long does therapy take?", "It varies. Some people find relief in a few sessions focused on a specific event; others prefer longer-term work. We'll check in regularly and adjust."),
 ("Can you prescribe medication?", "No. As a licensed clinical social worker I provide psychotherapy. I can coordinate with your doctor or psychiatrist if you wish."),
 ("What if I'm in crisis?", "Call or text 988 (Veterans and service members press 1), or call 911. I'm not an emergency service and can't respond to crises between sessions."),
]
write("faq.html", head("FAQ & Fees | Paul Blount, LCSW", "Answers about fees, insurance, confidentiality, telehealth and getting started with therapy for first responders and military in California.", "/faq.html",
    jsonld(business(), crumbs("FAQ", "/faq.html"), faq_ld(FAQ))) + header("faq.html") + f"""
<section class="hero sm"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> › FAQ</div><h1>FAQ, fees and what to expect</h1></div></section>
<section class="s"><div class="wrap narrow"><h2>Fees</h2>
<div class="grid" style="margin-bottom:36px">
<div class="card"><h3>Free consultation</h3><p style="font-size:1.8rem;margin:.2em 0"><strong>$0</strong></p><p>15 minutes to see if we're a good fit.</p></div>
<div class="card"><h3>Initial assessment</h3><p style="font-size:1.8rem;margin:.2em 0"><strong>$275</strong></p><p>Your first session: history, goals and a plan.</p></div>
<div class="card"><h3>Therapy session</h3><p style="font-size:1.8rem;margin:.2em 0"><strong>$200</strong></p><p>50 minutes, by secure video.</p></div>
<div class="card"><h3>Second-opinion consultation</h3><p style="font-size:1.8rem;margin:.2em 0"><strong>$750</strong></p><p>Full clinical report and care plan.</p></div></div>
<p class="note" style="margin-bottom:32px">A superbill is available for out-of-network insurance reimbursement. Reimbursement is determined by your insurer.</p>
<h2>Common questions</h2>
{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)}</div></section>
{cta_band("Still have questions? Ask me directly.")}""" + footer())
pages.append(("/faq.html", "0.7"))

# ---------- BOOK ----------
embed = f'<p><a class="btn" href="{CFG["booking_url"]}">Pick a time online</a></p><p class="note">Opens my secure scheduling page.</p><hr style="border:0;border-top:1px solid var(--line);margin:28px 0"><h3>Or request a call back</h3>' if CFG["booking_url"] else ""
write("book.html", head("Book a Free Consultation | Paul Blount, LCSW", "Book a free 15-minute consultation for confidential therapy in California for military, police, dispatchers, fire and EMS.", "/book.html",
    jsonld(business(), crumbs("Book", "/book.html"))) + header("book.html") + f"""
<section class="hero sm"><div class="wrap"><div class="crumbs"><a href="index.html">Home</a> › Book</div><h1>Book a free 15-minute consultation</h1>
<p>Tell me a little about what you're looking for. I'll reach out to find a time. Everything stays private.</p></div></section>
<section class="s"><div class="wrap two"><div class="card">{embed}
<form id="request-form" data-to="{e(CFG['email'])}">
<label>Your name<input name="name" required autocomplete="name"></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
<label>I am a…<select name="who"><option>Military / veteran</option><option>Police / law enforcement</option><option>911 dispatcher</option><option>Fire / EMS</option><option>Family member</option><option>Other</option></select></label>
<label>Best way to reach you<select name="how"><option>Phone call</option><option>Text</option><option>Email</option></select></label>
<label>Best time to reach you<input name="time" placeholder="e.g. weekdays after 5pm, between shifts"></label>
<label>Anything you'd like me to know (optional)<textarea name="msg" rows="4"></textarea></label>
<p class="note">Please don't include detailed clinical or case information. Email is not a fully secure channel; save details for our call or session.</p>
<button class="btn" type="submit">Send request</button>
<p id="form-ok" class="note" hidden>Your email app should have opened with your request. If not, email <a href="mailto:{e(CFG['email'])}">{e(CFG['email'])}</a> or call.</p>
</form></div>
<aside><div class="card"><h3>Prefer to call?</h3><p><a href="tel:{CFG['phone_tel']}"><strong>{e(CFG['phone'])}</strong></a></p><p class="note">If I can't answer, leave a brief, non-detailed message and I'll call back.</p></div>
<div class="card" style="margin-top:20px"><h3>In crisis?</h3><p>Call or text <a href="tel:988">988</a> (Veterans: press 1) or call <a href="tel:911">911</a>.</p></div></aside></div></section>""" + footer())
pages.append(("/book.html", "0.9"))

# ---------- PRIVACY ----------
write("privacy.html", head("Privacy & Notices | Paul Blount, LCSW", "Privacy, confidentiality and website notices for Paul Blount, LCSW.", "/privacy.html",
    jsonld(crumbs("Privacy", "/privacy.html"))) + header("privacy.html") + f"""
<section class="hero sm"><div class="wrap"><h1>Privacy &amp; notices</h1></div></section>
<section class="s"><div class="wrap narrow">
<h2>This website</h2><p>This site does not use advertising trackers. If you send a request, the information you enter is sent by your own email app to my inbox. Please avoid sending sensitive clinical details by email or text.</p>
<h2>Confidentiality</h2><p>Therapy is confidential within the limits of California law. I explain these limits in detail before treatment begins.</p>
<h2>Not an emergency service</h2><p>This website and my practice cannot respond to emergencies. If you are in crisis, call or text 988 (press 1 for Veterans Crisis Line) or call 911.</p>
<h2>No therapist–client relationship</h2><p>Browsing this site or contacting me does not by itself create a therapeutic relationship. Content is for general information only.</p>
<p class="note">Last updated {TODAY}. Have a lawyer or your professional association review before publishing.</p></div></section>""" + footer())

# ---------- 404, sitemap, robots ----------
write("404.html", head("Page not found | Paul Blount, LCSW", "Page not found.", "/404.html").replace('<meta name="robots" content="index,follow,max-image-preview:large">','<meta name="robots" content="noindex">') + header("404.html") + f"""
<section class="s"><div class="wrap narrow"><h1>Page not found</h1><p><a href="index.html">Back to the home page</a> or <a class="btn" href="{BOOK}">book a free consult</a>.</p></div></section>""" + footer())
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"<url><loc>{CFG['domain']}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n" for u, p in pages) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {CFG['domain']}/sitemap.xml\n")
print("Built", len(pages) + 2, "pages")
