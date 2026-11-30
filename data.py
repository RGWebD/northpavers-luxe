BASE = "https://rgwebd.github.io/northpavers-luxe/"
NAME = "North Pavers Hardscaping"
SHORT = "North Pavers"
PHONE = "(352) 318-4092"
TEL = "+13523184092"
PHONE2 = "(352) 888-2132"
TEL2 = "+13528882132"
EMAIL = "info@northpavers.com"
CITY = "Gainesville, FL 32608"
AREA = "Gainesville & North Florida"
RATING = 4.9
COUNT = 43
GMAPS = "https://maps.app.goo.gl/TS3NDQzpzmZiApQ46"
FB = "https://www.facebook.com/northpavershardscaping/"
IG = "https://www.instagram.com/northpavershardscaping/"
TT = "https://www.tiktok.com/@north.pavers.hard"
YT = "https://youtube.com/@northpavershardscaping"
# Mon..Sun (0=Mon), 24h
HOURS = [(7,17),(7,17),(7,17),(7,17),(7,17),(7,17),None]
DAYS = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

PROCESS = [
  ("I","Consultation","We walk the space with you, explain what each option involves and answer every question, so you start with clarity."),
  ("II","Custom design & quote","Once we know the service you need, we show you the designs we can offer, with the costs and rates laid out."),
  ("III","Previous work","We show you projects we've finished for the same service, so you can see the finish before you commit."),
  ("IV","Contract & planning","When you're happy with the advice and the price, we put every detail in writing, including the timeline for delivery."),
  ("V","Laid, sanded, finished","Pavers set, joints sanded, the finish checked with you. Delivered on the timeline agreed in the contract."),
]

# slug, name, one-liner, long text, bullets, img, alt
SERVICES = [
 ("pool-decks","Pool Decks","Slip-resistant surfaces around the water.",
  "Paver pool decks combine beauty with function: a durable, good-looking surface for lounging and entertaining that stands up to pool water and chemicals. Pavers come in many shapes, sizes, colors, textures and materials, so the deck can be matched to the house.",
  ["Slip resistance","Comfort underfoot","Resistant to pool chemicals","Durability","Easy maintenance","Quick installation","Aesthetic versatility","Increased property value"],
  "screen-pool","Pavers being laid around a pool inside a screened enclosure"),
 ("back-patios","Back Patios","Outdoor rooms, laid to last.",
  "A paver back patio turns the yard into living space. Careful installation gives a seamless, durable surface that looks good on day one and keeps looking good for years.",
  ["Durability","Versatility in design","Low maintenance","Enhanced safety","Environmentally friendly"],
  "travertine-porch","Travertine-look paver patio outside a home's French doors"),
 ("driveways","Driveways","Interlocking strength at the front of the house.",
  "Paver driveways are a handsome, durable alternative to plain concrete or asphalt. Individual units of concrete, brick or natural stone interlock to form a solid yet flexible surface, and any single paver can be lifted and replaced.",
  ["Increased property value","Improved drainage","Low maintenance","Flexibility","Easy repairs","Durability"],
  "paver-driveway","A grey paver driveway in front of a three-car garage"),
 ("walkways","Walkways","Paths in the style, color and size you choose.",
  "From the front door to the garden gate, we create walkways in the style, color and size you want, from wide formal runs to curved garden paths.",
  ["Custom layout","Choice of color & pattern","Durability","Low maintenance"],
  "driveway","A curved grey paver walkway leading to the front door of a new white farmhouse"),
 ("fire-pits","Fire Pits","A gathering place, built in stone.",
  "Customers have trusted us with paver fire pits as part of their patios: a round, stone-built centerpiece set into gravel or pavers for evenings outside.",
  ["Built with the patio","Matching stone","Gravel or paver surround"],
  "fire-circle","A paver fire-pit circle and walkway behind a home at sunset"),
 ("retaining-walls","Retaining Walls","Structure for gardens and the front of the home.",
  "Retaining walls give a special and functional touch to gardens and the front of the home: raised beds around trees, borders along the house and terraces that hold the soil in place.",
  ["Garden & tree beds","Borders and edging","Soil retention","Matching paver styles"],
  "retaining-bed","A curved paver retaining wall forming a raised bed around a tree"),
 ("outdoor-kitchens","Outdoor Kitchens","Cook and dine outside, in paver-built style.",
  "An outdoor kitchen made with pavers joins the joy of cooking with outdoor living. Built from durable, attractive paver materials, it blends into its surroundings and becomes the hub of the yard.",
  ["Entertainment hub","Expanded living space","Versatility in cooking","Year-round enjoyment","Increased property value","Energy efficiency"],
  None,None),
 ("deck-drains","Deck Drains","Water managed, surfaces protected.",
  "Deck drains redirect rainwater and collect excess water from the pool. By moving water off the deck they keep surfaces from getting slippery, protect the structure and the pavers, and prevent soil erosion.",
  ["Effective water management","Enhanced safety","Structural protection","Prevents soil erosion","Keeps the deck looking good"],
  "deck-drain","A pool deck with a long channel drain set into grey pavers"),
 ("concrete-pavers","Concrete Pavers","An elegant, sober and durable finish.",
  "Concrete pavers add sophistication and durability. They come in many shapes, sizes and colors for patios, walkways, driveways, porches and even interior floors.",
  ["Easy to clean","Cost-effective","Resistant to weathering","Flexibility & repairability","Quick installation","Low maintenance"],
  "covered-porch","Light grey concrete pavers on a long covered porch"),
 ("landscaping","Landscaping","Plants, trees and stone in balance.",
  "Thoughtful arrangement of plants, trees, shrubs and flowers around your hardscape, balancing nature with the built features for curb appeal and usable outdoor space.",
  ["Enhanced curb appeal","Functional outdoor spaces","Environmental benefits","Temperature regulation","Increased property value"],
  "herringbone-walk","A red brick herringbone path edged with planted beds"),
 ("pressure-washing","Pressure Washing","The true color, back from under the grime.",
  "Pressure washing cleans pavers, restores their appearance and extends their life. Not every paver material should be pressure washed, so talk with us before cleaning. It is also the first step before sealing.",
  ["Restores appearance","Prevents algae & mold","Extends lifespan","Enhances safety","Prepares for sealing"],
  "washing","A freshly installed paver patio being rinsed with a hose"),
 ("sanding-sealing","Sanding & Sealing","Joints locked, surfaces protected.",
  "Joint sand fills the gaps and keeps pavers from shifting; sealing protects against stains, UV and weather and keeps the surface looking new.",
  ["Joint stability","Protection against stains","UV resistance","Enhanced look","Longevity"],
  "sand-joints","Joint sand being swept across new pavers at a pool's edge"),
]

REVIEWS = [
 ("James Gainesville","5 months ago","I had a PHENOMAL experience with North Pavers Hardscape. They are professional, prompt, kind, and they do excellent work. They have fantastic attention to detail and I am confident that they can create whatever design you are seeking. …"),
 ("Tammy Sanders","10 months ago","They installed Pavers Around our new pool construction.  They did an amazing job. They worked steady with no delays and their workmanship was impeccable! …"),
 ("Carla McDonald","11 months ago","I can’t recommend this team enough! They are incredibly hardworking and did an amazing job. We are beyond happy with our pavers, fire pit, hot tub, and rock waterfall. …"),
]
