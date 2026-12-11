# -*- coding: utf-8 -*-
"""All site content lives here. Edit this file, then run: python3 src/build.py"""

BRAND = {
    "name": "Vakane Engineering",
    "legal": "Vakane Engineering",
    "tagline": "Independent inspection, verification and assessment.",
    "phone": "+91 90000 00000",
    "phone2": "+91 90000 00001",
    "email": "hello@vakane.example",
    "sales_email": "sales@vakane.example",
    "address": "Office 401, Business Centre, Andheri East, Mumbai 400069, India",
    "reg_address": "Registered office address goes here, Mumbai, India",
    "hours": "Mon – Sat, 9:30 am – 7:00 pm IST",
    "whatsapp": "919000000000",
    "socials": {"LinkedIn": "#", "Instagram": "#", "YouTube": "#", "X": "#"},
}

# --------------------------------------------------------------------------
# Practices (service groups)
# --------------------------------------------------------------------------
CATEGORIES = [
    {
        "slug": "trade-inspection", "kind": "trade", "num": "01", "img": "export-port",
        "name": "Trade & Shipment Inspection",
        "short": "Quality, quantity and loading checks before cargo leaves the port — plus country-specific import programmes.",
        "intro": "A shipment is easiest to fix before it sails. Our inspectors verify what is being shipped, how much of it, how it is packed and how it is loaded, and we sample bulk commodities such as coal and ores for laboratory analysis. Where the destination country runs a mandatory pre-shipment or conformity programme, we guide the consignment through it.",
    },
    {
        "slug": "engineering-inspection", "kind": "engineering", "num": "02", "img": "infra-site",
        "name": "Engineering & Infrastructure",
        "short": "Structural integrity, utility networks and plant performance — checked independently on site.",
        "intro": "Owners, lenders and contractors need an impartial view of what has actually been built and how well it performs. We combine site inspection, non-destructive testing, scanning and drone survey with laboratory work to report on structures, water systems and industrial plants.",
    },
    {
        "slug": "valuation-assessment", "kind": "valuation", "num": "03", "img": "ind-machinery",
        "name": "Valuation & Chartered Engineer",
        "short": "Independent valuation of plant, machinery and goods, and Chartered Engineer certificates for used equipment.",
        "intro": "Customs officers, banks, insurers and courts all need a defensible number. Our engineers inspect the asset, establish its condition and remaining life, and report a value using recognised valuation principles — including the Chartered Engineer certificate required when used machinery is imported into India.",
    },
    {
        "slug": "conformity-assessment", "kind": "conformity", "num": "04", "img": "cat-inspection",
        "name": "Conformity & Product Marking",
        "short": "Evidence that products meet the standards — for customs, regulators and buyers in the EU and the Gulf.",
        "intro": "Before a regulated product can cross a border, someone has to show that it meets the applicable standards. We test, review and inspect products against international and national codes, and support CE marking for Europe and SASO / GSO schemes for the Gulf.",
    },
    {
        "slug": "food-agri-inspection", "kind": "food", "num": "05", "img": "ind-food",
        "name": "Food & Agri Inspection",
        "short": "FSSAI audits, hygiene ratings, food-safety training and grain & feed superintendence.",
        "intro": "Food businesses are judged on what an auditor sees on the day. We audit kitchens, plants, campuses and warehouses against Indian food-safety law and buyer requirements, train the people who keep standards up, and supervise grain and feed cargoes for traders.",
    },
]

# --------------------------------------------------------------------------
# Individual services.
# fields: slug, name, full, cat, kind, blurb, who, region, timeline, tags, img,
#         points (what the service covers — shown on the service page)
# --------------------------------------------------------------------------
S = []


def add(cat, slug, name, full, blurb, who, region="", timeline="", tags=None, img=None, points=None):
    kind = next(c["kind"] for c in CATEGORIES if c["slug"] == cat)
    S.append(dict(cat=cat, kind=kind, slug=slug, name=name, full=full, blurb=blurb, who=who, region=region,
                  timeline=timeline, validity="", tags=tags or [], img=img, points=points or []))


# ---- 01 Trade & shipment -----------------------------------------------------
T = "trade-inspection"
add(T, "pre-shipment-inspection", "Pre-Shipment Inspection", "PSI for exports and imports",
    "An on-the-spot check of goods before they are shipped — quality, quantity, value and tariff classification — so that buyer, seller and customs all start from the same facts.",
    "Exporters, importers, banks financing trade, and buyers sourcing bulk or high-value cargo.",
    "Worldwide", "Report in 24 – 48 h", ["Shipping", "Bulk"], "export-port",
    ["Identity, quality and quantity of the goods against the contract",
     "Price and value checks against comparable trade data",
     "HS code and tariff classification review",
     "Packing, marking and labelling checks",
     "Supervision of stuffing, loading and container sealing",
     "Clean Report of Findings, or a discrepancy report when goods do not match"])
add(T, "psi-india-metal-scrap", "PSI for Metal Scrap into India", "Pre-shipment inspection for restricted imports",
    "Metal scrap and certain other restricted goods can only enter India with a pre-shipment inspection certificate. The inspection confirms the cargo is free of radioactive material, explosives, arms and hazardous or municipal waste.",
    "Overseas shippers and Indian importers of ferrous and non-ferrous scrap, shredded scrap and similar restricted goods.",
    "India", "Certificate per shipment", ["Scrap", "India", "Shipping"], "scrap-metal",
    ["Radiation survey of every container or lot",
     "Visual check for arms, ammunition, shells and explosive items",
     "Screening for municipal, medical and hazardous waste",
     "Verification of type, grade and weight against the shipping documents",
     "Photographic record of loading and sealing",
     "Inspection certificate prepared to the format Indian Customs expects"])
add(T, "egypt-coc", "Egypt Certificate of Conformity", "Conformity verification for regulated goods to Egypt",
    "Many consumer and industrial goods need proof of conformity with Egyptian standards before they are released at an Egyptian port. We inspect, test and document shipments so the certificate is ready when the cargo arrives.",
    "Exporters of food, cosmetics, textiles, electrical goods, building materials and other regulated products to Egypt.",
    "Egypt", "5 – 10 working days", ["Egypt", "Shipping"], "export-port",
    ["Confirming whether the product is on the regulated list (by HS code)",
     "Review of test reports against Egyptian mandatory standards",
     "Sampling and testing where existing reports fall short",
     "Physical inspection of the consignment and its labelling",
     "Issue of the conformity documentation for customs release"])
add(T, "malaysia-scrap-inspection", "Malaysia Scrap & Waste Paper Inspection", "Pre-shipment inspection for imports into Malaysia",
    "Malaysia requires an approved pre-shipment inspection for scrap metal and recovered paper. The inspection checks that the material is clean, correctly graded and free of contamination before it is loaded.",
    "Exporters of ferrous, copper and aluminium scrap and recovered paper to Malaysian buyers.",
    "Malaysia", "Certificate per shipment", ["Scrap", "Malaysia", "Shipping"], "scrap-metal",
    ["Contamination and prohibited-material check",
     "Radiation screening of the cargo",
     "Grade and description matched to the declared tariff code",
     "Moisture and impurity observations for recovered paper",
     "Loading supervision and seal verification",
     "Inspection certificate for the Malaysian importer"])
add(T, "coal-coke-inspection", "Coal & Coke Sampling and Analysis", "Bulk commodity sampling, weighing and testing",
    "In coal, the sample decides the price. We draw representative samples at the rake, truck, conveyor or vessel, prepare them correctly and send them for analysis, so buyer and seller can settle on numbers both trust.",
    "Power plants, steel and cement producers, coal traders, mines and public-sector buyers.",
    "India & ports", "Round-the-clock sampling", ["Bulk", "Power"], "coal",
    ["Sampling at loading and unloading points, around the clock",
     "Sample preparation and secure chain of custody",
     "Proximate and ultimate analysis, gross calorific value",
     "Sulphur, ash chemistry and ash fusion temperature",
     "Trace elements such as mercury, chlorine and lead",
     "Draft survey and weighment supervision"])

# ---- 02 Engineering & infrastructure -----------------------------------------
E = "engineering-inspection"
add(E, "infrastructure-inspection", "Infrastructure & Structural Integrity", "Third-party inspection of buildings and civil works",
    "From a factory shed to a bridge, we assess what has been built against what was designed — using site inspection, material testing and non-destructive techniques — and tell you how sound it is.",
    "Project owners, lenders' engineers, developers, EPC contractors, insurers and public authorities.",
    "India", "Scope-based", ["Civil", "Structures"], "infra-site",
    ["Design and drawing peer review",
     "Soil, concrete and steel material testing",
     "Non-destructive testing: rebound hammer, ultrasonic pulse velocity, cover meter",
     "Core sampling and compressive strength checks",
     "Thermal imaging, sub-surface scanning and laser measurement",
     "Drone survey for roofs, towers and hard-to-reach structures",
     "Foundation, electrical and acceptance audits; due-diligence reports"])
add(E, "water-supply-inspection", "Water Supply & Wastewater Inspection", "Inspection of water infrastructure",
    "Independent inspection of the assets that move and treat water — reservoirs, treatment plants, pumping stations and pipe networks — during construction and in operation.",
    "Municipal bodies, water utilities, EPC contractors and funding agencies.",
    "India", "Scope-based", ["Civil", "Utilities"], "water-plant",
    ["Stage inspection of pipes, valves, pumps and fittings at the factory",
     "Site inspection during laying, jointing and hydrostatic testing",
     "Treatment plant and pumping station commissioning checks",
     "Hydraulic and capacity review of networks",
     "Environmental and discharge compliance checks",
     "Progress and quality reports for funding agencies"])
add(E, "plant-efficiency-study", "Technical Study & Plant Efficiency", "Performance and process review of industrial plants",
    "A structured look at how a plant really runs — buying, weighing, sampling, processing and following procedures — to measure the gap between expected and actual performance and show where the losses are.",
    "Thermal and captive power plants, dairies, pharma and process industries.",
    "India", "2 – 6 weeks", ["Power", "Process"], "cat-report",
    ["Review of procurement, weighment and sampling practice",
     "Adherence to standard operating procedures",
     "Energy and material balance of key processes",
     "Equipment condition and utilisation",
     "Quantified loss areas with recommended actions"])

# ---- 03 Valuation & Chartered Engineer ---------------------------------------
V = "valuation-assessment"
add(V, "valuation-appraisal", "Valuation & Appraisal", "Plant, machinery and goods valuation",
    "An independent, engineer-led opinion of value for plant, machinery, inventory and traded goods — prepared on a recognised valuation basis and documented well enough to stand up to scrutiny.",
    "Importers, banks and lenders, insurers, courts, arbitrators and companies in a transaction or dispute.",
    "Worldwide", "1 – 3 weeks", ["Valuation", "Machinery"], "ind-machinery",
    ["Physical verification and condition assessment",
     "Valuation for customs, finance, insurance or dispute purposes",
     "Basis aligned with recognised valuation and customs-value principles",
     "Declared-value verification for traded goods",
     "Report of findings suitable for customs and legal use"])
add(V, "chartered-engineer-certificate", "Chartered Engineer Certificate", "CE certificate for used plant and machinery",
    "When second-hand capital goods are imported into India, customs expects a certificate from a Chartered Engineer confirming the equipment's age, condition, residual life and value. We inspect the machine where it stands and issue the report.",
    "Indian importers and overseas sellers of used machinery, production lines and capital goods.",
    "India", "3 – 7 working days", ["Valuation", "Machinery", "India"], "about-cnc",
    ["Year of manufacture and identification of the equipment",
     "Physical and functional condition on site",
     "Residual life assessment",
     "Fair market value for duty assessment",
     "Spares and accessories listing",
     "Certificate and photographs in the format customs accepts"])
add(V, "used-machinery-import-india", "Used Machinery Import to India", "Guidance and inspection for second-hand imports",
    "Bringing used equipment into India involves age limits, residual-life thresholds and specific paperwork. We check eligibility before you buy, then inspect and certify the machine before it is shipped.",
    "Manufacturers relocating lines to India, traders and buyers of refurbished equipment.",
    "India", "Before purchase & before shipment", ["Machinery", "India", "Shipping"], "ind-machinery",
    ["Eligibility check against current import policy",
     "Pre-purchase inspection of the machine",
     "Chartered Engineer certificate and valuation",
     "Document checklist for the customs broker",
     "Loading inspection and photographs"])

# ---- 04 Conformity & product marking -----------------------------------------
C = "conformity-assessment"
add(C, "product-conformity-assessment", "Conformity Assessment", "Inspection and testing against technical standards",
    "We verify that machinery, electrical equipment and fabricated metal products meet the codes they were bought against — by witnessing tests, reviewing records and inspecting the product itself.",
    "Buyers, importers and manufacturers who need certified evidence for customs, registration or acceptance.",
    "Worldwide", "Scope-based", ["Machinery", "Electrical", "Metals"], "cat-inspection",
    ["Machinery checked against API, IEC, IS, ASTM, ASME and AGMA requirements",
     "Electrical and optical equipment checked against ISO, IEC and IS standards",
     "Basic and fabricated metals checked against ASTM, ASME, API, IBR, BS and AWS codes",
     "Witnessing of in-line and off-line tests",
     "Review of mill certificates, test reports and inspection records",
     "Certificate of conformity for customs or regulatory registration"])
add(C, "ce-marking", "CE Marking Support", "Conformity for the European market",
    "CE marking lets a product move freely across Europe. We identify the directives and standards that apply, review your technical file, arrange type testing and coordinate with a notified body when one is needed.",
    "Manufacturers and exporters of machinery, electrical, construction and consumer products to the EU.",
    "European Union", "4 – 12 weeks", ["Europe", "Machinery", "Electrical"], "ind-electronics",
    ["Identification of applicable directives and harmonised standards",
     "Technical file review and gap analysis",
     "Initial type testing at accredited laboratories",
     "Factory and production control review",
     "Coordination with a notified body where required",
     "Declaration of conformity and marking guidance"])
add(C, "saso-gso-certification", "SASO & GSO Product Certification", "Conformity for Saudi Arabia and the Gulf",
    "Products such as building materials, batteries and low-voltage electrical goods need certification against Saudi and Gulf technical regulations before they can be sold there. We manage the testing, document review and certificate process.",
    "Exporters of construction products, batteries, electrical and electronic goods to Saudi Arabia and GCC states.",
    "Saudi Arabia / GCC", "3 – 8 weeks", ["Gulf", "Electrical", "Construction"], "cat-product",
    ["Identifying the technical regulation that covers the product",
     "Testing at accredited laboratories",
     "Technical documentation review",
     "Factory audit where the scheme requires it",
     "Product certificate and shipment certificate support"])

# ---- 05 Food & agri ----------------------------------------------------------
F = "food-agri-inspection"
add(F, "food-safety-inspection", "Food Safety Inspection", "Inspection and monitoring for food businesses",
    "Regular, independent inspection of how food is received, stored, prepared and served — with sampling and laboratory testing — so problems are found by you, not by a regulator or a customer.",
    "Manufacturers, caterers, restaurants, hotels, cloud kitchens, warehouses and retailers.",
    "India", "Report in 48 h", ["Food"], "ind-food",
    ["Hygiene, sanitation and pest-control checks",
     "Storage temperatures and cold chain",
     "Personal hygiene and food-handler practice",
     "Labelling and traceability",
     "Food and water sampling with laboratory analysis",
     "Corrective-action report with photographs"])
add(F, "fssai-third-party-audit", "FSSAI Third-Party Audit", "Food safety audit under FSSAI regulations",
    "FSSAI requires certain food businesses — especially high-risk categories — to be audited by a recognised third-party auditing agency. A satisfactory audit can also reduce the frequency of official inspections.",
    "Licensed food businesses in high-risk categories such as dairy, meat, fish, eggs, prepared and ready-to-eat foods and sweets.",
    "India", "Annual audit", ["Food", "India"], "ind-food",
    ["Compliance with the food-safety and hygiene schedule of the licence",
     "Documentation, licences and records",
     "Supplier control and raw-material checks",
     "Process controls and critical limits",
     "Audit report with conformity score"])
add(F, "hygiene-rating-audit", "Hygiene Rating Audit", "FSSAI hygiene rating for food service outlets",
    "The hygiene rating scheme gives restaurants, sweet shops, bakeries and meat shops a visible score customers can trust. We audit the outlet and help it reach — and keep — a good rating.",
    "Hotels, restaurants, cafeterias, sweet shops, bakeries and meat retail outlets.",
    "India", "1 – 2 days per outlet", ["Food", "India"], "ind-food",
    ["Licence and basic compliance check",
     "Premises, equipment and cleaning practices",
     "Food handling, storage and temperature control",
     "Trained food-safety supervisor on site",
     "Sample testing where required",
     "Rating recommendation with improvement points"])
add(F, "eat-right-audit", "Eat Right Initiative Audit", "Audits for Eat Right campuses and places",
    "FSSAI's Eat Right programme recognises places that serve safe and wholesome food. We audit campuses, stations, markets, street-food hubs and places of worship against the programme's criteria.",
    "Offices, colleges, schools, hospitals, railway stations, food streets and places of worship.",
    "India", "Scope-based", ["Food", "India"], "ind-food",
    ["Food safety and hygiene at every outlet in scope",
     "Healthy-diet and nutrition practices",
     "Sustainability practices such as reduced plastic and food waste",
     "Awareness activities and display requirements",
     "Consolidated audit report for the certifying authority"])
add(F, "second-party-audit", "Second-Party Supplier Audit", "Customised food audits for brands and buyers",
    "Brands, retailers and aggregators need to know their suppliers and franchisees are safe. We audit them on your behalf, against your own checklist combined with the legal requirements.",
    "Food brands, QSR chains, retailers, aggregators and institutional buyers.",
    "India", "Programme-based", ["Food"], "ind-food",
    ["Checklist designed around your standards",
     "Statutory food-safety compliance",
     "Unannounced or scheduled visits",
     "Scored reports and supplier ranking",
     "Follow-up audits to close actions"])
add(F, "food-safety-training", "Food Safety Training", "FoSTaC, HACCP, GMP and hygiene courses",
    "Most food-safety failures start with people. Our trainers run the courses food businesses need to have trained supervisors on site — and practical sessions that change daily habits.",
    "Food business operators, supervisors and food handlers in manufacturing, catering, retail, storage and street food.",
    "India", "1 – 2 days", ["Food", "Training"], "cat-training",
    ["FoSTaC basic and advanced courses by sector",
     "HACCP and GMP awareness",
     "Personal hygiene and allergen management",
     "In-house sessions at your premises",
     "Certificates for successful participants"])
add(F, "grain-feed-superintendence", "Grain & Feed Superintendence", "Quality, weight and sampling for grain and feed trade",
    "In agricultural commodities, contracts are settled on the superintendent's findings. We supervise loading and discharge, check weight and condition, and draw contract samples for analysis.",
    "Grain and feed traders, exporters, importers, shippers and warehouse operators.",
    "India & ports", "Per shipment", ["Food", "Bulk", "Shipping"], "grain",
    ["Hold and container cleanliness inspection",
     "Supervision of loading and discharge",
     "Weight determination and draft survey",
     "Condition and quality observations",
     "Contract sampling and sealed reference samples",
     "Certificates of weight, quality and condition"])

SERVICES = S

# --------------------------------------------------------------------------
# Regulated programmes shown on the home page (label, service slug)
# --------------------------------------------------------------------------
PROGRAMMES = [
    ("India · Metal scrap PSI", "psi-india-metal-scrap"),
    ("India · Used machinery", "chartered-engineer-certificate"),
    ("Egypt · Certificate of Conformity", "egypt-coc"),
    ("Malaysia · Scrap & paper", "malaysia-scrap-inspection"),
    ("Saudi Arabia · SASO", "saso-gso-certification"),
    ("European Union · CE", "ce-marking"),
    ("India · FSSAI audits", "fssai-third-party-audit"),
    ("Grain & feed contracts", "grain-feed-superintendence"),
]

# --------------------------------------------------------------------------
# Insights
# --------------------------------------------------------------------------
ARTICLES = [
    {
        "slug": "what-a-psi-certificate-proves",
        "title": "What a pre-shipment inspection certificate actually proves",
        "tag": "Trade", "date": "18 Nov 2026", "read": "5 min", "img": "export-port",
        "excerpt": "A PSI certificate is not a guarantee of quality forever. Here is what it does cover, and how to write an order that makes it useful.",
        "body": [
            ("p", "Buyers often treat a pre-shipment inspection certificate as a seal of approval on the whole order. It is more precise than that: it records what an independent inspector found, on a sample, at a particular place and time. Understanding that scope is what makes the certificate valuable."),
            ("h2", "It proves the facts on the day"),
            ("p", "The inspector confirms identity, quantity, packing and visible quality against the contract, and records how the goods were loaded and sealed. If the container is opened later, the seal numbers and photographs show what left the factory."),
            ("h2", "It depends on the specification you give"),
            ("p", "An inspector can only check against what is written down. Vague orders produce vague findings. Attach drawings, tolerances, approved samples and packing instructions to the booking, and say which defects are critical."),
            ("h2", "It is based on sampling"),
            ("p", "For most goods, inspection follows a statistical sampling plan. The acceptance level you choose decides how many units are opened. Tighter levels mean more units and higher confidence."),
            ("h2", "Use it to release payment"),
            ("p", "The most practical use of a PSI certificate is as a condition in the payment terms: balance is released only against a clean report. That single clause changes how carefully a supplier prepares a shipment."),
        ],
    },
    {
        "slug": "importing-metal-scrap-into-india",
        "title": "Importing metal scrap into India: a pre-shipment checklist",
        "tag": "Scrap", "date": "04 Nov 2026", "read": "4 min", "img": "scrap-metal",
        "excerpt": "Radiation, explosives and hidden waste are the three things that stop scrap at an Indian port. Here is how shippers avoid them.",
        "body": [
            ("p", "Metal scrap is one of India's largest imports by volume, and one of the most closely watched. Every consignment needs a pre-shipment inspection certificate before it is cleared. Most rejections trace back to a handful of avoidable problems."),
            ("h2", "Radiation screening"),
            ("p", "Every container is surveyed for radioactive contamination. Old industrial gauges and medical sources occasionally end up in scrap streams; a single reading above background stops the lot."),
            ("h2", "Arms, shells and explosive items"),
            ("p", "Shredded and heavy-melting scrap is checked for cylinders, shells and anything that could be live ordnance. Sealed containers and pressurised items must be cut open or removed."),
            ("h2", "Hidden waste"),
            ("p", "Municipal waste, medical waste, oil-soaked material and hazardous residues are not scrap and are not allowed. Inspectors look inside bales and under the top layer."),
            ("h2", "Documents that match"),
            ("p", "The grade, weight and description on the invoice, packing list and bill of lading must match what is physically loaded. Discrepancies cause more delays than contamination does."),
        ],
    },
    {
        "slug": "used-machinery-chartered-engineer",
        "title": "Used machinery into India: what the Chartered Engineer certificate covers",
        "tag": "Machinery", "date": "21 Oct 2026", "read": "5 min", "img": "about-cnc",
        "excerpt": "Age, residual life and value — the three numbers customs will look for, and how an engineer arrives at them.",
        "body": [
            ("p", "Second-hand capital goods can be a smart way to add capacity. When they are imported into India, customs relies on an independent Chartered Engineer certificate to decide whether the import is allowed and what duty applies."),
            ("h2", "Age and identity"),
            ("p", "The engineer confirms the make, model and serial number and establishes the year of manufacture from name plates, records and construction details."),
            ("h2", "Condition and residual life"),
            ("p", "The machine is inspected — ideally running — to judge wear, maintenance history and how many productive years remain. Policy thresholds are often expressed in terms of residual life."),
            ("h2", "Value"),
            ("p", "A fair market value is derived from replacement cost, depreciation and condition, cross-checked against market evidence. This figure is used to assess import duty."),
            ("h2", "Inspect before you pay"),
            ("p", "The best time to involve the engineer is before the purchase is final. An eligibility check and pre-purchase inspection cost little compared with a machine that cannot be cleared."),
        ],
    },
    {
        "slug": "fssai-third-party-audits-explained",
        "title": "FSSAI third-party audits: who needs one and how often",
        "tag": "Food", "date": "09 Oct 2026", "read": "4 min", "img": "ind-food",
        "excerpt": "High-risk food categories now face regular independent audits. Here is how to prepare for a good score.",
        "body": [
            ("p", "India's food regulator relies on recognised third-party auditors to check that food businesses follow the hygiene and safety conditions of their licence. For high-risk categories, these audits are a regular part of doing business."),
            ("h2", "Who is covered"),
            ("p", "Categories such as dairy, meat, fish, eggs, prepared and ready-to-eat foods and traditional sweets are treated as higher risk. Businesses in these categories should expect an annual audit."),
            ("h2", "What auditors look at"),
            ("p", "Premises and equipment, cleaning and pest control, temperature control, personal hygiene, supplier checks, records and the presence of a trained food-safety supervisor."),
            ("h2", "How to prepare"),
            ("p", "Walk your own premises with the audit checklist a month before. Fix the physical issues first, then make sure records for the last few months are complete and signed."),
        ],
    },
    {
        "slug": "coal-sampling-matters",
        "title": "Coal quality disputes start at the sampling point",
        "tag": "Bulk", "date": "26 Sep 2026", "read": "4 min", "img": "coal",
        "excerpt": "The laboratory is rarely the problem. How and where the sample was drawn usually is.",
        "body": [
            ("p", "When buyer and seller disagree on the calorific value or ash content of a coal shipment, attention usually turns to the laboratory. In practice, most of the difference is introduced long before the sample reaches the lab."),
            ("h2", "Coal is not uniform"),
            ("p", "Particle size and quality vary through a rake, a stockpile or a ship's hold. A sample is only meaningful if increments are taken systematically across the whole lot."),
            ("h2", "Preparation counts"),
            ("p", "Crushing, dividing and drying must follow the method, or moisture and fines are lost. Sealed, labelled containers and a clear chain of custody prevent arguments later."),
            ("h2", "Agree the method in the contract"),
            ("p", "State the sampling standard, the sampling point and the referee procedure in the contract. When everyone knows the rules beforehand, the numbers are rarely disputed."),
        ],
    },
    {
        "slug": "ndt-for-concrete-structures",
        "title": "Non-destructive testing of concrete structures, explained",
        "tag": "Engineering", "date": "12 Sep 2026", "read": "5 min", "img": "infra-site",
        "excerpt": "How engineers judge the strength of a building without breaking it — and when a core is still needed.",
        "body": [
            ("p", "Owners and lenders often need to know whether an existing structure is sound: before a purchase, a change of use or after a fire. Non-destructive testing gives a picture of the concrete without damaging it."),
            ("h2", "Rebound hammer"),
            ("p", "A quick surface-hardness test that gives an indication of strength and highlights weak areas. Useful for mapping, but not enough on its own."),
            ("h2", "Ultrasonic pulse velocity"),
            ("p", "Measures how fast sound travels through the concrete. Low velocities point to cracks, voids or poor compaction inside the member."),
            ("h2", "Cover and rebar scanning"),
            ("p", "Locates reinforcement and measures the concrete cover over it, which governs durability and corrosion risk."),
            ("h2", "When to take a core"),
            ("p", "Non-destructive results are calibrated with a small number of cores tested in a laboratory. Together they give a reliable estimate of in-place strength."),
        ],
    },
]

TEAM = [
    ("Founder & Managing Director", "Leads strategy, key accounts and relationships with regulators and trade bodies."),
    ("Head of Trade Inspection", "Runs pre-shipment, scrap, commodity and loading inspections across ports and factories."),
    ("Head of Engineering & Valuation", "Chartered Engineer leading structural, plant and machinery assessments."),
    ("Head of Food Safety", "Lead auditor for FSSAI, hygiene rating and supplier audit programmes."),
]

FAQ_HOME = [
    ("How quickly can you inspect?",
     "With 48 hours' notice we can usually attend in India's main industrial and port clusters. Urgent requests are handled case by case — call us and we will tell you honestly what is possible."),
    ("Who do you work for — the buyer or the seller?",
     "Whoever appoints us. Our findings are independent of both parties: we report what we see, and our fee never depends on whether goods pass or fail."),
    ("When will I receive the report?",
     "Most inspection reports, with photographs, are sent within 24 to 48 hours. Laboratory results follow once testing is complete; each service page shows a typical timeline."),
    ("Which standards do you inspect against?",
     "Against your contract and specification first, and against the applicable national or international standard — for example IS, ASTM, ASME, IEC or ISO sampling plans — where the order refers to one."),
    ("Is your pricing fixed?",
     "Yes. You receive a written quote per inspection, per man-day or per programme before we start, with travel and laboratory costs shown separately."),
]
