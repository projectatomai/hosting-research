"""Clearmeadow /mental-health/: mental health AWARENESS pages (not diagnosis or treatment).

Brad 2026-12-02: our clinics offer mental and psychological health awareness, not care by licensed
psychologists or psychiatrists. Each page: what it is, signs, myths, stigma, what helps, latest research,
when to get help, a crisis box (988 / 911) and numbered, linked sources (NIMH, WHO, peer-reviewed).
Our words are public domain (CC0). Imported by build.py. Images: domain-sites/clearmeadow.ai/mental-health/img/<id>.webp
(gpt-image-2.6; prompts in /mnt/project-files/clearmeadow-mind/prompts.json).
"""
import html

UPDATED = "December 2026"

CSS = """<style>
.mh{max-width:820px;padding:24px 0 48px}.mh h1{font-size:clamp(36px,5.4vw,58px);margin-top:14px}.mh h2{font-size:clamp(25px,3.3vw,33px);margin:46px 0 12px}
.mh h3{font-size:19px;margin:22px 0 6px}.mh p,.mh li{font-size:17.5px}.mh p{margin:0 0 14px}.mh ul{padding-left:22px;margin:0 0 14px}.mh li{margin:0 0 8px;color:var(--mut)}.mh li b{color:var(--fg)}
.mh .crumb{display:inline-block;font-size:15px;color:var(--mut);text-decoration:none}.mh .crumb:hover{color:var(--fg)}
.mh .hero-img{border-radius:22px;overflow:hidden;margin:18px 0 24px}.mh .hero-img img{width:100%;aspect-ratio:3/2;object-fit:cover}
.mh .crisis{border:2px solid var(--a);border-radius:20px;padding:18px 22px;margin:20px 0 22px;background:var(--card)}
.mh .crisis h2{font-size:20px;margin:0 0 8px}.mh .crisis p{margin:0 0 6px;font-size:16.5px}.mh .crisis a{color:var(--a);font-weight:700}
.mh .aware{background:var(--soft);border-radius:18px;padding:16px 20px;margin:0 0 22px}.mh .aware p{margin:0;font-size:16px}
.mh table{width:100%;border-collapse:collapse;margin:10px 0 18px;font-size:16.5px}.mh th,.mh td{text-align:left;vertical-align:top;padding:11px 12px;border-bottom:1px solid var(--line)}
.mh th{font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--mut)}.mh td:first-child{font-weight:600;color:var(--fg);width:40%}.mh td{color:var(--mut)}
.mh sup a{color:var(--a);text-decoration:none;font-weight:700;font-size:12.5px}
.mh ol.src{padding-left:22px}.mh ol.src li{font-size:15.5px}.mh ol.src a{color:var(--fg)}
.mh .pd{font-size:14px;color:var(--mut);border-top:1px solid var(--line);margin-top:44px;padding-top:18px}
.mhgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:22px 0}
.mhgrid a{display:block;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none}
.mhgrid a:hover{border-color:var(--a)}.mhgrid img{width:100%;aspect-ratio:3/2;object-fit:cover}.mhgrid div{padding:14px 18px 18px}
.mhgrid h3{margin:0 0 4px;font-size:19px;color:var(--fg)}.mhgrid p{margin:0;font-size:15.5px;color:var(--mut)}
@media (max-width:620px){.mh table,.mh thead,.mh tbody,.mh tr,.mh td,.mh th{display:block}.mh thead{display:none}.mh td{border:0;padding:4px 0}.mh tr{border-bottom:1px solid var(--line);padding:10px 0}.mh td:first-child{width:auto}}
</style>"""

CRISIS = """<aside class="crisis" aria-label="Crisis help"><h2>If you or someone near you is in crisis</h2>
<p><b>Call or text <a href="tel:988">988</a></b> or chat at <a href="https://988lifeline.org/chat/" rel="noopener" target="_blank">988lifeline.org</a> to reach the 988 Suicide &amp; Crisis Lifeline in the US. It's free, confidential and open 24 hours a day. Veterans can press 1 after dialing 988.</p>
<p>If someone is in immediate danger, or has taken an overdose, <b>call <a href="tel:911">911</a></b>. Outside the US, call your local emergency number.</p></aside>"""

AWARE = """<div class="aware"><p><b>Awareness, not diagnosis.</b> Clearmeadow shares mental health awareness: plain, sourced information so people can notice signs early, talk openly and know when to get help. Our team does not diagnose or treat mental illness. For that, see a licensed professional such as a psychiatrist, psychologist, counselor or your primary care clinician.</p></div>"""

PD = (f'<p class="pd">Our words on this page are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>). '
      'Copy, print and share them freely. Each linked source belongs to its authors. This is general awareness information, not medical advice '
      f'and not a diagnosis. Research changes, so check the linked sources. Updated {UPDATED}.</p>')

NIMH = "https://www.nimh.nih.gov/health/topics/"
WHO = "https://www.who.int/news-room/fact-sheets/detail/"


def esc(s): return html.escape(s, quote=True)


def table(rows, head=("Myth", "What the evidence says")):
    return ('<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' +
            ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows) + '</tbody></table>')


# Each topic: slug, img id, title, card line, meta description, sources [(title, who, url)], body(r) -> html
TOPICS = []


def topic(slug, img, title, card, desc, sources):
    def deco(fn):
        TOPICS.append(dict(slug=slug, img=img, title=title, card=card, desc=desc, sources=sources, body=fn))
        return fn
    return deco


# ------------------------------------------------------------------ depression
@topic("depression", "depression", "Depression", "More than sadness. Common, real and treatable.",
       "Depression in plain words: what it is, signs to look for, common myths, stigma, what helps and the latest research, with sources.",
       [("Depression", "National Institute of Mental Health (NIMH)", NIMH + "depression"),
        ("Depressive disorder (depression) fact sheet", "World Health Organization", WHO + "depression"),
        ("Comparative efficacy and acceptability of 21 antidepressant drugs for major depressive disorder", "Cipriani et al., The Lancet, 2018", "https://pubmed.ncbi.nlm.nih.gov/29477251/"),
        ("Effect of exercise for depression: systematic review and network meta-analysis of randomised controlled trials", "Noetel et al., BMJ, 2024", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10870815/"),
        ("Spravato (esketamine) approved in the US as the first monotherapy for adults with treatment-resistant depression", "Johnson & Johnson press release, January 2025", "https://www.jnj.com/media-center/press-releases/spravato-esketamine-approved-in-the-u-s-as-the-first-and-only-monotherapy-for-adults-with-treatment-resistant-depression"),
        ("FDA approves first oral treatment for postpartum depression (zuranolone)", "US Food and Drug Administration, 2023", "https://www.fda.gov/news-events/press-announcements/fda-approves-first-oral-treatment-postpartum-depression"),
        ("Compass Pathways completes FDA application for COMP360 psilocybin for treatment-resistant depression", "Psychiatric Times, November 2026", "https://www.psychiatrictimes.com/view/nda-submission-complete-comp360-psilocybin-for-treatment-resistant-depression"),
        ("Trends in public stigma of mental illness in the US, 1996-2018", "Pescosolido et al., JAMA Network Open, 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8693212/"),
        ("Screening for depression and suicide risk in adults", "US Preventive Services Task Force, 2023", "https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/screening-depression-suicide-risk-adults")])
def depression(r):
    return f"""<p class="lede">Depression is a common medical condition that changes how a person feels, thinks, sleeps and gets through the day. It is not weakness and not something people can just snap out of. Most people get better with the right help.{r(1,2)}</p>
<h2>What it actually is</h2>
<p>Major depression means a low mood or a loss of interest or pleasure in almost everything, lasting most of the day, nearly every day, for at least two weeks, along with other symptoms that make daily life hard.{r(1)} The World Health Organization counts depression among the leading causes of disability worldwide, and estimates it affects roughly 5% of adults.{r(2)}</p>
<p>It comes from a mix of things: genes and family history, major life stress, trauma, loss, medical illness, some medicines, and changes in the brain and body. It can start at any age, including childhood.{r(1)}</p>
<h2>Signs to look out for</h2>
<ul><li>Sad, empty or hopeless mood most days, or feeling irritable (common in teens and men)</li>
<li>Losing interest in things you used to enjoy</li>
<li>Sleeping much more or much less than usual</li>
<li>Low energy, moving or talking more slowly, or feeling restless</li>
<li>Big changes in appetite or weight</li>
<li>Trouble focusing, remembering or deciding</li>
<li>Feeling worthless or guilty</li>
<li>Aches, pains or stomach problems with no clear cause</li>
<li>Thoughts of death or suicide. <b>This always deserves help right away.</b></li></ul>
<p>After giving birth, depression is common and different from the short "baby blues." It can affect any parent and is treatable.{r(1,6)}</p>
<h2>Common myths</h2>
{table([
 ("It's just sadness. Everyone gets down.", "Sadness passes. Depression lasts weeks or longer, affects sleep, energy and thinking, and gets in the way of daily life."),
 ("People with depression are weak or lazy.", "Depression is a medical condition linked to genes, stress and brain changes. Strong, hard-working people get it too."),
 ("Talking about it makes it worse.", "Talking openly and being listened to helps. Asking directly about suicide does not plant the idea."),
 ("Antidepressants don't work, or change who you are.", "A large 2018 review of 522 trials found all 21 antidepressants studied worked better than placebo for adults with major depression. They don't change your personality, though finding the right one can take time."),
 ("You have to have a reason to be depressed.", "Depression can happen when life looks fine from the outside."),
])}
<h2>Stigma that still lingers</h2>
<p>There is real progress. A US study tracking public attitudes from 1996 to 2018 found stigma toward depression dropped for the first time, and more people now see it as a health problem. Even so, many people still say they wouldn't want to work closely with someone who has depression.{r(8)} Men, older adults and many communities still feel pressure to hide it, and that silence keeps people from getting help.</p>
<h2>What helps</h2>
<ul><li><b>Talk therapies</b> such as cognitive behavioral therapy (CBT) and interpersonal therapy.{r(1)}</li>
<li><b>Medicines</b> prescribed and followed by a licensed clinician. Never stop one suddenly on your own.{r(1,3)}</li>
<li><b>Movement.</b> A 2024 review of 218 trials found walking or jogging, yoga and strength training all reduced depression, with larger benefits from more vigorous activity.{r(4)}</li>
<li><b>Sleep, daylight, time with people</b> and cutting back on alcohol.</li>
<li>For hard-to-treat depression, options a psychiatrist may discuss include esketamine nasal spray, brain stimulation (such as TMS or ECT) and specialized care.{r(1,5)}</li></ul>
<h2>Latest research</h2>
<ul><li>In January 2025 the FDA approved esketamine nasal spray as a stand-alone treatment for adults with treatment-resistant depression. It is given only in certified clinics.{r(5)}</li>
<li>In 2023 the FDA approved zuranolone, the first pill made for postpartum depression, taken for 14 days.{r(6)}</li>
<li>Psilocybin therapy (the active compound in "magic mushrooms") met its main goal in phase 3 trials for treatment-resistant depression, and an application was sent to the FDA in November 2026. It is <b>not approved</b>, and using mushrooms on your own is not the same as the controlled trial treatment.{r(7)}</li>
<li>US experts recommend screening all adults and teens 12 and older for depression in regular care.{r(9)}</li></ul>
<h2>When to get help</h2>
<p>See a licensed professional if symptoms last two weeks or more, or get in the way of work, school or relationships. Get help right away for any thoughts of suicide: call or text 988.</p>"""


# ------------------------------------------------------------------ anxiety
@topic("anxiety", "anxiety", "Anxiety disorders", "When worry and fear don't switch off.",
       "Anxiety disorders in plain words: generalized anxiety, panic, phobias and social anxiety, signs, myths, stigma, what helps and new research.",
       [("Anxiety disorders", "NIMH", NIMH + "anxiety-disorders"),
        ("Anxiety disorders fact sheet", "World Health Organization", WHO + "anxiety-disorders"),
        ("Mindfulness-based stress reduction vs escitalopram for the treatment of adults with anxiety disorders: a randomized clinical trial", "Hoge et al., JAMA Psychiatry, 2023", "https://pubmed.ncbi.nlm.nih.gov/36350591/"),
        ("Screening for anxiety disorders in adults", "US Preventive Services Task Force, 2023", "https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/anxiety-adults-screening"),
        ("Panic disorder: when fear overwhelms", "NIMH", "https://www.nimh.nih.gov/health/publications/panic-disorder-when-fear-overwhelms")])
def anxiety(r):
    return f"""<p class="lede">Everyone feels anxious sometimes. An anxiety disorder is different: the worry or fear is stronger than the situation calls for, it doesn't go away, and it starts to shape a person's life. Anxiety disorders are the most common mental health conditions in the world, and they respond well to treatment.{r(1,2)}</p>
<h2>What it actually is</h2>
<p>The main types are generalized anxiety disorder (constant, hard-to-control worry about many things), panic disorder (sudden waves of intense fear with a pounding heart, shortness of breath or dizziness), social anxiety disorder (intense fear of being judged) and specific phobias.{r(1)} The World Health Organization estimates about 4% of people worldwide live with an anxiety disorder.{r(2)}</p>
<h2>Signs to look out for</h2>
<ul><li>Worry that is hard to control and lasts most days for months</li>
<li>Feeling restless, on edge or easily tired</li>
<li>Tense muscles, headaches, stomach upset</li>
<li>Trouble sleeping or focusing</li>
<li>Sudden panic attacks: racing heart, sweating, shaking, feeling of doom</li>
<li>Avoiding places, people or situations because of fear</li></ul>
<p>Chest pain and shortness of breath can also be a heart attack. If you're not sure, call 911.</p>
<h2>Common myths</h2>
{table([
 ("It's just stress. Everyone has it.", "Normal stress fits the situation and passes. An anxiety disorder lasts, is out of proportion, and gets in the way of life."),
 ("Avoiding what scares you helps.", "Avoidance brings short relief but makes fear grow. Facing fears step by step, with support, is one of the best-proven treatments."),
 ("A panic attack can make you lose your mind.", "Panic attacks feel terrifying but don't cause madness. They usually peak within minutes."),
 ("Anxious people just need to relax.", "If relaxing were enough, they would. Anxiety disorders need real tools and sometimes medicine."),
])}
<h2>Stigma that still lingers</h2>
<p>Anxiety is often brushed off as being dramatic, shy or "a worrier." Many people, especially men and older adults, hide it or treat only the physical symptoms. At work and school, people may fear they'll be seen as unable to cope. Naming it plainly helps people seek care sooner.</p>
<h2>What helps</h2>
<ul><li><b>Cognitive behavioral therapy (CBT)</b>, including gradual exposure to feared situations.{r(1)}</li>
<li><b>Medicines</b> such as certain antidepressants, prescribed by a licensed clinician.{r(1)}</li>
<li><b>Mindfulness training, exercise, steady sleep</b> and cutting back on caffeine and alcohol.</li></ul>
<h2>Latest research</h2>
<ul><li>In a 2023 trial of 276 adults, an 8-week mindfulness-based stress reduction course worked as well as escitalopram, a common anxiety medicine.{r(3)}</li>
<li>Since 2023, US experts recommend screening adults 64 and younger for anxiety, including during pregnancy and after birth.{r(4)}</li></ul>
<h2>When to get help</h2>
<p>See a licensed professional if worry or fear lasts for weeks, causes panic attacks, or makes you avoid daily life. Call 911 for chest pain you can't explain.</p>"""


# ------------------------------------------------------------------ bipolar
@topic("bipolar", "bipolar", "Bipolar disorder", "Big shifts in mood and energy, and why early care matters.",
       "Bipolar disorder in plain words: mania and depression, signs, myths, stigma, what helps and the latest research.",
       [("Bipolar disorder", "NIMH", NIMH + "bipolar-disorder"),
        ("Mental disorders fact sheet", "World Health Organization", WHO + "mental-disorders"),
        ("Meta-analysis of the interval between the onset and management of bipolar disorder", "Dagani et al., Canadian Journal of Psychiatry, 2017", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5407546/"),
        ("Lithium in the prevention of suicide in mood disorders: updated systematic review and meta-analysis", "Cipriani et al., BMJ, 2013 (University of Oxford summary)", "https://www.psych.ox.ac.uk/news/lithium-reduces-risk-of-suicide-in-people-with-mood-disorders"),
        ("Effects of lithium on suicide and suicidal behaviour: a systematic review and meta-analysis of randomised trials", "Nabi et al., Epidemiology and Psychiatric Sciences, 2022", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9533115/"),
        ("Genome-wide association study of more than 40,000 bipolar disorder cases", "Mullins et al., Nature Genetics, 2021", "https://pubmed.ncbi.nlm.nih.gov/34002096/")])
def bipolar(r):
    return f"""<p class="lede">Bipolar disorder causes big shifts in mood, energy and activity, far beyond everyday ups and downs. With the right long-term care, most people with bipolar disorder live full lives, work, raise families and do well.{r(1)}</p>
<h2>What it actually is</h2>
<p>People with bipolar disorder have episodes of <b>mania</b> or the milder <b>hypomania</b> (unusually high energy, little need for sleep, racing thoughts) and usually episodes of <b>depression</b>. Between episodes, many people feel well. Bipolar I involves full mania; bipolar II involves hypomania and depression.{r(1)} WHO estimates about 40 million people worldwide live with bipolar disorder.{r(2)}</p>
<p>It runs strongly in families. A 2021 study of more than 40,000 people with bipolar disorder found 64 places in the genome linked to it, and many genes each add a small amount of risk.{r(6)}</p>
<h2>Signs to look out for</h2>
<h3>During mania or hypomania</h3>
<ul><li>Feeling extremely up, wired or irritable for days</li><li>Needing little sleep without feeling tired</li><li>Talking fast, jumping between ideas</li><li>Big plans, risky spending, driving or sex that's out of character</li><li>Feeling unusually important or powerful</li></ul>
<h3>During depression</h3>
<ul><li>Deep sadness or emptiness, low energy, sleeping a lot or very little</li><li>Losing interest in everything</li><li>Thoughts of death or suicide</li></ul>
<h2>Common myths</h2>
{table([
 ("Bipolar means moody. Everyone's a little bipolar.", "Bipolar episodes last days to weeks and change sleep, energy and behavior. Everyday mood swings are not bipolar disorder."),
 ("Mania is just being happy and productive.", "Mania can lead to sleepless nights, risky choices, debt, broken relationships and sometimes psychosis."),
 ("People with bipolar can't work or have stable lives.", "With steady treatment, many people stay well for long stretches and lead full lives."),
 ("Once you feel better, you can stop treatment.", "Stopping medicine suddenly is a common cause of relapse. Any change should be planned with a clinician."),
])}
<h2>Stigma that still lingers</h2>
<p>"Bipolar" is often used as an insult for anyone whose mood changes. That casual use makes it harder for people to say they have it. Many people also wait years for an accurate diagnosis: a review of studies found an average gap of about six years between first symptoms and treatment, often because early depression is treated without noticing past highs.{r(3)}</p>
<h2>What helps</h2>
<ul><li><b>Mood-stabilizing medicine</b> such as lithium, and some other medicines, prescribed and monitored by a psychiatrist.{r(1)}</li>
<li><b>Talk therapy and education</b> about warning signs for the person and their family.{r(1)}</li>
<li><b>A steady daily rhythm:</b> regular sleep, meals and routines. Missed sleep can trigger mania.</li>
<li>Avoiding alcohol and drugs, which make episodes worse.</li></ul>
<h2>Latest research</h2>
<ul><li>Lithium has long been linked with fewer suicides: a 2013 review of trials found people on lithium had lower suicide risk.{r(4)} A 2022 review argued the trials are too small to be certain, and the debate continues.{r(5)} It remains a first-line medicine in many guidelines.</li>
<li>Gene studies point to biology shared with depression and schizophrenia, opening doors to new treatments.{r(6)}</li></ul>
<h2>When to get help</h2>
<p>See a licensed professional if you notice cycles of unusually high energy and low mood. Get help right away for risky behavior during a high, signs of psychosis, or any thoughts of suicide.</p>"""


# ------------------------------------------------------------------ schizophrenia
@topic("schizophrenia", "schizophrenia", "Schizophrenia and psychosis", "Often feared, often misunderstood, and treatable.",
       "Schizophrenia and psychosis in plain words: what they are, early signs, myths about violence and split personality, stigma, treatment and new research.",
       [("Schizophrenia", "NIMH", NIMH + "schizophrenia"),
        ("Schizophrenia fact sheet", "World Health Organization", WHO + "schizophrenia"),
        ("Community violence perpetration and victimization among adults with mental illnesses", "Desmarais et al., American Journal of Public Health, 2014", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4133297/"),
        ("Trends in public stigma of mental illness in the US, 1996-2018", "Pescosolido et al., JAMA Network Open, 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8693212/"),
        ("Comprehensive versus usual community care for first-episode psychosis: 2-year outcomes from the NIMH RAISE program", "Kane et al., American Journal of Psychiatry, 2016", "https://ajp.psychiatryonline.org/doi/10.1176/appi.ajp.2015.15050632"),
        ("FDA approves drug with new mechanism of action for treatment of schizophrenia", "US Food and Drug Administration, September 2024", "https://www.fda.gov/news-events/press-announcements/fda-approves-drug-new-mechanism-action-treatment-schizophrenia"),
        ("Mapping genomic loci implicates genes and synaptic biology in schizophrenia", "Trubetskoy et al., Nature, 2022", "https://pubmed.ncbi.nlm.nih.gov/35396580/"),
        ("Understanding psychosis", "NIMH", "https://www.nimh.nih.gov/health/publications/understanding-psychosis")])
def schizophrenia(r):
    return f"""<p class="lede">Schizophrenia is a serious but treatable brain condition that affects how a person thinks, perceives the world and expresses emotion. It is not a "split personality," and most people who have it are not violent. Early, steady care makes a big difference.{r(1,2)}</p>
<h2>What it actually is</h2>
<p>Schizophrenia affects about 1 in 300 people worldwide, about 24 million people.{r(2)} It usually begins between the late teens and early thirties, a little earlier in men.{r(1)}</p>
<p>Its symptoms fall into three groups:{r(1)}</p>
<ul><li><b>Psychosis:</b> hearing or seeing things others don't (hallucinations), firmly believing things that aren't true (delusions), and confused thinking or speech.</li>
<li><b>Negative symptoms:</b> less motivation, flat emotions, pulling away from people, speaking less.</li>
<li><b>Thinking problems:</b> trouble with attention, memory and planning.</li></ul>
<p><b>Psychosis</b> itself is a symptom, not a diagnosis. It can also come with bipolar disorder, severe depression, lack of sleep, some medical illnesses, and drugs such as high-potency cannabis, methamphetamine or hallucinogens.{r(8)}</p>
<p>Genes play a large role. A 2022 study of more than 76,000 people with schizophrenia found 287 regions of the genome linked to it, many involving the connections between brain cells. Environment matters too.{r(7)}</p>
<h2>Early signs to look out for</h2>
<p>Psychosis often has a lead-up period of months. Families and friends may notice:{r(8)}</p>
<ul><li>Pulling away from friends and family, falling behind at school or work</li>
<li>Suspicion or unusual beliefs that seem out of character</li>
<li>Hearing or seeing things others don't</li>
<li>Speech that's hard to follow</li>
<li>Strong, inappropriate emotions or very few emotions</li>
<li>Declining self-care</li></ul>
<h2>Common myths</h2>
{table([
 ("Schizophrenia means a split or multiple personality.", "No. That's a different, rare condition. Schizophrenia affects thinking and perception."),
 ("People with schizophrenia are violent.", "Most are not. A 2014 US study found adults with serious mental illness were far more likely to be victims of violence than to commit it."),
 ("It's caused by bad parenting.", "No. It comes from a mix of genes and brain development, with outside factors such as heavy cannabis use adding risk."),
 ("There's no recovery.", "Many people improve a great deal, especially with early care. Some recover fully, many live independently and work."),
 ("Hearing voices always means schizophrenia.", "Not always. Voices can come with other conditions, grief, lack of sleep or drugs, and some people hear them without illness."),
])}
<h2>Stigma that still lingers</h2>
<p>Schizophrenia carries some of the heaviest stigma of any health condition. The same study that found stigma toward depression falling found attitudes toward schizophrenia had not improved, and the false link to violence stayed strong.{r(4)} Movies and news coverage feed this fear. Stigma makes families wait, and people with schizophrenia face exclusion, unemployment and homelessness. WHO notes that people with schizophrenia die 10 to 20 years earlier than the general public, mostly from preventable physical illnesses.{r(2)}</p>
<h2>What helps</h2>
<ul><li><b>Antipsychotic medicines</b>, prescribed and managed by a psychiatrist.{r(1)}</li>
<li><b>Coordinated specialty care</b> after a first episode: a team offering medicine, therapy, family education, and help with work and school. In the US RAISE study, people in this care stayed in treatment longer and had better quality of life, especially when they started early.{r(5)}</li>
<li><b>Family support</b>, peer support, stable housing and work.</li>
<li>Avoiding cannabis and other drugs, and keeping up physical health checks.</li></ul>
<h2>Latest research</h2>
<ul><li>In September 2024 the FDA approved a medicine combining xanomeline and trospium, the first schizophrenia medicine in decades that works on a different brain system (muscarinic receptors) rather than blocking dopamine directly.{r(6)}</li>
<li>Early intervention programs, now in every US state, aim to shorten the time between first symptoms and good care.{r(5,8)}</li></ul>
<h2>When to get help</h2>
<p>If someone shows early signs of psychosis, help them see a licensed professional soon. Earlier care leads to better outcomes. If they may harm themselves or others, call 988 or 911.</p>"""


# ------------------------------------------------------------------ PTSD
@topic("ptsd", "ptsd", "PTSD and trauma", "When the danger is over but the body still reacts.",
       "Post-traumatic stress disorder in plain words: what it is, signs, myths, stigma, what helps and the latest research.",
       [("Post-traumatic stress disorder", "NIMH", NIMH + "post-traumatic-stress-disorder-ptsd"),
        ("Post-traumatic stress disorder fact sheet", "World Health Organization", WHO + "post-traumatic-stress-disorder"),
        ("How common is PTSD in adults?", "US Department of Veterans Affairs, National Center for PTSD", "https://www.ptsd.va.gov/understand/common/common_adults.asp"),
        ("FDA declines to approve MDMA-assisted therapy for PTSD", "NPR, August 2024", "https://www.npr.org/sections/shots-health-news/2024/08/09/nx-s1-5068634/mdma-therapy-fda-decision-ptsd-psychedelic-treatment"),
        ("PTSD treatment basics", "US Department of Veterans Affairs, National Center for PTSD", "https://www.ptsd.va.gov/understand_tx/tx_basics.asp")])
def ptsd(r):
    return f"""<p class="lede">Post-traumatic stress disorder (PTSD) can follow a frightening or dangerous event. The mind and body stay on high alert long after the danger is gone. It is not a sign of weakness, and it is very treatable.{r(1)}</p>
<h2>What it actually is</h2>
<p>Most people have some stress reactions after trauma, and most recover over time. PTSD is when those reactions last more than a month and disrupt life.{r(1)} About 6 in every 100 people in the US will have PTSD at some point.{r(3)} It can follow combat, assault, abuse, accidents, disasters, violence or the sudden death of a loved one, and it can affect anyone, including children.{r(1,2)}</p>
<h2>Signs to look out for</h2>
<ul><li><b>Reliving:</b> flashbacks, nightmares, upsetting memories that come out of nowhere</li>
<li><b>Avoiding:</b> staying away from places, people or thoughts that bring it back</li>
<li><b>On edge:</b> easily startled, tense, angry outbursts, trouble sleeping</li>
<li><b>Mood and thinking changes:</b> guilt, blame, numbness, losing interest, feeling cut off from others</li></ul>
<h2>Common myths</h2>
{table([
 ("Only soldiers get PTSD.", "Anyone can. Sexual assault, car crashes, abuse and disasters are common causes."),
 ("If you have PTSD, you're weak.", "PTSD is a known response to overwhelming events, not a character flaw."),
 ("It shows up right away or not at all.", "Symptoms can start months or even years after the event."),
 ("Talking about it will only make it worse.", "Trauma-focused therapies that work through memories carefully are among the most effective treatments."),
])}
<h2>Stigma that still lingers</h2>
<p>Many people, especially veterans, first responders and men, fear being seen as broken or dangerous. Survivors of sexual violence may fear not being believed. That silence can lead to years of struggling alone, often with alcohol or drugs.</p>
<h2>What helps</h2>
<ul><li><b>Trauma-focused talk therapies</b> such as prolonged exposure, cognitive processing therapy and EMDR have the strongest evidence.{r(5)}</li>
<li><b>Medicines</b> such as certain antidepressants, prescribed by a licensed clinician.{r(1,5)}</li>
<li>Support from people you trust, steady sleep and exercise. Service dogs help some veterans.</li></ul>
<h2>Latest research</h2>
<ul><li>In August 2024 the FDA declined to approve MDMA-assisted therapy for PTSD and asked for another trial, citing concerns about study design. Research continues, but it is not an approved treatment.{r(4)}</li>
<li>Shorter therapies, such as written exposure therapy with as few as five sessions, are being studied to reach more people.{r(5)}</li></ul>
<h2>When to get help</h2>
<p>See a licensed professional if reactions to a past event last more than a month or keep you from living your life. Call or text 988 for any thoughts of suicide. Veterans can press 1.</p>"""


# ------------------------------------------------------------------ OCD
@topic("ocd", "ocd", "Obsessive-compulsive disorder", "Not about being neat. Unwanted thoughts and urges that take over.",
       "Obsessive-compulsive disorder (OCD) in plain words: obsessions and compulsions, myths, stigma, what helps and research.",
       [("Obsessive-compulsive disorder", "NIMH", NIMH + "obsessive-compulsive-disorder-ocd"),
        ("Obsessive-compulsive disorder: when unwanted thoughts or repetitive behaviors take over", "NIMH", "https://www.nimh.nih.gov/health/publications/obsessive-compulsive-disorder-when-unwanted-thoughts-or-repetitive-behaviors-take-over"),
        ("FDA permits marketing of transcranial magnetic stimulation for treatment of obsessive compulsive disorder", "US Food and Drug Administration, 2018", "https://www.fda.gov/news-events/press-announcements/fda-permits-marketing-transcranial-magnetic-stimulation-treatment-obsessive-compulsive-disorder")])
def ocd(r):
    return f"""<p class="lede">Obsessive-compulsive disorder (OCD) is a long-lasting condition where unwanted thoughts (obsessions) cause strong distress, and a person feels driven to repeat actions or mental rituals (compulsions) to make the distress go away. It is not a quirk or a love of tidiness.{r(1)}</p>
<h2>What it actually is</h2>
<p>About 1 in 100 US adults has OCD in a given year, and it often starts in childhood or the teen years.{r(1)} The rituals bring only short relief, and they can take hours each day.{r(2)}</p>
<h2>Signs to look out for</h2>
<ul><li>Fears of germs or harm, with repeated washing or checking</li>
<li>Unwanted, upsetting thoughts about violence, sex or religion that the person does not want and finds horrifying</li>
<li>A need for things to feel "just right," with ordering, counting or repeating</li>
<li>Seeking reassurance over and over</li>
<li>Spending more than an hour a day on thoughts or rituals</li></ul>
<h2>Common myths</h2>
{table([
 ("\"I'm so OCD\" just means neat.", "OCD is distressing and can be disabling. Liking order is not OCD."),
 ("People with OCD might act on their scary thoughts.", "Intrusive thoughts in OCD go against what a person wants. Their distress shows how much they reject them."),
 ("They could stop if they tried.", "Compulsions are driven by intense anxiety. Willpower alone rarely works; treatment does."),
])}
<h2>Stigma that still lingers</h2>
<p>Jokes about OCD make it seem trivial, and people with taboo intrusive thoughts often feel too ashamed to say them out loud, even to a clinician. Many wait years before getting help.</p>
<h2>What helps</h2>
<ul><li><b>Exposure and response prevention (ERP)</b>, a type of CBT where people gradually face triggers without doing the ritual.{r(1,2)}</li>
<li><b>Medicines</b> such as certain antidepressants, often at higher doses, prescribed by a licensed clinician.{r(1)}</li></ul>
<h2>Latest research</h2>
<ul><li>In 2018 the FDA cleared deep transcranial magnetic stimulation (TMS) for adults with OCD who haven't improved with standard treatment.{r(3)}</li></ul>
<h2>When to get help</h2>
<p>See a licensed professional if thoughts or rituals take up a lot of time, cause distress, or get in the way of daily life.</p>"""


# ------------------------------------------------------------------ eating disorders
@topic("eating-disorders", "eating", "Eating disorders", "Serious illnesses that affect every body type, age and gender.",
       "Eating disorders in plain words: anorexia, bulimia, binge-eating disorder and ARFID, signs, myths, stigma, what helps and research.",
       [("Eating disorders", "NIMH", NIMH + "eating-disorders"),
        ("Mortality rates in patients with anorexia nervosa and other eating disorders: a meta-analysis of 36 studies", "Arcelus et al., Archives of General Psychiatry, 2011", "https://pubmed.ncbi.nlm.nih.gov/21727255/"),
        ("Eating disorders: what you need to know", "NIMH", "https://www.nimh.nih.gov/health/publications/eating-disorders")])
def eating(r):
    return f"""<p class="lede">Eating disorders are serious, sometimes life-threatening illnesses that affect eating, body image and health. They are not a choice or a phase, and people of every size, age, gender and background can have them.{r(1)}</p>
<h2>What it actually is</h2>
<ul><li><b>Anorexia nervosa:</b> severe food restriction and intense fear of gaining weight.</li>
<li><b>Bulimia nervosa:</b> episodes of binge eating followed by vomiting, laxatives, fasting or over-exercise.</li>
<li><b>Binge-eating disorder:</b> repeated episodes of eating large amounts while feeling out of control, without purging. It's the most common type in the US.</li>
<li><b>ARFID:</b> avoiding or restricting food, not because of body image, but because of fear, texture or low interest, leading to poor nutrition.{r(1,3)}</li></ul>
<p>Anorexia has one of the highest death rates of any mental health condition. A review of 36 studies found people with anorexia died at about five to six times the expected rate.{r(2)}</p>
<h2>Signs to look out for</h2>
<ul><li>Strict dieting, skipping meals, or cutting out whole food groups</li>
<li>Constant talk about weight, food or calories</li>
<li>Going to the bathroom right after meals; swollen cheeks; worn tooth enamel</li>
<li>Exercising through illness or injury</li>
<li>Eating in secret, hiding food</li>
<li>Dizziness, fainting, feeling cold, missed periods</li></ul>
<h2>Common myths</h2>
{table([
 ("Only thin young women get eating disorders.", "People of every gender, age and body size do. Many people with serious eating disorders are not underweight."),
 ("It's about vanity.", "Eating disorders are complex illnesses linked to genes, anxiety, trauma and brain biology."),
 ("It's a choice. Just eat.", "No one chooses an eating disorder. Recovery needs medical, nutritional and mental health care."),
])}
<h2>Stigma that still lingers</h2>
<p>Boys and men, older adults and people in larger bodies are often missed because they don't fit the stereotype. Praise for weight loss can hide a dangerous illness. Shame keeps many people from speaking up.</p>
<h2>What helps</h2>
<ul><li>Care from a team: a licensed clinician, a mental health professional and a dietitian.{r(1)}</li>
<li><b>Family-based treatment</b> for teens, where parents help with meals at home, has strong evidence.{r(3)}</li>
<li>CBT for bulimia and binge-eating disorder.{r(3)}</li></ul>
<h2>When to get help</h2>
<p>See a licensed clinician soon if you notice these signs. Fainting, chest pain, a very slow heartbeat or confusion need emergency care: call 911.</p>"""


# ------------------------------------------------------------------ substance use
@topic("substance-use", "substance", "Substance use and addiction", "A treatable condition, not a moral failing.",
       "Substance use disorders in plain words: what addiction is, signs, myths, stigma, naloxone, treatment and research.",
       [("Drug misuse and addiction", "National Institute on Drug Abuse (NIDA)", "https://nida.nih.gov/publications/drugs-brains-behavior-science-addiction/drug-misuse-addiction"),
        ("Treatment and recovery", "NIDA", "https://nida.nih.gov/publications/drugs-brains-behavior-science-addiction/treatment-recovery"),
        ("Mortality risk during and after opioid substitution treatment: systematic review and meta-analysis of cohort studies", "Sordo et al., BMJ, 2017", "https://pmc.ncbi.nlm.nih.gov/articles/PMC5421454/"),
        ("FDA approves first over-the-counter naloxone nasal spray", "NPR, March 2023", "https://www.wbur.org/npr/1166750095/narcan-fda-approval-naloxone-over-the-counter-otc"),
        ("SAMHSA National Helpline", "Substance Abuse and Mental Health Services Administration", "https://www.samhsa.gov/find-help/helplines/national-helpline")])
def substance(r):
    return f"""<p class="lede">Addiction is a treatable medical condition that changes the brain's reward and self-control systems. People can and do recover. Mental health conditions and substance use often go together, so caring for one means paying attention to both.{r(1,2)}</p>
<h2>What it actually is</h2>
<p>A substance use disorder means continuing to use alcohol or drugs despite harm to health, work or relationships, with cravings, needing more to get the same effect, and withdrawal when stopping. It ranges from mild to severe.{r(1)}</p>
<h2>Signs to look out for</h2>
<ul><li>Using more, or for longer, than planned</li><li>Wanting to cut down but not being able to</li>
<li>Strong cravings; much of the day spent getting, using or recovering</li><li>Falling behind at work, school or home</li>
<li>Giving up activities and people you used to enjoy</li><li>Withdrawal symptoms when stopping</li></ul>
<h2>Common myths</h2>
{table([
 ("Addiction is a choice or a lack of willpower.", "Using the first time may be a choice, but addiction changes the brain in ways that make stopping very hard."),
 ("Medicine for opioid addiction just trades one drug for another.", "Methadone and buprenorphine are proven treatments. A large review found the risk of death was much lower while people stayed on them."),
 ("People have to hit rock bottom first.", "Earlier treatment works and prevents harm. No one needs to lose everything first."),
 ("Relapse means treatment failed.", "Relapse is common in many long-term illnesses. It's a signal to adjust care, not give up."),
])}
<h2>Stigma that still lingers</h2>
<p>Words like "addict" or "junkie" and the idea that people deserve what happens to them keep many from seeking help and make families hide the problem. Person-first words, such as "a person with a substance use disorder," help.</p>
<h2>What helps</h2>
<ul><li><b>Medicines</b> for opioid and alcohol use disorders, prescribed by a licensed clinician.{r(2,3)}</li>
<li><b>Behavioral therapies</b>, support groups and peer recovery support.{r(2)}</li>
<li><b>Naloxone</b> reverses opioid overdoses. Since 2023 it has been sold over the counter in the US. Keep it at home if anyone uses opioids.{r(4)}</li>
<li>Free, confidential treatment referrals any time: SAMHSA National Helpline, 1-800-662-4357.{r(5)}</li></ul>
<h2>When to get help</h2>
<p>Reach out to a licensed professional or the SAMHSA helpline if use is causing harm. For an overdose (very slow breathing, blue lips, can't be woken), give naloxone if you have it and <b>call 911</b>.</p>"""


# ------------------------------------------------------------------ suicide prevention
@topic("suicide-prevention", "crisis", "Suicide: warning signs and how to help", "What to watch for, what to say, and where to call.",
       "Suicide warning signs, how to ask and help someone, and the 988 Suicide & Crisis Lifeline, with sources.",
       [("Suicide prevention", "NIMH", NIMH + "suicide-prevention"),
        ("988 Suicide & Crisis Lifeline", "988 Lifeline", "https://988lifeline.org/"),
        ("Does asking about suicide and related behaviours induce suicidal ideation? What is the evidence?", "Dazzi et al., Psychological Medicine, 2014", "https://www.cambridge.org/core/product/FCAEE9E5BC840D76CF10AEBECD921AC9"),
        ("Facts about suicide", "Centers for Disease Control and Prevention", "https://www.cdc.gov/suicide/facts/index.html"),
        ("Warning signs of suicide", "NIMH", "https://www.nimh.nih.gov/health/publications/warning-signs-of-suicide")])
def suicide(r):
    return f"""<p class="lede">Suicide is a leading cause of death in the US, and it can be prevented. Most people who are thinking about suicide show some signs, and a caring person who notices and asks can make a real difference.{r(1,4)}</p>
<h2>Warning signs</h2>
<p>Take these seriously, especially if they are new or getting worse:{r(5)}</p>
<ul><li>Talking about wanting to die, being a burden, or having no reason to live</li>
<li>Looking for ways to die, such as searching online or getting a weapon or pills</li>
<li>Talking about feeling trapped or in unbearable pain</li>
<li>Pulling away from people, saying goodbye, giving away belongings</li>
<li>Drinking or using drugs more</li><li>Big mood swings, rage, or sudden calm after a hard time</li></ul>
<h2>How to help: five steps</h2>
<ul><li><b>Ask.</b> Ask directly: "Are you thinking about suicide?" Research shows asking does not put the idea in someone's head.{r(3)}</li>
<li><b>Keep them safe.</b> Put time and distance between the person and any means, such as firearms or stockpiled medicines.</li>
<li><b>Be there.</b> Listen without judging. You don't need the perfect words.</li>
<li><b>Help them connect.</b> Call or text 988 together, or help them reach a licensed professional.</li>
<li><b>Follow up.</b> Check in over the next days and weeks.{r(1,2)}</li></ul>
<h2>Common myths</h2>
{table([
 ("Asking about suicide gives people the idea.", "No. Asking directly is safe and can bring relief."),
 ("People who talk about it won't do it.", "Many people who die by suicide told someone first. Always take it seriously."),
 ("Nothing can stop someone who has decided.", "Suicidal crises often pass. Most people who survive an attempt do not go on to die by suicide."),
 ("It only happens to people with a mental illness.", "Many factors play a part, including loss, money problems, pain and access to lethal means."),
])}
<h2>Taboos that still linger</h2>
<p>In many families, faiths and cultures, suicide is still something people don't talk about, and survivors of loss often grieve in silence. Saying "died by suicide" rather than "committed suicide" treats it as a health crisis, not a crime.</p>
<h2>Where to call</h2>
<p>Call or text <b>988</b>, or chat at 988lifeline.org, any time. If someone is in immediate danger, call <b>911</b>.{r(2)}</p>"""


# ------------------------------------------------------------------ myths and stigma
@topic("myths-and-stigma", "stigma", "Myths, stigma and taboos", "What people still get wrong about mental illness, and why it matters.",
       "Common myths, stigma and taboos about mental illness, and what the research says, with sources.",
       [("Trends in public stigma of mental illness in the US, 1996-2018", "Pescosolido et al., JAMA Network Open, 2021", "https://pmc.ncbi.nlm.nih.gov/articles/PMC8693212/"),
        ("Community violence perpetration and victimization among adults with mental illnesses", "Desmarais et al., American Journal of Public Health, 2014", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4133297/"),
        ("Over a billion people living with mental health conditions; services require urgent scale-up", "World Health Organization, September 2025", "https://www.who.int/news/item/02-09-2025-over-a-billion-people-living-with-mental-health-conditions-services-require-urgent-scale-up"),
        ("Mental illness statistics", "NIMH", "https://www.nimh.nih.gov/health/statistics/mental-illness"),
        ("Mental health fact sheet", "World Health Organization", WHO + "mental-health-strengthening-our-response")])
def stigma(r):
    return f"""<p class="lede">Mental health conditions are common. More than a billion people worldwide live with one, and about 1 in 5 US adults has a mental illness in a given year.{r(3,4)} Yet stigma, the shame and fear attached to them, still keeps many people from getting help.</p>
<h2>Myths that won't go away</h2>
{table([
 ("Mental illness is rare.", "It touches almost every family. About 1 in 5 US adults lives with one in a given year."),
 ("People with mental illness are dangerous.", "Most are not violent. They are much more likely to be victims of violence."),
 ("It's a personal weakness.", "Mental illnesses come from genes, biology, life events and environment, like other health conditions."),
 ("Kids don't get mental illness.", "Half of all lifelong mental illnesses start by age 14, and early help works."),
 ("Therapy is just talking. It doesn't really work.", "Talk therapies are tested in clinical trials and work as well as medicine for many conditions."),
 ("Once you have it, you'll never recover.", "Many people recover fully or manage well and lead full lives."),
], ("Myth", "Fact"))}
<h2>What the research says about stigma</h2>
<p>A study tracking US attitudes over 22 years found that by 2018 stigma toward depression had dropped for the first time, but stigma toward schizophrenia and alcohol dependence had not, and the belief that people with schizophrenia are dangerous had grown.{r(1)} People with serious mental illness are, in fact, far more likely to be harmed by violence than to cause it.{r(2)}</p>
<h2>Taboos people still carry</h2>
<ul><li>Keeping it in the family and not telling anyone outside</li>
<li>"Real men" or "strong" people don't need help</li>
<li>Faith or prayer alone should be enough. Many faith leaders today encourage both spiritual support and medical care.</li>
<li>Taking medicine for the mind is shameful, even though medicine for the body is not</li>
<li>Not speaking of suicide, even after a loss</li></ul>
<h2>How each of us can help</h2>
<ul><li>Use person-first words: "a person with schizophrenia," not "a schizophrenic."</li>
<li>Don't use diagnoses as jokes or insults ("so bipolar," "so OCD," "psycho").</li>
<li>Talk openly about your own mental health if you feel safe to.</li>
<li>Listen without fixing. Ask how you can help.</li>
<li>Treat mental health checkups like any other checkup.</li></ul>"""


def sources_html(srcs):
    return '<h2 id="sources">Sources</h2><ol class="src">' + ''.join(
        f'<li id="s{i}"><a href="{esc(u)}" rel="noopener" target="_blank">{esc(t)}</a>. {esc(w)}.</li>' for i, (t, w, u) in enumerate(srcs, 1)) + '</ol>'


def ref(*n):
    return "<sup>" + ",".join(f'<a href="#s{i}">{i}</a>' for i in n) + "</sup>"


def card(t):
    return (f'<a href="/mental-health/{t["slug"]}/"><img src="/mental-health/img/{t["img"]}.webp" width="480" height="320" alt="" loading="lazy">'
            f'<div><h3>{t["title"]}</h3><p>{t["card"]}</p></div></a>')


HUB_SOURCES = [
    ("Over a billion people living with mental health conditions; services require urgent scale-up", "World Health Organization, September 2025", "https://www.who.int/news/item/02-09-2025-over-a-billion-people-living-with-mental-health-conditions-services-require-urgent-scale-up"),
    ("Mental illness statistics", "NIMH", "https://www.nimh.nih.gov/health/statistics/mental-illness"),
    ("Caring for your mental health", "NIMH", NIMH + "caring-for-your-mental-health"),
    ("Help for mental illnesses", "NIMH", "https://www.nimh.nih.gov/health/find-help"),
    ("FindTreatment.gov", "Substance Abuse and Mental Health Services Administration", "https://findtreatment.gov/"),
    ("988 Suicide & Crisis Lifeline", "988 Lifeline", "https://988lifeline.org/"),
]


def hub_body():
    cards = ''.join(card(t) for t in TOPICS)
    return f"""{CSS}<section class="mh"><a class="crumb" href="/">&larr; Home</a>
<p class="eyebrow" style="display:block;margin-top:18px">Mental health awareness</p><h1>Know the signs. Drop the shame.</h1>
<div class="hero-img"><img src="/mental-health/img/hero.webp" width="1200" height="800" alt="Two friends on a park bench, one listening closely to the other" fetchpriority="high"></div>
<p class="lede">Mental health is health. More than a billion people worldwide live with a mental health condition, and about 1 in 5 US adults has one in a given year.{ref(1,2)} Most can be helped, and the sooner the better.</p>
{CRISIS}{AWARE}
<p>On these pages we explain common conditions in plain words: what each one actually is, the signs to look out for, the myths and taboos people still believe, and what the latest research says. Every claim links to its source, such as the National Institute of Mental Health (NIMH), the World Health Organization (WHO) and peer-reviewed studies.</p>
<h2>Conditions and topics</h2><div class="mhgrid">{cards}</div>
<h2>What our clinics do, and don't do</h2>
<ul><li><b>We do:</b> share awareness, talk openly about how you're doing, notice warning signs, and help you find licensed mental health care.</li>
<li><b>We don't:</b> diagnose mental illness, prescribe psychiatric medicine or provide therapy. Our team are not licensed psychologists or psychiatrists.</li>
<li><b>We never:</b> handle emergencies. For a crisis, call or text 988. For immediate danger, call 911.</li></ul>
<h2>When to get professional help</h2>
<ul><li>Changes in mood, sleep, appetite or thinking that last two weeks or more</li>
<li>Trouble keeping up at work, school or home</li>
<li>Hearing or seeing things others don't, or beliefs that worry family</li>
<li>Using alcohol or drugs to cope</li>
<li>Any thoughts of suicide or self-harm. <b>Get help now: call or text 988.</b></li></ul>
<p>Good places to start: your primary care clinician, a licensed counselor, psychologist or psychiatrist, or FindTreatment.gov.{ref(4,5)}</p>
<h2>Everyday habits that protect your mind</h2>
<p>Sleep, movement, daylight, time with people and less alcohol all support mental health. See our <a href="/prevention/mind/">mind and connection guide</a>.{ref(3)}</p>
{sources_html(HUB_SOURCES)}
{PD}</section>"""


def topic_body(t):
    nav = ''.join(card(o) for o in TOPICS if o["slug"] != t["slug"])
    return f"""{CSS}<article class="mh"><a class="crumb" href="/mental-health/">&larr; Mental health awareness</a>
<h1>{t['title']}</h1>
<div class="hero-img"><img src="/mental-health/img/{t['img']}.webp" width="1200" height="800" alt="" fetchpriority="high"></div>
{CRISIS}{AWARE}
{t['body'](ref)}
{sources_html(t['sources'])}
<h2>More topics</h2><div class="mhgrid">{nav}</div>
{PD}</article>"""


def build_mind(s, page, write, join):
    out = s["_out"]
    write(join(out, "mental-health", "index.html"), page(s, "Mental health awareness | Clearmeadow",
          "Plain, sourced mental health awareness: what depression, anxiety, bipolar disorder, schizophrenia, PTSD and more really are, signs to watch for, myths, stigma and the latest research. Crisis: call or text 988.",
          hub_body(), "/mental-health/"))
    for t in TOPICS:
        write(join(out, "mental-health", t["slug"], "index.html"), page(s, f"{t['title']} | Clearmeadow", t["desc"], topic_body(t), f"/mental-health/{t['slug']}/"))
    return ["/mental-health/"] + [f"/mental-health/{t['slug']}/" for t in TOPICS]


def text():
    """Plain text of all pages, for llms.txt and Glimmer."""
    import re
    parts = []
    for t in TOPICS:
        b = re.sub(r'<sup>.*?</sup>', '', t["body"](ref))
        b = re.sub(r'<(td)[^>]*>', ' | ', b)
        b = re.sub(r'<(li|tr|p|h2|h3|div)[^>]*>', '\n', b)
        b = html.unescape(re.sub(r'<[^>]+>', '', b))
        b = re.sub(r'\n\s*\n+', '\n', b).strip()
        src = '\n'.join(f'- {a} ({w}): {u}' for a, w, u in t["sources"])
        parts.append(f"## {t['title']}\nhttps://clearmeadow.ai/mental-health/{t['slug']}/\n{b}\nSources:\n{src}")
    return "\n\n".join(parts)
