"""Nov 30 2026 — Solidarity Supper follow-up. Source copy: Google Doc
"Newsletter Nov 30 - Solidarity Suppers Follow Up". Run: python3 .claude/newsletter-kit/issues/2026-11-followup.py"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from nl import *

I = "images/newsletter/2026-11-followup/"
JAN = "https://luma.com/8dw5uukd"
DONATE = "https://www.every.org/spiritofthefrontrange?donateTo=spiritofthefrontrange#/donate/card"
SIGNAL = "https://signal.group/#CjQKICvNS6sz0wFOPD_OpHM4JbDEeOJriw-hIhcTZbB55oxGEhCOMWzDyVm3fmWdTSE-jx7K"
GIVES = "https://mtyc.co/8w3cxf"
NYLAND = "Nyland Cohousing Community, 3525 Nyland Way, Lafayette, CO 80026"

body = "".join([
    banner(I + "thank-you.jpg", "Thank you", 600, 320),
    lead("Dear Ones,"),
    rule("So Many Thanks", 26),
    p("Thank you so much for joining SPIRIT’s first Solidarity Supper: for listening, for caring for one another, for nourishing our community heart with your presence. We are so grateful to our esteemed guests for being so generous with their wisdom, hearts, and passion – and for showing us how we can support their important work in the world.", 16),
    photo(I + "elders.jpg", "Six of the supper’s honored guests and hosts standing together, smiling, beneath string lights.", 341),
    p("We give thanks to the Buffalo Nation, MASA Seed Foundation, Grama Grass, and Sarah D’Antoni for feeding us so deliciously. We also give thanks to the Nyland Community for hosting us in their beautifully-tended space.", 28),
    photo(I + "long-table-pair.jpg", "Two views down the long supper table at Nyland: neighbors eating and talking under string lights.", 371),
    p("We still remember the Lakota Sundance thank-you song lifting up the field of our hearts as we took another step closer to the solidarity that makes us real family to each other. On we walk together.", 28),

    rule("Solidarity Follow-Through"),
    lead("Beloved Council Members:", 24),
    p("If you'd like to keep supporting our esteemed guests and their work, here is where you can give, connect, or get involved with deep respect for their time and available energy:", 14),
    people([
        ("Mary Amber Martinez Yellow Horse", a("303WEAREHERE@GMAIL.COM", "mailto:303WEAREHERE@GMAIL.COM") + "<br>Support with ColoradoGivesDay: " + a("https://mtyc.co/8w3cxf", GIVES)),
    ]),
    note("Colorado Gives Day · December 8", "Colorado Gives Day is next week, which makes this a timely moment to give. Mary Amber’s link supports Hear Us Now See Us Now, a Native-led nonprofit rooted in Boulder County that brings Native youth, elders, and families together through cultural education, storytelling, and community events. This is their first year as their own 501(c)(3). " + a("Give to Hear Us Now See Us Now&nbsp;→", GIVES), top=6),
    people([
        ("Chief Lee Plenty Wolf", a("facebook.com/share/1DbdEAdDgf", "https://www.facebook.com/share/1DbdEAdDgf/?mibextid=wwXIfr") + ", Sweat lodges on Saturdays at 1pm Lyons"),
        ("Ivan Looking Horse", a("(605)863&#8209;1454", "tel:+16058631454") + " &amp; partner Uma " + a("(605)407&#8209;1246", "tel:+16054071246")),
        ("Gloria Yellow Horse", a("g_yellowhorse@hotmail.com", "mailto:g_yellowhorse@hotmail.com")),
        ("Paul Harney Soderman and Greg", a("ancestralhealingcircle.org", "http://ancestralhealingcircle.org/") + ", Sweats monthly in East Boulder"),
    ], top=14),
    p("To stay in active dialogue with their work and our future conversations, you can join The Front Range Commons Signal group " + a("here", SIGNAL) + ".", 22),
    p("We were grateful to share our last Solidarity Supper with our friend Tubby Love who hosted a fundraiser event for The Four Winds Foundation, an organization dedicated to providing humanitarian aid and support to Indigenous families living below the poverty line on the Pine Ridge Reservation. You can contribute toward that fundraiser " + a("here", "https://kindbee.com/fundraisers/four-winds-foundation") + "."),
    p("Here are other ways to follow through on those good thoughts and support Native-led initiatives, collated with devotion by our dear Taishya Adams:"),

    banner(I + "calls-to-action.jpg", "Calls to Solidarity Action!", 600, 230, top=36),
    group_label("City of Boulder", 30),
    items([
        ("Tribal/Indigenous Reconciliation Strategy 2027 - 2030", "https://bouldercolorado.gov/projects/citywide-strategic-plan-2027-2030",
         "Proposed at City of Boulder Strategic Planning Community Meeting.",
         ["Land Back for Tribes AND Indigenous led organizations in Service Area III and beyond",
          "Co-management with governmental agencies on public lands and beyond",
          "Reparations for Indigenous people"]),
        ("Ft. Chambers and Poor Farm Concept Plan", "https://bouldercolorado.gov/fort-chambers-poor-farm-concept-plan", None, None),
        ("Harvest of All First Nations - Programs &amp; Botanic Garden", "https://hafnco.org/", None, None),
    ]),
    group_label("Boulder County", 18),
    items([
        ("Haystack Mountain", "https://www.dailycamera.com/2026/08/12/letters-boulder-county-haystack-mountain-open-space-land-management/",
         "Boulder County acquired Haystack Mountain (located at " + a("5655 Niwot Rd", "https://www.google.com/maps/search/5655+Niwot+Rd?entry=gmail") + " near Niwot and Longmont) for public open space after purchasing the landmark through an auction. Haystack Mountain holds deep cultural and historical significance for many Native Nations. Local groups such as " + a("Right Relationship Boulder", "https://rightrelationshipboulder.org/") + " and advocates like Rick Williams alongside " + a("People of the Sacred Land", "https://www.peopleofthesacredland.org/") + " have asked Boulder County to consider Indigenous co-management and the establishment of a Native cultural center at the site rather than traditional, exclusive county-only control. This is an opportunity for Boulder County to evolve its open space stewardship into a deeper relationship with displaced Indigenous Tribes returning to the Front Range.", None),
        ("Boulder County &amp; CU Boulder Bison Back Project", "https://nccasc.colorado.edu/news/colorado-buffalo-collective",
         "Boulder County and the University of Colorado Boulder are working to reintroduce bison (buffalo) to local open space lands to restore native grasslands, improve soil health, and support Indigenous-led co-stewardship. Boulder County allocated $1 million in its open space budget for specialized buffalo fencing and handling facilities. The county identified three potential sites totaling approximately 5,000 acres west of Longmont: (1) Imel / Lagerman Reservoir; (2) South Down Indian Mountain / Cemex; and (3) East Rabbit Mountain. Learn more about the Colorado Buffalo Collective and ways to get more involved " + a("here", "https://www.sudinglab.org/bison") + ".", None),
    ]),
    group_label("State of Colorado", 18),
    items([
        ("Colorado American Indian Cultural Embassy", "https://www.denvergov.org/Government/Agencies-Departments-Offices/Agencies-Departments-Offices-Directory/Human-Rights-Community-Partnerships/News-and-Events/Denver-Announces-Leader-for-Effort-to-Plan-Future-American-Indian-Cultural-Embassy-Project",
         "Denver is planning the United States' first-ever American Indian Cultural Embassy, backed by a $20 million allocation approved by Denver voters through the Vibrant Denver Bond package. Proposed for the 10-acre First Creek Open Space at East 56th Avenue and Peña Boulevard in northeast Denver, near the Denver International Airport and the Rocky Mountain Arsenal National Wildlife Refuge. Designed as a cross between a diplomatic embassy, a cultural center, a museum, a convention space, and a marketplace for regional tribes (including Cheyenne, Arapaho, Lakota, Ute, Northern Cheyenne, and over 50 other tribes with historic ties to the Front Range).", None),
    ]),
    group_label("National", 18),
    items([
        ("Bipartisan American Affordability and Jobs Act", "https://narf.org/baaja-reform-bill/",
         "On November 9, 2026, the Senate voted 73–25 to move the Bipartisan American Affordability and Jobs Act (BAAJA) forward despite opposition from Tribal Nations. The bill would weaken protections for sacred places and Tribal Nations’ ability to have a say in projects affecting their communities. The fight is not over. This procedural vote moved BAAJA forward, but a Senate vote on whether to pass the bill is still ahead.", None),
    ]),

    rule("SPIRIT of the Front Range", 28),
    p("Our next Solidarity Supper is Friday, January 8, at 5pm at Nyland Community again, where we will hold a council with elders and honored guests on Neighborhood Resiliency.", 22),
    photo(I + "solidarity-suppers-flyer.jpg", "Solidarity Suppers and Resilience Council: Come to the table, and come to listen. Nov 24 Cultural Resiliency, Jan 8 Neighborhood Resiliency, Feb 9 Food Systems Resiliency. 5 to 9 PM, Nyland Cohousing, Lafayette. Sliding scale, free to $200.", 512, top=26, href=JAN),
    p("Is there an elder you believe should be on that council? We welcome your input! Send us an email at " + a("admin@spiritofthefrontrange.org", "mailto:admin@spiritofthefrontrange.org") + ".", 24),
    p("You can get your tickets for the next Solidarity Supper here."),
    button("Join Us", JAN, top=22),
    p("We're also always welcoming donations to keep these suppers going.", 34),
    button("Donate", DONATE, top=22),

    photo(I + "table-family.jpg", "A father feeding his baby at the supper table while talking with a neighbor.", 341, top=44),
    p("Thank you to everyone who cooked, cleaned, set up, and showed up! We hope to greet you around the table again soon.", 28),
    signoff("In solidarity and gratitude,", "Sarah, Josie, and Benjamin",
            'SPIRIT of the Front Range, 501(c)3<br><a href="https://www.spiritofthefrontrange.org" style="color:#7E4226; text-decoration:underline;">www.spiritofthefrontrange.org</a>'),
    note("PS.", "Our dear friend and colleague, Taishya Adams, shared some additional resources we weren’t able to include in this email. You can explore and learn thanks to her generous curation " + a("here", "https://docs.google.com/document/d/1_YHZZ7mIJzU23k81hH6fiGXHTWXedSawcqkKw88ls8g/edit?usp=sharing") + "."),
])

for l in build("newsletter-suppers-followup-2026-11", "So Many Thanks", body): print("  ", l)
