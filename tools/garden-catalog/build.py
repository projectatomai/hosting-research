#!/usr/bin/env python3
"""Rootward Gardens starter catalog for the Home and Garden Designer: plants, houseplants,
ground covers and paths we carry, plus the "your space" pieces (house, driveway, walls...).

    python3 tools/garden-catalog/build.py

Writes apps/home-and-garden-designer/assets/catalog.json and domain-sites/rootwardgardens.ai/designer/catalog.json.
Edit the tables below to change what we carry. Our own made products (pots, beds, furniture) come from
tools/product-models instead. Sizes are in feet. Public domain (Unlicense).

Fields for plants: id, name, sci, cat, where (yard|home), shape, color, accent, w (grown spread),
h (grown height), s (spread at planting), size (container), yrs (years to grow up), sun (yard) or light (home),
water, salt, native, pets (safe for pets that chew), note.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", ".."))

F, P, S = "full", "part", "shade"

# id, name, sci, shape, color, accent, w, h, s, size, yrs, sun, water, salt, native, pets, note
YARD = {
 "Shade trees": [
  ("live-oak", "Live oak", "Quercus virginiana", "canopy", "#4f7d3a", "", 60, 50, 5, "30 gal", 25, [F, P], "low", "high", True, False,
   "Florida's great shade tree, and one of the best at standing up to hurricanes. Give it at least 20 ft from the house."),
  ("little-gem-magnolia", "Little Gem magnolia", "Magnolia grandiflora 'Little Gem'", "canopy", "#3f6b3a", "#f6f1e3", 12, 25, 3, "15 gal", 12, [F, P], "med", "med", True, True,
   "A compact magnolia with big white flowers. Fits smaller yards."),
  ("bald-cypress", "Bald cypress", "Taxodium distichum", "canopy", "#6f9a4a", "", 25, 60, 3, "15 gal", 15, [F], "med", "low", True, True,
   "Takes wet ground and dry spells. Soft needles turn rust in fall."),
  ("red-maple", "Florida red maple", "Acer rubrum", "canopy", "#6b8f3e", "#c4472f", 30, 45, 3, "15 gal", 12, [F, P], "high", "low", True, True,
   "Red flowers in late winter and fall color. Likes moist spots."),
  ("gumbo-limbo", "Gumbo limbo", "Bursera simaruba", "canopy", "#7aa04f", "", 35, 40, 4, "15 gal", 12, [F], "low", "high", True, True,
   "Peeling copper bark and strong in wind. Protect young trees from hard freezes."),
  ("dahoon-holly", "Dahoon holly", "Ilex cassine", "canopy", "#3d6b39", "#c8332b", 12, 30, 3, "15 gal", 12, [F, P], "med", "med", True, False,
   "Red winter berries for birds. Berries can upset pets' stomachs."),
  ("silver-buttonwood", "Silver buttonwood", "Conocarpus erectus var. sericeus", "canopy", "#a9b9a2", "", 15, 20, 3, "15 gal", 8, [F], "low", "high", True, True,
   "Silvery leaves and great near the water."),
  ("southern-red-cedar", "Southern red cedar", "Juniperus virginiana", "canopy", "#3e5e3a", "", 15, 35, 3, "15 gal", 15, [F], "low", "high", True, True,
   "An evergreen that makes a soft screen and shelters birds."),
  ("sea-grape", "Sea grape", "Coccoloba uvifera", "canopy", "#6f8f3c", "#7b3a6b", 20, 25, 3, "15 gal", 10, [F], "low", "high", True, True,
   "Big round leaves, edible grapes, and made for salt and sand."),
  ("crape-myrtle", "Crape myrtle", "Lagerstroemia indica", "canopy", "#5e8a45", "#e07fb0", 15, 20, 3, "15 gal", 8, [F], "low", "med", False, True,
   "Summer-long flowers and smooth bark. Never top it; prune lightly."),
 ],
 "Palms": [
  ("cabbage-palm", "Cabbage palm", "Sabal palmetto", "fan", "#6c8f3f", "", 12, 40, 8, "Field grown", 8, [F, P], "low", "high", True, True,
   "Florida's state tree. Tough in storms, salt and drought."),
  ("saw-palmetto", "Saw palmetto", "Serenoa repens", "fan", "#6f9443", "", 7, 6, 2, "3 gal", 10, [F, P, S], "low", "high", True, True,
   "A low native palm that feeds wildlife and needs almost nothing once settled."),
  ("silver-saw-palmetto", "Silver saw palmetto", "Serenoa repens (silver form)", "fan", "#9fb3a6", "", 7, 6, 2, "3 gal", 10, [F, P], "low", "high", True, True,
   "The blue-silver form of saw palmetto. A favorite accent."),
  ("needle-palm", "Needle palm", "Rhapidophyllum hystrix", "fan", "#4c7a3a", "", 6, 6, 2, "7 gal", 10, [P, S], "med", "low", True, True,
   "A shade-loving clumping palm with sharp needles at its base."),
  ("thatch-palm", "Florida thatch palm", "Thrinax radiata", "fan", "#5f8f45", "", 8, 20, 3, "15 gal", 10, [F, P], "low", "high", True, True,
   "A slim native palm for small yards and the coast."),
  ("foxtail-palm", "Foxtail palm", "Wodyetia bifurcata", "palm", "#4f8a3c", "", 12, 30, 6, "25 gal", 8, [F], "med", "med", False, True,
   "Full, bushy fronds on a smooth trunk."),
  ("pygmy-date-palm", "Pygmy date palm", "Phoenix roebelenii", "palm", "#5a8a40", "", 6, 10, 3, "15 gal", 6, [F, P], "med", "med", False, True,
   "A small palm for entries and pots. Sharp spines near the trunk."),
 ],
 "Fruit trees": [
  ("mango", "Mango", "Mangifera indica", "fruit", "#3f6e35", "#f2a33a", 20, 20, 3, "15 gal", 8, [F], "med", "low", False, True,
   "We prune mangos to stay small enough to pick. Needs full sun and frost protection when young."),
  ("avocado", "Avocado", "Persea americana", "fruit", "#43703a", "#5b7d2a", 20, 25, 3, "15 gal", 8, [F], "med", "low", False, False,
   "Plant two types that flower at different times for more fruit. Leaves and pits are not safe for pets."),
  ("lychee", "Lychee", "Litchi chinensis", "fruit", "#3e6b39", "#d2444f", 15, 20, 3, "15 gal", 8, [F], "med", "low", False, True,
   "A handsome evergreen with sweet summer fruit."),
  ("key-lime", "Key lime", "Citrus aurantiifolia", "fruit", "#4f7f3b", "#c6d44a", 10, 10, 2, "7 gal", 5, [F], "med", "med", False, False,
   "Grown in screened, certified houses to keep citrus disease out."),
  ("fig", "Fig", "Ficus carica", "fruit", "#5f8a45", "#6b3a5f", 12, 12, 2, "7 gal", 5, [F], "med", "med", False, False,
   "Sweet summer figs. The sap irritates skin and is not safe for pets."),
  ("banana", "Banana clump", "Musa", "tropical", "#6fa04a", "#f2d43a", 8, 14, 2, "7 gal", 1, [F], "high", "low", False, True,
   "Fast, leafy and fruiting in about a year. Loves water and compost."),
  ("papaya", "Papaya", "Carica papaya", "palm", "#6a9a45", "#e8a23a", 6, 12, 1.5, "3 gal", 1, [F], "med", "low", False, True,
   "Fruits in its first year. Short-lived, so plant a new one every few years."),
  ("jaboticaba", "Jaboticaba", "Plinia cauliflora", "fruit", "#3c6a36", "#4a2a5a", 10, 12, 2, "7 gal", 8, [F, P], "high", "low", False, True,
   "Grape-like fruit grows right on the trunk."),
  ("starfruit", "Starfruit", "Averrhoa carambola", "fruit", "#4a7a3a", "#e8cf3a", 15, 20, 3, "15 gal", 6, [F], "med", "low", False, False,
   "Star-shaped fruit. Not safe for pets."),
  ("barbados-cherry", "Barbados cherry", "Malpighia emarginata", "shrub", "#3f6e35", "#d13b3b", 8, 8, 2, "7 gal", 4, [F, P], "med", "med", False, True,
   "A shrub full of tart red cherries, rich in vitamin C."),
 ],
 "Shrubs": [
  ("firebush", "Firebush", "Hamelia patens", "shrub", "#4e7d3a", "#e2572b", 5, 8, 1.5, "3 gal", 3, [F, P], "low", "med", True, True,
   "Hummingbirds and butterflies love the orange-red flowers."),
  ("simpsons-stopper", "Simpson's stopper", "Myrcianthes fragrans", "shrub", "#46713a", "#f4f1e6", 8, 12, 2, "7 gal", 5, [F, P], "low", "high", True, True,
   "Fragrant white flowers and orange berries. Makes a great natural hedge."),
  ("wild-coffee", "Wild coffee", "Psychotria nervosa", "shrub", "#2f6a34", "#c8332b", 4, 5, 1.5, "3 gal", 3, [P, S], "med", "low", True, True,
   "Glossy leaves and red berries for birds. Made for shade."),
  ("walters-viburnum", "Walter's viburnum", "Viburnum obovatum", "shrub", "#4a7a3e", "#f4f1e6", 8, 10, 2, "3 gal", 4, [F, P], "med", "med", True, True,
   "Small leaves, spring flowers and easy to shape."),
  ("beautyberry", "American beautyberry", "Callicarpa americana", "shrub", "#6a9a4a", "#9b4fbd", 6, 6, 1.5, "3 gal", 2, [F, P], "med", "low", True, True,
   "Bright purple berries in fall that birds love."),
  ("cocoplum", "Cocoplum", "Chrysobalanus icaco", "shrub", "#4f803d", "", 8, 8, 1.5, "3 gal", 4, [F, P], "low", "high", True, True,
   "A dense hedge that handles salt spray."),
  ("dwarf-yaupon", "Dwarf yaupon holly", "Ilex vomitoria (dwarf)", "shrub", "#4c7a3c", "", 4, 3, 1.2, "3 gal", 4, [F, P], "low", "high", True, False,
   "A tidy round shrub. Leaves and berries can upset pets' stomachs."),
  ("marlberry", "Marlberry", "Ardisia escallonioides", "shrub", "#2f6234", "#3a2a3a", 6, 10, 1.5, "3 gal", 5, [P, S], "low", "med", True, True,
   "A shade shrub with fragrant flowers and black berries."),
  ("necklacepod", "Yellow necklacepod", "Sophora tomentosa", "shrub", "#9bb08a", "#f2c230", 6, 8, 1.5, "3 gal", 3, [F], "low", "high", True, False,
   "Silver leaves and yellow flower spikes. Seeds are toxic."),
  ("plumbago", "Plumbago", "Plumbago auriculata", "shrub", "#5f8f45", "#8db4e8", 6, 5, 1.5, "3 gal", 2, [F, P], "low", "med", False, False,
   "Sky-blue flowers most of the year."),
  ("dwarf-ixora", "Dwarf ixora", "Ixora (dwarf)", "shrub", "#3f6e35", "#e2483b", 4, 4, 1.2, "3 gal", 3, [F, P], "med", "low", False, True,
   "Clusters of red flowers. Likes slightly acid soil."),
  ("peregrina", "Peregrina", "Jatropha integerrima", "shrub", "#3f6e35", "#e0303a", 6, 10, 1.5, "3 gal", 3, [F], "low", "med", False, False,
   "Red flowers all year, loved by butterflies. Seeds are toxic."),
  ("hibiscus", "Tropical hibiscus", "Hibiscus rosa-sinensis", "shrub", "#3f6e35", "#e64f6b", 5, 8, 1.5, "3 gal", 3, [F], "med", "med", False, True,
   "Big tropical flowers in many colors."),
  ("coontie", "Coontie", "Zamia integrifolia", "cycad", "#3f6b36", "", 3, 3, 1, "3 gal", 6, [F, P, S], "low", "high", True, False,
   "A tough native cycad and the only food of the atala butterfly. Every part is toxic to pets."),
 ],
 "Flowers": [
  ("blanket-flower", "Blanket flower", "Gaillardia pulchella", "flower", "#6f9a4a", "#e8742d", 2, 1.5, 0.5, "1 gal", 1, [F], "low", "high", True, True,
   "Red and yellow flowers on sand. Blooms nearly all year."),
  ("dune-sunflower", "Dune sunflower", "Helianthus debilis", "flower", "#5f8f45", "#f2c230", 3, 2, 0.7, "1 gal", 1, [F], "low", "high", True, True,
   "A spreading sunflower for sunny, salty spots."),
  ("tropical-sage", "Tropical sage", "Salvia coccinea", "flower", "#5a8a44", "#d93a3a", 2, 3, 0.6, "1 gal", 1, [F, P], "low", "med", True, True,
   "Red spikes that hummingbirds visit all day."),
  ("porterweed", "Blue porterweed", "Stachytarpheta jamaicensis", "flower", "#4f803d", "#5b6fd6", 3, 3, 0.7, "1 gal", 1, [F, P], "low", "high", True, True,
   "The native low porterweed. A butterfly magnet."),
  ("swamp-milkweed", "Pink swamp milkweed", "Asclepias incarnata", "flower", "#5f8f45", "#e07fb0", 2, 4, 0.6, "1 gal", 1, [F], "high", "low", True, False,
   "The host plant for monarch caterpillars. Not safe for pets."),
  ("black-eyed-susan", "Black-eyed Susan", "Rudbeckia hirta", "flower", "#5f8f45", "#f2b52b", 2, 2, 0.6, "1 gal", 1, [F], "low", "med", True, True,
   "Cheerful gold flowers in summer."),
  ("tickseed", "Leavenworth's tickseed", "Coreopsis leavenworthii", "flower", "#6a9a4a", "#f2c230", 1.5, 2, 0.5, "1 gal", 1, [F], "low", "med", True, True,
   "A Florida wildflower with bright yellow daisies."),
  ("pentas", "Pentas", "Pentas lanceolata", "flower", "#4f803d", "#e45f9a", 2, 2, 0.6, "1 gal", 1, [F, P], "med", "low", False, True,
   "Star-shaped flower clusters for butterflies."),
  ("pineland-lantana", "Pineland lantana", "Lantana depressa", "flower", "#5a8a44", "#f2c230", 3, 1.5, 0.7, "1 gal", 1, [F], "low", "high", True, False,
   "The native low lantana. Leaves and berries are not safe for pets."),
  ("spiderwort", "Ohio spiderwort", "Tradescantia ohiensis", "flower", "#6f9a4a", "#7a5ad8", 1.5, 2, 0.5, "1 gal", 1, [F, P], "med", "low", True, True,
   "Blue-violet flowers each morning."),
  ("blue-flag-iris", "Blue flag iris", "Iris virginica", "flower", "#5f8f45", "#6b63d0", 2, 3, 0.6, "1 gal", 1, [F, P], "high", "low", True, False,
   "For rain gardens and wet edges."),
  ("pickerelweed", "Pickerelweed", "Pontederia cordata", "flower", "#4f803d", "#6a6ad8", 2, 3, 0.6, "1 gal", 1, [F], "high", "low", True, True,
   "Blue flower spikes for pond edges and rain gardens."),
  ("blue-eyed-grass", "Blue-eyed grass", "Sisyrinchium angustifolium", "flower", "#6f9a4a", "#6b8fe0", 1, 1, 0.4, "1 gal", 1, [F, P], "med", "low", True, True,
   "Tiny blue stars in spring."),
  ("bulbine", "Bulbine", "Bulbine frutescens", "flower", "#7aa04f", "#f29a2b", 2, 1.5, 0.6, "1 gal", 1, [F], "low", "high", False, True,
   "Succulent leaves and orange flower spikes."),
 ],
 "Grasses": [
  ("muhly-grass", "Muhly grass", "Muhlenbergia capillaris", "grass", "#6f9a4a", "#d77fb0", 3, 3, 1, "1 gal", 2, [F], "low", "high", True, True,
   "Clouds of pink plumes every fall."),
  ("fakahatchee-grass", "Fakahatchee grass", "Tripsacum dactyloides", "grass", "#5a8a44", "", 5, 5, 1.2, "3 gal", 2, [F, P], "med", "med", True, True,
   "A big, soft clumping grass for wet or dry spots."),
  ("sand-cordgrass", "Sand cordgrass", "Spartina bakeri", "grass", "#7a9a52", "", 5, 5, 1.2, "3 gal", 2, [F], "med", "high", True, True,
   "A fine-textured clump that handles salt and wet feet."),
  ("lovegrass", "Elliott's lovegrass", "Eragrostis elliottii", "grass", "#9fb3a6", "#c9c2b0", 2, 2, 0.6, "1 gal", 1, [F], "low", "high", True, True,
   "Blue-silver leaves and airy seed heads."),
  ("lemongrass", "Lemongrass", "Cymbopogon citratus", "grass", "#8ab04f", "", 3, 4, 1, "1 gal", 1, [F], "med", "low", False, False,
   "Fragrant leaves for cooking."),
 ],
 "Ferns and groundcovers": [
  ("sunshine-mimosa", "Sunshine mimosa", "Mimosa strigillosa", "ground", "#6a9a4a", "#e9a0c8", 3, 0.5, 0.8, "1 gal", 1, [F, P], "low", "med", True, True,
   "A low lawn alternative with pink puffball flowers. Spreads quickly."),
  ("frogfruit", "Frogfruit", "Phyla nodiflora", "ground", "#5f8f45", "#f4f1e6", 3, 0.3, 0.8, "1 gal", 1, [F, P], "low", "high", True, True,
   "A tough groundcover that feeds small butterflies."),
  ("leather-fern", "Giant leather fern", "Acrostichum danaeifolium", "fern", "#4f7f3b", "", 6, 8, 1.5, "3 gal", 3, [F, P], "high", "high", True, True,
   "A huge native fern for wet, salty spots."),
  ("shield-fern", "Southern shield fern", "Thelypteris kunthii", "fern", "#6a9a4a", "", 2.5, 3, 0.8, "1 gal", 2, [P, S], "med", "low", True, True,
   "A soft green fern that fills shady beds."),
  ("swamp-fern", "Swamp fern", "Telmatoblechnum serrulatum", "fern", "#5a8a44", "", 3, 3, 0.8, "1 gal", 2, [P, S], "high", "med", True, True,
   "For damp shade under trees."),
 ],
 "Vines": [
  ("coral-honeysuckle", "Coral honeysuckle", "Lonicera sempervirens", "vine", "#4f803d", "#d9443a", 6, 15, 1, "3 gal", 2, [F, P], "med", "low", True, True,
   "Red tube flowers for hummingbirds. Grow it on a trellis or fence."),
  ("passion-vine", "Purple passionflower", "Passiflora incarnata", "vine", "#5a8a44", "#8e5fd0", 6, 15, 1, "3 gal", 1, [F, P], "low", "med", True, True,
   "Host plant for gulf fritillary and zebra longwing butterflies."),
  ("crossvine", "Crossvine", "Bignonia capreolata", "vine", "#4a7a3e", "#d86a2c", 6, 20, 1, "3 gal", 2, [F, P], "med", "low", True, True,
   "Orange trumpet flowers in spring."),
  ("carolina-jessamine", "Carolina jessamine", "Gelsemium sempervirens", "vine", "#4f803d", "#f2d03a", 5, 15, 1, "3 gal", 2, [F, P], "med", "med", True, False,
   "Fragrant yellow flowers in late winter. Toxic to people and pets."),
 ],
 "Vegetables and herbs": [
  ("tomato", "Tomato", "Solanum lycopersicum", "veg", "#4f803d", "#d9443a", 2, 5, 0.8, "4 in", 0.3, [F], "med", "low", False, False,
   "Grow in the cool season here, fall to spring. Leaves are not safe for pets."),
  ("everglades-tomato", "Everglades tomato", "Solanum pimpinellifolium", "veg", "#5a8a44", "#d9443a", 3, 4, 0.8, "4 in", 0.3, [F], "low", "low", False, False,
   "Tiny tomatoes that keep going in summer heat."),
  ("sweet-pepper", "Sweet pepper", "Capsicum annuum", "veg", "#3f6e35", "#4caf50", 1.5, 2.5, 0.6, "4 in", 0.3, [F], "med", "low", False, True,
   "Plant in fall or early spring."),
  ("datil-pepper", "Datil pepper", "Capsicum chinense", "veg", "#3f6e35", "#f29a2b", 2, 3, 0.6, "4 in", 0.3, [F], "med", "low", False, True,
   "A hot Florida heirloom pepper."),
  ("okra", "Okra", "Abelmoschus esculentus", "veg", "#5f8f45", "#e8e0a0", 2, 5, 0.6, "4 in", 0.3, [F], "med", "low", False, True,
   "Loves summer heat."),
  ("seminole-pumpkin", "Seminole pumpkin", "Cucurbita moschata", "vine", "#5a8a44", "#e8902b", 8, 1.5, 1, "4 in", 0.3, [F], "med", "low", False, True,
   "A Florida heritage squash that sprawls and shrugs off heat and bugs."),
  ("sweet-potato", "Sweet potato", "Ipomoea batatas", "ground", "#4f803d", "#a35b8a", 4, 1, 0.8, "4 in", 0.3, [F], "med", "med", False, True,
   "A summer groundcover with roots to dig in fall."),
  ("lettuce", "Lettuce", "Lactuca sativa", "veg", "#8ac05a", "", 1, 1, 0.5, "4 in", 0.2, [F, P], "med", "low", False, True,
   "A cool-season crop. Sow every few weeks fall through spring."),
  ("basil", "Basil", "Ocimum basilicum", "veg", "#5aa04a", "", 1.5, 2, 0.5, "4 in", 0.2, [F], "med", "low", False, True,
   "Pinch the flowers off to keep leaves coming."),
  ("cuban-oregano", "Cuban oregano", "Plectranthus amboinicus", "veg", "#8ab06a", "", 2, 1.5, 0.6, "4 in", 0.5, [F, P], "low", "med", False, False,
   "Fuzzy, fragrant leaves that thrive in heat."),
  ("rosemary", "Rosemary", "Salvia rosmarinus", "shrub", "#6f8f6a", "#8db4e8", 3, 3, 0.8, "1 gal", 1, [F], "low", "high", False, True,
   "Likes sandy, fast-draining soil and full sun."),
  ("pineapple", "Pineapple", "Ananas comosus", "succulent", "#6f8f55", "#e8b02b", 3, 3, 1, "1 gal", 2, [F, P], "low", "med", False, True,
   "Plant a top and harvest in about two years."),
 ],
}

# Houseplants: id, name, sci, shape, color, accent, w, h, s, size, yrs, light, water, pets, note
HOME = [
  ("snake-plant", "Snake plant", "Dracaena trifasciata", "sword", "#4f7f4a", "#d6d28a", 1.5, 3, 1.2, "10 in pot", 3, "low", "low", False, "Nearly impossible to kill. Water once a month."),
  ("golden-pothos", "Golden pothos", "Epipremnum aureum", "trail", "#5f9a45", "#e2d96a", 2, 2, 1.2, "8 in pot", 2, "low", "med", False, "Trails from shelves and baskets. Easy in low light."),
  ("zz-plant", "ZZ plant", "Zamioculcas zamiifolia", "sword", "#2f6a34", "", 2, 3, 1.2, "10 in pot", 3, "low", "low", False, "Glossy and slow. Happy in dim corners."),
  ("peace-lily", "Peace lily", "Spathiphyllum", "tropical", "#2f6a34", "#f6f3e6", 2, 2.5, 1.2, "10 in pot", 2, "low", "high", False, "White flowers in low light. Droops when thirsty."),
  ("monstera", "Monstera", "Monstera deliciosa", "tropical", "#2f6a34", "", 4, 6, 2, "12 in pot", 4, "medium", "med", False, "Big split leaves. Give it a pole to climb."),
  ("fiddle-leaf-fig", "Fiddle-leaf fig", "Ficus lyrata", "tropical", "#3f6e35", "", 3, 7, 1.5, "12 in pot", 5, "bright", "med", False, "Wants bright light and hates being moved."),
  ("white-bird-of-paradise", "White bird of paradise", "Strelitzia nicolai", "tropical", "#3f6e35", "", 4, 7, 2, "14 in pot", 5, "bright", "med", False, "Huge paddle leaves for a sunny room."),
  ("rubber-plant", "Rubber plant", "Ficus elastica", "tropical", "#2a4a2f", "", 2.5, 6, 1.2, "12 in pot", 4, "medium", "med", False, "Deep green, glossy leaves."),
  ("parlor-palm", "Parlor palm", "Chamaedorea elegans", "palm", "#4f8a3c", "", 2, 4, 1.2, "10 in pot", 4, "low", "med", True, "A small, soft palm that is safe for pets."),
  ("areca-palm", "Areca palm", "Dypsis lutescens", "palm", "#7aa04f", "", 4, 7, 2, "14 in pot", 4, "bright", "med", True, "Feathery fronds for a bright room. Safe for pets."),
  ("boston-fern", "Boston fern", "Nephrolepis exaltata", "fern", "#6aa04a", "", 2.5, 2, 1.5, "10 in basket", 2, "medium", "high", True, "Lush and safe for pets. Likes humid bathrooms."),
  ("calathea", "Calathea", "Goeppertia", "tropical", "#3f6e45", "#b04a6a", 2, 2, 1.2, "8 in pot", 2, "low", "high", True, "Painted leaves that fold up at night. Safe for pets."),
  ("spider-plant", "Spider plant", "Chlorophytum comosum", "grass", "#8ac05a", "#f4f1e6", 2, 1.5, 1, "8 in pot", 2, "medium", "med", True, "Easy, fast and safe for pets. Makes baby plants to share."),
  ("heartleaf-philodendron", "Heartleaf philodendron", "Philodendron hederaceum", "trail", "#4f8a3c", "", 2, 2, 1.2, "8 in pot", 2, "low", "med", False, "Heart-shaped leaves that trail or climb."),
  ("bromeliad", "Bromeliad", "Guzmania", "succulent", "#4f803d", "#d9443a", 1.5, 1.5, 1.2, "6 in pot", 1, "medium", "low", True, "A bright flower spike that lasts for months. Safe for pets."),
  ("moth-orchid", "Moth orchid", "Phalaenopsis", "flower", "#3f6e35", "#c86ad8", 1, 2, 0.8, "5 in pot", 1, "medium", "low", True, "Flowers for months. Water when the roots turn silver."),
  ("aloe", "Aloe", "Aloe vera", "succulent", "#7a9a6a", "", 1.5, 2, 1, "6 in pot", 2, "bright", "low", False, "A sunny-sill succulent. Not safe for pets."),
  ("haworthia", "Zebra haworthia", "Haworthiopsis attenuata", "succulent", "#3f6e45", "#f4f1e6", 0.5, 0.5, 0.4, "4 in pot", 2, "bright", "low", True, "A tiny striped succulent. Safe for pets."),
  ("chinese-evergreen", "Chinese evergreen", "Aglaonema", "tropical", "#4f7f4a", "#d6c7a0", 2, 2, 1.2, "10 in pot", 3, "low", "med", False, "Patterned leaves that handle low light."),
  ("cast-iron-plant", "Cast iron plant", "Aspidistra elatior", "sword", "#2f5a34", "", 2, 2.5, 1.2, "10 in pot", 3, "low", "low", True, "As tough as its name. Safe for pets."),
  ("kitchen-herbs", "Kitchen herb trio", "Basil, parsley and chives", "veg", "#5aa04a", "", 1.5, 1, 1.2, "8 in pot", 0.2, "bright", "med", False, "Fresh herbs on a sunny sill. Chives are not safe for pets."),
]

# Ground covers and paths, sold by area: id, name, pattern, color, accent, w, d (default ft), est, note
GROUND = [
  ("pine-bark-mulch", "Pine bark mulch", "mulch", "#8a5a3a", "", 10, 6, "mulch3", "Keeps roots cool and weeds down. Spread 2 to 3 in deep, never against trunks."),
  ("pine-straw", "Pine straw", "straw", "#b98a4a", "", 10, 6, "straw", "Light, airy mulch that knits together on slopes."),
  ("shell-path", "Crushed shell path", "shell", "#e8e0cc", "", 4, 16, "shell2", "A bright Florida path that lets rain soak in."),
  ("pea-gravel", "Pea gravel", "gravel", "#b9b2a3", "", 6, 6, "shell2", "For paths, dry beds and around pots."),
  ("brick-pavers", "Brick pavers", "pavers", "#b65c42", "", 12, 12, "", "A classic patio laid on sand so water drains through the joints."),
  ("stone-pavers", "Stone pavers", "stone", "#d9cbb0", "", 12, 12, "", "Large, cool-colored pavers that stay comfortable underfoot."),
  ("flagstone", "Flagstone path", "flag", "#a99f8f", "", 4, 12, "", "Irregular stones set in gravel or groundcover."),
  ("perennial-peanut", "Perennial peanut lawn", "peanut", "#6aa04a", "#f2c230", 12, 10, "flats", "A mowable lawn alternative with yellow flowers. Needs little water once rooted."),
  ("bahia-sod", "Bahia sod", "sod", "#79a65a", "", 20, 15, "sod", "The most drought-tough lawn grass here. Keep lawn to the spaces you use."),
  ("zoysia-sod", "Zoysia sod", "sod", "#62a050", "", 20, 15, "sod", "A dense, soft lawn grass."),
  ("st-augustine-sod", "St. Augustine sod", "sod", "#5f9a45", "", 20, 15, "sod", "Wide blades, handles some shade, and needs the most water of the three."),
]

# Your space (not for sale; helps you lay out the plan): id, name, where, shape, color, w, d, round
SPACE = [
  ("house", "House", "yard", "house", "#d9d4c7", 40, 30, False),
  ("driveway", "Driveway", "yard", "drive", "#cfcac0", 12, 20, False),
  ("sidewalk", "Walk or sidewalk", "yard", "drive", "#dcd8cf", 4, 20, False),
  ("pool", "Pool", "yard", "pool", "#8ccbe0", 14, 28, False),
  ("shed", "Shed", "yard", "shed", "#cdbfa8", 8, 10, False),
  ("existing-tree", "Tree you already have", "yard", "tree", "#9db88f", 20, 20, True),
  ("fence", "Fence", "yard", "fence", "#b49a7a", 20, 0.5, False),
  ("ac-unit", "AC unit", "yard", "ac", "#c9cdd0", 3, 3, False),
  ("door", "Door", "home", "door", "#c9b79a", 3, 0.4, False),
  ("window", "Window", "home", "window", "#bfe0ef", 4, 0.4, False),
  ("sofa", "Sofa", "home", "sofa", "#e6dfd2", 7, 3, False),
  ("armchair", "Armchair", "home", "chair", "#e6dfd2", 3, 3, False),
  ("table", "Table", "home", "table", "#e6dfd2", 5, 3, False),
  ("bed", "Bed", "home", "bed", "#ece6da", 5, 7, False),
  ("desk", "Desk", "home", "table", "#e6dfd2", 4, 2, False),
  ("counter", "Counter or cabinet", "home", "table", "#ddd5c6", 8, 2, False),
  ("interior-wall", "Wall", "home", "wall", "#8f877a", 10, 0.4, False),
]


# Sample plans: (title, mode, name, w, d, [(id, x, y, rot, w, d)])
SAMPLES = [
  ("Florida-friendly front yard", "Yard", "Front yard", 60, 50, [
    ("house", 30, 12, 0, 40, 24), ("driveway", 52, 37, 0, 12, 26), ("shell-path", 28, 37, 0, 4, 26),
    ("pine-bark-mulch", 18, 27.5, 0, 16, 7), ("pine-bark-mulch", 38, 27.5, 0, 16, 7),
    ("bahia-sod", 13, 40.5, 0, 26, 19), ("perennial-peanut", 38, 40.5, 0, 16, 19),
    ("little-gem-magnolia", 12, 43, 0, 0, 0), ("cabbage-palm", 5, 20, 0, 0, 0), ("cabbage-palm", 55, 18, 0, 0, 0), ("saw-palmetto", 4, 30, 0, 0, 0),
    ("firebush", 12, 27.5, 0, 0, 0), ("coontie", 16, 28, 0, 0, 0), ("coontie", 19, 28, 0, 0, 0), ("coontie", 22, 28, 0, 0, 0),
    ("muhly-grass", 33, 28.5, 0, 0, 0), ("muhly-grass", 36.5, 28.5, 0, 0, 0), ("muhly-grass", 40, 28.5, 0, 0, 0), ("simpsons-stopper", 44, 27.5, 0, 0, 0),
    ("blanket-flower", 25, 33, 0, 0, 0), ("blanket-flower", 25, 37, 0, 0, 0), ("blanket-flower", 25, 41, 0, 0, 0),
    ("blanket-flower", 31, 33, 0, 0, 0), ("blanket-flower", 31, 37, 0, 0, 0), ("blanket-flower", 31, 41, 0, 0, 0),
    ("round-pot-28", 25.2, 25.4, 0, 0, 0), ("round-pot-28", 30.8, 25.4, 0, 0, 0), ("ac-unit", 52, 5, 0, 0, 0)]),
  ("Butterfly garden", "Yard", "Butterfly garden", 30, 20, [
    ("pine-bark-mulch", 15, 10, 0, 28, 18), ("flagstone", 15, 10, 0, 3, 18),
    ("firebush", 4, 4, 0, 0, 0), ("firebush", 26, 4, 0, 0, 0), ("beautyberry", 4, 16, 0, 0, 0),
    ("trellis-6ft", 23.5, 1.4, 0, 0, 0), ("coral-honeysuckle", 23.5, 2.4, 0, 0, 0),
    ("swamp-milkweed", 8, 8, 0, 0, 0), ("swamp-milkweed", 9.5, 10, 0, 0, 0), ("swamp-milkweed", 8, 12, 0, 0, 0),
    ("porterweed", 20, 8, 0, 0, 0), ("porterweed", 22.5, 10, 0, 0, 0), ("porterweed", 20, 12, 0, 0, 0),
    ("tropical-sage", 11, 4, 0, 0, 0), ("tropical-sage", 12, 6.5, 0, 0, 0), ("tropical-sage", 19, 4, 0, 0, 0), ("tropical-sage", 18, 6.5, 0, 0, 0),
    ("blanket-flower", 11, 14.5, 0, 0, 0), ("blanket-flower", 19, 14.5, 0, 0, 0), ("tickseed", 12, 17, 0, 0, 0), ("tickseed", 18, 17, 0, 0, 0),
    ("muhly-grass", 26, 16, 0, 0, 0), ("muhly-grass", 26, 12.5, 0, 0, 0), ("birdbath", 25.5, 8.5, 0, 0, 0), ("bee-house", 3.5, 10, 0, 0, 0),
    ("lowline-chair", 15, 1.8, 0, 0, 0)]),
  ("Edible backyard", "Yard", "Edible backyard", 40, 30, [
    ("house", 20, 3, 0, 40, 6), ("brick-pavers", 20, 10, 0, 16, 8),
    ("lanai-loveseat", 20, 7.6, 0, 0, 0), ("lanai-coffee-table", 20, 10.6, 0, 0, 0),
    ("lanai-lounge-chair", 14.2, 11, -90, 0, 0), ("lanai-lounge-chair", 25.8, 11, 90, 0, 0),
    ("raised-bed-4x8", 8, 20, 0, 0, 0), ("raised-bed-4x8", 20, 20, 0, 0, 0), ("raised-bed-4x8", 32, 20, 0, 0, 0),
    ("tomato", 5.5, 20, 0, 0, 0), ("tomato", 7.5, 20, 0, 0, 0), ("basil", 9.5, 20.5, 0, 0, 0), ("sweet-pepper", 11, 20, 0, 0, 0),
    ("lettuce", 17, 19.5, 0, 0, 0), ("lettuce", 19, 19.5, 0, 0, 0), ("lettuce", 21, 19.5, 0, 0, 0), ("lettuce", 23, 19.5, 0, 0, 0),
    ("okra", 18, 21, 0, 0, 0), ("okra", 22, 21, 0, 0, 0),
    ("datil-pepper", 29, 20, 0, 0, 0), ("everglades-tomato", 31.5, 20, 0, 0, 0), ("cuban-oregano", 34, 20.5, 0, 0, 0),
    ("shell-path", 20, 25, 0, 36, 3), ("key-lime", 6, 28, 0, 0, 0), ("papaya", 14, 28, 0, 0, 0), ("fig", 24, 28, 0, 0, 0), ("mango", 35, 28, 0, 0, 0),
    ("banana", 3, 12, 0, 0, 0), ("compost-bin", 36, 9, 0, 0, 0), ("rain-barrel", 2.5, 7.5, 0, 0, 0)]),
  ("Bright living room", "Home", "Living room", 16, 14, [
    ("window", 8, 0.2, 0, 6, 0.4), ("window", 15.8, 7, 90, 4, 0.4), ("door", 2.2, 13.8, 0, 3, 0.4),
    ("sofa", 8, 11.6, 180, 7, 3), ("armchair", 3, 7, -90, 3, 3), ("lanai-coffee-table", 8, 7.6, 0, 0, 0),
    ("fiddle-leaf-fig", 13, 1.6, 0, 0, 0), ("white-bird-of-paradise", 3, 1.8, 0, 0, 0), ("monstera", 14.4, 4.4, 0, 0, 0),
    ("snake-plant", 1.2, 12.4, 0, 0, 0), ("plant-stand", 1.3, 9.5, 90, 0, 0), ("golden-pothos", 1.3, 9.5, 0, 0, 0),
    ("parlor-palm", 14.6, 12.6, 0, 0, 0), ("cube-planter-18", 11.6, 12.7, 0, 0, 0), ("peace-lily", 11.6, 12.7, 0, 0, 0)]),
]


def samples():
    out = []
    for title, mode, name, w, d, rows in SAMPLES:
        items = [dict(uid=i + 1, cid=c, x=x, y=y, rot=r, w=iw, d=idd) for i, (c, x, y, r, iw, idd) in enumerate(rows)]
        out.append(dict(title=title, plan=dict(v=1, name=name, mode=mode, w=w, d=d, pets=False, salt=False, items=items, next=len(items) + 1)))
    return out


# Height on planting day where it differs from the plain size ratio (field-grown palms arrive with trunks).
START_H = {"cabbage-palm": 14, "foxtail-palm": 9, "thatch-palm": 6, "pygmy-date-palm": 4, "live-oak": 10}


def build():
    items = []
    for cat, rows in YARD.items():
        for (i, n, sci, shape, col, acc, w, h, s, size, yrs, sun, water, salt, nat, pets, note) in rows:
            items.append(dict(id=i, name=n, sci=sci, cat=cat, where="yard", kind="plant", shape=shape, color=col, accent=acc,
                              w=w, h=h, s=s, size=size, yrs=yrs, sun=sun, water=water, salt=salt, native=nat, pets=pets, note=note))
    for it in items:
        if it["id"] in START_H:
            it["sh"] = START_H[it["id"]]
    for (i, n, sci, shape, col, acc, w, h, s, size, yrs, light, water, pets, note) in HOME:
        items.append(dict(id=i, name=n, sci=sci, cat="Houseplants", where="home", kind="plant", shape=shape, color=col, accent=acc,
                          w=w, h=h, s=s, size=size, yrs=yrs, light=light, water=water, native=False, pets=pets, note=note))
    for (i, n, pat, col, acc, w, d, est, note) in GROUND:
        items.append(dict(id=i, name=n, cat="Ground and paths", where="yard", kind="area", shape=pat, color=col, accent=acc, w=w, d=d, est=est, note=note))
    for (i, n, where, shape, col, w, d, rnd) in SPACE:
        items.append(dict(id=i, name=n, cat="Your space", where=where, kind="space", shape=shape, color=col, w=w, d=d, round=rnd, note=""))
    doc = {"title": "Rootward Gardens catalog", "status": "Starter list. What we carry changes with the seasons.",
           "license": "Unlicense (public domain)", "items": items}
    for out in (os.path.join(REPO, "apps", "home-and-garden-designer", "assets", "catalog.json"),
                os.path.join(REPO, "domain-sites", "rootwardgardens.ai", "designer", "catalog.json")):
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, "w").write(json.dumps(doc, indent=1))
    ids = {i["id"] for i in items} | {m["id"] for k in ("garden", "furniture") for m in json.load(open(os.path.join(REPO, "apps", "home-and-garden-designer", "assets", "models", k, "models.json")))["items"]}
    sm = samples()
    for s in sm:
        for it in s["plan"]["items"]:
            assert it["cid"] in ids, it["cid"]
    open(os.path.join(REPO, "apps", "home-and-garden-designer", "assets", "samples.json"), "w").write(json.dumps(sm, indent=1))
    print(len(items), "catalog items,", len(sm), "samples")


if __name__ == "__main__":
    build()
