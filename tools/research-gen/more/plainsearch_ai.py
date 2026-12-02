GROUPS = [
    ("How search engines rank pages", [
        ("The anatomy of a large-scale hypertextual web search engine", "Brin and Page, Computer Networks and ISDN Systems", "1998", "https://ethw.org/w/images/0/0a/Ref14b-BrinPage1998-AnatomySearchEngine.pdf",
         "This paper describes ranking pages partly by the links pointing to them, treating a link as a vote of confidence. Link signals still help sort the web, though people have learned to game them, so they cannot be the only measure of quality."),
        ("The probabilistic relevance framework: BM25 and beyond", "Robertson and Zaragoza, Foundations and Trends in Information Retrieval", "2009", "https://staff.city.ac.uk/~sbrp622/papers/foundations_bm25_review.pdf",
         "The authors explain the thinking behind BM25, a long-standing way to score how well a page's words match a query. It remains a strong, transparent baseline that newer methods are often measured against."),
        ("Accurately interpreting clickthrough data as implicit feedback", "Joachims et al., ACM SIGIR", "2005", "https://www.doi.org/10.1145/1076034.1076063",
         "Using eye tracking, researchers showed that people click top results partly just because they are on top. Clicks are a biased signal, so a ranker that learns from them has to correct for position."),
        ("Common Crawl overview", "Common Crawl Foundation", "", "https://commoncrawl.org/overview",
         "A nonprofit publishes a free, regularly refreshed copy of billions of web pages for anyone to study. Open crawls like this lower the barrier to building and testing an independent search index."),
    ]),
    ("Checking sources, spam and paid placement", [
        ("We compared eight AI search engines. They're all bad at citing news", "Tow Center for Digital Journalism, Columbia Journalism Review", "2025", "https://www.cjr.org/tow_center/we-compared-eight-ai-search-engines-theyre-all-bad-at-citing-news.php",
         "Asked to identify the source of news excerpts, AI search tools got it wrong in more than half of tests and rarely admitted uncertainty. Linking to the original page, rather than paraphrasing it, lets readers check for themselves."),
        ("Is Google getting worse? A longitudinal investigation of SEO spam in search engines", "Bevendorff et al., European Conference on Information Retrieval", "2024", "https://gwern.net/doc/technology/google/2024-bevendorff.pdf",
         "Over a year of product-review searches on three major engines, top results were often heavily optimized, affiliate-driven pages with thinner text. Engine updates helped only for a while, which shows how hard it is to keep spam out of rankings."),
        ("Letter to search engines on distinguishing advertisements from search results", "U.S. Federal Trade Commission", "2013", "https://www.ftc.gov/sites/default/files/attachments/press-releases/ftc-consumer-protection-staff-updates-agencys-guidance-search-engine-industryon-need-distinguish/130625searchenginespecializedletter.pdf",
         "FTC staff told search engines that paid placements must be clearly and prominently set apart from regular results with visible labels and shading. A search page with no paid ranking avoids the problem entirely."),
    ]),
]
