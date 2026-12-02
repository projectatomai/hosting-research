"""Clearmeadow /prevention/ pages: public preventive-care guidance in plain words.

Every page summarizes public guidance (USPSTF, CDC, NIH, HHS and others) in our own words and links the
original. Our text is public domain (CC0). Imported by build.py; edit TOPICS below and re-run build.py,
then tools/research-gen/build.py and tools/visitor-welcome/apply.py.
"""

UPDATED = "December 2026"

EXTRA_CSS = """<style>
.pv{padding:24px 0 56px;max-width:860px}.pv h1{font-size:clamp(36px,5.4vw,58px)}.pv h2{font-size:clamp(24px,3.2vw,32px);margin:44px 0 10px}
.pv h3{font-size:19px;margin:22px 0 6px}.pv p,.pv li{color:var(--mut);font-size:17px}.pv ul{padding-left:22px}.pv li{margin:6px 0}
.pv .crumb{display:inline-block;margin-bottom:6px;font-size:15px;color:var(--mut);text-decoration:none}.pv .crumb:hover{color:var(--fg)}
.pv .tip{background:var(--soft);border-radius:18px;padding:18px 22px;margin:22px 0}.pv .tip p{margin:0;color:var(--fg)}
.pv table{width:100%;border-collapse:collapse;margin:10px 0 18px;font-size:16px}.pv th,.pv td{text-align:left;vertical-align:top;padding:10px 12px;border-bottom:1px solid var(--line)}
.pv th{font-size:13px;text-transform:uppercase;letter-spacing:.08em;color:var(--mut)}.pv td:first-child{font-weight:600;color:var(--fg);width:34%}.pv td{color:var(--mut)}
.pv .src{font-size:15px}.pv .src a{color:var(--a)}.pv .pd{font-size:14px;color:var(--mut);border-top:1px solid var(--line);margin-top:44px;padding-top:18px}
.pvgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin:24px 0}
.pvgrid a{display:block;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:20px 22px;text-decoration:none}
.pvgrid a:hover{border-color:var(--a)}.pvgrid h3{margin:0 0 6px;font-size:19px;color:var(--fg)}.pvgrid p{margin:0;font-size:16px;color:var(--mut)}
ol.top{padding-left:24px}ol.top li{margin:10px 0}ol.top b{color:var(--fg)}
@media (max-width:620px){.pv table,.pv thead,.pv tbody,.pv tr,.pv td,.pv th{display:block}.pv thead{display:none}.pv td{border:0;padding:4px 0}.pv tr{border-bottom:1px solid var(--line);padding:10px 0}.pv td:first-child{width:auto}}
</style>"""

PD = (f'<p class="pd">Our words on this page are public domain (<a href="https://creativecommons.org/publicdomain/zero/1.0/" rel="noopener" target="_blank">CC0</a>). '
      'Copy, print and share them freely. Each linked source belongs to its authors; most US government sources are public domain too. '
      f'This is general health information, not medical advice for you. Guidance changes, so check the linked source. In an emergency, call 911. Updated {UPDATED}.</p>')


def src(*links):
    return '<p class="src">Sources: ' + ' · '.join(f'<a href="{u}" rel="noopener" target="_blank">{t}</a>' for t, u in links) + '</p>'


def table(rows, head=("Who", "What the guidance says")):
    return ('<table><thead><tr>' + ''.join(f'<th>{h}</th>' for h in head) + '</tr></thead><tbody>' +
            ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in rows) + '</tbody></table>')


USPSTF = "https://www.uspreventiveservicestaskforce.org/uspstf/recommendation-topics/uspstf-a-and-b-recommendations"

TOPICS = []  # (slug, title, card text, desc, body html)

# ------------------------------------------------------------------ screenings
TOPICS.append(("screenings", "Screenings by age", "The checks that catch problems early, grouped by who they're for.",
"Preventive screenings recommended by the US Preventive Services Task Force (grade A and B), in plain words.",
f"""<p class="lede">The US Preventive Services Task Force (USPSTF) is an independent panel of national experts who review the evidence on screenings and preventive care. Below are the services it recommends with a grade of A or B, meaning there is good evidence they help. Your own clinician may adjust these for your history.</p>
<div class="tip"><p>Under US law, most health plans must cover USPSTF A and B services with no out-of-pocket charge.</p></div>
<h2>All adults</h2>
{table([
 ("Blood pressure", "Check blood pressure in every adult 18 and older. Confirm high readings outside the clinic, such as at home."),
 ("Depression", "Screen all adults for depression, with a plan in place for follow-up care."),
 ("Anxiety", "Screen adults 64 and younger, including during pregnancy and after birth."),
 ("Unhealthy alcohol use", "Screen adults 18 and older and offer brief counseling when it helps."),
 ("Drug use", "Ask adults 18 and older about unhealthy drug use when accurate diagnosis and care can be offered."),
 ("Tobacco", "Ask every adult about tobacco, advise quitting, and offer counseling and FDA-approved medicines to help quit."),
 ("HIV", "Test everyone 15 to 65 at least once, and younger or older people at increased risk. Offer PrEP medicine to people at high risk."),
 ("Hepatitis C", "Test all adults 18 to 79 at least once."),
 ("Hepatitis B", "Test teens and adults at increased risk."),
 ("Prediabetes and type 2 diabetes", "Screen adults 35 to 70 who have overweight or obesity, and refer people with prediabetes to proven prevention programs."),
 ("Weight", "Offer intensive behavioral programs to adults with a body mass index of 30 or more."),
 ("Heart-healthy eating and activity", "Offer behavioral counseling to adults with heart disease risk factors."),
 ("Statins", "Offer a statin to adults 40 to 75 with at least one heart risk factor and a 10-year heart disease risk of 10% or more."),
 ("Colorectal cancer", "Screen adults 45 to 75. Options include stool tests every year or few years, or colonoscopy every 10 years."),
 ("Lung cancer", "Yearly low-dose CT for adults 50 to 80 with a 20 pack-year smoking history who still smoke or quit within the past 15 years."),
 ("Latent tuberculosis", "Test adults at increased risk."),
 ("Syphilis", "Screen people at increased risk."),
 ("Sexually transmitted infections", "Offer behavioral counseling to sexually active teens and adults at increased risk."),
])}
<h2>Women</h2>
{table([
 ("Breast cancer", "Mammogram every 2 years for women 40 to 74."),
 ("Cervical cancer", "Ages 21 to 29: a Pap test every 3 years. Ages 30 to 65: an HPV test every 5 years, a Pap test every 3 years, or both together every 5 years. Federal guidelines from January 2026 add the option to collect your own HPV sample at ages 30 to 65."),
 ("Chlamydia and gonorrhea", "Screen sexually active women 24 and younger, and older women at increased risk."),
 ("Osteoporosis", "Bone density testing for women 65 and older, and younger women past menopause at increased risk."),
 ("BRCA risk", "Women with a personal or family history of breast, ovarian, tubal or peritoneal cancer should be assessed and, if positive, offered genetic counseling."),
 ("Breast cancer medicines", "Offer risk-reducing medicines to women at increased risk and low risk of side effects."),
 ("Intimate partner violence", "Screen women of reproductive age and connect them with support."),
 ("Folic acid", "Everyone who could become pregnant should take 0.4 to 0.8 mg of folic acid daily to prevent birth defects."),
])}
<h2>Men</h2>
{table([
 ("Abdominal aortic aneurysm", "A one-time ultrasound for men 65 to 75 who have ever smoked."),
 ("Prostate cancer", "Men 55 to 69: a personal decision about PSA testing after talking through the benefits and harms (grade C). The USPSTF recommends against PSA screening at 70 and older."),
])}
<h2>During pregnancy</h2>
{table([
 ("Routine tests", "HIV, syphilis and hepatitis B testing early in pregnancy; Rh(D) blood typing; urine testing for bacteria."),
 ("Gestational diabetes", "Screen at 24 weeks or later."),
 ("Blood pressure", "Check blood pressure at every visit to catch preeclampsia. Low-dose aspirin after 12 weeks for those at high risk."),
 ("Healthy weight gain", "Offer counseling to support healthy weight gain."),
 ("Depression", "Refer people at increased risk of perinatal depression to counseling."),
 ("Breastfeeding", "Support breastfeeding during pregnancy and after birth."),
 ("Tobacco", "Advise quitting and offer behavioral support."),
])}
<h2>Older adults</h2>
{table([
 ("Falls", "Exercise programs for adults 65 and older living at home who are at increased risk of falling."),
 ("Bone health", "Bone density testing for women 65 and older (see above)."),
])}
<h2>Children and teens</h2>
{table([
 ("Vision", "Check vision at least once between ages 3 and 5."),
 ("Teeth", "Fluoride varnish on baby teeth from the first tooth; fluoride supplements from 6 months where the water is low in fluoride."),
 ("Weight", "Children 6 and older with obesity should be offered comprehensive behavioral programs."),
 ("Depression", "Screen teens 12 to 18."),
 ("Anxiety", "Screen children and teens 8 to 18."),
 ("Tobacco", "Education or brief counseling to prevent starting tobacco or vaping."),
 ("Sun safety", "Counsel fair-skinned people aged 6 months to 24 years about limiting UV exposure."),
])}
<h2>What the Task Force advises against</h2>
<p>Prevention also means skipping things that don't help. For example, the USPSTF recommends against taking vitamin E or beta-carotene supplements to prevent heart disease or cancer, and against PSA screening in men 70 and older.</p>
{src(("USPSTF A and B recommendations", USPSTF), ("USPSTF recommendation topics", "https://www.uspreventiveservicestaskforce.org/uspstf/topic_search_results?topic_status=P"), ("HRSA women's preventive services guidelines", "https://www.hrsa.gov/womens-guidelines"), ("HealthCare.gov preventive services", "https://www.healthcare.gov/coverage/preventive-care-benefits/"))}"""))

# ------------------------------------------------------------------ heart and numbers
TOPICS.append(("know-your-numbers", "Know your numbers", "Blood pressure, blood sugar and cholesterol: what the readings mean.",
"What blood pressure, blood sugar and cholesterol numbers mean, and the proven ways to improve them.",
f"""<p class="lede">Heart disease is the leading cause of death in the US, and most of it builds quietly for years. A few simple numbers tell you a lot, long before you feel anything.</p>
<h2>Blood pressure</h2>
{table([("Normal", "Below 120 over below 80"), ("Elevated", "120 to 129 over below 80"), ("High, stage 1", "130 to 139, or 80 to 89"), ("High, stage 2", "140 or higher, or 90 or higher"), ("Get help now", "Above 180 over 120 with chest pain, shortness of breath, weakness or trouble speaking: call 911")], ("Reading", "What it means"))}
<p>Home checks with a validated cuff are a good way to see your true numbers. Sit quietly for five minutes, feet flat, arm supported at heart level.</p>
<h2>Blood sugar</h2>
{table([("Normal", "A1C below 5.7%, fasting glucose below 100 mg/dL"), ("Prediabetes", "A1C 5.7% to 6.4%, fasting glucose 100 to 125"), ("Diabetes", "A1C 6.5% or higher, fasting glucose 126 or higher")], ("Result", "Numbers"))}
<p>About 1 in 3 US adults has prediabetes, and most don't know it. In the large Diabetes Prevention Program trial, people who lost a modest amount of weight and walked about 150 minutes a week cut their risk of type 2 diabetes by 58%, and by 71% for those 60 and older.</p>
<h2>Cholesterol</h2>
<p>A simple blood test shows LDL ("bad") cholesterol, HDL and triglycerides. Adults should be checked every few years starting in young adulthood, more often with risk factors. Your clinician uses these with your age, blood pressure, smoking and diabetes status to estimate your 10-year heart risk.</p>
<h2>What moves the numbers</h2>
<ul><li>Moving more: about 150 minutes a week of brisk activity lowers blood pressure and blood sugar.</li>
<li>Eating more vegetables, fruit, beans, whole grains, nuts and fish, and less salty and highly processed food.</li>
<li>Not smoking. Within a year of quitting, extra heart disease risk drops sharply.</li>
<li>Sleeping 7 or more hours.</li>
<li>Losing even 5% to 7% of body weight if you carry extra weight.</li>
<li>Taking medicines as prescribed when lifestyle changes aren't enough.</li></ul>
{src(("CDC: high blood pressure", "https://www.cdc.gov/high-blood-pressure/about/index.html"), ("CDC: prediabetes", "https://www.cdc.gov/diabetes/prevention-type-2/prediabetes-prevent-type-2.html"), ("CDC: cholesterol", "https://www.cdc.gov/cholesterol/about/index.html"), ("NIH: Diabetes Prevention Program", "https://www.niddk.nih.gov/about-niddk/research-areas/diabetes/diabetes-prevention-program-dpp"), ("NHLBI: heart-healthy living", "https://www.nhlbi.nih.gov/health/heart-healthy-living"))}"""))

# ------------------------------------------------------------------ movement
TOPICS.append(("move", "Move every day", "How much activity helps, for every age.",
"The Physical Activity Guidelines for Americans in plain words, for children, adults, older adults and pregnancy.",
f"""<p class="lede">Regular activity is one of the most powerful things you can do for your health. It lowers the risk of heart disease, stroke, type 2 diabetes, several cancers, depression and dementia, and helps you sleep better. Some is better than none, and every bit counts.</p>
<h2>How much</h2>
{table([
 ("Ages 3 to 5", "Active throughout the day: play, running, climbing."),
 ("Ages 6 to 17", "60 minutes or more a day, mostly moderate to vigorous. Include muscle- and bone-strengthening activity at least 3 days a week."),
 ("Adults", "150 to 300 minutes a week of moderate activity (like brisk walking), or 75 to 150 minutes of vigorous activity (like running), or a mix. Plus muscle strengthening at least 2 days a week."),
 ("Older adults", "The adult amounts as you are able, plus balance training to prevent falls."),
 ("Pregnancy and after birth", "At least 150 minutes a week of moderate activity, if your clinician agrees."),
 ("Chronic conditions or disability", "The adult amounts as you are able. Talk with your clinician about what's safe."),
], ("Who", "Weekly goal"))}
<h2>Easy ways in</h2>
<ul><li>Walk for 10 minutes after meals. Short walks add up and help blood sugar.</li>
<li>Take the stairs, park farther away, walk or bike for short trips.</li>
<li>Do bodyweight moves at home: squats, wall push-ups, lunges, carrying groceries.</li>
<li>Sit less. Stand up and move a little every 30 to 60 minutes.</li>
<li>Find something you enjoy: dancing, gardening, swimming, playing with kids.</li></ul>
<h2>Steps</h2>
<p>A 2022 pooled analysis of 15 studies found that more daily steps were linked with a lower risk of death, leveling off around 6,000 to 8,000 steps a day for adults 60 and older and 8,000 to 10,000 for younger adults.</p>
{src(("Physical Activity Guidelines for Americans, 2nd edition (HHS)", "https://odphp.health.gov/our-work/nutrition-physical-activity/physical-activity-guidelines"), ("CDC: physical activity basics", "https://www.cdc.gov/physical-activity-basics/index.html"), ("Move Your Way (HHS)", "https://odphp.health.gov/moveyourway"))}"""))

# ------------------------------------------------------------------ food
TOPICS.append(("food", "Eat real food", "What the national dietary guidance agrees on.",
"Eating for prevention: the Dietary Guidelines for Americans and the long-standing evidence, in plain words.",
f"""<p class="lede">Food is daily medicine. Across decades of research, the same simple pattern keeps coming out ahead: mostly whole, minimally processed foods, plenty of plants, and little added sugar.</p>
<h2>What the Dietary Guidelines for Americans 2025–2030 say</h2>
<ul><li>Eat whole foods: vegetables and fruit (fresh, frozen, dried or canned), beans, nuts, whole grains, eggs, fish, meat and dairy.</li>
<li>Avoid highly processed packaged foods that are salty or sweet.</li>
<li>Avoid sugar-sweetened drinks such as soda, fruit drinks and energy drinks. No amount of added sugar is considered part of a healthy diet, and young children shouldn't have it at all.</li>
<li>Include protein at every meal.</li>
<li>Choose fiber-rich whole grains over refined grains.</li>
<li>Keep saturated fat to under 10% of daily calories.</li>
<li>Drink less alcohol for better health.</li></ul>
<h2>Patterns with strong evidence</h2>
<p>Mediterranean-style eating (vegetables, fruit, beans, whole grains, olive oil, nuts, fish) has been linked with lower heart disease risk in large trials. The DASH eating plan from the National Heart, Lung, and Blood Institute lowers blood pressure within weeks.</p>
<h2>Simple habits</h2>
<ul><li>Fill half your plate with vegetables and fruit.</li>
<li>Drink water as your main drink.</li>
<li>Cook at home when you can, and read labels for added sugar and sodium.</li>
<li>Eat slowly and stop when you're comfortably full.</li>
<li>Keep fruit, nuts and cut vegetables easy to grab.</li></ul>
<div class="tip"><p>Supplements don't replace food. Most healthy adults don't need them, though folic acid before and during pregnancy, and vitamin B12 for some older adults and vegans, are common exceptions. Ask your clinician.</p></div>
{src(("Dietary Guidelines for Americans", "https://www.dietaryguidelines.gov/"), ("HHS fact sheet, January 2026", "https://www.hhs.gov/press-room/fact-sheet-historic-reset-federal-nutrition-policy.html"), ("NHLBI: DASH eating plan", "https://www.nhlbi.nih.gov/education/dash-eating-plan"), ("NIH Office of Dietary Supplements", "https://ods.od.nih.gov/"))}"""))

# ------------------------------------------------------------------ sleep
TOPICS.append(("sleep", "Sleep enough", "How much sleep each age needs, and how to get it.",
"How much sleep children, teens and adults need, why it matters, and habits that help, from CDC and NIH.",
f"""<p class="lede">Sleep is when your body repairs itself. Too little sleep over time is linked with heart disease, type 2 diabetes, obesity, depression and accidents. About a third of US adults regularly get less than they need.</p>
<h2>How much</h2>
{table([("Babies 4 to 12 months", "12 to 16 hours, naps included"), ("Ages 1 to 2", "11 to 14 hours, naps included"), ("Ages 3 to 5", "10 to 13 hours, naps included"), ("Ages 6 to 12", "9 to 12 hours"), ("Ages 13 to 18", "8 to 10 hours"), ("Adults", "7 or more hours")], ("Age", "Per 24 hours"))}
<h2>Habits that help</h2>
<ul><li>Keep the same bedtime and wake time, weekends too.</li>
<li>Get daylight in the morning.</li>
<li>Keep your bedroom dark, quiet and cool.</li>
<li>Put screens away before bed.</li>
<li>Skip caffeine late in the day, and large meals and alcohol before bed.</li>
<li>Be active during the day.</li></ul>
<div class="tip"><p>Loud snoring, gasping in your sleep or heavy daytime sleepiness can be signs of sleep apnea, which is common and treatable. Mention it at your next visit.</p></div>
{src(("CDC: about sleep", "https://www.cdc.gov/sleep/about/index.html"), ("NHLBI: sleep deprivation", "https://www.nhlbi.nih.gov/health/sleep-deprivation"), ("NHLBI: sleep apnea", "https://www.nhlbi.nih.gov/health/sleep-apnea"))}"""))

# ------------------------------------------------------------------ mind
TOPICS.append(("mind", "Mind and connection", "Stress, mood and the health power of other people.",
"Mental health, stress and social connection as part of prevention, with public guidance from NIMH, CDC and the US Surgeon General.",
f"""<p class="lede">Whole-person care means your mind and your relationships count as much as your blood pressure. Mental health conditions are common and treatable, and strong social ties are one of the best predictors of a long life.</p>
<h2>Connection is health</h2>
<p>The 2023 US Surgeon General's advisory on loneliness found that social disconnection raises the risk of heart disease, stroke, dementia, depression and early death. A major 2010 review of 148 studies found people with stronger social relationships had about 50% better odds of survival over the study periods.</p>
<ul><li>Make time for people every week: a call, a walk, a shared meal.</li>
<li>Join something: a class, a faith or volunteer group, a team.</li>
<li>Put the phone down when you're with others.</li>
<li>Check in on a neighbor or friend who lives alone.</li></ul>
<h2>Everyday mental health</h2>
<ul><li>Move, sleep and eat well. All three affect mood.</li>
<li>Spend time outside.</li>
<li>Try slow breathing, stretching or quiet time to lower stress.</li>
<li>Limit alcohol, which worsens anxiety and sleep.</li>
<li>Notice changes that last more than two weeks: sadness, loss of interest, trouble sleeping, hopelessness. Ask for a screening.</li></ul>
<div class="tip"><p>If you or someone you know is in crisis or thinking about suicide, call or text 988 to reach the 988 Suicide &amp; Crisis Lifeline, any time.</p></div>
{src(("US Surgeon General: our epidemic of loneliness and isolation (2023)", "https://www.hhs.gov/sites/default/files/surgeon-general-social-connection-advisory.pdf"), ("NIMH: caring for your mental health", "https://www.nimh.nih.gov/health/topics/caring-for-your-mental-health"), ("CDC: about mental health", "https://www.cdc.gov/mental-health/about/index.html"), ("988 Lifeline", "https://988lifeline.org/"))}"""))

# ------------------------------------------------------------------ vaccines
TOPICS.append(("vaccines", "Vaccines", "Protection that lasts, and where to check the current schedule.",
"Vaccines as preventive care, with the official CDC schedules and the vaccines long recommended for adults.",
f"""<p class="lede">Vaccines prevent serious illness for people of every age. Federal vaccine recommendations changed several times in 2025 and 2026, and some changes are under court review, so always check the current official schedule and talk it over with your clinician.</p>
<h2>Long-standing adult recommendations</h2>
{table([
 ("Flu", "Every year for everyone 6 months and older."),
 ("Tetanus, diphtheria, whooping cough", "One Tdap dose, then a Td or Tdap booster every 10 years, and Tdap during each pregnancy."),
 ("Shingles", "Two doses of recombinant shingles vaccine at 50 and older."),
 ("Pneumococcal", "Adults 50 and older, and younger adults with certain conditions."),
 ("RSV", "One dose for adults 75 and older, and for adults 50 to 74 at increased risk."),
 ("HPV", "Routine at ages 11 to 12, and through age 26 if not already vaccinated. Prevents most cervical cancers."),
 ("Hepatitis B", "Adults 19 to 59, and older adults with risk factors."),
 ("Measles, mumps, rubella", "Adults born in 1957 or later without proof of immunity."),
], ("Vaccine", "Who"))}
<p>A Swedish study of 1.7 million girls and women found that HPV vaccination before age 17 was linked with an 88% lower rate of invasive cervical cancer.</p>
<h2>Children</h2>
<p>Children's vaccines protect against measles, whooping cough, polio and other diseases that used to fill hospitals. Use the official schedule below and your child's clinician to stay on track.</p>
{src(("CDC: adult immunization schedule", "https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html"), ("CDC: child and adolescent schedule", "https://www.cdc.gov/vaccines/hcp/imz-schedules/child-adolescent-age.html"), ("Congressional Research Service: changes to CDC vaccine recommendations in 2025 and 2026", "https://www.congress.gov/crs-product/IN12684"), ("Vaccines.gov: find a vaccine", "https://www.vaccines.gov/"))}"""))

# ------------------------------------------------------------------ habits and safety
TOPICS.append(("habits", "Everyday protection", "Tobacco, alcohol, sun, teeth and staying safe.",
"Quitting tobacco, cutting back on alcohol, sun safety, oral health and injury prevention, from public health guidance.",
f"""<p class="lede">Some of the biggest wins in prevention are habits: what you skip, what you protect, and small routines that add up over a lifetime.</p>
<h2>Tobacco and vaping</h2>
<p>Smoking is still the leading preventable cause of death in the US. A large 2013 study found that people who quit before age 40 avoid about 90% of the extra risk of dying from smoking. It's never too late: benefits start within days.</p>
<p>Free help: call 1-800-QUIT-NOW or visit smokefree.gov. Counseling plus medicine works best.</p>
<h2>Alcohol</h2>
<p>Less is better. Alcohol is linked with several cancers, liver disease, high blood pressure, injuries and depression. Don't drink if you're pregnant, under 21, driving or taking medicines that interact. Free, confidential help is available 24/7 from the SAMHSA National Helpline at 1-800-662-4357.</p>
<h2>Sun</h2>
<ul><li>Use broad-spectrum sunscreen SPF 15 or higher, and reapply every two hours outside.</li><li>Wear a hat, sunglasses and long sleeves; seek shade at midday.</li><li>Skip tanning beds.</li></ul>
<h2>Teeth and gums</h2>
<ul><li>Brush twice a day with fluoride toothpaste and clean between teeth daily.</li>
<li>Cut down on sugary drinks and snacks.</li>
<li>Chewing sugar-free gum after meals boosts saliva, which helps wash away food and neutralize acids.</li>
<li>Get regular dental checkups. Gum disease is linked with heart disease and diabetes.</li></ul>
<h2>Staying safe</h2>
<ul><li>Wear a seat belt every ride, use the right car seat for kids, and never drive impaired or distracted.</li>
<li>Test smoke and carbon monoxide alarms monthly.</li>
<li>Store medicines and any firearms locked and out of children's reach.</li>
<li>Prevent falls at home: good lighting, grab bars, no loose rugs, and strength and balance exercise.</li>
<li>Wear a helmet when biking.</li>
<li>Wash your hands often to avoid getting and spreading illness.</li></ul>
{src(("CDC: smoking and tobacco", "https://www.cdc.gov/tobacco/index.html"), ("Smokefree.gov", "https://smokefree.gov/"), ("CDC: alcohol use", "https://www.cdc.gov/alcohol/index.html"), ("SAMHSA National Helpline", "https://www.samhsa.gov/find-help/helplines/national-helpline"), ("CDC: sun safety", "https://www.cdc.gov/skin-cancer/sun-safety/index.html"), ("CDC: oral health", "https://www.cdc.gov/oral-health/index.html"), ("CDC: STEADI fall prevention", "https://www.cdc.gov/steadi/index.html"), ("CDC: injury prevention", "https://www.cdc.gov/injury/index.html"))}"""))


TOP_TEN = [
 ("Don't smoke or vape.", "If you do, quitting at any age adds years."),
 ("Move every day.", "Aim for 150 minutes a week, plus strength work twice a week."),
 ("Eat mostly whole foods.", "Plenty of plants, little added sugar, few highly processed foods."),
 ("Sleep 7 or more hours.", "Same schedule every day."),
 ("Know your numbers.", "Blood pressure, blood sugar, cholesterol and weight."),
 ("Get your screenings.", "Cancer, diabetes, depression and more, at the right ages."),
 ("Stay up to date on vaccines.", "Check the current schedule each year."),
 ("Drink less alcohol.", "Less is better for health."),
 ("Stay connected.", "Time with people protects your heart and mind."),
 ("Protect yourself every day.", "Seat belts, sunscreen, smoke alarms and safe storage."),
]


def hub_body():
    cards = ''.join(f'<a href="/prevention/{s}/"><h3>{t}</h3><p>{c}</p></a>' for s, t, c, _, _ in TOPICS)
    top = ''.join(f'<li><b>{a}</b> {b}</li>' for a, b in TOP_TEN)
    return f"""{EXTRA_CSS}<section class="pv"><a class="crumb" href="/">&larr; Home</a>
<p class="eyebrow" style="display:block;margin-top:18px">Preventive care</p><h1>Stay well, not just get well.</h1>
<p class="lede">Clearmeadow is planned as a holistic clinic: we look at the whole person, including body, mind, sleep, food, movement and relationships, and we put prevention first. Here is the best public guidance we could find, in plain words, free for anyone to use and share.</p>
<p>"Holistic" here means whole-person care grounded in evidence. Everything on these pages comes from public health agencies and peer-reviewed research, and every source is linked.</p>
<div class="pvgrid">{cards}<a href="/research/"><h3>The research</h3><p>The studies behind prevention, summarized and linked.</p></a></div>
<h2>Ten things that matter most</h2><ol class="top">{top}</ol>
{PD}</section>"""


def topic_body(slug, title, body):
    nav = ''.join(f'<a href="/prevention/{s}/"><h3>{t}</h3><p>{c}</p></a>' for s, t, c, _, _ in TOPICS if s != slug)
    return f"""{EXTRA_CSS}<section class="pv"><a class="crumb" href="/prevention/">&larr; Preventive care</a>
<h1 style="margin-top:18px">{title}</h1>
{body}
<h2>More guides</h2><div class="pvgrid">{nav}</div>
{PD}</section>"""


def build_prevention(s, page, write, join):
    out = s["_out"]
    write(join(out, "prevention", "index.html"), page(s, "Preventive care | Clearmeadow",
          "Free, public preventive-care guidance: screenings, heart health, movement, food, sleep, mental health, vaccines and everyday protection.",
          hub_body(), "/prevention/"))
    for slug, title, _, desc, body in TOPICS:
        write(join(out, "prevention", slug, "index.html"), page(s, f"{title} | Clearmeadow", desc, topic_body(slug, title, body), f"/prevention/{slug}/"))
    return ["/prevention/"] + [f"/prevention/{t[0]}/" for t in TOPICS]


def glimmer_text():
    """Plain-text version of all guides, for Glimmer and llms.txt."""
    import re, html as h
    parts = []
    for slug, title, card, desc, body in TOPICS:
        t = re.sub(r'<(td)[^>]*>', ' | ', body)
        t = re.sub(r'<(li|tr|p|h2|h3|div)[^>]*>', '\n', t)
        t = h.unescape(re.sub(r'<[^>]+>', '', t))
        t = re.sub(r'\n\s*\n+', '\n', t).strip()
        parts.append(f"## {title}\nhttps://clearmeadow.ai/prevention/{slug}/\n{t}")
    return "\n\n".join(parts)
