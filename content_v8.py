# ---------------------------------------------------------------------
# Content: Friday 27 November 2026. 2 heroes + 8 illustrated cards
# + 33 briefs = 43 stories. Every item audited claim by claim
# against two sources for that day (see fact-check-claim-log.md).
# Thursday events first reported Friday carry their timing on the
# page. Wrong-day stories are named in DATE_CHECK, never printed
# as Friday's news.
# ---------------------------------------------------------------------

HERO_LEAD = {
    "kicker": "GULF OF OMAN  ·  THE BLOCKADE",
    "region": "MIDDLE EAST",
    "headline": "U.S. Disables Ship That Tried to Run Its Iran Blockade",
    "deck": ("Palau-Flagged Pacific Archer Is the 15th Vessel Disabled "
             "Since Spring; Its Crew Was Unharmed, Central Command "
             "Said on Friday"),
    "byline": "By THE WORLD IN ONE PAGE STAFF",
    "cols": [
        ("WASHINGTON — The U.S. military said on Friday that it "
         "had disabled another ship that tried to breach its naval "
         "blockade of Iranian ports, firing precision munitions at "
         "the vessel's stern from a military aircraft."),
        ("The ship, the Palau-flagged M/V Pacific Archer, was "
         "disabled on Thursday in the Gulf of Oman. “The ship's "
         "propulsion was ultimately disabled and the civilian crew "
         "was unharmed,” Central Command said."),
        ("The Pacific Archer is at least the 15th vessel disclosed "
         "as disabled since the blockade began in the spring, and "
         "the sixth since it resumed this summer. The previous "
         "vessel was disabled on 7 November."),
        ("The announcement came as threats to shipping in the "
         "Strait of Hormuz kept oil markets on edge: Brent crude "
         "settled at $95.44 a barrel on Friday, down $1.13, yet "
         "still posted its first weekly gain in November."),
    ],
}

HERO_RAIL = {
    "kicker": "EUROPE  ·  THE SUMMIT",
    "region": "EUROPE",
    "headline": "EU Summit Ends With No Deal on Budget or Ukraine Loan",
    "body": ("BRUSSELS — European Union leaders ended their "
             "extraordinary summit early on Friday without agreeing "
             "the bloc's 2028–2034 budget or an additional €45 "
             "billion loan for Ukraine. Twenty-four of the 27 member "
             "states backed the loan; António Costa's compromise "
             "budget stood at €1.78 trillion. The argument resumes "
             "at the European Council on 17–18 December."),
    "pull": "24 of 27 backed the loan",
}

DAY_NUMBERS = ("16 — hunger hotspots worldwide, up from 13  ·  65 of 130 — "
               "seats held by New Zealand's governing coalition  ·  "
               "€45 billion — the Ukraine loan left undecided  ·  155 — "
               "drones Russia launched overnight at Ukraine  ·  "
               "+5.6% — Wall Street's week, its best since April 2025")

# key (matches v8/imgs/NN-scene-<key>.png), region, headline, body
CARDS = [
    ("gaza", "MIDDLE EAST", "Israeli Strikes Kill Five Across Gaza",
     "Hospital officials said Friday's strikes killed one person in "
     "a Gaza City car, three in Muwasi and one in Jabaliya. Thursday's "
     "heavier toll is named in the date check, not counted here."),
    ("ukraine", "EUROPE", "Russia Fires 155 Drones at Ukraine Overnight",
     "Air defences downed or suppressed 110 of the drones, 83 of them "
     "jet-powered, with hits at 27 locations; one man died in "
     "Zaporizhzhia. Zelenskyy told the BBC it was “strange” that "
     "Trump called Putin a friend."),
    ("storm", "N. AMERICA", "Storm Cleanup: Hundreds of Thousands Still Out",
     "Friday's cleanup followed Thursday's Thanksgiving storm, when "
     "outages peaked above 900,000. Rain wound down over the East "
     "Coast, with water rescues from New York to Virginia and snow "
     "in the Tennessee Valley."),
    ("nz", "OCEANIA", "New Zealand Count Leaves Coalition One Seat Short",
     "Final results gave Christopher Luxon's coalition 65 of 130 "
     "seats, one short of a majority. The newcomer Opportunity "
     "Party, with seven seats, now holds the balance. Turnout was "
     "77.2%."),
    ("hunger", "AFRICA", "UN Raises Hunger Hotspots From 13 to 16",
     "The FAO and WFP say acute food insecurity will worsen from "
     "December to May in 16 hotspots. Of highest concern: Sudan, "
     "South Sudan, Somalia, northern Nigeria and Yemen."),
    ("spain", "EUROPE", "Spain's Campaign Closes Before Sunday's Vote",
     "Pedro Sánchez vowed to defy polls favouring a People's "
     "Party–Vox coalition as the campaign closed on Friday, with "
     "final rallies in Madrid, Seville and Valencia."),
    ("karachi", "ASIA", "Karachi Collapse Toll Rises to Eight",
     "The building near Baloch Colony fell on Wednesday; on Friday "
     "rescuers put the toll at eight dead, about ten still missing "
     "and 14 injured. Four suspects were arrested, and the building "
     "authority's chief was removed."),
    ("markets", "N. AMERICA", "Wall Street Caps Its Best Week in Over a Year",
     "The S&P 500 rose 1.6% on Friday and 5.6% for the week, its "
     "biggest gain since April 2025. The Dow rose 592 points and "
     "the Nasdaq 2.3%, in a shortened post-Thanksgiving session."),
]

BRIEFS = [
    ("ASIA", "Pakistan, Turkey, Saudis Hold Defence Talks"),
    ("MIDDLE EAST", "Lebanon: France Drafting UN Peacekeeper Proposal"),
    ("MIDDLE EAST", "Trump Backs Iraq's Premier vs Armed Factions"),
    ("EUROPE", "German Jobless Rises 9,000 to 3.025 Million"),
    ("AFRICA", "Johannesburg Elects Mashaba Mayor"),
    ("AFRICA", "Bank of Zambia Holds Rate at 10.75%"),
    ("AFRICA", "Kenya Ex-Governor Obado Jailed 25 Years"),
    ("AFRICA", "Kenya, Zimbabwe Launch Joint Commission"),
    ("AFRICA", "UNHCR: 171 Refugee Safe Spaces Have Closed"),
    ("ASIA", "Thailand, Myanmar Agree 12 River Test Sites"),
    ("EUROPE", "Reuters: Russian Convoy to Libya Turned Back"),
    ("ASIA", "CPTPP Opens Talks for UAE, Indonesia, Philippines"),
    ("AFRICA", "Uganda to Pull Troops From Lubero in Two Weeks"),
    ("AFRICA", "Kenya Court Convicts Cult Leader Mackenzie"),
    ("ASIA", "Taiwan Campaigns Close Before Saturday Vote"),
    ("EUROPE", "France Face South Africa in Rugby Final Sunday"),
    ("ASIA", "Reuters: $254m Orders Shift Bangladesh to India"),
    ("AFRICA", "Purple Group Probes Cybersecurity Incident"),
    ("ASIA", "India Examines Tata Steel\u2013APL Apollo Deal"),
    ("EUROPE", "Italy Ex-Police Chief's Suicide Note Released"),
    ("N. AMERICA", "Black Friday Carts Hold Necessities, Too"),
    ("N. AMERICA", "Reuters: Hackers Breached Air Force Cloud One"),
    ("ASIA", "China Industrial Profits Rise 16% in 10 Months"),
    ("N. AMERICA", "Mexico Debates Double-Digit Wage Rise"),
    ("EUROPE", "Marseille Fans Charge Levski Supporters"),
    ("AFRICA", "Kenya Shares KSh17.6bn Maternal-Health Fund"),
    ("EUROPE", "Lithuania Threatens Taiwan Office's Status"),
    ("EUROPE", "44 States Issue OPCW Statement on Ukraine"),
    ("AFRICA", "Gavi Restores $214m Malaria Vaccine Funding"),
    ("EUROPE", "Amazon Strikes Hit 11 German Sites"),
    ("ASIA", "Reuters: Chip Curbs Threaten Chinese AI"),
    ("EUROPE", "UK DWP Services Offline After Cyber Incident"),
    ("ASIA", "China Pledge Lifts Tech After AI Selloff"),
]

# Not Friday's news, named on the page as left out.
DATE_CHECK = (
    "Not Friday's news, and not printed as if it were: Thursday's "
    "Gaza strikes, 10 dead incl. Hamas official Khaled Abu Nada · "
    "the Jazan refinery hit (Thursday) · tanker mine claims off "
    "Khasab (Wed\u2013Thu) · the Kuwait drone attack (Thursday \u2014 "
    "yesterday's lead) · the Macy's parade postponement (Thursday) · "
    "Cairo's tanker fire, 31 dead (Wednesday) · the Depardieu trial "
    "ruling (Thursday) · the FCC's SpaceX satellite approval "
    "(Wednesday)")
