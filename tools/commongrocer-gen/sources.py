"""Public sources cited on Common Grocer pages. key -> (short label shown in the link, url). Facts checked 2026-12-03."""
S = {
 # what is in food
 'cdc-upf': ('CDC, NCHS Data Brief 536 (2025)', 'https://www.cdc.gov/nchs/products/databriefs/db536.htm'),
 'nih-upf': ('National Institutes of Health (2019)', 'https://www.nih.gov/news-events/news-releases/nih-study-finds-heavily-processed-foods-cause-overeating-weight-gain'),
 'bmj-upf': ('The BMJ, umbrella review (2024)', 'https://www.bmj.com/content/384/bmj-2023-077310'),
 'gao-gras': ('GAO report GAO-10-246, food additives', 'https://www.gao.gov/products/gao-10-246'),
 'fda-red3': ('FDA, Red No. 3 (2025)', 'https://www.fda.gov/food/hfp-constituent-updates/fda-revoke-authorization-use-red-no-3-food-and-ingested-drugs'),
 'fda-bvo': ('FDA, brominated vegetable oil (2024)', 'https://www.fda.gov/food/food-additives-petitions/brominated-vegetable-oil-bvo'),
 'fda-benzene': ('FDA, benzene in soft drinks', 'https://www.fda.gov/food/environmental-contaminants-food/questions-and-answers-occurrence-benzene-soft-drinks-and-other-beverages'),
 'fda-rawmilk': ('FDA, raw milk', 'https://www.fda.gov/food/buy-store-serve-safe-food/dangers-raw-milk-unpasteurized-milk-can-pose-serious-health-risk'),
 # pesticides and organic
 'usda-pdp': ('USDA Pesticide Data Program, 2024 summary', 'https://www.ams.usda.gov/press-release/usda-publishes-2024-pesticide-data-program-annual-summary'),
 'hyland': ('Hyland and others, Environmental Research (2019)', 'https://pubmed.ncbi.nlm.nih.gov/30765100/'),
 'berkeley-organic': ('UC Berkeley School of Public Health', 'https://publichealth.berkeley.edu/articles/spotlight/research/organic-diet-intervention-significantly-reduces-urinary-pesticide-levels-in-us-children-and-adults'),
 'stanford-organic': ('Stanford Medicine, review of 237 studies (2012)', 'https://med.stanford.edu/news/all-news/2012/09/little-evidence-of-health-benefits-from-organic-foods-study-finds.html'),
 'usda-organic': ('USDA organic standards', 'https://www.ams.usda.gov/grades-standards/organic-standards'),
 'cfr-land': ('7 CFR 205.202', 'https://www.law.cornell.edu/cfr/text/7/205.202'),
 'national-list': ('USDA National List', 'https://www.ams.usda.gov/rules-regulations/organic/national-list'),
 # animals
 'hmsa': ('USDA National Agricultural Library, Humane Methods of Slaughter Act', 'https://www.nal.usda.gov/humane-methods-slaughter-act'),
 '28hour': ('USDA National Agricultural Library, Twenty-Eight Hour Law', 'https://www.nal.usda.gov/animal-health-and-welfare/twenty-eight-hour-law'),
 'cagefree': ('USDA monthly cage-free shell egg report', 'https://www.ams.usda.gov/mnreports/pymcagefree.pdf'),
 'zuidhof': ('Zuidhof and others, Poultry Science (2014)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4988556/'),
 'avma-sows': ('American Veterinary Medical Association, sow housing review', 'https://www.avma.org/resources-tools/literature-reviews/welfare-implications-gestation-sow-housing'),
 'fda-hormones': ('FDA, steroid hormone implants', 'https://www.fda.gov/animal-veterinary/product-safety-information/steroid-hormone-implants-used-growth-food-producing-animals'),
 'fda-bst': ('FDA, bovine somatotropin', 'https://www.fda.gov/animal-veterinary/product-safety-information/bovine-somatotropin-bst'),
 'five-domains': ('Mellor and others, the Five Domains Model, Animals (2020)', 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7602120/'),
 'ny-declaration': ('New York Declaration on Animal Consciousness (2024)', 'https://sites.google.com/nyu.edu/nydeclaration/declaration'),
 'organic-livestock': ('USDA Organic Livestock and Poultry Standards', 'https://www.ams.usda.gov/rules-regulations/organic-livestock-and-poultry-standards'),
 # antibiotics
 'cdc-amr': ('CDC, antimicrobial resistance facts', 'https://www.cdc.gov/antimicrobial-resistance/data-research/facts-stats/index.html'),
 'fda-amr': ('FDA, 2024 summary of antimicrobial sales for farm animals', 'https://www.fda.gov/animal-veterinary/cvm-updates/fda-releases-annual-summary-sales-and-distribution-antimicrobials-2024-use-food-producing-animals'),
 # money and waste
 'food-dollar': ('USDA Economic Research Service, Food Dollar', 'https://www.ers.usda.gov/data-products/food-dollar/summary-findings'),
 'packers': ('USDA Economic Research Service (2024)', 'https://www.ers.usda.gov/amber-waves/2024/january/concentration-in-u-s-meatpacking-industry-and-how-it-affects-competition-and-cattle-prices'),
 'food-waste': ('USDA, food loss and waste', 'https://www.usda.gov/foodlossandwaste'),
 # choice
 'fmi': ('FMI, The Food Industry Association', 'https://www.fmi.org/our-research/food-industry-facts'),
 'jam': ('Iyengar and Lepper, Journal of Personality and Social Psychology (2000)', 'https://faculty.washington.edu/jdb/345/345%20Articles/Iyengar%20%26%20Lepper%20(2000).pdf'),
 'choice-meta': ('Scheibehenne and others, Journal of Consumer Research (2010)', 'https://abcwest.cogs.indiana.edu/pmwiki/pdf/scheibehenne.options.2010.pdf'),
 # packaging
 'epa-packaging': ('EPA, containers and packaging data', 'https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/containers-and-packaging-product-specific'),
 'epa-plastics': ('EPA, plastics data', 'https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/plastics-material-specific-data'),
 'ftc-recyclable': ('FTC Green Guides, 16 CFR 260.12', 'https://www.law.cornell.edu/cfr/text/16/260.12'),
 'ftc-recycled': ('FTC Green Guides, 16 CFR 260.13', 'https://www.law.cornell.edu/cfr/text/16/260.13'),
 'pierce-recycle': ('Pierce County curbside recycling list', 'https://www.piercecountywa.gov/4665/Detailed-Curbside-Recycling-List'),
 'cdc-honey': ('CDC, botulism prevention', 'https://www.cdc.gov/botulism/prevention/index.html'),
 'epa-recycle': ('EPA, how to recycle common recyclables', 'https://www.epa.gov/recycle/how-do-i-recycle-common-recyclables'),
 # grains
 'fda-oats': ('FDA health claim rule, 21 CFR 101.81', 'https://www.ecfr.gov/current/title-21/chapter-I/subchapter-B/part-101/subpart-E/section-101.81'),
 'bmj-grains': ('Aune and others, The BMJ (2016)', 'https://www.bmj.com/content/353/bmj.i2716'),
}
