#!/usr/bin/env python3
"""Research pages for the static app sites that live in their own repos.

Run: python3 tools/research-gen/apps.py /path/to/repos-parent
Each entry: domain -> (repo folder name, brand name, data). Uses build.build() with the repo root.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build import build  # noqa: E402

APPS = {
    'bucksley.ai': ('bucksley-site', 'Bucksley', {
        'intro': 'Public research on household money, budgeting and who should control your financial data.',
        'items': [
            ('Economic Well-Being of U.S. Households in 2024', 'Federal Reserve Board', '2025',
             'https://www.federalreserve.gov/publications/2025-economic-well-being-of-us-households-in-2024-executive-summary.htm',
             'The Fed surveys thousands of adults every year about how they are doing with money. The 2024 report tracks how many people could cover a surprise expense with cash, how many are doing at least okay, and how worries about prices shape everyday choices. It is a clear picture of why seeing all your money in one place matters.'),
            ('Personal Financial Data Rights rule', 'Consumer Financial Protection Bureau, Federal Register', '2024',
             'https://www.federalregister.gov/documents/2024/11/18/2024-25079/required-rulemaking-on-personal-financial-data-rights',
             'This rule says your bank account data belongs to you, and that you can share it with apps you choose and take it back. It limits what those apps may do with the data. Read-only apps that keep data on your own devices fit the spirit of this rule well.'),
        ]}),
    'textley.ai': ('textley-site', 'Textley', {
        'intro': 'Public research on writing code and text, and on working next to AI coding agents.',
        'items': [
            ('Measuring the impact of early-2025 AI on experienced open-source developer productivity', 'METR', '2025',
             'https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/',
             'In a randomized study, experienced developers working in their own large projects took longer with AI tools than without, even though they felt faster. The lesson we take: keep the agent optional and keep you in charge of your own files.'),
            ('The Impact of AI on Developer Productivity: Evidence from GitHub Copilot', 'Peng et al., arXiv', '2023',
             'https://arxiv.org/abs/2302.06590',
             'In a controlled test, programmers with an AI pair helper finished a small, well-defined task about half again as fast as those without one. Help works best on clear, bounded work.'),
            ('Experimental evidence on the productivity effects of generative AI', 'Noy and Zhang, Science (MIT summary)', '2023',
             'https://economics.mit.edu/news/study-finds-chatgpt-boosts-worker-productivity-some-writing-tasks',
             'Professionals given a writing assistant finished writing tasks faster and with better rated quality, and the biggest gains went to those who started out weaker. Good tools can narrow the gap between writers.'),
        ]}),
    'jobley.ai': ('jobley-site', 'Jobley', {
        'intro': 'Public research on volunteering: who does it, and what it does for people.',
        'items': [
            ('More than 75.7 million people volunteered in America', 'AmeriCorps', '2024',
             'https://americorps.gov/newsroom/press-release/more-757-million-people-volunteered-america-americorps-reports',
             'The national survey on volunteering found that about 28 percent of people in the United States volunteered through an organization, and many more helped neighbors informally. Giving time is common, and it is coming back after the pandemic dip.'),
            ('Is volunteering a public health intervention? A systematic review', 'Jenkinson et al., BMC Public Health', '2013',
             'https://pmc.ncbi.nlm.nih.gov/articles/PMC3766013',
             'A review of studies found volunteering is linked with lower depression, higher life satisfaction and better well-being, and some cohort studies found lower death rates. The authors say more trials are needed to prove cause and effect.'),
        ]}),
    'voxley.si': ('voxley-site', 'Voxley', {
        'intro': 'Public research on speaking instead of typing, and on capturing words as you say them.',
        'items': [
            ('Speech is 3x faster than typing for English and Mandarin text entry on mobile devices', 'Ruan et al., Stanford University', '2016',
             'https://news.stanford.edu/stories/2016/08/stanford-study-speech-recognition-faster-texting',
             'Researchers at Stanford found that people entered text about three times faster by speaking than by typing on a phone keyboard, with fewer errors once corrections were counted. Dictation is not just a convenience; it is often the faster way to write.'),
            ('The pen is mightier than the keyboard', 'Mueller and Oppenheimer, Psychological Science', '2014',
             'https://pubmed.ncbi.nlm.nih.gov/24760141/',
             'Students who typed lecture notes word for word remembered ideas less well than those who wrote shorter notes in their own words. Capturing words fast is great, and it still helps to reread and put ideas in your own words.'),
        ]}),
    'pulsecanvas.ai': ('pulsecanvas-website', 'PulseCanvas', {
        'intro': 'Public research on hearing the beat in music and turning sound into pictures.',
        'items': [
            ('OBTAIN: Real-time beat tracking in audio signals', 'Mottaghi et al., arXiv', '2017',
             'https://arxiv.org/pdf/1704.02216',
             'This paper describes a way to find the beat of music as it plays, with low delay, by watching for sudden changes in sound energy and keeping a running guess of the tempo. Live visuals depend on exactly this kind of fast beat finding.'),
            ('A Survey on Visualizations for Musical Data', 'Khulusi et al., Computer Graphics Forum', '2020',
             'https://imada.sdu.dk/u/stjaenicke/data/papers/A_Survey_on_Visualizations_for_Musical_Data.pdf',
             'A broad review of the many ways people have drawn music: from sheet music and waveforms to color, shape and motion driven by sound. It maps what each kind of picture is good at showing.'),
        ]}),
}

if __name__ == '__main__':
    parent = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser('~')
    only = set(sys.argv[2:])
    for domain, (folder, name, site) in APPS.items():
        if only and domain not in only:
            continue
        build(domain, site, d=os.path.join(parent, folder), name=name)
