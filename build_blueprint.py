"""
Generate Voyajo_Blueprint.pdf - the working-title blueprint document.

Content is intentionally written in flowing prose. No bullet lists.
"""

from pdfgen import (
    PDF, MARGIN_L, MARGIN_R, CONTENT_W, PAGE_H, PAGE_W,
    INK, INK_SOFT, MUTED, HAIR, PAPER,
    NAVY, DEEP, CORAL, SUN, LEAF, SKY, SAND, LILAC, ROSE, TEAL, GOLD,
)
import diagrams as dg


def section_header(p, num, title, kicker, color=NAVY):
    """Big sectional opener. Forces a page break."""
    p.new_page()
    # banner block
    band_top = PAGE_H - 70
    p.rect(0, band_top - 110, PAGE_W, 110, fill=color)
    # accent strip
    p.rect(0, band_top - 110, 6, 110, fill=CORAL)
    p.text(MARGIN_L, band_top - 32, f"SECTION {num:02d}", "F2", 9.5, (0.96, 0.85, 0.65))
    # Wrap title
    title_lines = p.wrap(title, 24, PAGE_W - MARGIN_L - MARGIN_R, "F2")
    cy = band_top - 56
    for ln in title_lines:
        p.text(MARGIN_L, cy, ln, "F2", 24, (1, 1, 1))
        cy -= 26
    # kicker beneath title
    p.text(MARGIN_L, band_top - 110 + 18, kicker, "F3", 11, (0.85, 0.90, 0.96))
    p.y = band_top - 130


def lead_paragraph(p, text):
    """Slightly bigger leading paragraph, navy ink."""
    p.paragraph(text, size=12, color=NAVY, leading=1.5, gap_after=12)


def body(p, text):
    p.paragraph(text, size=10.5, color=INK_SOFT, leading=1.5, gap_after=10)


def small_heading(p, text):
    p.heading(text, level=3, color=NAVY, top_gap=8, bottom_gap=6)


def subsection(p, text):
    p.heading(text, level=2, color=NAVY, top_gap=14, bottom_gap=8)


def tagline(p, text):
    """Centered standalone tagline in italic."""
    p.ensure_space(28)
    p.text_centered(MARGIN_L + CONTENT_W / 2, p.y - 14, text, "F3", 13, NAVY)
    p.y -= 24


# =====================================================================
def build():
    p = PDF()

    # ---------------------------------------------------------- COVER
    p.new_page(draw_chrome=False)
    dg.draw_cover(p)

    # ---------------------------------------------------------- WIRE PAGE CHROME
    p._on_page_start = dg.page_chrome

    # ---------------------------------------------------------- TABLE OF CONTENTS
    p.new_page()
    p.heading("Contents", 1)
    body(p,
         "This document is a complete product blueprint, written so anyone on the team, an investor, "
         "or a partnered travel agency can read it cover-to-cover and understand what we are building, "
         "why it works, where it fits in the market, and how it will be delivered. It is organised into "
         "fourteen short sections, each with its own diagram. There is a closing one-page message that "
         "you can copy-paste to forward this PDF to anyone on the team.")
    p.rule()

    toc = [
        ("01", "The one-paragraph pitch"),
        ("02", "The real problem we are solving"),
        ("03", "Positioning  -  why \"travel + dating\" is the wrong frame"),
        ("04", "The five layers of the product"),
        ("05", "Match Layer  -  modes, filters, and chemistry"),
        ("06", "Trip Layer  -  the retention engine"),
        ("07", "Trust & Safety  -  the layer that decides if we live"),
        ("08", "The Compatibility Engine  -  matching behavioural systems"),
        ("09", "Dating, done as an emergent layer"),
        ("10", "Differentiating ideas no other app gives"),
        ("11", "Commerce  -  how the money is actually made"),
        ("12", "Community Layer  -  the long-term identity moat"),
        ("13", "Launch strategy and target audience"),
        ("14", "Brand, voice, and the moat we are building"),
        ("--", "Closing manifesto"),
        ("--", "Message to Aman (copy-paste)"),
    ]
    for num, title in toc:
        p.ensure_space(18)
        p.text(MARGIN_L, p.y - 12, num, "F2", 10.5, CORAL)
        p.text(MARGIN_L + 36, p.y - 12, title, "F1", 10.5, INK)
        # dot leaders
        # (decorative, optional)
        p.y -= 18

    # ---------------------------------------------------------- SECTION 1
    section_header(p, 1, "The one-paragraph pitch",
                   "Read this paragraph and the rest of the document is just elaboration.")
    lead_paragraph(p,
        "Voyajo is a social travel coordination app. People use it to find other humans to "
        "experience places with - as a travel buddy for a long trip, as a partner for a single weekend, "
        "as a small group for a planned itinerary, as a local guide when they land somewhere new, "
        "or as someone they might fall for along the way. Every traveller has a profile that says what "
        "they are open to, what their travel style is, what their budget is, and how they show up under "
        "the small stresses of a real trip. Trips themselves live as objects on the platform: anyone can "
        "create a public or private trip, others apply to join, and once locked the group plans the "
        "itinerary, books the stays, splits the costs, shares live location for safety, and walks away "
        "with shared memories. Hotels, hostels, rooms, flights, experiences and partnered agency packages "
        "are bookable inside the app, which is also where the company makes most of its money. Dating is "
        "supported, but it is the quiet emergent layer that grows out of shared experience, not the loud "
        "headline. The app's promise to the user is one line: \"find people to experience places with.\"")
    tagline(p, "\"Travel is the utility. Connection is the product.\"")

    # ---------------------------------------------------------- SECTION 2
    section_header(p, 2, "The real problem we are solving",
                   "Four pains, all unsolved by Tinder, Bumble, MakeMyTrip, or Airbnb on their own.")
    body(p,
         "When you ask people who travel today what hurts, four answers come back over and over and "
         "none of them are solved by the apps they already have. The first is loneliness - solo travel "
         "looks beautiful in reels but feels heavy in real life, and memories made without anyone to "
         "share them with fade unusually fast. The second is safety - first-time travellers, women, "
         "queer travellers, students moving to new cities, and anyone landing in an unfamiliar place "
         "without a network all want a floor of trust under them before they share a room or a road trip "
         "with a stranger. The third is planning friction - twelve people in a WhatsApp group trying to "
         "agree on dates, twelve more spreadsheets for splitting fuel and food, half-planned trips that "
         "die in the chat. The fourth is cost - travel gets dramatically cheaper when shared, but there "
         "is no clean way to discover the right person to share it with.")
    body(p,
         "Dating apps don't solve any of these. Booking apps don't either. Travel communities on "
         "Instagram and Reddit are too noisy and have no trust layer. The whitespace is real, and it is "
         "exactly where Voyajo sits.")
    dg.diagram_problem_quadrant(p)
    body(p,
         "Notice that all four problems are simultaneously social, logistical, and financial. That "
         "combination is what makes the opportunity defensible: a single-vector app cannot fix it. "
         "An app that fixes all four at once becomes the default verb people use when they say \"I'm "
         "going to Bali next month.\"")

    # ---------------------------------------------------------- SECTION 3
    section_header(p, 3, "Positioning  -  why \"travel + dating\" is the wrong frame",
                   "Both categories already exist. The defensible angle is what they cannot do alone.")
    body(p,
         "The instinct is to call this \"a dating app for travellers,\" or worse, \"Tinder for trips.\" "
         "Both phrasings sound clever for thirty seconds and then collapse. Dating apps are saturated, "
         "fatigued, and have a public reputation problem - leading with that frame attracts the wrong "
         "early users, scares away women, and makes partners (hotels, agencies, payment processors) "
         "nervous. Travel apps are crowded too, but they compete on inventory and price, which is a "
         "race to zero margin.")
    body(p,
         "The defensible position is a third category that nobody owns yet. Call it social travel "
         "coordination with a relationship intent layer. The primary utility is travel: finding people, "
         "planning trips, booking, splitting, staying safe. The relationship layer - friendship, dating, "
         "networking, group bonding - rides on top of that utility, contextually, only when the user "
         "opts into it. This framing solves three things at once. It makes the app safe enough that "
         "women will join. It makes the app useful even when the user is not interested in dating, "
         "which protects retention. And it makes the app premium enough that booking partners and "
         "agencies will sign with us instead of staying away.")
    p.callout(
        "The wrong sentence vs. the right sentence",
        "Wrong: \"It's like Tinder, but for travel.\"  That phrasing tells everyone we are unserious, "
        "unsafe, and shallow.   Right: \"It's where you find the people you want to experience a place "
        "with.\"  That phrasing makes us sound like infrastructure, which is what we actually are.",
        accent=CORAL,
    )
    body(p,
         "There is one more reason this framing matters. The thing people actually want from dating "
         "apps - meaningful human connection - is something dating apps have become structurally unable "
         "to deliver, because endless catalogue swiping kills depth. Travel naturally creates depth: a "
         "destination, a timeline, a shared activity, a small set of unknowns to navigate together. "
         "Voyajo is not trying to replace dating apps. It is offering the thing dating apps were "
         "supposed to give people in the first place, by approaching it from the side.")

    # ---------------------------------------------------------- SECTION 4
    section_header(p, 4, "The five layers of the product",
                   "Everything we build fits inside one of these five concentric layers.")
    body(p,
         "It helps to think of Voyajo as five layers stacked on top of each other. The lower a layer "
         "sits, the more foundational it is - if it breaks, everything above it breaks. The higher a "
         "layer sits, the more identity-defining and harder to copy it becomes. Most app teams design "
         "top-down and end up with weak foundations. We will design bottom-up.")
    dg.diagram_five_layers(p)
    subsection(p, "How to read the stack")
    body(p,
         "The Match Layer is the foundation: people discover compatible humans across many modes, not "
         "just dating. The Trip Layer sits directly above it and is what turns a one-off match into "
         "real-world activity, which is why it is also our retention engine - dating apps die after the "
         "match, but trips create a recurring reason to come back. Trust & Safety sits above the trip "
         "because no trip ever feels right without it; this layer is what determines whether women, "
         "students, and first-time travellers will join at all. Commerce sits on top of trust because "
         "you cannot ask people to spend money on something they do not yet trust. The Community Layer "
         "is at the very top, where the app stops being a tool and becomes an identity - tribes, "
         "stories, voice rooms, local maps. Once a user enters the community layer, they essentially "
         "stop being a customer and start being a co-owner of the platform.")

    # ---------------------------------------------------------- SECTION 5
    section_header(p, 5, "Match Layer  -  modes, filters, and chemistry",
                   "The match is not just \"do you like this face.\" It is \"can we travel together.\"")
    body(p,
         "Every user lands on the match layer first, and the very first thing the app asks is what "
         "kind of human they are looking for right now. We do not assume the answer is dating. The user "
         "picks one or more modes, and the app rearranges itself around those choices. Someone in "
         "travel-buddy mode sees other people who want a one-on-one travel partner. Someone in "
         "group-trip mode sees open trips they can apply to. Someone in local-guide mode is matched "
         "with locals who have time to host. Someone in dating mode opts in to see the relationship "
         "intent overlay. The same human can be in multiple modes at once - that flexibility is the "
         "point.")
    body(p,
         "Beyond modes, the filters that drive matching are not the usual ones. Distance and age range "
         "are weak signals for travel compatibility. The signals that actually matter are budget range, "
         "travel style, sleep schedule, drinking and smoking, food preferences, languages spoken, "
         "preferred verification level, music taste, work schedule, whether they are a remote worker, "
         "a student or a creator, and a small personality and energy snapshot. The reason this matters "
         "is operational: a beautiful match becomes useless within forty-eight hours if one person "
         "wants hostels and the other wants five-star resorts, or if one is a 6 a.m. trekker and the "
         "other is a 2 a.m. clubber. Travel exposes incompatibility faster than any other social "
         "context, so we have to filter for it before the trip, not during.")
    dg.diagram_compat_wheel(p)
    body(p,
         "Each of the ten dimensions in the wheel above feeds into a single trip-compatibility score. "
         "The user does not see the underlying weights. They see one number with a few sub-bars: "
         "budget sync, energy sync, planning sync, safety sync, social-intent sync. The point of the "
         "score is psychological - it makes the user feel understood and gives them a defensible "
         "reason to swipe in or out without it feeling shallow.")
    p.callout(
        "Quiet but important",
        "Travel compatibility matters more than attraction. A beautiful match is worth nothing if the "
        "two people fight on day two over money, sleep, or pace. Our matching engine is allowed to "
        "rank a less attractive but high-compatibility person above a more attractive but "
        "low-compatibility one, and that single decision is the soul of the product.",
        accent=NAVY,
    )

    # ---------------------------------------------------------- SECTION 6
    section_header(p, 6, "Trip Layer  -  the retention engine",
                   "A match is a moment. A trip is a story. Stories bring people back.")
    body(p,
         "The Trip Layer is where Voyajo stops being a discovery app and becomes infrastructure. Any "
         "user can create a trip - public, semi-public, or private - and that trip exists as a real "
         "object on the platform with dates, a destination, a budget band, an indicative itinerary, a "
         "cap on how many people can join, and a host. Other users find that trip either by searching "
         "for the destination, by being matched into it because their compatibility score with the "
         "host is high, or by their friends sharing it. They apply, the host accepts, and the trip "
         "moves from \"open\" to \"locked.\"")
    dg.diagram_trip_card(p)
    body(p,
         "Once a trip is locked, the app stops behaving like a discovery surface and starts behaving "
         "like a workspace. The group can vote on places to visit and stays to book. Bookings are made "
         "directly inside the app, which is also where commerce lives. Costs are split using a built-in "
         "wallet that handles airport rides, fuel, food, and shared rooms. Live location is shared "
         "among the group during the trip, with emergency contacts visible. After the trip, every "
         "member writes a short, structured review of every other member - this is what feeds into the "
         "next layer, Trust & Safety. Photos and stories are stitched into a shared trip timeline that "
         "sits on each member's profile permanently.")
    body(p,
         "The reason this layer is the retention engine is simple. Dating apps see a match and then "
         "lose the user, because the conversation moves to WhatsApp or Instagram. Voyajo never lets "
         "the conversation leave, because all the planning, booking, splitting, and remembering "
         "happens inside the app. The user has a structural reason to come back, not just an emotional "
         "one.")

    # ---------------------------------------------------------- SECTION 7
    section_header(p, 7, "Trust & Safety  -  the layer that decides if we live",
                   "Without trust there are no women on the app. Without women there is no app.")
    body(p,
         "This is the section the team should re-read most often. Every other feature can be wrong "
         "and we will recover. If trust is wrong, we are dead, because women will not join, and a "
         "social travel app without women is a fraternity hostel that nobody wants to enter. The "
         "verification stack therefore has to be elite, and the social signals that emerge from it have "
         "to be visible, fair, and earned.")
    dg.diagram_trust_pyramid(p)
    body(p,
         "Verification is layered. At account creation we collect phone and email, which is enough to "
         "browse but not enough to apply for a trip. To apply, the user must complete identity "
         "verification - a government ID matched against a live selfie, with an AI liveness check to "
         "stop deepfakes. Linking a real social account moves them up to community-verified. After two "
         "completed trips with positive structured reviews from co-travellers, they reach "
         "verified-traveller status, which is the level at which most premium features unlock. "
         "Eventually a small number of power users become trusted hosts, who are allowed to host paid "
         "trips and take a share of the booking revenue.")
    subsection(p, "Women-first design choices")
    body(p,
         "Women travellers receive specific affordances that male travellers do not. They can require "
         "that only verified users see them. They can switch into women-only mode for trips, which "
         "filters out everyone else automatically. They can require that any first meet-up happens in "
         "a public place, with the app suggesting cafes, hostel commons, or coworking spaces in the "
         "destination city. There is a one-tap SOS button that pings preset emergency contacts and "
         "shares live location. None of these are buried in settings - they are surfaced during "
         "onboarding and again before every trip. The product takes the position that safety is not a "
         "checkbox, it is a default.")
    p.callout(
        "Anti-pattern we will refuse to ship",
        "We will not ship a swipe-card UI that ranks faces. That interface is the single biggest "
        "reason existing apps feel unsafe. Discovery in Voyajo happens through trips, activities, and "
        "compatibility scores, not through faces in a deck.",
        accent=CORAL,
    )

    # ---------------------------------------------------------- SECTION 8
    section_header(p, 8, "The Compatibility Engine  -  matching behavioural systems",
                   "We are not matching attraction. We are matching how two people behave under stress.")
    body(p,
         "Most matching algorithms today optimise for one thing: short-term dopamine. Faces, "
         "proximity, and a couple of shared interests. That is sufficient for a swipe and a dinner. "
         "It is not sufficient for forty-eight hours in a hostel in Goa during monsoon. Voyajo's "
         "compatibility engine is built around a different premise: under conditions of stress, "
         "uncertainty, money pressure, and social exposure, what determines whether two strangers will "
         "still like each other on day three? That question has measurable answers, and they are not "
         "the things dating apps measure.")
    dg.diagram_compat_score(p)
    subsection(p, "Conflict prediction, not just compatibility")
    body(p,
         "The score is not just additive. Before any user joins a trip, the engine flags specific "
         "friction risks - travel-pace mismatch, budget asymmetry, sleep-schedule conflict, food "
         "logistics issue. The user sees a small honest line that says, in plain English, where this "
         "trip might rub. They can still join. They go in informed. Half of why group trips fail is "
         "expectation mismatch, and we can lower that failure rate dramatically just by making the "
         "mismatch visible up front.")
    subsection(p, "Trip roles")
    body(p,
         "We will let users self-identify with one or two trip roles - planner, navigator, "
         "photographer, driver, food hunter, social organiser, budget manager, safety lead. The "
         "matching engine prefers groups that have a balanced role spread, because balanced groups "
         "have measurably better trip outcomes. Roles are also identity - the photographer in your "
         "Goa trip becomes the photographer on your profile, and that is the kind of detail that "
         "makes profiles feel like real humans rather than dating cards.")

    # ---------------------------------------------------------- SECTION 9
    section_header(p, 9, "Dating, done as an emergent layer",
                   "If dating is the front door, the app dies. If dating is what naturally grows out of trips, the app is unstoppable.")
    body(p,
         "Dating exists inside Voyajo, but it is the second-floor of the building, not the lobby. The "
         "user signals on their profile what they are open to right now - travel only, friendship "
         "only, networking only, casual exploration, dating, or serious. That intent is private until "
         "two users have moved past the first interaction. We deliberately do not let intent be the "
         "first thing visible on a profile, because the moment a profile reads as a dating card, the "
         "whole interaction becomes performative.")
    dg.diagram_funnel(p)
    body(p,
         "The funnel above is the safe path the app gently encourages. Strangers meet in a group "
         "activity. A sub-conversation forms inside that group. Two of them DM. They meet in a public "
         "place at the destination. They eventually plan something together. Each step is "
         "lower-stakes than what dating apps demand, and each step gives both people more information "
         "about each other than a swipe ever does. Women, in particular, trust this structure more, "
         "and that is the whole point.")
    subsection(p, "Chemistry modes")
    body(p,
         "Rather than the binary \"dating: yes or no,\" Voyajo lets users toggle the kind of "
         "chemistry they are open to: adventure, romantic, intellectual, creative, wellness. This "
         "lets the app surface compatible people without forcing the conversation into a romantic "
         "frame. A traveller can match with someone for the adventure-chemistry channel and never "
         "need to think about whether they are also dating.")
    subsection(p, "Time-limited connections")
    body(p,
         "Because travel naturally has start and end dates, we can use urgency without manufacturing "
         "it. \"In Rome for forty-eight hours\" is a real constraint, not a marketing trick. The app "
         "uses these windows to let users find each other quickly and meaningfully without infinite "
         "swiping. A connection that has a clear end date often has a much higher quality beginning.")

    # ---------------------------------------------------------- SECTION 10
    section_header(p, 10, "Differentiating ideas no other app gives",
                   "The features below are the reason a partnered agency, an investor, or a competitor will pay attention.")
    subsection(p, "AI Trip Chemistry")
    body(p,
         "An ML system looks at all our compatibility signals plus historical trip outcomes and "
         "produces a single chemistry score for any pair or group. Over time it stops being about "
         "stated preferences and starts being about behavioural fingerprints - how this person "
         "actually behaved on past trips, not just what they said they like.")
    subsection(p, "Dynamic Group Matching")
    body(p,
         "Six strangers want to do Himachal next month. The system assembles them into a balanced "
         "group automatically: two extroverts, two planners, one driver, one photographer. Balanced "
         "groups have demonstrably better retention and review scores, and this assembly is something "
         "no human can do at scale.")
    subsection(p, "Temporary Cities")
    body(p,
         "When a verified user enters a city, they appear on a temporary local map for the duration "
         "of their stay. Other travellers, locals, and small group hosts can invite them to dinners, "
         "pub crawls, hikes, photography walks, and coworking sessions. The map vanishes when they "
         "leave. The city becomes a living, breathing surface instead of a static directory.")
    subsection(p, "SplitPay travel wallet")
    body(p,
         "An in-app wallet that handles shared expenses, automatic splits, debt balancing across the "
         "group, and a per-trip budget. Splitwise is a separate app today; we make it native, which "
         "removes the single most annoying friction in group travel.")
    subsection(p, "Experience-first matching")
    body(p,
         "Instead of swiping faces, users discover each other by joining experiences: a sunrise "
         "trek, a jazz night, a scuba dive, a road trip, a cafe walk. The relationship begins with "
         "shared activity, not with a profile photo. This produces a meaningfully different "
         "conversation on day one.")
    subsection(p, "Verified Trip Hosts")
    body(p,
         "Power users can become hosts. They run small mini-tours - nightlife guides in Bangkok, "
         "trek leaders in Spiti, cafe-hopping curators in Lisbon. They earn a share of bookings, the "
         "platform takes a take-rate, and the supply side of the marketplace gets a self-reinforcing "
         "growth loop without us hiring a single tour guide.")
    subsection(p, "Travel timeline")
    body(p,
         "Every trip a user completes appears as a stamp on their profile timeline. Countries "
         "visited, people met, reviews earned, photos taken. This single feature is what makes a "
         "Voyajo profile feel like a life, not a catalog entry.")
    subsection(p, "Conflict prediction AI")
    body(p,
         "Already discussed above, but worth repeating here as a differentiator: no other social or "
         "travel app today tells two users, before they commit, where their incompatibilities are. "
         "We do, in plain language. That is a feature investors will remember.")
    subsection(p, "Memory-based relationship building")
    body(p,
         "Trip albums, shared maps, milestones, playlists, voice notes - all of these accumulate "
         "between two people who have travelled together. The app becomes the memory keeper. That "
         "creates emotional persistence, which is structurally what dating apps lack.")

    # ---------------------------------------------------------- SECTION 11
    section_header(p, 11, "Commerce  -  how the money is actually made",
                   "We are not a free social toy. The travel context lets us monetise without feeling extractive.")
    body(p,
         "Most social apps die financially because their only lever is advertising, which forces them "
         "to optimise for engagement at the expense of safety. Voyajo has a fundamentally different "
         "shape, because every trip carries real money - hotel nights, flights, experiences, travel "
         "gear. We sit in the path of that money without inserting friction, and that is the basis of "
         "the business model.")
    dg.diagram_revenue(p)
    body(p,
         "Booking commissions are the largest single line at maturity. Every hotel, hostel, room, "
         "flight, train ticket, and bus ticket booked inside the app earns us a take-rate from "
         "partners we negotiate with directly or through a global aggregator while we are small. "
         "Premium subscriptions are next - features like seeing who viewed your trip, priority "
         "matching, AI itinerary generation, last-minute escape deals, and access to luxury circles "
         "or female-only verified circles. The trip-host take-rate is a third line: when a verified "
         "host runs a paid mini-tour through the app, we take a percentage. Trip insurance and "
         "concierge upsells, sponsored destinations, and a small marketplace for travel gear round "
         "out the mix. The blend is intentionally diversified - no single line ever exceeds half of "
         "revenue, which makes us harder to disrupt than a pure booking platform.")
    subsection(p, "Why partnered agencies will sign with us")
    body(p,
         "Partnered travel agencies care about three things: distribution, demographic, and trust. "
         "Voyajo gives them all three. Distribution comes for free because their packages appear "
         "natively next to relevant trips. The demographic - young, urban, mobile-first, "
         "credit-card-having - is the most expensive cohort in travel marketing today. And trust "
         "matters because our verified users are not random internet strangers; they have a "
         "platform reputation that agencies can underwrite against. We will start with two or three "
         "lighthouse agency partnerships in India and one in Southeast Asia, and use those as proof "
         "for everything that comes after.")

    # ---------------------------------------------------------- SECTION 12
    section_header(p, 12, "Community Layer  -  the long-term identity moat",
                   "A tool gets uninstalled. An identity does not.")
    body(p,
         "The community layer is what we ship last and what defines the company decade-by-decade. "
         "It is where users stop being customers and start being members of a tribe. Concretely, "
         "this means sub-communities like \"Solo women in Bali,\" \"Creators in Thailand,\" "
         "\"Tech founders retreat,\" \"Delhi to Kasol weekenders,\" or \"Europe under two thousand "
         "dollars.\" Each community has its own voice rooms, shared albums, travel stories, reels, "
         "polls, and local recommendations. People join multiple communities, and the communities "
         "themselves build identity around their behaviours.")
    body(p,
         "The reason this layer is the long-term moat is that you cannot copy a community by hiring "
         "engineers. You can copy our matching algorithm, our trip card UI, our booking flow, our "
         "wallet - but you cannot copy the fact that fifteen thousand verified solo women travellers "
         "talk to each other on Voyajo every day, because that fact is the product of years of "
         "trust we have earned. Every additional community we host makes the whole platform "
         "structurally harder to dislodge.")

    # ---------------------------------------------------------- SECTION 13
    section_header(p, 13, "Launch strategy and target audience",
                   "Pick one identity, win it, and only then expand. The wrong sequence is the most common way teams die.")
    body(p,
         "The single most expensive mistake we can make is launching with all of the layers visible "
         "at once. \"Dating plus travel plus group trips plus bookings plus community\" sounds "
         "ambitious in a deck and reads as unfocused everywhere else. What we actually ship in v1 is "
         "a sliver. Specifically, we begin as a solo-traveller social network with a strong "
         "travel-buddy matching feature. We are the safest place online for a solo traveller to find "
         "another solo traveller heading to the same place at the same time.")
    dg.diagram_staircase(p)
    body(p,
         "Once that core is loved, we add group trips, because group trips are the natural step up "
         "from one-on-one travel-buddy matching. Once group trips have inventory and host "
         "behaviour, we layer in bookings, because by then we have a captive demand-side that "
         "agencies will pay to reach. Only then do we surface the dating overlay properly, because "
         "by then the userbase is large, verified, and trusts us. Each step compounds. Reverse the "
         "order and the app reads as creepy from day one.")
    subsection(p, "Who the first ten thousand users are")
    body(p,
         "Twenty-one to thirty-five years old, urban, credit-card-having. Remote workers and "
         "creators are the easiest beachhead because their work is mobile and they travel four to "
         "eight times a year. Solo women travellers are the highest-leverage segment because they "
         "set the trust standard for everyone else. Backpackers and weekend escape travellers are "
         "the highest-frequency segment, which makes them ideal for retention metrics. We will "
         "deliberately under-target hard-core dating users in the first six months, because they "
         "create the wrong cultural texture early.")

    # ---------------------------------------------------------- SECTION 14
    section_header(p, 14, "Brand, voice, and the moat we are building",
                   "What the company sounds like, and what we have at the end of five years that nobody else can replicate.")
    subsection(p, "Voice")
    body(p,
         "The brand voice is warm, calm, slightly literary, and never thirsty. Not corporate, not "
         "ironic, not performatively young. We talk like a friend who has travelled a lot and is "
         "happy to share what they know. We do not say \"hot singles in your area.\" We do say "
         "\"someone in this city is going to the same place as you next weekend.\"")
    subsection(p, "Tagline candidates")
    tagline(p, "\"Find your people anywhere.\"")
    tagline(p, "\"Never travel alone again.\"")
    tagline(p, "\"Travel starts with connection.\"")
    tagline(p, "\"Shared journeys. Real people.\"")
    tagline(p, "\"Meet through experiences.\"")
    body(p,
         "We will A/B test these in early acquisition, but the underlying message is consistent: "
         "the app is about people you experience places with, never about catalogues of faces.")
    subsection(p, "The moat")
    dg.diagram_flywheel(p)
    body(p,
         "The flywheel above is the simplest description of why Voyajo gets more defensible the "
         "longer it runs. More verified travellers means better trip outcomes, because there are "
         "more compatible people to draw from. Better trip outcomes mean richer reviews and stronger "
         "trust graphs, because every successful trip adds verified social signal. Stronger trust "
         "graphs mean higher-quality matches and lower-friction commerce. Higher-quality matches "
         "attract more verified travellers. The loop closes. Each turn of the wheel adds proprietary "
         "data - trip outcomes, role behaviour, conflict patterns, host reputations - that no "
         "competitor can scrape, buy, or fake. Five years in, the moat is not the app. The moat is "
         "the dataset and the trust graph, and those compound.")

    # ---------------------------------------------------------- CLOSING MANIFESTO
    p.new_page()
    p.heading("Closing manifesto", 1)
    body(p,
         "Most people do not actually want a dating app. They want to feel less lonely, to belong "
         "somewhere, to do something spontaneous safely, and to have meaningful interactions with "
         "humans they would not otherwise meet. Travel is the most reliable vehicle for all four of "
         "those things at once. The category nobody owns yet is the one that uses travel as the "
         "vehicle and connection as the product.")
    body(p,
         "We are not building \"Tinder for trips.\" We are building the place where two strangers "
         "meet at a hostel in Goa because the app told them they were going to like each other, "
         "spend four days laughing about how badly they planned the trip, and walk away either as "
         "friends, as collaborators, as a couple, or simply as two people who now have a slightly "
         "better story than they would have had alone. Every product decision in this document "
         "ladders up to that moment. If a feature serves it, we ship it. If a feature does not, we "
         "do not.")
    p.pull_quote("\"Travel is the vehicle. Connection is the product.\"")

    # ---------------------------------------------------------- MESSAGE TO AMAN
    p.new_page()
    p.heading("Message to Aman", 1)
    body(p,
         "Below is a short note you can copy-paste when you forward this PDF to Aman or anyone else "
         "on the team. It is written in your voice, casual.")
    p.callout(
        "Copy-paste",
        "Hey Aman - sending you the full blueprint for the travel app idea we have been talking "
        "about. Read it cover to cover when you have an hour, the visuals tell most of the story. "
        "The short version is this: we are not building a dating app and we are not building a "
        "booking app, we are building the missing layer in between - the place people go to find "
        "other humans to experience a place with. Dating sits inside it as a quiet emergent "
        "feature, not as the headline. The doc has fourteen sections plus a closing manifesto. "
        "Section 3 explains why \"travel plus dating\" is the wrong frame, section 4 lays out the "
        "five layers, sections 5 through 9 go deep on each layer, section 10 is the differentiating "
        "features list, and section 13 is the actual launch order. Tell me what you would change "
        "and what you would push harder on. Honest reactions only.",
        accent=NAVY,
    )
    body(p,
         "If the team reads only one thing, ask them to read sections 3, 8, and 13 - those are the "
         "three pages that determine whether the product feels generic or feels inevitable.")

    # ---------------------------------------------------------- BACK COVER
    p.new_page(draw_chrome=False)
    p.rect(0, 0, PAGE_W, PAGE_H, fill=DEEP)
    p.text(MARGIN_L, PAGE_H - 110, "Voyajo", "F2", 48, (1, 1, 1))
    p.text(MARGIN_L, PAGE_H - 138, "(working title)", "F3", 11, (0.85, 0.88, 0.94))
    p.text(MARGIN_L, PAGE_H - 200, "Find people to experience places with.", "F2", 16, (1, 1, 1))
    p.rect(MARGIN_L, PAGE_H - 230, 180, 1, fill=(0.96, 0.85, 0.65))
    p.text(MARGIN_L, PAGE_H - 260, "Travel is the utility.", "F1", 12, (0.86, 0.90, 0.96))
    p.text(MARGIN_L, PAGE_H - 278, "Connection is the product.", "F1", 12, (0.86, 0.90, 0.96))
    # tiny route motif on back
    p.line(MARGIN_L, 200, MARGIN_L + 200, 240, color=SUN, lw=1.2)
    p.line(MARGIN_L + 200, 240, MARGIN_L + 320, 210, color=SUN, lw=1.2)
    p.line(MARGIN_L + 320, 210, MARGIN_L + 470, 250, color=SUN, lw=1.2)
    for cx, cy in [(MARGIN_L, 200), (MARGIN_L + 200, 240), (MARGIN_L + 320, 210), (MARGIN_L + 470, 250)]:
        p.circle(cx, cy, 4, fill=SUN)
    p.text(MARGIN_L, 70, "End of blueprint  -  v1", "F2", 9, (0.74, 0.79, 0.86))
    p.text_right(PAGE_W - MARGIN_R, 70, "Internal document", "F1", 9, (0.74, 0.79, 0.86))

    p.save("Voyajo_Blueprint.pdf",
           title="Voyajo Blueprint",
           author="Founding team",
           subject="Social travel coordination with relationship intent layer")


if __name__ == "__main__":
    build()
    print("Voyajo_Blueprint.pdf written")
