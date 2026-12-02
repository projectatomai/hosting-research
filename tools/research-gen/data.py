# Public research shown on each site's /research/ page.
# Rules: summarize in our own words, link the original, no prices/money, no medical or legal advice,
# no mentions of other brands we run. Each entry: (title, source, year, url, summary).

SITES = {}

SITES['brightiris.ai'] = dict(
  intro="We are an eye-health research group. These are the studies and official sources behind our pages on daily eye habits, going without glasses, eye exercises and medicines that affect the eyes, summarized in our own words. Our summaries are public domain (CC0); each study belongs to its authors.",
  items=[
    ('A systematic review of the applicability and efficacy of eye exercises', 'Rawstron, Burley and Elder, J Pediatr Ophthalmol Strabismus', '2005', 'https://pubmed.ncbi.nlm.nih.gov/15825744/', 'Reviewing the published studies, the authors found no clear scientific evidence that eye exercises improve eyesight or refractive errors such as nearsightedness.'),
    ('Vision training not proven to make vision sharper', 'American Academy of Ophthalmology', '', 'https://www.aao.org/eye-health/tips-prevention/vision-training-not-proven-to-make-vision-sharper', 'An AAO task force looked at vision-training programs sold to improve eyesight and found no good evidence that they reduce nearsightedness, farsightedness or astigmatism.'),
    ('Undercorrection of myopia enhances rather than inhibits myopia progression', "Chung, Mohidin and O'Leary, Vision Research", '2002', 'https://pubmed.ncbi.nlm.nih.gov/12445849/', 'In a two-year trial, children given deliberately weaker glasses became more nearsighted than children given full-strength glasses.'),
    ('The possible effect of undercorrection on myopic progression in children', 'Adler and Millodot, Clinical and Experimental Optometry', '2006', 'https://pubmed.ncbi.nlm.nih.gov/16907670/', 'Under-correcting nearsighted children did not slow their myopia compared with full correction.'),
    ('Role of un-correction, under-correction and over-correction of myopia as a strategy for slowing myopic progression', 'Logan and Wolffsohn, Clinical and Experimental Optometry', '2020', 'https://pubmed.ncbi.nlm.nih.gov/31854025/', 'A review of the research concluded that leaving myopia uncorrected or under-corrected is not a reliable way to slow it.'),
    ('Randomized clinical trial of treatments for symptomatic convergence insufficiency in children', 'Convergence Insufficiency Treatment Trial Group, Archives of Ophthalmology', '2008', 'https://pubmed.ncbi.nlm.nih.gov/18852411/', 'In this NIH-funded trial, office-based vision therapy with home exercises worked far better than pencil push-ups or placebo for children whose eyes struggle to work together up close.'),
    ('Non-surgical interventions for convergence insufficiency', 'Scheiman et al., Cochrane', '2011', 'https://pubmed.ncbi.nlm.nih.gov/21412896/', 'A Cochrane review found that office-based vergence and focusing exercises are the best-supported treatment for convergence insufficiency.'),
    ("Reduced daily eye patching effectively treats childhood's most common eye disorder", 'National Eye Institute', '', 'https://www.nei.nih.gov/about/news-and-events/news/reduced-daily-eye-patching-effectively-treats-childhoods-most-common-eye-disorder', 'NIH trials showed that patching the stronger eye a few hours a day improves vision in children with lazy eye (amblyopia).'),
    ('Effect of time spent outdoors at school on the development of myopia', 'He et al., JAMA', '2015', 'https://jamanetwork.com/journals/jama/article-abstract/2441261', 'In a randomized trial in Guangzhou schools, adding an extra 40 minutes of outdoor time each school day lowered the number of children who became short-sighted over three years.'),
    ('Myopia prevention and outdoor light intensity in a school-based cluster randomized trial', 'Wu et al., Ophthalmology', '2018', 'https://pubmed.ncbi.nlm.nih.gov/29371008/', 'In Taiwan, more time outdoors, especially in bright light, slowed the onset and progression of nearsightedness in schoolchildren.'),
    ('Interventions for myopia control in children: a living systematic review and network meta-analysis', 'Cochrane', '2025', 'https://pubmed.ncbi.nlm.nih.gov/39945354/', 'An ongoing Cochrane review finds that treatments such as low-dose atropine drops and special myopia-control lenses slow nearsightedness in children.'),
    ('Laptop tips', 'Cornell University Ergonomics Web', '', 'https://ergo.human.cornell.edu/culaptoptips.html', "Explains why a laptop's joined screen and keyboard force a poor posture, and recommends a separate keyboard and mouse with the screen raised, or a full desktop setup for long work."),
    ('Computer workstations evaluation checklist', 'U.S. Occupational Safety and Health Administration (OSHA)', '', 'https://www.osha.gov/etools/computer-workstations/checklists/evaluation', 'A checklist for screen height, viewing distance, keyboard and mouse position and glare at a computer workstation.'),
    ('Differences in posture kinematics between using a tablet, a laptop, and a desktop computer in sitting and in standing', 'Work', '2018', 'https://pubmed.ncbi.nlm.nih.gov/30373975/', 'Measured head and neck posture across devices and found more forward bending with tablets and laptops than with a desktop computer.'),
    ('Notebook computer use on a desk, lap and lap support: effects on posture, performance and comfort', 'Ergonomics', '2010', 'https://pubmed.ncbi.nlm.nih.gov/20069483/', 'Found that where a laptop sits changes head, neck and wrist posture, with low screens leading to more neck bending.'),
    ('Computers, digital devices and eye strain', 'American Academy of Ophthalmology', '', 'https://www.aao.org/eye-health/diseases/computer-usage', "We blink less at screens. The 20-20-20 habit, good lighting and keeping screens at arm's length ease strain and dryness, though they don't change a prescription."),
    ('Lutein + zeaxanthin and omega-3 fatty acids for age-related macular degeneration (AREDS2)', 'AREDS2 Research Group, JAMA', '2013', 'https://pubmed.ncbi.nlm.nih.gov/23644932/', 'A large NIH trial refined the vitamin formula that slows late macular degeneration in people already at risk. Adding omega-3 did not help.'),
    ('A review of drug-induced acute angle closure glaucoma for non-ophthalmologists', 'Yang et al., Qatar Medical Journal', '2015', 'https://pubmed.ncbi.nlm.nih.gov/26535174/', 'Lists common medicines, including anticholinergics, antihistamines, antidepressants and topiramate, that can trigger angle-closure glaucoma in people with narrow angles.'),
    ('Systemic medications and their ocular side effects', 'Review in PMC', '2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11692015/', 'A broad review of how medicines taken by mouth or injection can affect focusing, dryness, eye pressure, the retina and the optic nerve.'),
    ('Ocular adverse effects associated with systemic medications', 'Santaella and Fraunfelder, Drugs', '2007', 'https://pubmed.ncbi.nlm.nih.gov/17209665/', 'A widely cited review of eye side effects from medicines including amiodarone, isotretinoin, anti-seizure drugs and erectile dysfunction drugs.'),
    ('Drug-induced ocular disorders', 'Li et al., Drug Safety', '2008', 'https://pubmed.ncbi.nlm.nih.gov/18217789/', 'A review of eye side effects from common drugs, including sedatives and digoxin, and how they are recognized.'),
    ('Topiramate prescribing information', 'U.S. National Library of Medicine, DailyMed', '', 'https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=5d9b2c1d-565e-4c43-96ef-e5cd2593d0a8', 'The official label warns of acute myopia and secondary angle-closure glaucoma, usually within the first month of use.'),
    ('Steroid-induced glaucoma', 'StatPearls, NCBI Bookshelf', '', 'https://pubmed.ncbi.nlm.nih.gov/28613653/', 'Explains how long-term corticosteroids, from pills to eye drops, can raise eye pressure and lead to glaucoma.'),
    ('The effects of intranasal, inhaled and systemic glucocorticoids on intraocular pressure', 'Literature review in PMC', '2022', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8999749/', 'Reviews how steroid inhalers, nasal sprays and pills affect eye pressure.'),
    ('Recommendations on screening for chloroquine and hydroxychloroquine retinopathy (2016 revision)', 'Marmor et al., American Academy of Ophthalmology', '2016', 'https://pubmed.ncbi.nlm.nih.gov/26992838/', 'Recommends a baseline eye exam and yearly screening after five years of hydroxychloroquine use to catch retinal damage early.'),
    ('Toxic optic neuropathies: an updated review', 'Acta Ophthalmologica', '2015', 'https://pubmed.ncbi.nlm.nih.gov/25159832/', 'Covers medicines such as ethambutol and amiodarone that can damage the optic nerve.'),
    ('Intraoperative floppy iris syndrome associated with tamsulosin', 'Chang and Campbell, J Cataract Refract Surg', '2005', 'https://pubmed.ncbi.nlm.nih.gov/15899440/', 'First described how tamsulosin can make the iris floppy during cataract surgery, which is why surgeons ask about it.'),
    ('PRAC concludes eye condition NAION is a very rare side effect of semaglutide medicines', 'European Medicines Agency', '2025', 'https://www.ema.europa.eu/en/news/prac-concludes-eye-condition-naion-very-rare-side-effect-semaglutide-medicines-ozempic-rybelsus-wegovy', 'European regulators concluded that a sudden optic nerve stroke (NAION) is a very rare side effect of Ozempic, Wegovy and Rybelsus.'),
    ('World report on vision', 'World Health Organization', '2019', 'https://www.who.int/publications/i/item/9789241516570', 'At least 2.2 billion people live with a vision problem, and about a billion of those cases could have been prevented or have not yet been addressed, often for lack of a simple eye exam.'),
  ])

SITES['brightpatchstories.com'] = dict(
  intro="We are making warm, hopeful stories. Here is the public research on why reading together, and reading for joy, matters so much.",
  items=[
    ("Literacy promotion: an essential component of primary care pediatric practice", "American Academy of Pediatrics, Pediatrics", "2014", "https://pubmed.ncbi.nlm.nih.gov/24962987/",
     "The AAP asked pediatricians to encourage parents to read aloud to children from infancy, because shared reading builds language, early literacy and the bond between parent and child."),
    ("AAP promotes shared reading starting in infancy", "American Academy of Pediatrics", "2024", "https://www.aap.org/en/news-room/news-releases/aap/2024/american-academy-of-pediatrics-promotes-shared-reading-starting-in-infancy-as-a-positive-parenting-practice-with-lifelong-benefits/",
     "An updated AAP statement describes shared reading as a positive parenting practice with benefits that reach past literacy, including emotional connection and healthy relationships."),
    ("Beyond literacy: shared reading starting in infancy offers lifelong benefits", "HealthyChildren.org (AAP)", "2024", "https://www.healthychildren.org/English/news/Pages/beyond-literacy-shared-reading-starting-in-infancy-offers-lifelong-benefits.aspx",
     "A parent-friendly summary of why a few minutes of reading together every day helps children feel safe, talk more and learn to love books."),
    ("Does reading a single passage of literary fiction really improve theory of mind?", "Panero et al., Journal of Personality and Social Psychology", "2016", "https://pubmed.ncbi.nlm.nih.gov/27642659/",
     "A careful replication found that reading one short story does not instantly make people better at reading others' feelings. Lifelong reading habits may still matter, which is why we care about stories children return to again and again."),
  ])

SITES['calendarley.ai'] = dict(
  intro="We are building a calm calendar. Here is the public research on planning, time and follow-through that shapes how we think about it.",
  items=[
    ("Implementation intentions and goal achievement: a meta-analysis", "Gollwitzer and Sheeran, Advances in Experimental Social Psychology", "2006", "https://www.socmot.uni-konstanz.de/publications/implementation-intentions-and-goal-achievement-meta-analysis-effects-and-processes",
     "Across 94 studies, people who decided in advance when and where they would act (\"if it is 7 am, I will walk\") reached their goals far more often than people who only set the goal."),
    ("Implementation intentions", "National Cancer Institute, Behavioral Research Program", "", "https://cancercontrol.cancer.gov/brp/research/constructs/implementation-intentions",
     "A public research summary explaining how simple if-then plans help people turn intentions into action, from health habits to everyday tasks."),
    ("Exploring the planning fallacy", "Buehler, Griffin and Ross, Journal of Personality and Social Psychology", "1994", "https://bear.warrington.ufl.edu/brenner/mar7588/Papers/buehler-et-al-1994.pdf",
     "People reliably underestimate how long their own tasks will take, even when they remember past delays. Leaving honest buffers in a calendar is one of the simplest fixes."),
    ("Checking email less frequently reduces stress", "Kushlev and Dunn, Computers in Human Behavior (UBC summary)", "2015", "https://psych.ubc.ca/news/checking-your-email-less-can-help-reduce-stress-new-study-by-phd-candidate-kostadin-kushlev/",
     "When people batched their email into a few checks a day instead of checking constantly, they felt less stressed. Fewer interruptions leave more room for the day you planned."),
  ])

SITES['carryspan.ai'] = dict(
  intro="We are planning door-to-door shipping, ocean and air freight, starting with Costa Rica. These are the public sources we study to plan routes honestly.",
  items=[
    ("Review of Maritime Transport 2024", "UNCTAD", "2024", "https://unctad.org/publication/review-maritime-transport-2024",
     "The UN's yearly review of world shipping tracks cargo volumes, port performance and the effect of chokepoints. The 2024 edition focused on disruption in the Red Sea and the Panama Canal and how longer routes ripple into delays."),
    ("Logistics Performance Index 2023", "World Bank", "2023", "https://lpi.worldbank.org/report",
     "The World Bank compares how easily goods move through 139 countries. A key finding is that reliability, not raw speed, drives good logistics, and that most delays happen in ports and at borders rather than at sea."),
    ("Moín Container Terminal", "APM Terminals", "", "https://www.apmterminals.com/en/moin",
     "Costa Rica's deep-water container terminal on the Caribbean coast near Limón opened in 2019 and handles large ships and refrigerated cargo such as bananas and pineapples, connecting the country with Europe, North America and Asia."),
    ("Moín Container Terminal reaches one million TEUs", "APM Terminals", "2019", "https://www.apmterminals.com/en/news/news-releases/2019/191213-moin-container-terminal-reaches-1-million-te-us",
     "Within its first year the terminal moved a million twenty-foot container units, a sign of how much of Costa Rica's trade now runs through one modern port."),
    ("2023 IMO Strategy on Reduction of GHG Emissions from Ships", "International Maritime Organization", "2023", "https://www.imo.org/en/OurWork/Environment/Pages/2023-IMO-Strategy-on-Reduction-of-GHG-Emissions-from-Ships.aspx",
     "Shipping nations agreed to reach net-zero greenhouse gas emissions from international shipping by or around 2050, with checkpoints in 2030 and 2040. Any new shipping service should plan for cleaner fuels from the start."),
  ])

SITES['chewandrinse.com'] = dict(
  intro="We recommend chewing sugar-free gum for about 20 minutes after every meal, snack and sweet drink, alongside brushing with fluoride toothpaste and cleaning between teeth. These are the studies and official sources behind that advice, including the cautions, summarized in our own words.",
  items=[
    ("A systematic review and meta-analysis of the role of sugar-free chewing gum in dental caries", "Newton et al., JDR Clinical & Translational Research (King's College London summary)", "2020", "https://www.kcl.ac.uk/news/chewing-sugar-free-gum-could-help-reduce-tooth-decay",
     "Pooling trials from around the world, researchers found that people who chewed sugar-free gum developed about 28 percent fewer new cavities than people who did not."),
    ("A systematic review and meta-analysis of the role of sugar-free chewing gum on plaque quantity in the oral cavity", "Frontiers in Oral Health", "2022", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9006880/",
     "Across the trials reviewed, chewing sugar-free gum reduced the amount of plaque on teeth compared with not chewing, though the studies varied a lot in design."),
    ("Sugar-free chewing gum and dental caries: a systematic review", "Mickenautsch et al., Journal of Applied Oral Science", "2007", "https://www.scielo.br/j/jaos/a/HShK55JTbdBdRdYYjrWKSVb/?lang=en",
     "An earlier review of clinical trials concluded that chewing sugar-free gum has a cavity-preventing effect, and called for better-designed trials to measure how large it is."),
    ("The impact of polyol-containing chewing gums on dental caries: a systematic review of original randomized controlled trials and observational studies", "Deshpande and Jadad, Journal of the American Dental Association", "2008", "https://pubmed.ncbi.nlm.nih.gov/19047666/",
     "Reviewing randomized trials and observational studies, the authors found that gum sweetened with xylitol or sorbitol lowers cavities compared with no gum."),
    ("Effects of nine different chewing-gums and lozenges on salivary flow rate and pH", "Dawes and Macpherson, Caries Research", "1992", "https://pubmed.ncbi.nlm.nih.gov/1628291/",
     "Gums and lozenges raised saliva flow sharply, especially in the first minutes, and the extra saliva raised its pH, which helps neutralize the acid that dissolves enamel."),
    ("A concise review of chewing gum as an anti-cariogenic agent", "Review in PMC", "2023", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10299855/",
     "Summarizes how chewing gum fights cavities: more saliva, faster acid clearance, delivery of helpful ingredients such as xylitol or calcium, and mechanical cleaning."),
    ("Chewing gum", "American Dental Association", "", "https://www.ada.org/resources/ada-library/oral-health-topics/chewing-gum",
     "The ADA explains that chewing sugar-free gum for 20 minutes after meals can help prevent tooth decay, and that gums carrying the ADA Seal have shown evidence of safety and effectiveness. It adds that gum does not replace brushing and cleaning between teeth."),
    ("Quantification and qualification of bacteria trapped in chewed gum", "Wessel et al., PLoS One", "2015", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4300184/",
     "Each piece of gum chewed for up to 10 minutes trapped about 100 million bacteria, which are removed from the mouth when the gum is thrown away. The study was funded in part by a gum maker."),
    ("The effect of saliva on dental caries", "Stookey, Journal of the American Dental Association", "2008", "https://pubmed.ncbi.nlm.nih.gov/18595200/",
     "Explains how saliva protects teeth: it washes away food, buffers acid and supplies the calcium and phosphate that rebuild early weak spots in enamel."),
    ("The effect of chewing sugar-free gum after meals on clinical caries incidence", "Journal of the American Dental Association", "1998", "https://pubmed.ncbi.nlm.nih.gov/9818584/",
     "In a two-year trial, children who chewed sugar-free gum after meals developed fewer new cavities than children who did not chew gum."),
    ("Does chewing sucrose-free chewing gum after meals reduce the development of carious lesions?", "Medical Journal of Australia", "2005", "https://www.mja.com.au/journal/2005/182/2/does-chewing-sucrose-free-chewing-gum-after-meals-reduce-development-carious",
     "An evidence summary for doctors that looked at the trials of chewing sugar-free gum after meals and found they support a reduction in new cavities."),
    ("Xylitol-containing products for preventing dental caries in children and adults", "Riley et al., Cochrane", "2015", "https://pubmed.ncbi.nlm.nih.gov/25809586/",
     "A Cochrane review found low-quality evidence that fluoride toothpaste with xylitol may reduce cavities in children more than fluoride toothpaste alone, and not enough evidence to say other xylitol products beat regular sugar-free options."),
    ("Mutans streptococci dose response to xylitol chewing gum", "Milgrom et al., BMC Oral Health", "2006", "https://link.springer.com/article/10.1186/1472-6831-6-6",
     "Adults who chewed xylitol gum had fewer of the main cavity-causing bacteria at daily doses of about 6 to 10 grams, spread across the day, with little extra effect at higher doses."),
    ("Sugar alcohols: what is the evidence for caries-preventive and caries-therapeutic effects?", "Caries Research", "2004", "https://pubmed.ncbi.nlm.nih.gov/15153702/",
     "A review of xylitol, sorbitol and similar sweeteners concluded that sugar-free gum helps mainly by stimulating saliva, and that any special effect of xylitol over sorbitol is not firmly proven."),
    ("The anticariogenic effect of sugar-free gum containing CPP-ACP nanocomplexes on approximal caries", "Morgan et al., Caries Research", "2008", "https://findanexpert.unimelb.edu.au/scholarlywork/298976-the-anticariogenic-effect-of-sugar-free-gum-containing-cpp-acp-nanocomplexes-on-approximal-caries-determined-using-digital-bitewing-radiography",
     "In a two-year trial in Australian teenagers, sugar-free gum with added milk-derived calcium phosphate (CPP-ACP) slowed early decay between back teeth more than the same gum without it."),
    ("The effect of chewing sugar-free gum on gastro-esophageal reflux", "Moazzez et al., Journal of Dental Research", "2005", "https://pubmed.ncbi.nlm.nih.gov/16246942/",
     "In people with reflux, chewing sugar-free gum after a meal lowered acid in the esophagus, likely because swallowing more saliva washes acid back down."),
    ("Chewing gum for postoperative recovery of gastrointestinal function", "Short et al., Cochrane", "2015", "https://pubmed.ncbi.nlm.nih.gov/25914904/",
     "Across many trials, chewing gum after abdominal surgery was linked with the gut starting to work again a little sooner, with no sign of harm."),
    ("A systematic review of the effects of polyols on gastrointestinal health and irritable bowel syndrome", "Lenhart and Chey, Advances in Nutrition", "2017", "https://pubmed.ncbi.nlm.nih.gov/28710145/",
     "Sugar alcohols such as sorbitol and xylitol are only partly absorbed. In larger amounts they can cause gas, bloating and loose stools, and people with irritable bowel syndrome are more sensitive."),
    ("Severe weight loss caused by chewing gum", "Bauditz et al., BMJ", "2008", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2190242/",
     "Doctors described two patients whose chronic diarrhea and weight loss came from eating a large amount of sorbitol every day from sugar-free gum and sweets, and cleared up when they cut back. A reminder that moderation matters."),
    ("Fluoride toothpastes of different concentrations for preventing dental caries", "Walsh et al., Cochrane", "2019", "https://www.cochrane.org/CD007868",
     "A large Cochrane review confirmed that brushing with fluoride toothpaste prevents cavities in children and teens, with stronger toothpastes preventing more."),
    ("Home use of interdental cleaning devices, in addition to toothbrushing, for preventing and controlling periodontal diseases and dental caries", "Worthington et al., Cochrane", "2019", "https://www.cochrane.org/CD012018",
     "Adding floss or small interdental brushes to toothbrushing reduced gum inflammation compared with brushing alone. Interdental brushes did best in the trials reviewed."),
    ("Guideline: sugars intake for adults and children", "World Health Organization", "2015", "https://www.who.int/publications/i/item/9789241549028",
     "The WHO recommends keeping free sugars under 10 percent of daily energy, and ideally under 5 percent, partly because sugar is the main dietary cause of tooth decay."),
    ("Sealants for preventing dental decay in the permanent teeth", "Ahovuo-Saloranta et al., Cochrane", "2017", "https://www.cochrane.org/CD001830",
     "Sealants painted on the chewing surfaces of children's back teeth reduced decay for up to four years compared with no sealants."),
    ("Evidence-based clinical practice guideline on nonrestorative treatments for carious lesions", "Slayton et al., Journal of the American Dental Association", "2018", "https://pubmed.ncbi.nlm.nih.gov/30261951/",
     "An ADA guideline recommends treatments that stop or reverse decay without drilling, such as silver diamine fluoride, fluoride varnish and sealants, for many early and some advanced lesions."),
    ("Self-assembling peptide P11-4 and fluoride for regenerating enamel", "Alkilzy et al., Journal of Dental Research", "2018", "https://pubmed.ncbi.nlm.nih.gov/28892645/",
     "In a children's trial, a peptide that helps enamel rebuild itself, used with fluoride varnish, made early white-spot decay shrink more than fluoride varnish alone."),
    ("Treatment of periodontitis for glycaemic control in people with diabetes mellitus", "Simpson et al., Cochrane", "2022", "https://www.cochrane.org/CD004714",
     "Treating gum disease in people with diabetes lowered long-term blood sugar (HbA1c) by a small but meaningful amount over the following months."),
    ("TMD (temporomandibular disorders)", "National Institute of Dental and Craniofacial Research", "", "https://www.nidcr.nih.gov/health-info/tmd",
     "The NIH explains jaw joint and muscle problems and suggests simple self-care, including resting the jaw and avoiding habits that strain it, such as frequent gum chewing, when it hurts."),
    ("Paws off xylitol; it's dangerous for dogs", "U.S. Food and Drug Administration", "", "https://www.fda.gov/consumers/consumer-updates/paws-xylitol-its-dangerous-dogs",
     "Xylitol can cause a sudden, dangerous drop in blood sugar and liver failure in dogs, even in small amounts. Keep sugar-free gum away from pets."),
    ("Xylitol is prothrombotic and associated with cardiovascular risk", "Witkowski et al., European Heart Journal", "2024", "https://pubmed.ncbi.nlm.nih.gov/38842092/",
     "Higher blood levels of xylitol were linked with heart attack and stroke in large groups of patients, and a large xylitol drink made blood platelets clot more easily. The dose was far higher than a piece of gum, and the link does not prove cause."),
    ("First-in-human trial of a tooth regrowth antibody (TRG-035)", "Japan Registry of Clinical Trials", "2024", "https://jrct.mhlw.go.jp/en-latest-detail/jRCT2051240154",
     "The registry entry for the first human safety trial of an antibody designed to block USAG-1, a protein that stops extra teeth from forming. It is early research toward one day regrowing missing teeth."),
  ])

SITES['clearmeadow.ai'] = dict(
  intro="We are a non-emergency clinic open to all, with a small fee per visit, opening first in Seattle, built around prevention, with a steady team who knows you. This is the public research behind that plan. Our plain-language guides are at clearmeadow.ai/prevention.",
  items=[
    ("Continuity of care with doctors: a matter of life and death?", "Pereira Gray et al., BMJ Open", "2018", "https://pubmed.ncbi.nlm.nih.gov/29959146/",
     "A systematic review found that in most studies, seeing the same doctor over time was linked with fewer deaths. Knowing a patient well appears to be good medicine, not just good manners."),
    ("Association of primary care physician supply with population mortality", "Basu et al., JAMA Internal Medicine", "2019", "https://pubmed.ncbi.nlm.nih.gov/30776056/",
     "Across US counties, more primary care doctors per person was associated with longer life expectancy, a bigger link than seen for specialists."),
    ("More primary care physicians lead to longer life spans", "Stanford Medicine", "2019", "https://med.stanford.edu/news/all-news/2019/02/more-primary-care-physicians-lead-to-longer-life-spans.html",
     "A plain-language summary of the study above, and of the finding that the number of primary care doctors per person in the US has been falling."),
    ("Free and charitable clinics served 5.8 million people in 2022", "National Association of Free and Charitable Clinics", "2023", "https://www.globenewswire.com/news-release/2023/04/26/2655159/0/en/Free-and-Charitable-Clinics-Served-5-8-million-People-in-2022.html",
     "Free and charitable clinics across the US cared for millions of people in one year, many of them working adults who could not otherwise get regular care."),
    ("Reduction in the incidence of type 2 diabetes with lifestyle intervention or metformin", "Diabetes Prevention Program Research Group, New England Journal of Medicine", "2002", "https://pubmed.ncbi.nlm.nih.gov/11832527/",
     "In more than 3,000 adults with prediabetes, a program of modest weight loss and about 150 minutes of weekly activity cut new cases of type 2 diabetes by 58%, almost twice the effect of the medicine metformin (31%)."),
    ("Daily steps and all-cause mortality: a meta-analysis of 15 international cohorts", "Paluch et al., Lancet Public Health", "2022", "https://pubmed.ncbi.nlm.nih.gov/35247352/",
     "Pooling data from about 47,000 adults, people in the highest step group had roughly half the risk of dying during follow-up compared with the lowest. The benefit leveled off around 6,000 to 8,000 steps a day for older adults and 8,000 to 10,000 for younger adults."),
    ("Exercise for preventing falls in older people living in the community", "Sherrington et al., Cochrane Database of Systematic Reviews", "2019", "https://pubmed.ncbi.nlm.nih.gov/30703272/",
     "A review of more than 100 trials found that exercise programs, especially balance and strength training, reduced the rate of falls in older adults by about 23%."),
    ("Reducing mortality from colorectal cancer by screening for fecal occult blood", "Mandel et al., New England Journal of Medicine", "1993", "https://pubmed.ncbi.nlm.nih.gov/8474513/",
     "In the Minnesota trial of about 46,000 adults, yearly stool testing for hidden blood lowered deaths from colorectal cancer by about a third over 13 years. It helped show that simple screening saves lives."),
    ("Reduced lung-cancer mortality with low-dose computed tomographic screening", "National Lung Screening Trial Research Team, New England Journal of Medicine", "2011", "https://doi.org/10.1056/NEJMoa1102873",
     "Among more than 53,000 people with a heavy smoking history, yearly low-dose CT scans lowered lung cancer deaths by 20% compared with chest X-rays. This trial is the basis for today's lung screening recommendation."),
    ("21st-century hazards of smoking and benefits of cessation in the United States", "Jha et al., New England Journal of Medicine", "2013", "https://pubmed.ncbi.nlm.nih.gov/23343063/",
     "Smokers lost more than 10 years of life on average. People who quit before age 40 avoided about 90% of the extra risk of death from continued smoking."),
    ("A randomized trial of intensive versus standard blood-pressure control", "SPRINT Research Group, New England Journal of Medicine", "2015", "https://doi.org/10.1056/NEJMoa1511939",
     "In adults at high heart risk, aiming for a top blood pressure number below 120 instead of below 140 lowered major heart events and deaths. Keeping blood pressure in check is among the most effective prevention there is."),
    ("Primary prevention of cardiovascular disease with a Mediterranean diet supplemented with extra-virgin olive oil or nuts", "Estruch et al. (PREDIMED), New England Journal of Medicine", "2018", "https://doi.org/10.1056/NEJMoa1800389",
     "In about 7,400 adults at high heart risk in Spain, a Mediterranean-style diet with extra olive oil or nuts lowered heart attacks, strokes and heart deaths by about 30% compared with a reduced-fat diet."),
    ("HPV vaccination and the risk of invasive cervical cancer", "Lei et al., New England Journal of Medicine", "2020", "https://pubmed.ncbi.nlm.nih.gov/32997908/",
     "Following 1.7 million girls and women in Sweden, those vaccinated against HPV before age 17 had an 88% lower rate of invasive cervical cancer than those who were not vaccinated."),
    ("Efficacy of an adjuvanted herpes zoster subunit vaccine in older adults", "Lal et al. (ZOE-50), New England Journal of Medicine", "2015", "https://doi.org/10.1056/NEJMoa1501184",
     "In more than 15,000 adults 50 and older, the recombinant shingles vaccine prevented about 97% of shingles cases over about three years."),
    ("Social relationships and mortality risk: a meta-analytic review", "Holt-Lunstad, Smith and Layton, PLoS Medicine", "2010", "https://doi.org/10.1371/journal.pmed.1000316",
     "Across 148 studies and more than 300,000 people, those with stronger social relationships had about 50% better odds of survival over the study periods, an effect comparable to quitting smoking."),
    ("Our epidemic of loneliness and isolation", "US Surgeon General's Advisory", "2023", "https://www.hhs.gov/sites/default/files/surgeon-general-social-connection-advisory.pdf",
     "The Surgeon General described social disconnection as a public health concern linked with heart disease, stroke, dementia, depression and early death, and set out ways communities can rebuild connection."),
    ("Sleep duration and all-cause mortality: a systematic review and meta-analysis of prospective studies", "Cappuccio et al., Sleep", "2010", "https://doi.org/10.1093/sleep/33.5.585",
     "Pooling studies of more than a million people, regularly sleeping too little was linked with a higher risk of death. Regularly sleeping much longer than average was also linked with higher risk, and may signal other health problems."),
    ("Alcohol use and burden for 195 countries and territories, 1990 to 2016", "GBD 2016 Alcohol Collaborators, The Lancet", "2018", "https://doi.org/10.1016/S0140-6736(18)31310-2",
     "This global analysis found that the level of drinking that minimized overall health loss was zero, because risks such as cancer rise with any amount."),
    ("Physical Activity Guidelines for Americans, 2nd edition", "US Department of Health and Human Services", "2018", "https://odphp.health.gov/our-work/nutrition-physical-activity/physical-activity-guidelines",
     "The federal guidelines summarize strong evidence that regular activity lowers the risk of heart disease, stroke, type 2 diabetes, several cancers, depression and dementia, and that some activity is better than none."),
    ("USPSTF A and B recommendations", "US Preventive Services Task Force", "", "https://www.uspreventiveservicestaskforce.org/uspstf/recommendation-topics/uspstf-a-and-b-recommendations",
     "The independent national panel's current list of screenings, counseling and preventive medicines with good evidence of benefit. Most US health plans must cover them with no out-of-pocket charge."),
    ('Colorectal cancer: screening', 'U.S. Preventive Services Task Force', '2021', 'https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening', 'Recommends colorectal cancer screening for adults 45 to 75, lowered from 50 because more younger adults are getting the disease. Several test types work, from stool tests at home to colonoscopy.'),
    ('Breast cancer: screening', 'U.S. Preventive Services Task Force', '2024', 'https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/breast-cancer-screening', 'Recommends a mammogram every two years for women 40 to 74, moved earlier from age 50.'),
    ('Adult immunization schedule', 'U.S. Centers for Disease Control and Prevention', '', 'https://www.cdc.gov/vaccines/hcp/imz-schedules/adult-age.html', 'The national schedule of vaccines recommended for adults by age and health condition, such as flu, tetanus, shingles, pneumonia and HPV.'),
    ('Muscle-strengthening activities are associated with lower risk and mortality in major non-communicable diseases', 'Momma et al., British Journal of Sports Medicine', '2022', 'https://pubmed.ncbi.nlm.nih.gov/35228201/', 'About 30 to 60 minutes a week of strength exercise was linked with a 10 to 20 percent lower risk of death, heart disease, cancer and diabetes.'),
    ('An hour of moderate exercise a day enough to counter health risks from prolonged sitting', 'University of Cambridge (Ekelund et al., The Lancet)', '2016', 'https://www.cam.ac.uk/research/news/an-hour-of-moderate-exercise-a-day-enough-to-counter-health-risks-from-prolonged-sitting', 'Data from more than a million people showed that about 60 to 75 minutes a day of moderate activity offset the higher death risk linked with sitting for long hours.'),
    ('Effect of exercise for depression: systematic review and network meta-analysis of randomised controlled trials', 'Noetel et al., BMJ', '2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10870815/', 'Across 218 trials, walking or jogging, yoga and strength training all eased depression, with effects comparable to talk therapy for many people.'),
    ('Meditation programs for psychological stress and well-being', 'Goyal et al., JAMA Internal Medicine', '2014', 'https://pubmed.ncbi.nlm.nih.gov/24395196/', 'Mindfulness meditation programs produced small to moderate improvements in anxiety, depression and pain in adults.'),
    ('Carbohydrate quality and human health: a series of systematic reviews and meta-analyses', 'Reynolds et al., The Lancet', '2019', 'https://pubmed.ncbi.nlm.nih.gov/30638909/', 'People who ate the most fiber and whole grains had 15 to 30 percent less heart disease, stroke, type 2 diabetes, colon cancer and early death. Benefits grew past 25 to 29 grams of fiber a day.'),
    ('Ultra-processed diets cause excess calorie intake and weight gain', 'Hall et al., Cell Metabolism', '2019', 'https://pubmed.ncbi.nlm.nih.gov/31105044/', 'In a controlled NIH study, people offered ultra-processed meals ate about 500 more calories a day and gained weight, compared with the same people offered minimally processed meals.'),
    ('Effects on blood pressure of reduced dietary sodium and the DASH diet', 'Sacks et al., New England Journal of Medicine', '2001', 'https://pubmed.ncbi.nlm.nih.gov/11136953/', 'Eating more fruit, vegetables and low-fat dairy (the DASH diet) and less salt each lowered blood pressure, and together they lowered it the most.'),
    ('Recommended amount of sleep for a healthy adult', 'Watson et al., American Academy of Sleep Medicine and Sleep Research Society', '2015', 'https://pubmed.ncbi.nlm.nih.gov/25979105/', 'Sleep experts agreed adults should sleep 7 or more hours a night regularly. Less is linked with weight gain, diabetes, high blood pressure, heart disease, depression and accidents.'),
    ("Alcohol and cancer risk: the U.S. Surgeon General's advisory", 'U.S. Department of Health and Human Services', '2025', 'https://www.hhs.gov/sites/default/files/oash-alcohol-cancer-risk.pdf', 'Alcohol is the third leading preventable cause of cancer in the US after tobacco and obesity, and the risk starts rising even at about one drink a day for some cancers.'),
    ('Reduced melanoma after regular sunscreen use: randomized trial follow-up', 'Green et al., Journal of Clinical Oncology', '2011', 'https://pubmed.ncbi.nlm.nih.gov/21135266/', 'Australian adults assigned to apply sunscreen daily for four years had about half as many melanomas over the following decade.'),
    ('Guideline: sugars intake for adults and children', 'World Health Organization', '2015', 'https://www.who.int/publications/i/item/9789241549028', 'The WHO recommends keeping free sugars under 10 percent of daily energy, and ideally under 5 percent, to lower the risk of weight gain and tooth decay.'),
    ('Treatment of periodontitis for glycaemic control in people with diabetes mellitus', 'Simpson et al., Cochrane', '2022', 'https://www.cochrane.org/CD004714', 'Treating gum disease in people with diabetes lowered long-term blood sugar by a small but meaningful amount, one example of how mouth and body health connect.'),
    ('Contribution of primary care to health systems and health', 'Starfield, Shi and Macinko, Milbank Quarterly', '2005', 'https://pubmed.ncbi.nlm.nih.gov/16202000/', 'A landmark review found that places with more primary care have better health, fewer early deaths and fairer outcomes, largely through prevention and early care.'),
    ('Over a billion people living with mental health conditions; services require urgent scale-up', 'World Health Organization', '2025', 'https://www.who.int/news/item/02-09-2025-over-a-billion-people-living-with-mental-health-conditions-services-require-urgent-scale-up', 'WHO estimates more than a billion people worldwide live with a mental health condition, and most do not get the care they need. Our awareness pages are at clearmeadow.ai/mental-health.'),
    ('Trends in public stigma of mental illness in the US, 1996-2018', 'Pescosolido et al., JAMA Network Open', '2021', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8693212/', 'Over 22 years, stigma toward depression fell for the first time, but stigma toward schizophrenia and alcohol dependence did not, and the belief that people with schizophrenia are dangerous grew.'),
    ('Community violence perpetration and victimization among adults with mental illnesses', 'Desmarais et al., American Journal of Public Health', '2014', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4133297/', 'Adults with serious mental illness were far more likely to be victims of violence than to commit it.'),
    ('Comparative efficacy and acceptability of 21 antidepressant drugs for major depressive disorder', 'Cipriani et al., The Lancet', '2018', 'https://pubmed.ncbi.nlm.nih.gov/29477251/', 'Across 522 trials, all 21 antidepressants studied worked better than placebo for adults with major depression.'),
    ('Effect of exercise for depression: systematic review and network meta-analysis', 'Noetel et al., BMJ', '2024', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10870815/', 'Across 218 trials, walking or jogging, yoga and strength training all reduced depression, with bigger effects from more vigorous exercise.'),
    ('Mindfulness-based stress reduction vs escitalopram for anxiety disorders', 'Hoge et al., JAMA Psychiatry', '2023', 'https://pubmed.ncbi.nlm.nih.gov/36350591/', 'In 276 adults, an 8-week mindfulness course worked as well as a common anxiety medicine.'),
    ('Comprehensive versus usual community care for first-episode psychosis (RAISE)', 'Kane et al., American Journal of Psychiatry', '2016', 'https://ajp.psychiatryonline.org/doi/10.1176/appi.ajp.2015.15050632', 'Team-based early care after a first episode of psychosis kept people in treatment longer and improved quality of life, most of all when started early.'),
    ('Mapping genomic loci implicates genes and synaptic biology in schizophrenia', 'Trubetskoy et al., Nature', '2022', 'https://pubmed.ncbi.nlm.nih.gov/35396580/', 'A study of more than 76,000 people with schizophrenia found 287 genome regions linked to it, many involving connections between brain cells.'),
    ('FDA approves drug with new mechanism of action for treatment of schizophrenia', 'US Food and Drug Administration', '2024', 'https://www.fda.gov/news-events/press-announcements/fda-approves-drug-new-mechanism-action-treatment-schizophrenia', 'Xanomeline-trospium became the first schizophrenia medicine in decades that works on muscarinic receptors instead of blocking dopamine directly.'),
    ('Meta-analysis of the interval between the onset and management of bipolar disorder', 'Dagani et al., Canadian Journal of Psychiatry', '2017', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5407546/', 'People waited about six years on average between first symptoms of bipolar disorder and treatment.'),
    ('Does asking about suicide and related behaviours induce suicidal ideation?', 'Dazzi et al., Psychological Medicine', '2014', 'https://www.cambridge.org/core/product/FCAEE9E5BC840D76CF10AEBECD921AC9', 'A review of studies found asking people about suicide does not increase suicidal thoughts and may reduce distress.'),
    ('Mortality risk during and after opioid substitution treatment', 'Sordo et al., BMJ', '2017', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5421454/', 'Staying on methadone or buprenorphine was linked with a much lower risk of death from any cause and from overdose.'),
    ('Mortality rates in patients with anorexia nervosa and other eating disorders', 'Arcelus et al., Archives of General Psychiatry', '2011', 'https://pubmed.ncbi.nlm.nih.gov/21727255/', 'Across 36 studies, people with anorexia died at about five to six times the expected rate, among the highest of any mental health condition.'),
  ])

SITES['clearwake.ai'] = dict(
  intro="Clearwake is a quiet browser written in Rust with ad blocking always on. Here is the public research on why both choices matter.",
  items=[
    ("Memory safety", "The Chromium Projects", "2020", "https://www.chromium.org/Home/chromium-security/memory-safety/",
     "The team behind the most widely used browser engine found that around 70 percent of its serious security bugs were memory safety problems, the kind of bug that memory-safe languages such as Rust are designed to prevent."),
    ("The case for memory safe roadmaps", "CISA, NSA, FBI and international partners", "2023", "https://www.cisa.gov/case-memory-safe-roadmaps",
     "Cybersecurity agencies from several countries urged software makers to move to memory-safe languages, naming Rust among the options, because it removes a whole class of common vulnerabilities."),
    ("Cyber criminals impersonating brands using search engine ads", "FBI Internet Crime Complaint Center", "2022", "https://www.ic3.gov/PSA/2022/PSA221221",
     "The FBI warned that criminals buy search ads that imitate real brands to lead people to fake sites, and suggested using an ad blocking extension as one way to stay safe."),
    ("Ad-blocking: a study on performance, privacy and counter-measures", "Garimella, Kostakis and Mathioudakis (arXiv)", "2017", "https://arxiv.org/abs/1705.03193",
     "Measuring real page loads, researchers found that blocking ads made pages load faster, used less data and cut the number of third-party trackers contacted."),
    ("A proactive approach to more secure code", "Microsoft Security Response Center", "2019", "https://msrc.microsoft.com/blog/2019/07/a-proactive-approach-to-more-secure-code/",
     "Microsoft found that about 70% of the security fixes it shipped each year were for memory safety bugs, the kind of mistake that memory-safe languages like Rust rule out."),
    ("Eliminating memory safety vulnerabilities at the source", "Google Security Blog", "2024", "https://security.googleblog.com/2024/09/eliminating-memory-safety-vulnerabilities-Android.html",
     "As Android wrote new code in memory-safe languages, memory safety bugs fell from 76% of its vulnerabilities in 2019 to 24% in 2024, without rewriting the old code."),
    ("How unique is your web browser?", "Eckersley, Privacy Enhancing Technologies Symposium", "2010", "https://doi.org/10.1007/978-3-642-14527-8_1",
     "Of nearly half a million browsers tested, about 84% could be told apart by their settings alone, with no cookies at all. Browsers can track people just by how they are set up."),
    ("Online tracking: a 1-million-site measurement and analysis", "Englehardt and Narayanan, ACM CCS", "2016", "https://doi.org/10.1145/2976749.2978313",
     "Crawling the top million websites, researchers found tracking on most of them, run by a small number of large companies, and documented new hidden ways sites fingerprint visitors."),
  ])

SITES['clothworks.ai'] = dict(
  intro="We are developing our own thread and fabric so our clothes can be remade into new clothes. Here is the public research on textiles, waste and recycling that guides us.",
  items=[
    ("Textiles: material-specific data", "U.S. Environmental Protection Agency", "", "https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/textiles-material-specific-data",
     "The EPA estimates that Americans throw away millions of tons of textiles each year, and that most of it ends up in landfills. Only a small share is recycled."),
    ("A new textiles economy: redesigning fashion's future", "Ellen MacArthur Foundation", "2017", "https://www.unccd.int/sites/default/files/library/1356_A-New-Textiles-Economy_Full-Report_Updated_1-12-17.pdf",
     "This landmark report found that less than 1 percent of the material used to make clothing is recycled into new clothing. It calls for clothes designed from the start to be remade."),
    ("Materials Market Report 2025", "Textile Exchange", "2025", "https://www.textileexchange.org/resources/materials-market-report-2025/",
     "Textile Exchange tracks every major fibre. Polyester is now more than half of all fibre made worldwide, and only a small share of it is recycled, mostly from bottles rather than old clothes."),
    ("Release of synthetic microplastic fibres from domestic washing machines", "Napper and Thompson, Marine Pollution Bulletin", "2016", "https://pubmed.ncbi.nlm.nih.gov/27686821/",
     "Washing synthetic fabrics releases tiny fibres. In lab tests a single load could shed hundreds of thousands of them, which is why fabric construction and finishing matter for any synthetic garment."),
    ("Quantifying shedding of synthetic fibers from textiles", "Peer-reviewed study (PubMed)", "2017", "https://pubmed.ncbi.nlm.nih.gov/29081044/",
     "A study measuring how many fibres synthetic textiles shed, adding to the evidence that how clothes are made and washed affects microplastic pollution."),
  ])

SITES['commongrocer.ai'] = dict(
  intro="We are opening a grocery store that sells only our own products, grown and made with local farmers. Here is the public research on local food and food waste.",
  items=[
    ("Local foods", "USDA Economic Research Service", "", "https://www.ers.usda.gov/topics/food-markets-prices/local-foods",
     "The USDA tracks how farms sell food locally, through farmers markets, stores, restaurants and schools, and how those sales have grown."),
    ("Local food sales continue to grow through a variety of marketing channels", "USDA ERS, Amber Waves", "2021", "https://ers.usda.gov/amber-waves/2021/october/local-food-sales-continue-to-grow-through-a-variety-of-marketing-channels",
     "Most local food now reaches people through grocery stores, restaurants and institutions rather than farm stands, which is the path we are building."),
    ("Food-miles and the relative climate impacts of food choices in the United States", "Weber and Matthews, Environmental Science & Technology", "2008", "https://pubmed.ncbi.nlm.nih.gov/18546681/",
     "Transport is a smaller part of food's climate footprint than most people think; how food is produced matters more. Local is a good start, and how it is grown matters too."),
    ("You want to reduce the carbon footprint of your food? Focus on what you eat, not whether your food is local", "Our World in Data", "2020", "https://ourworldindata.org/food-choice-vs-eating-local",
     "A clear chart-based explainer on where food's emissions actually come from, supporting the finding above."),
    ("Food loss and waste", "U.S. Department of Agriculture", "", "https://www.usda.gov/foodlossandwaste",
     "The USDA estimates that 30 to 40 percent of the US food supply is wasted. Shorter supply chains and buying from farms we know can help cut that."),
  ])

SITES['commonwakemarine.org'] = dict(
  intro="We are designing a nuclear-electric cruise ship, quiet electric boats and underwater robots. Here is the public research and history we build on.",
  items=[
    ("NS Savannah", "U.S. Maritime Administration", "", "https://www.maritime.dot.gov/nssavannah",
     "The world's first nuclear-powered merchant ship carried passengers and cargo in the 1960s as a public demonstration. It proved the technology could work at sea, and its history is a guide for anyone trying again."),
    ("2023 IMO Strategy on Reduction of GHG Emissions from Ships", "International Maritime Organization", "2023", "https://www.imo.org/en/OurWork/Environment/Pages/2023-IMO-Strategy-on-Reduction-of-GHG-Emissions-from-Ships.aspx",
     "Shipping nations agreed to reach net-zero greenhouse gas emissions from international shipping by or around 2050."),
    ("The return of the cruise: how luxury cruises are polluting Europe's cities", "Transport & Environment", "2023", "https://www.transportenvironment.org/discover/europes-luxury-cruise-ships-emit-as-much-toxic-sulphur-as-1bn-cars-study/",
     "A study of Europe's cruise fleet found that in 2022 its ships emitted as much sulphur oxide pollution as about a billion cars, much of it in port cities. A ship with no smokestack avoids that entirely."),
    ("Ship noise", "International Maritime Organization", "2023", "https://www.imo.org/en/MediaCentre/HotTopics/Pages/Noise.aspx",
     "Underwater noise from ships can disturb whales and other marine life. The IMO's revised 2023 guidelines describe quieter propellers, hulls and machinery, goals our electric designs aim for."),
    ("How much of the ocean has been explored?", "NOAA Ocean Exploration", "", "https://oceanexplorer.noaa.gov/facts/explored.html",
     "Most of the deep ocean has never been seen directly or mapped in high detail. Underwater robots are one of the main ways that is changing."),
    ("Seabed 2030", "NOAA Ocean Service", "2022", "https://oceanservice.noaa.gov/news/jun22/seabed-2030.html",
     "An international effort aims to map the entire seafloor by 2030, and every ship and robot that collects depth data can help."),
  ])

SITES['cyclical.systems'] = dict(
  intro="Cyclical organizes and plays movies, TV and music. Here is the public research on open media formats and keeping media playable for the long run.",
  items=[
    ("Recommended Formats Statement: moving image works", "Library of Congress", "", "https://www.loc.gov/preservation/resources/rfs/moving.html",
     "The Library of Congress lists the video formats it prefers for long-term keeping, favoring open, well-documented formats that many tools can read."),
    ("Recommended Formats Statement: audio works", "Library of Congress", "", "https://www.loc.gov/preservation/resources/rfs/audio.html",
     "The same guidance for sound recordings, which favors uncompressed or openly documented formats for anything you want to keep."),
    ("Embracing FFV1 and Matroska as a preferred format", "Library of Congress, The Signal", "2023", "https://blogs.loc.gov/thesignal/2023/12/embracing-ffv1-matroska-container-preferred/",
     "The Library explains why it added an open, royalty-free video codec and the open Matroska container to its preferred formats for preservation."),
    ("An overview of coding tools in AV1", "APSIPA Transactions on Signal and Information Processing", "2020", "https://www.cambridge.org/core/product/5972E00494363BE37E3439FAE382DB10/core-reader",
     "A technical overview of AV1, the open, royalty-free video codec from the Alliance for Open Media, and how it compresses video efficiently."),
  ])

SITES['cypressinbloom.com'] = dict(
  intro="Cypress is a planned Seattle storefront built around medical patients. It is not open. Here is the public research and law we are studying. This is not medical advice; talk with your doctor.",
  items=[
    ("The health effects of cannabis and cannabinoids", "National Academies of Sciences, Engineering, and Medicine", "2017", "https://www.nationalacademies.org/news/2017/01/health-effects-of-marijuana-and-cannabis-derived-products-presented-in-new-report",
     "A review of more than 10,000 studies found good evidence that cannabis or cannabinoids can help with chronic pain in adults, nausea from chemotherapy and muscle spasms in multiple sclerosis. It also found evidence of real risks, including car crashes and psychosis in some people."),
    ("The health effects of cannabis and cannabinoids (full report)", "National Academies Press, via NCBI Bookshelf", "2017", "https://www.ncbi.nlm.nih.gov/books/NBK425767/",
     "The full report, including where the evidence is strong, where it is weak and which research is still missing."),
    ("Medical cannabis", "Washington State Liquor and Cannabis Board", "", "https://lcb.wa.gov/medical-cannabis",
     "Washington's regulator explains how medical patients are served in the state, including stores that hold a medical endorsement and trained staff called consultants."),
    ("RCW 69.50.375: Medical cannabis endorsement", "Washington State Legislature", "", "https://lawfilesext.leg.wa.gov/Law/RCW/RCW%20%2069%20%20TITLE/RCW%20%2069%20.%2050%20%20CHAPTER/RCW%20%2069%20.%2050%20.375.htm",
     "The state law that sets the rules for a store's medical endorsement, which is the model Cypress is planning around."),
  ])

SITES['evenharbor.ai'] = dict(
  intro="We are organizing a community bank in Seattle. These are the public studies we read about what community banks do well and who still lacks good banking.",
  items=[
    ("FDIC Community Banking Study", "Federal Deposit Insurance Corporation", "2020", "https://www.fdic.gov/community-banking-research-program/community-banking-studies",
     "The FDIC's in-depth studies show that community banks remain a major source of small business and farm loans and are the only bank offices in many US counties."),
    ("Small banks, big impact: community banks and their role in small business lending", "Federal Reserve Bank of St. Louis", "2023", "https://www.stlouisfed.org/publications/regional-economist/2023/oct/small-banks-big-impact-community-banks-small-business-lending",
     "Community banks lend to small businesses well beyond their size, partly because local bankers know their borrowers and can judge them on more than a score."),
    ("Small businesses more satisfied with small bank lending", "Federal Reserve Bank of St. Louis", "2016", "https://www.stlouisfed.org/on-the-economy/2016/march/small-businesses-more-satisfied-small-bank-lending",
     "In Federal Reserve surveys, small businesses that borrowed from small banks reported higher satisfaction than those that borrowed from large banks or online lenders."),
    ("2023 FDIC National Survey of Unbanked and Underbanked Households", "Federal Deposit Insurance Corporation", "2024", "https://fdic.gov/household-survey/2023-fdic-national-survey-unbanked-and-underbanked-households-executive-summary",
     "About 4 percent of US households had no bank account in 2023, a record low, but gaps remain for lower-income households and some communities. Plain, low-friction accounts help close them."),
    ("Understanding deposit insurance", "Federal Deposit Insurance Corporation", "", "https://www.fdic.gov/resources/deposit-insurance/understanding-deposit-insurance",
     "How federal deposit insurance protects people's money at insured banks, and what it covers. Any new bank must earn this insurance before it can open."),
  ])

SITES['fieldofwhy.ai'] = dict(
  intro="Field of Why AI Learning Centers are planned free, teacher-led centers where people learn by asking questions and building things. Here is the research we build on.",
  items=[
    ("The impressive effects of tutoring on PreK-12 learning", "Nickow, Oreopoulos and Quan, NBER", "2020", "https://www.nber.org/papers/w27476",
     "A review of 96 randomized trials found that tutoring produces large, reliable learning gains, strongest when tutors are teachers or trained staff and sessions happen often."),
    ("AI tutoring outperforms in-class active learning", "Kestin et al., Scientific Reports", "2025", "https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/",
     "In a Harvard physics course, students using a carefully designed AI tutor learned more in less time than in an active-learning class. The tutor was built on teaching best practices, not just a chatbot."),
    ("Professor tailored AI tutor to physics course; engagement doubled", "Harvard Gazette", "2024", "https://news.harvard.edu/gazette/story/2024/09/professor-tailored-ai-tutor-to-physics-course-engagement-doubled/",
     "A plain-language account of how the AI tutor above was designed to guide students to answers instead of giving them away."),
    ("Active learning increases student performance in science, engineering and mathematics", "Freeman et al., PNAS", "2014", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4060654/",
     "Across 225 studies, students in classes built around doing and discussing did better on exams and were much less likely to fail than students in traditional lectures."),
  ])

SITES['groundroom.ai'] = dict(
  intro="Groundroom is for planning rooms and gardens. Here is the public research on why light, plants and a view of green matter to people.",
  items=[
    ("View through a window may influence recovery from surgery", "Ulrich, Science", "1984", "https://pubmed.ncbi.nlm.nih.gov/6143402/",
     "Patients whose hospital rooms looked out on trees had shorter stays and needed fewer strong pain medicines than patients facing a brick wall. What we see from a room matters."),
    ("Tree and forest effects on air quality and human health in the United States", "Nowak et al., Environmental Pollution (USDA Forest Service)", "2014", "https://www.itreetools.org/documents/628/nrs_2014_nowak_001.pdf",
     "Forest Service scientists estimated that trees across the US remove millions of tons of air pollution a year, with real benefits to human health."),
    ("Native plants improve breeding and foraging habitat for an insectivorous bird", "Narango, Tallamy and Marra, PNAS (Smithsonian summary)", "2018", "https://nationalzoo.si.edu/news/new-smithsonian-study-links-declines-suburban-backyard-birds-presence-nonnative-plants",
     "Backyards planted mostly with native plants raised more chickadees, because native plants feed the caterpillars the birds need. A garden plan can help wildlife."),
  ])

SITES['homeandroad.ai'] = dict(
  intro="We are getting ready to offer Florida auto and home insurance. Here is the public research on Florida's market and on homes that hold up in storms.",
  items=[
    ("OIR provides update on Florida's strengthening property insurance market", "Florida Office of Insurance Regulation", "2024", "https://floir.gov/home/2024/05/18/oir-provides-update-on-florida-s-strengthening-property-insurance-market",
     "Florida's regulator describes the 2022 and 2023 reforms and reports new insurers entering the state, after years when many left."),
    ("2023 legislative summary", "Florida Office of Insurance Regulation", "2023", "https://floir.gov/docs-sf/default-source/legislative-summary/2023-legislative-summary.pdf",
     "A plain summary of the 2023 Florida insurance laws, including changes to lawsuits and claims handling."),
    ("Performance of IBHS FORTIFIED Home construction in Hurricane Sally", "University of Alabama Center for Risk and Insurance Research", "2025", "https://crir.culverhouse.ua.edu/2025/05/19/performance-of-ibhs-fortified-hometm-construction-in-hurricane-sally/",
     "Homes built or re-roofed to the FORTIFIED standard had fewer claims and smaller losses in Hurricane Sally than similar homes nearby. Stronger roofs protect families and lower claims."),
    ("Fortified homes performed better during Hurricane Sally", "Alabama Department of Insurance", "", "https://aldoi.gov/currentnewsitem.aspx?ID=1321",
     "Alabama's insurance department summarizes the same findings for homeowners."),
  ])

SITES['homegrove.ai'] = dict(
  intro="We take care of everything a home needs. Here is the public research we use to keep homes safe, efficient and comfortable.",
  items=[
    ("Smoke alarms in U.S. home fires", "National Fire Protection Association (via Connecticut State Fire Administrator)", "", "https://portal.ct.gov/cfpc/_old/state-fire-administrator/general/smoke-alarms-in-us-home-fires",
     "Roughly two-thirds of home fire deaths happen in homes with no smoke alarms or with alarms that do not work. Testing alarms and replacing old ones saves lives."),
    ("Heat pump water heaters", "ENERGY STAR (U.S. EPA and DOE)", "", "https://www.energystar.gov/products/heat_pump_water_heaters",
     "A heat pump water heater moves heat from the air into the water instead of making heat, so it uses far less electricity than a standard electric tank."),
    ("WaterSense statistics and facts", "U.S. Environmental Protection Agency", "", "https://www.epa.gov/watersense/statistics-and-facts",
     "Household leaks waste large amounts of water every year, and outdoor watering is a big share of home water use. Fixing leaks and tuning irrigation are simple wins."),
    ("Residential toilets", "U.S. EPA WaterSense", "", "https://www.epa.gov/watersense/residential-toilets",
     "Toilets are the largest source of water use inside most homes. Newer efficient models use much less water per flush without losing performance."),
  ])

SITES['kindpaw.ai'] = dict(
  intro="We design products for cats, dogs and backyard birds. Here is the public research on animal health and wildlife that shapes what we make.",
  items=[
    ("2022 State of U.S. Pet Obesity Report", "Association for Pet Obesity Prevention", "2022", "https://petobesityprevention.org/2022-state-of-pet-obesity-report-summary",
     "Veterinary clinics reported that well over half of dogs and cats they see are overweight or obese. Feeding tools, play and portion control all help."),
    ("Effects of diet restriction on life span and age-related changes in dogs", "Kealy et al., JAVMA", "2002", "https://pubmed.ncbi.nlm.nih.gov/11991408/",
     "In a lifelong study of Labrador retrievers, dogs kept lean lived longer than their littermates, by close to two years on average, and showed age-related problems later."),
    ("The impact of free-ranging domestic cats on wildlife of the United States", "Loss, Will and Marra, Nature Communications", "2013", "https://www.nature.com/articles/ncomms2380",
     "Researchers estimated that free-roaming cats kill billions of birds and small mammals in the US each year. Indoor play, catios and supervised outdoor time protect both cats and wildlife."),
    ("Bird-building collisions in the United States", "Loss et al., The Condor", "2014", "https://media.audubon.org/documents/loss_et_al_bird-building_collisons_condor_2014.pdf",
     "Hundreds of millions of birds die each year hitting windows, many of them at homes. Feeder placement and window markings help backyard birds."),
    ("Will a hiding box provide stress reduction for shelter cats?", "Vinke et al., Applied Animal Behaviour Science", "2014", "https://research-portal.uu.nl/en/publications/will-a-hiding-box-provide-stress-reduction-for-shelter-cats/",
     "Cats given a simple place to hide settled faster and showed less stress in a new space. Hiding spots are not a luxury for cats."),
  ])

SITES['laceless.ai'] = dict(
  intro="We make shoes with nothing to tie. Here is the public research on footwear, fit and falls, and on what happens to shoes after they wear out.",
  items=[
    ("Optimizing footwear for older people at risk of falls", "Menant et al., Journal of Rehabilitation Research and Development", "2008", "https://pubmed.ncbi.nlm.nih.gov/19235118/",
     "A research review recommends shoes that fit well and stay secure on the foot, with low, broad heels and firm, slip-resistant soles, to lower the risk of falls."),
    ("Effect of foot orthoses and shoe characteristics on balance in healthy older subjects", "Systematic review (PubMed)", "2015", "https://pubmed.ncbi.nlm.nih.gov/26112468/",
     "A review of how shoe features such as sole thickness, hardness and heel height affect balance in healthy older adults."),
    ("Textiles: material-specific data", "U.S. Environmental Protection Agency", "", "https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/textiles-material-specific-data",
     "Clothing and footwear make up a large share of the textiles Americans throw away each year, and most of it goes to landfill. We design shoes to be taken apart and remade instead."),
  ])

SITES['makeaclip.ai'] = dict(
  intro="We are building a simple tool for turning a moment from your video into a clip. Here is the public research on making video clear and easy to share.",
  items=[
    ("Who benefits from captions on videos?", "University of Washington DO-IT Center", "", "https://www.washington.edu/doit/node/6528",
     "Captions help deaf and hard-of-hearing viewers, and also people watching in noisy places, people learning a language and anyone watching with the sound off."),
    ("Video captions benefit everyone", "Gernsbacher, Policy Insights from the Behavioral and Brain Sciences", "2015", "https://www.adaccessibility.org/adaccessibility/2015/10/01/video-captions-benefit-everyone",
     "A review of more than 100 studies found captions improve attention, understanding and memory of video for many kinds of viewers."),
    ("An overview of coding tools in AV1", "APSIPA Transactions on Signal and Information Processing", "2020", "https://www.cambridge.org/core/product/5972E00494363BE37E3439FAE382DB10/core-reader",
     "AV1 is an open, royalty-free video codec that keeps clips small without losing quality, useful for fast sharing."),
  ])

SITES['neverwastv.com'] = dict(
  intro="We make original shows and stories. Here is the public research on what stories do for the people who watch and read them.",
  items=[
    ("Does reading a single passage of literary fiction really improve theory of mind?", "Panero et al., Journal of Personality and Social Psychology", "2016", "https://pubmed.ncbi.nlm.nih.gov/27642659/",
     "Three labs tried to repeat a famous finding that one short story boosts empathy, and could not. Honest science matters, including when results are smaller than hoped."),
    ("Fiction and empathy: a replication", "Mar et al., York University", "", "https://www.yorku.ca/mar/Mar%20et%20al_in%20press_fiction%20and%20empathy%20replication.pdf",
     "A replication study from Raymond Mar's lab on the links between how much fiction people take in and how well they understand others."),
  ])

SITES['paywell.company'] = dict(
  intro="Paywell pays a guaranteed wage plus a daily Bitcoin bonus, replaces tips with ratings, and signs people in with passkeys only. These are the public sources behind each part of that design: pay law, taxes, money rules, reviews, fairness and the technology. Our summaries are public domain (CC0); each source belongs to its authors. Nothing here is legal or tax advice.",
  items=[
    ("Tipping culture in America: public sees a changed landscape", "Pew Research Center", "2023", "https://www.pewresearch.org/2023/11/09/tipping-culture-in-america-public-sees-a-changed-landscape/",
     "Most Americans say tipping is expected in more places than it used to be, and many are unsure how much to tip or feel pressured by tip screens. Paywell removes the tip screen entirely."),
    ("Race differences in tipping", "Michael Lynn, Cornell University", "2020", "https://ecommons.cornell.edu/bitstream/handle/1813/71090/Lynn_202006_20Race_20differences.pdf",
     "Decades of research by Cornell's tipping expert show that tips depend on many things besides service quality, including the race of customers and workers. A fair wage plus checked ratings avoids leaving pay to chance."),
    ("Discriminating tastes: Uber's customer ratings as vehicles for workplace discrimination", "Rosenblat, Levy, Barocas and Hwang, Policy & Internet", "2017", "https://doi.org/10.1002/poi3.153",
     "Customer ratings can carry customers' biases straight into workers' pay and jobs. That is why Paywell checks every 1 or 2 star rating before it counts, lets team members dispute any rating, and never lets a rating lower a wage."),
    ("The effects of feedback interventions on performance", "Kluger and DeNisi, Psychological Bulletin", "1996", "https://doi.org/10.1037/0033-2909.119.2.254",
     "A large review found feedback helps performance on average, but about a third of the time it made things worse, especially when it felt like a judgment of the person rather than the work. Our check-ins rate the work (teamwork, care, reliability) and stay private."),
    ("The importance of employee recognition: low cost, high impact", "Gallup", "2016", "https://www.gallup.com/workplace/236441/employee-recognition-low-cost-high-impact.aspx",
     "Gallup's workplace research finds that regular, specific recognition, including from peers, is linked to better engagement and lower turnover. The daily check-in and shout-outs channel make peer recognition a habit."),
    ("Minimum wages for tipped employees", "U.S. Department of Labor", "", "https://www.dol.gov/agencies/whd/state/minimum-wage/tipped",
     "The federal and state rules that let employers pay tipped workers a lower cash wage and count tips toward the minimum wage. Paywell never uses a tip credit: the full wage is paid by the company."),
    ("Fact Sheet #15: Tipped employees under the FLSA", "U.S. Department of Labor", "", "https://www.dol.gov/agencies/whd/fact-sheets/15-tipped-employees-flsa",
     "Explains tip credits, tip pools and who may keep tips. Because no tips are asked for or accepted, none of these complications arise."),
    ("State minimum wage laws", "U.S. Department of Labor", "", "https://www.dol.gov/agencies/whd/minimum-wage/state",
     "Each state's minimum wage. A team member's base pay is always at least the highest of the federal, state and local minimum where they work."),
    ("Fact Sheet #56C: Bonuses under the FLSA", "U.S. Department of Labor", "", "https://www.dol.gov/agencies/whd/fact-sheets/56c-bonuses",
     "Bonuses promised for performance are non-discretionary and must be included in the regular rate used to work out overtime. Paywell's daily bonus is treated this way."),
    ("Fact Sheet #23: Overtime pay requirements of the FLSA", "U.S. Department of Labor", "", "https://www.dol.gov/agencies/whd/fact-sheets/23-flsa-overtime-pay",
     "How overtime and the regular rate are calculated. Our roles are part-time, up to 39 hours a week, but if overtime ever happens it is paid in full."),
    ("Fact Sheet #21: Recordkeeping requirements under the FLSA", "U.S. Department of Labor", "", "https://www.dol.gov/agencies/whd/fact-sheets/21-flsa-recordkeeping",
     "The payroll records employers must keep. Every bonus, its dollar value on the day it is paid and how it was worked out are kept and shown to the team member."),
    ("Notice 2014-21: virtual currency guidance", "Internal Revenue Service", "2014", "https://www.irs.gov/pub/irs-drop/n-14-21.pdf",
     "Virtual currency paid to employees is wages, valued in dollars on the day it is paid, and subject to income tax withholding and payroll taxes, reported on Form W-2."),
    ("Frequently asked questions on virtual currency transactions", "Internal Revenue Service", "", "https://www.irs.gov/individuals/international-taxpayers/frequently-asked-questions-on-virtual-currency-transactions",
     "Your tax basis in Bitcoin received as wages is its dollar value when received; selling or spending it later can create a gain or loss. The app keeps those records for each person."),
    ("Digital assets", "Internal Revenue Service", "", "https://www.irs.gov/filing/digital-assets",
     "The IRS overview of how digital assets are taxed and the digital-asset question on every tax return."),
    ("About Form 1099-DA, digital asset proceeds from broker transactions", "Internal Revenue Service", "", "https://www.irs.gov/forms-pubs/about-form-1099-da",
     "Brokers now report digital asset sales to the IRS on Form 1099-DA. Any licensed provider that converts a team member's Bitcoin to dollars handles this reporting."),
    ("Publication 15 (Circular E), Employer's Tax Guide", "Internal Revenue Service", "", "https://www.irs.gov/publications/p15",
     "The employer's rulebook for withholding, including how supplemental wages such as bonuses are withheld. Paywell bonuses go through normal payroll withholding."),
    ("Understanding employment taxes", "Internal Revenue Service", "", "https://www.irs.gov/businesses/small-businesses-self-employed/understanding-employment-taxes",
     "Income tax withholding, Social Security, Medicare and unemployment taxes that apply to all wages, bonuses included."),
    ("Application of FinCEN's regulations to certain business models involving convertible virtual currencies", "FinCEN, U.S. Treasury", "2019", "https://www.fincen.gov/resources/statutes-regulations/guidance/application-fincens-regulations-certain-business-models",
     "Explains when handling other people's virtual currency makes a company a money transmitter. Unhosted wallets, where only the user holds the keys, are treated differently. Our wallet is non-custodial: only the person's passkey can open it."),
    ("Money services business definition", "FinCEN, U.S. Treasury", "", "https://www.fincen.gov/money-services-business-definition",
     "Who must register as a money services business. Converting dollars and Bitcoin is done only through licensed providers, never by Paywell itself."),
    ("Money Transmission Modernization Act", "Conference of State Bank Supervisors", "", "https://www.csbs.org/csbs-money-transmission-modernization-act-mtma",
     "The model law many states use for licensing money transmitters, including virtual currency. It is why real money waits until licensed partners and state rules are in place."),
    ("FTC announces final rule banning fake reviews and testimonials", "Federal Trade Commission", "2024", "https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials",
     "The federal rule bans fake reviews, buying reviews and suppressing negative ones. Paywell ratings are never bought, never edited, and low ratings are checked, not hidden."),
    ("Web Authentication Level 3", "W3C", "", "https://www.w3.org/TR/webauthn-3/",
     "The open standard behind passkeys, including the PRF extension that lets a passkey produce a secret key. We use it for sign-in and to lock the wallet backup."),
    ("Passkeys", "FIDO Alliance", "", "https://fidoalliance.org/passkeys/",
     "Passkeys replace passwords with a key kept on your device and unlocked by your face, fingerprint or screen lock. They can't be phished or reused."),
    ("Implementing phishing-resistant MFA", "CISA", "2022", "https://www.cisa.gov/sites/default/files/publications/fact-sheet-implementing-phishing-resistant-mfa-508c.pdf",
     "The U.S. cybersecurity agency calls FIDO/WebAuthn sign-in the gold standard against phishing. That is why Paywell has no passwords at all."),
    ("RFC 5869: HKDF key derivation", "IETF", "2010", "https://www.rfc-editor.org/rfc/rfc5869",
     "The standard method we use to turn the passkey's secret into two separate keys: one to lock the wallet backup and one to prove it is yours."),
    ("Bitcoin: a peer-to-peer electronic cash system", "Satoshi Nakamoto", "2008", "https://bitcoin.org/bitcoin.pdf",
     "The original paper describing Bitcoin, the network our bonuses are paid on."),
    ("BIP 39: mnemonic code for generating deterministic keys", "Bitcoin Improvement Proposals", "", "https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki",
     "The standard for wallet backup words. Our wallet uses it, so a person can always move their wallet to any other standard wallet."),
    ("BIP 84: derivation scheme for P2WPKH accounts", "Bitcoin Improvement Proposals", "", "https://github.com/bitcoin/bips/blob/master/bip-0084.mediawiki",
     "The standard address type our wallet uses, supported by nearly every modern wallet."),
    ("BIP 325: Signet", "Bitcoin Improvement Proposals", "", "https://github.com/bitcoin/bips/blob/master/bip-0325.mediawiki",
     "The test network our test mode runs on. Signet coins have no value, so anyone can try the whole app safely."),
  ])

SITES['petgrove.ai'] = dict(
  intro="We care for dogs and cats through daycare, boarding, grooming and private cat suites. Here is the public research behind how we design their days.",
  items=[
    ("Will a hiding box provide stress reduction for shelter cats?", "Vinke et al., Applied Animal Behaviour Science", "2014", "https://research-portal.uu.nl/en/publications/will-a-hiding-box-provide-stress-reduction-for-shelter-cats/",
     "Cats given a place to hide adjusted to a new space faster and showed less stress. Every cat suite we plan has hiding spots."),
    ("The effect of a hiding box on stress levels in Dutch shelter cats: a randomized controlled trial", "van der Leij et al., PLOS ONE", "2019", "https://pmc.ncbi.nlm.nih.gov/articles/PMC6791553/",
     "A larger trial confirmed that a hiding box lowered stress in cats during their first days in a new place."),
    ("2015 AAHA Canine and Feline Behavior Management Guidelines", "American Animal Hospital Association", "2015", "https://www.aaha.org/aaha-guidelines/behavior-management/",
     "Veterinary guidelines on reading stress in dogs and cats, using reward-based handling and giving animals enrichment and choice."),
    ("2022 State of U.S. Pet Obesity Report", "Association for Pet Obesity Prevention", "2022", "https://petobesityprevention.org/2022-state-of-pet-obesity-report-summary",
     "Most dogs and cats seen by vets are overweight. Daily play and exercise in daycare help keep pets fit."),
    ("The impact of free-ranging domestic cats on wildlife of the United States", "Loss, Will and Marra, Nature Communications", "2013", "https://www.nature.com/articles/ncomms2380",
     "Free-roaming cats kill billions of birds and small mammals a year. Secure catios let cats enjoy fresh air safely while protecting wildlife."),
  ])

SITES['pureloo.ai'] = dict(
  intro="We are designing a bidet that fits almost any toilet with no plumbing: its own water bottle, swappable batteries and replaceable parts. Here is the public research behind the design. This is not medical advice.",
  items=[
    ("Be kind to your behind: a systematic review of the habitual use of bidets in benign perianal disease", "Systematic review, PMC", "2022", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9173983/",
     "A review of the medical studies on regular bidet use found the evidence is still limited and mixed, and that very strong pressure may irritate. Our default is gentle, and the pressure is always in your hand."),
    ("Bidet toilet use and incidence of hemorrhoids or urogenital infections: a one-year follow-up", "Follow-up web survey study (PMC)", "2017", "https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5345955/",
     "A large Japanese follow-up survey did not find that regular bidet toilet use raised the risk of hemorrhoids or urogenital infections."),
    ("Bidet toilet seats with warm-water tanks: residual chlorine, microbial community, and structural analyses", "Journal of Water and Health", "2016", "https://doi.org/10.2166/wh.2015.057",
     "Warm-water tanks in bidet seats lost their chlorine and could grow bacteria. That is why we never keep warm water waiting: we warm one wash at a time, and keep stored water cool, dark and fresh."),
    ("Public health and healthcare-associated risk of electric, warm-water bidet toilets", "Journal of Hospital Infection", "2017", "https://pubmed.ncbi.nlm.nih.gov/28756169/",
     "A review of bidet toilets in hospitals points to nozzles and warm-water parts as places germs can live. Our nozzle rinses itself before and after every wash and snaps out to be cleaned or replaced."),
    ("Safe water storage", "U.S. Centers for Disease Control and Prevention", "", "https://www.cdc.gov/global-water-sanitation-hygiene/about/about-safe-water-storage.html",
     "Covered containers that are cleaned often keep stored water cleaner. Our bottle is closed, opaque, wide-mouthed for washing and dishwasher safe."),
    ("The potential of wash-and-dry toilets to improve the toileting experience for nursing home residents", "The Gerontologist", "2005", "https://pubmed.ncbi.nlm.nih.gov/16199405/",
     "Wash-and-dry toilets helped some nursing home residents use the toilet more independently, so our controls work by touch."),
    ("Wipe or wash? Do bidets save forest and water resources?", "Scientific American", "", "https://www.scientificamerican.com/article/earth-talks-bidets/",
     "Making toilet paper takes trees, water and energy. A bidet uses a small amount of water per wash and can cut paper use sharply."),
    ("Airline passengers and batteries", "U.S. Federal Aviation Administration", "", "https://www.faa.gov/hazmat/packsafe/airline-passengers-and-batteries",
     "Lithium-ion batteries of 100 watt-hours or less are the easiest to carry and ship, so our packs stay at 90 watt-hours."),
    ("ASME A112.4.2 / CSA B45.16: personal hygiene devices for water closets", "ASME and CSA Group", "2021", "https://webstore.ansi.org/standards/asme/asmea1122021csab451621",
     "The North American standard for bidet seats and similar devices. We are designing to be tested against it before anything is sold."),
    ("Residential toilets", "U.S. EPA WaterSense", "", "https://www.epa.gov/watersense/residential-toilets",
     "Toilets are the largest use of water inside most homes. Keeping the toilet you have, and adding a bidet to it, avoids making and shipping a new one."),
  ])

SITES['quillflow.ai'] = dict(
  intro="We are building a calm, private place to write. Here is the public research on what writing does for people.",
  items=[
    ("Writing about emotional experiences as a therapeutic process", "Pennebaker, Psychological Science", "1997", "https://sanlab.psych.ucla.edu/wp-content/uploads/sites/31/2016/03/Pennebaker_Psychscience_1997.pdf",
     "James Pennebaker's research found that writing about difficult experiences for a few short sessions was linked with better mood and health in many studies."),
    ("Writing about emotions may ease stress and trauma", "Harvard Health Publishing", "", "https://www.health.harvard.edu/healthbeat/writing-about-emotions-may-ease-stress-and-trauma",
     "A plain-language summary of expressive writing research and how to try it."),
    ("The pen is mightier than the keyboard", "Mueller and Oppenheimer, Psychological Science", "2014", "https://pubmed.ncbi.nlm.nih.gov/24760141/",
     "Students who took notes by hand wrote less word-for-word and understood ideas better than students typing on laptops."),
    ("Replication finds no immediate advantage to writing notes by hand", "Association for Psychological Science", "2019", "https://www.psychologicalscience.org/news/releases/no-benefit-handwriting-notes.html",
     "A later replication did not find the same advantage, a reminder that how you write, slowly and in your own words, may matter more than the tool."),
  ])

SITES['rootwardgardens.ai'] = dict(
  intro="We plant and care for yards and gardens. Here is the public research on native plants, trees and water that guides our designs.",
  items=[
    ("Native plants improve breeding and foraging habitat for an insectivorous bird", "Narango, Tallamy and Marra, PNAS (Smithsonian summary)", "2018", "https://nationalzoo.si.edu/news/new-smithsonian-study-links-declines-suburban-backyard-birds-presence-nonnative-plants",
     "Chickadees only kept their numbers up in yards where most of the plants were native, because native plants feed the caterpillars that baby birds need."),
    ("Non-native plants, birds and insects", "University of Delaware UDaily", "2018", "https://www.udel.edu/udaily/2018/october/non-native-plants-birds-insects-washington-chickadee-desiree-narango-doug-tallamy/",
     "The research team explains how even small changes, like swapping some ornamental shrubs for native ones, make a yard more alive."),
    ("Tree and forest effects on air quality and human health in the United States", "Nowak et al., Environmental Pollution (USDA Forest Service)", "2014", "https://www.itreetools.org/documents/628/nrs_2014_nowak_001.pdf",
     "US trees remove millions of tons of air pollution each year, preventing illness and saving lives, mostly in cities."),
    ("WaterSense statistics and facts", "U.S. Environmental Protection Agency", "", "https://www.epa.gov/watersense/statistics-and-facts",
     "Outdoor watering is a large share of household water use, and much of it is wasted through overwatering. Smart irrigation and the right plants cut that waste."),
  ])

SITES['sidestreetmakers.com'] = dict(
  intro="We build Adirondack chairs from solid recycled-plastic lumber, with every board and bolt replaceable. Here is the public research on synthetic lumber and the chair itself.",
  items=[
    ("ASTM D6662: Standard specification for polyolefin-based plastic lumber decking boards", "ASTM International", "2022", "https://store.astm.org/d6662-22.html",
     "The industry standard for plastic lumber made from polyethylene and similar plastics sets tests for strength, stiffness, slip resistance and weathering. It is the benchmark we hold our boards to."),
    ("Structural properties of recycled HDPE plastic lumber decking planks", "Missouri State University / Missouri S&T", "", "https://scholarsmine.mst.edu/mec_aereng_facwork/769",
     "Engineers tested recycled high-density polyethylene planks and measured how they bend and creep under load. Plastic lumber is less stiff than wood, so thicker boards and good support spacing matter."),
    ("Plastics: material-specific data", "U.S. Environmental Protection Agency", "", "https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/plastics-material-specific-data",
     "Only a small share of US plastic is recycled. HDPE bottles and jugs are among the most recycled plastics, which makes them a good source for long-lasting lumber."),
    ("PE: protecting against the sun", "UL Prospector", "", "https://ulprospector.ul.com/21276/pe-protecting-against-the-sun-guide-to-platic-us-resistance/",
     "Sunlight breaks down plain polyethylene over time. UV stabilizers and pigments added during manufacturing are what let outdoor plastic lumber keep its color and strength for years."),
    ("Adirondack chair", "Wikipedia", "", "https://en.wikipedia.org/wiki/Adirondack_chair",
     "The design began as the Westport chair, made by Thomas Lee in Westport, New York, around 1903, and patented by Harry Bunnell in 1905. Its wide arms and low, sloped seat are why it stays so comfortable."),
    ("How the Adirondack chair became the feel-good recliner", "Smithsonian Magazine", "", "https://www.smithsonianmag.com/innovation/how-adirondack-chair-became-feel-good-recliner-cures-what-ails-you-180978322/",
     "The story of how a simple plank chair from the mountains became an American classic."),
  ])

SITES['tradenook.ai'] = dict(
  intro="Tradenook helps neighbors swap, consign and pass along good things through local nooks and a simple website with a built-in Bitcoin wallet. Here is the public research on reuse, fair matching, Bitcoin and passkeys that shapes how we work.",
  items=[
    ("Reducing and reusing basics", "U.S. Environmental Protection Agency", "", "https://www.epa.gov/recycle/reducing-and-reusing-basics",
     "Reusing things keeps them out of landfills and avoids the energy and materials needed to make new ones. The EPA ranks reuse above recycling for that reason."),
    ("Measuring the environmental, economic and social impacts of reuse", "NSW Environment Protection Authority", "", "https://www.epa.nsw.gov.au/Working-together/Partnerships-with-the-EPA/Measuring-impacts-of-reuse",
     "An Australian government project measured how reuse organizations save materials and greenhouse gas emissions while also building community."),
    ("Resale grew 15 times faster than retail in 2023", "ThredUp Resale Report", "2024", "https://newsroom.thredup.com/news/thredup-12th-annual-resale-report",
     "An industry report found secondhand clothing sales grew much faster than new clothing sales in 2023, as more people choose used goods."),
    ("The Prize in Economic Sciences 2012: stable matching and market design", "The Royal Swedish Academy of Sciences (Nobel Prize)", "2012", "https://www.nobelprize.org/prizes/economic-sciences/2012/popular-information/",
     "Lloyd Shapley and Alvin Roth showed how to match people fairly when there are no prices, including trading cycles where each person gives one thing and gets another. Our trade chains build on this idea, with one simple rule: no haggling, and the first offer takes the item."),
    ("Bitcoin: A Peer-to-Peer Electronic Cash System", "Satoshi Nakamoto", "2008", "https://bitcoin.org/bitcoin.pdf",
     "The original Bitcoin paper describes money that moves directly between two people without a bank in the middle. Tradenook offers settle this way, wallet to wallet."),
    ("Passkeys", "FIDO Alliance", "", "https://fidoalliance.org/passkeys/",
     "Passkeys replace passwords with a key that stays on your own devices and can't be phished. Tradenook uses a passkey to lock each person's wallet backup."),
  ])

SITES['watchencyclopedia.org'] = dict(
  intro="We explain how watches work. These are the public sources on timekeeping history and science we rely on.",
  items=[
    ("How NIST-F2 works", "National Institute of Standards and Technology", "", "https://www.nist.gov/pml/time-and-frequency-division/background-how-nist-f2-works",
     "NIST explains how its cesium fountain clock defines the second by measuring the natural vibration of cesium atoms, the standard every watch is ultimately checked against."),
    ("Who was John Harrison?", "Royal Museums Greenwich", "", "https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem",
     "John Harrison's marine timekeepers, finished with H4 in 1759, solved the problem of finding longitude at sea by keeping accurate time aboard ship."),
    ("Milestones: Electronic Quartz Wristwatch, 1969", "IEEE (Engineering and Technology History Wiki)", "", "https://ethw.org/Milestones:Electronic_Quartz_Wristwatch%2C_1969",
     "The IEEE recognizes the Seiko Quartz Astron of 1969 as the first quartz wristwatch, the invention that made accurate watches affordable for everyone."),
  ])

SITES['moontrace.ai'] = dict(
  intro="Moontrace is developing the Communicator, a desk setup and early civilian space research. Here is the public research we study, in our own words, with links to every original source.",
  items=[
    ("The attentional cost of receiving a cell phone notification", "Stothart, Mitchum and Yehnert, Journal of Experimental Psychology", "2015", "https://www.sciencedaily.com/releases/2015/07/150709133044.htm",
     "Simply receiving a phone notification, without answering it, hurt people's performance on an attention task about as much as using the phone. A device with no notification stream is a design choice backed by research."),
    ("The mere presence of your smartphone reduces brain power", "Ward et al., Journal of the Association for Consumer Research (UT Austin summary)", "2017", "https://news.utexas.edu/2017/06/26/the-mere-presence-of-your-smartphone-reduces-brain-power",
     "Students did worse on memory and reasoning tests when their phone was on the desk, even face down and silent."),
    ("Reexamining the brain drain effect: a replication of Ward et al. (2017)", "Ruiz Pardo and Minda, Acta Psychologica", "2022", "https://pubmed.ncbi.nlm.nih.gov/36007374/",
     "A replication found weaker results than the original study, so the effect may be smaller than first reported. We share both so the picture is honest."),
    ("Checking email less frequently reduces stress", "Kushlev and Dunn, Computers in Human Behavior (UBC summary)", "2015", "https://psych.ubc.ca/news/checking-your-email-less-can-help-reduce-stress-new-study-by-phd-candidate-kostadin-kushlev/",
     "People who checked email a few times a day instead of constantly felt less stressed. Letting an agent sort messages and bring you only what matters follows the same idea."),
    ("FCC makes AI-generated voices in robocalls illegal", "Federal Communications Commission", "2024", "https://www.fcc.gov/document/fcc-makes-ai-generated-voices-robocalls-illegal",
     "The FCC ruled that AI-generated voices count as artificial voices under the Telephone Consumer Protection Act. Any AI agent that calls people must have consent and follow these rules."),
    ("Single Network Future: Supplemental Coverage from Space (Report and Order)", "Federal Communications Commission", "2024", "https://docs.fcc.gov/public/attachments/FCC-24-28A1.pdf",
     "The FCC created a framework that lets satellite operators partner with mobile carriers so ordinary devices can connect straight to satellites where there is no cell coverage."),
    ("Non-Terrestrial Networks (NTN) overview", "3GPP", "", "https://www.3gpp.org/technologies/deep-dive/ntn-overview",
     "The global mobile standards body explains how 5G was extended, starting with Release 17, to work over satellites and other non-ground networks, the technical basis for direct-to-device links."),
    ("Streamlining licensing procedures for small satellites", "Federal Communications Commission (Federal Register)", "2020", "https://www.federalregister.gov/documents/2020/07/20/2020-12013/streamlining-licensing-procedures-for-small-satellites",
     "The FCC created a simpler licensing path for small satellites on short missions, the kind of route a demonstration satellite through a licensed provider would follow."),
    ("In-space Servicing, Assembly and Manufacturing (ISAM) State of Play 2023", "NASA", "2023", "https://ntrs.nasa.gov/api/citations/20230013986/downloads/ISAM_State_of_Play_2023.pdf",
     "NASA's survey of robots and missions that inspect, repair, refuel and build things in orbit, from past demonstrations to programs in development."),
    ("Astrobee", "NASA Ames Research Center", "", "https://www.nasa.gov/ames/astrobee/",
     "Astrobee is a set of free-flying robots aboard the International Space Station used to test how robots can help astronauts and work on their own in space."),
    ("Digging into the new QD-OLED TVs", "IEEE Spectrum", "2022", "https://spectrum.ieee.org/qd-oled-2656060973",
     "How QD-OLED panels work: a blue OLED layer lights quantum dots that turn the light into red and green, for bright, saturated color. This is the panel type we target for our optional monitor."),
  ])


# Swapwell home equipment (pool system + hub; solar/battery moved to Sunlaid 2026-12-02). Sources mirror tools/hometech-gen/build.py.
import importlib.util as _ilu, os as _os
_spec = _ilu.spec_from_file_location("_ht", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "hometech-gen", "build.py"))
_ht_src = open(_spec.origin).read().split("# ---------- pages ----------")[0]
_ht = {}; exec(_ht_src, _ht)
SITES['swapwell.ai'] = dict(
  intro="We design home equipment built to be repaired, starting with an all-in-one electric pool system. Here is the public research behind every design choice.",
  items=[(t, who, "", u, why) for t, who, u, why in _ht["SRC_POOL"]])
SITES['stridewell.ai'] = dict(
  intro="We design prosthetic legs and robotic legs. Here is the public research on limb loss, prosthetic and powered legs, exoskeletons and the new science of restoring walking. This is not medical advice.",
  items=[
    ("Estimating the prevalence of limb loss in the United States: 2005 to 2050", "Ziegler-Graham et al., Archives of Physical Medicine and Rehabilitation", "2008", "https://pubmed.ncbi.nlm.nih.gov/18295618/",
     "About 1.6 million Americans were living with the loss of a limb in 2005, and the authors projected 3.6 million by 2050. Most amputations came from poor blood flow, often linked to diabetes, followed by injury; cancer was a small share."),
    ("WHO standards for prosthetics and orthotics", "World Health Organization and ISPO", "2017", "https://www.who.int/publications/i/item/9789241512480",
     "The WHO estimates tens of millions of people need a prosthesis or brace, and only a small fraction in low- and middle-income countries have one. Its standards set out how countries can build fair, quality prosthetics services and train the people to run them."),
    ("Design and clinical implementation of an open-source bionic leg", "Azocar et al., Nature Biomedical Engineering", "2020", "https://pmc.ncbi.nlm.nih.gov/articles/PMC7581510",
     "Researchers at the University of Michigan published a full open design for a powered knee and ankle, with parts, electronics and software, and showed people with above-knee amputations walking, standing and climbing stairs on it. It lowers the cost of entry for labs and shows what open hardware can do in this field."),
    ("A prosthesis driven by the nervous system helps people with amputation walk naturally", "MIT News (Song et al., Nature Medicine)", "2024", "https://news.mit.edu/2024/prosthesis-helps-people-with-amputation-walk-naturally-0701",
     "Seven people whose below-knee amputations kept leg muscles working in pairs controlled a powered ankle with their own muscle signals. They walked faster than people with a conventional amputation using the same ankle, and handled slopes, stairs and obstacles more naturally."),
    ("Bionic ankle-foot prosthesis normalizes walking gait for persons with leg amputation", "Herr and Grabowski, Proceedings of the Royal Society B", "2012", "https://pmc.ncbi.nlm.nih.gov/articles/PMC3234569",
     "A powered ankle that pushes off at the end of each step lowered the energy people used to walk and let them walk faster, bringing them close to people without an amputation. It is a small study, but a landmark for powered ankles."),
    ("Clinical effectiveness and safety of powered exoskeleton-assisted walking in patients with spinal cord injury", "Miller et al., Medical Devices: Evidence and Research", "2016", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4809334",
     "Across the studies reviewed, most people with spinal cord injury could walk in a powered exoskeleton after training, usually slowly and with crutches, and serious problems were rare. Some studies reported other benefits such as less pain and better bowel function, but the evidence for those is limited."),
    ("Walking naturally after spinal cord injury using a brain-spine interface", "Lorach et al., Nature", "2023", "https://pmc.ncbi.nlm.nih.gov/articles/PMC10709562",
     "A man paralyzed for more than ten years walked again using implants that read his intention to move in the brain and stimulated his spinal cord to carry it out. He could stand, walk and climb stairs, and regained some movement even with the system off."),
    ("Manufacturing guidelines: trans-tibial prosthesis", "International Committee of the Red Cross", "", "https://www.icrc.org/eng/assets/files/other/eng-transtibial.pdf",
     "The ICRC's free step-by-step guide to making a durable below-knee leg from polypropylene in a small workshop. It is one of the most widely used open manuals in the world for making legs where resources are limited."),
  ])
SITES['everbuilt.ai'] = dict(
  intro="We are designing whole homes made in our own factory from recycled and renewed synthetic materials: framing, rafters, wall and interior panels, roof, windows, plumbing, electrical, heating and cooling, all pre-cut, pre-assembled and joined on site with nothing cut there. Here is the public research behind our plans, including the hard parts: fire, creep, moisture, codes and what recycling can and cannot do. Nothing here is built or certified yet.",
  items=[
    ("Recycled plastics in infrastructure", "National Academies of Sciences, Engineering, and Medicine", "2023", "https://nap.nationalacademies.org/read/27172",
     "A major report on recycled plastics in roads, bridges and structures. It sees real promise and asks for more research on long-term performance, microplastic release and end of life, the same open questions we face."),
    ("Full-scale testing of thermoplastic composite I-beams for bridges", "U.S. Army Engineer Research and Development Center (via DTIC)", "", "https://apps.dtic.mil/sti/html/tr/AD1049228/index.html",
     "Full-size recycled thermoplastic composite beams tested for bridges. Hard test data like this is what each of our structural members will need."),
    ("ASCE/SEI 74-23: design of pultruded FRP structures", "American Society of Civil Engineers", "2023", "https://webstore.ansi.org/standards/asce/ascesei742023",
     "A recognized design method for structures built from pultruded glass-fiber composite shapes, the family our framing belongs to."),
    ("Modular construction: from projects to products", "McKinsey & Company", "2019", "https://www.mckinsey.com/industries/engineering-construction-and-building-materials/our-insights/modular-construction-from-projects-to-products",
     "Why factory building can cut build time a lot, and why it has boomed and busted before. Gains depend on steady demand, standard designs and well-run factories."),
    ("ICC and MBI release standards for off-site construction", "International Code Council", "2021", "https://www.iccsafe.org/building-safety-journal/press-releases/international-code-council-and-modular-building-institute-release-new-standards-for-off-site-construction",
     "ICC/MBI 1200 and 1205 set out how homes made off-site are designed, built, inspected and approved."),
    ("Assessment of alternate materials and methods", "International Code Council", "", "https://www.iccsafe.org/wp-content/uploads/Assessment-of-Alternate-Materials-and-Methods-of-Construction.pdf",
     "How a material the code does not name gets approved. The maker must prove it is at least as safe, and that burden is ours."),
    ("Home fire sprinkler myths and facts", "NFPA (via Home Fire Sprinkler Coalition)", "2024", "https://homefiresprinkler.org/wp-content/uploads/2024/06/NFPA-Sprinkler-Myths-and-Facts-Updated-6-2024.pdf",
     "Home sprinklers sharply cut the risk of dying in a home fire. Every Everbuilt home has them."),
    ("Natural vs synthetic home furnishings", "UL Fire Safety Research Institute", "", "https://fsri.org/research/new-comparison-natural-and-synthetic-home-furnishings",
     "Rooms full of synthetic materials reach deadly conditions faster. This is the main reason fire is the first thing we design for."),
    ("Core and manifold plumbing", "Building America Solution Center (PNNL, for DOE)", "", "https://basc.pnnl.gov/resource-guides/core-and-manifold-plumbing",
     "Group wet rooms around a central manifold to cut hot-water wait and waste. Our service core is built on it."),
    ("Understanding vapor barriers (BSD-106)", "Building Science Corporation", "2013", "https://buildingscience.com/sites/default/files/migrate/pdf/BSD-106_Understanding Vapor Barriers_2013.pdf",
     "Plastic skins block vapor, so walls must still be able to dry. Our wall has a ventilated rainscreen gap for this reason."),
    ("Plastics: material-specific data", "U.S. Environmental Protection Agency", "", "https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/plastics-material-specific-data",
     "Only a small share of U.S. plastic waste is recycled. Our feedstock is real but limited, and we will not overstate how much waste we remove."),
    ("What Katerra's demise means for modular", "Construction Dive", "2021", "https://www.constructiondive.com/news/what-does-katerras-demise-mean-for-the-contech-and-modular-industries/608037/",
     "A large factory builder that tried to own every step shut down in 2021. We do the same thing on purpose, so we grow slowly and keep one product line."),
  ])
SITES['platewell.ai'] = dict(
  intro="We are building a restaurant chain with a dining room, a pickup-only drive-through and our own delivery, cooked from scratch with food sourced locally from our partner farms. Here is the public research on food and health, food safety, restaurant and drive-through operations, delivery and local farms behind our plans. Guests order and pay ahead on our website, there is no cash at the restaurant, and our team works only inside. This is not medical advice.",
  items=[
    ("Ultra-processed diets cause excess calorie intake and weight gain", "Hall et al., Cell Metabolism (NIH news release)", "2019", "https://www.nih.gov/news-events/news-releases/nih-study-finds-heavily-processed-foods-cause-overeating-weight-gain",
     "In a tightly controlled NIH study, 20 adults ate about 500 more calories a day and gained weight on an ultra-processed diet compared with a whole-food diet matched for sugar, fat, salt and fiber. It is a small study, but the clearest evidence yet that processing itself changes how much people eat. It is why we cook from whole foods."),
    ("Healthy Eating Plate", "Harvard T.H. Chan School of Public Health, The Nutrition Source", "", "https://nutritionsource.hsph.harvard.edu/healthy-eating-plate/",
     "A simple guide to a healthy meal: half the plate vegetables and fruit, a quarter whole grains, a quarter healthy protein, healthy oils and water to drink. Our bowls and plates are built on this shape."),
    ("Primary prevention of cardiovascular disease with a Mediterranean diet supplemented with extra-virgin olive oil or nuts", "Estruch et al., New England Journal of Medicine (PREDIMED, republished)", "2018", "https://pubmed.ncbi.nlm.nih.gov/29549354/",
     "In a large Spanish trial of people at high heart risk, a Mediterranean diet with extra olive oil or nuts led to fewer heart attacks, strokes and heart deaths than advice to eat a low-fat diet. It is part of why we cook with olive oil and lean on vegetables, beans and fish."),
    ("Salt reduction fact sheet", "World Health Organization", "", "https://www.who.int/news-room/fact-sheets/detail/salt-reduction",
     "Most adults eat about twice the salt the WHO recommends, raising blood pressure and the risk of heart disease and stroke. Much of it comes from processed and restaurant food, so cutting salt in kitchens helps everyone who eats there."),
    ("Food Code 2022", "U.S. Food and Drug Administration", "2022", "https://www.fda.gov/food/fda-food-code/food-code-2022",
     "The FDA's model rules for restaurants and food stores, adopted by most states and counties: safe temperatures, cooking, cooling, hand washing, sick-worker rules and allergen awareness. Our kitchens, drive-through and delivery plans are written to meet it."),
    ("HACCP principles and application guidelines", "U.S. Food and Drug Administration", "", "https://www.fda.gov/food/hazard-analysis-critical-control-point-haccp/haccp-principles-application-guidelines",
     "The seven HACCP steps for preventing foodborne illness: find hazards, set critical control points and limits, monitor them, fix problems, verify the system works and keep records. Our food safety plan follows these steps from the farm delivery to your door."),
    ("Market phase-out of grease-proofing substances containing PFAS", "U.S. Food and Drug Administration", "2024", "https://www.fda.gov/food/process-contaminants-food/market-phase-out-grease-proofing-substances-containing-pfas",
     "The FDA announced that PFAS grease-proofing agents used in fast-food wrappers, bags and boxes are no longer being sold for food contact in the U.S. We specify packaging with no PFAS grease-proofing at all."),
    ("California Supreme Court upholds Prop 22", "CalMatters", "2024", "https://calmatters.org/economy/2024/07/prop-22-california-gig-work-law-upheld/",
     "California's top court upheld the 2020 ballot measure that lets app-based delivery companies treat drivers as independent contractors rather than employees. It shows the model most delivery runs on today, and why we chose a different one: every Platewell driver is our employee."),
    ("Regional Food Hub Resource Guide", "U.S. Department of Agriculture, Agricultural Marketing Service", "2012", "https://www.ams.usda.gov/sites/default/files/media/Regional%20Food%20Hub%20Resource%20Guide.pdf",
     "USDA's guide to food hubs: local groups that gather, store and deliver food from many small and mid-sized farms so restaurants, schools and stores can buy local food in volume. A key piece of how a chain can source locally."),
  ])
