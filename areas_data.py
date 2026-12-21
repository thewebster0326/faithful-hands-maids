"""Suburb / estate landing pages. Each entry builds maids-<slug>.html.

top:    three service slugs (from services_data.py) shown first for the area
nearby: slugs of other areas linked at the bottom of the page
"""

GROUPS = ["Johannesburg North", "Midrand & Kyalami", "Pretoria East"]

AREAS = [
    {
        "slug": "steyn-city", "name": "Steyn City", "group": "Midrand & Kyalami", "kind": "estate",
        "image": "housekeeper.jpg",
        "headline": 'Trusted domestic staff for <span class="gold-text">Steyn City</span> homes.',
        "tagline": "Verified housekeepers, nannies, chefs and drivers for one of Gauteng's most exclusive lifestyle estates.",
        "intro": [
            "Steyn City homes are large, beautifully finished and run to a high standard, and the people who look after them need to match. We place experienced housekeepers, nannies, private chefs and drivers who are used to working in premium homes and respecting a family's privacy.",
            "Because Steyn City has strict access control, we make sure every candidate has clear ID, verified references and the paperwork your estate office needs to register staff, so your new helper can start without delays at the gate.",
        ],
        "highlights": [
            ("Estate-ready staff", "ID, references and documents prepared for estate staff registration and access cards."),
            ("Premium-home experience", "Housekeepers who know how to care for fine finishes, linen, glassware and large living spaces."),
            ("Discreet & professional", "Staff who understand privacy, routines and the quiet professionalism expected in an estate home."),
        ],
        "top": ["housekeepers", "chefs", "drivers"],
        "local_faq": ("Can your staff get access to Steyn City?", "Steyn City manages its own staff registration. We supply each candidate's certified ID and verified references so you can register them with the estate quickly. Stay-in or daily staff are both possible, depending on estate rules and your home."),
        "nearby": ["dainfern", "fourways", "kyalami-estates"],
    },
    {
        "slug": "dainfern", "name": "Dainfern", "group": "Johannesburg North", "kind": "estate",
        "image": "nanny.jpg",
        "headline": 'Caring nannies &amp; housekeepers for <span class="gold-text">Dainfern</span> families.',
        "tagline": "Reliable, background-checked domestic staff for Dainfern Golf Estate and Dainfern Valley homes.",
        "intro": [
            "Dainfern is a family-centred golf estate with busy households: school runs, sports, homework and a home that still needs to run smoothly. Our nannies and housekeepers help Dainfern families keep everything on track.",
            "We match you with someone who fits your routine, whether that's a stay-in nanny for young children, a daily housekeeper, or a gardener to keep your garden neat along the estate's green spaces.",
        ],
        "highlights": [
            ("Family-focused nannies", "Patient, loving nannies experienced with babies, toddlers and school-going children."),
            ("Estate access sorted", "Clear ID and references ready for Dainfern's staff access and registration process."),
            ("Help that fits your week", "Full-time, part-time, stay-in or stay-out: we work around your family's schedule."),
        ],
        "top": ["nannies", "housekeepers", "gardeners"],
        "local_faq": ("Do you place nannies who can do school lifts in Dainfern?", "Yes. Many families ask for a nanny who can also drive. Tell us you need a driving nanny and we'll match you with candidates who hold a valid licence and are comfortable with school and activity lifts."),
        "nearby": ["steyn-city", "fourways", "bryanston"],
    },
    {
        "slug": "waterfall-estate", "name": "Waterfall Estate", "group": "Midrand & Kyalami", "kind": "estate",
        "image": "family.jpg",
        "headline": 'Domestic help for <span class="gold-text">Waterfall Estate</span> households.',
        "tagline": "Verified housekeepers, nannies and caregivers for the Waterfall estates in Midrand.",
        "intro": [
            "Waterfall's modern estates attract busy professionals and young families who need dependable help at home. We place housekeepers, nannies and caregivers who are punctual, trustworthy and ready to fit into a fast-paced lifestyle.",
            "With Waterfall sitting between Johannesburg and Pretoria, we can match you with staff who live within easy reach, so daily stay-out help is practical and reliable.",
        ],
        "highlights": [
            ("For busy professionals", "Housekeepers who keep the home running while you're at the office or travelling."),
            ("Childcare you can trust", "Nannies with verified references and experience caring for young children."),
            ("Reliable commuters", "Stay-out staff who live within practical travelling distance of Waterfall."),
        ],
        "top": ["housekeepers", "nannies", "caregivers"],
        "local_faq": ("Which Waterfall estates do you cover?", "We place staff across the Waterfall residential estates in Midrand. Let us know which estate you live in so we can make sure your helper meets its access requirements."),
        "nearby": ["kyalami-estates", "steyn-city", "sandton"],
    },
    {
        "slug": "silver-lakes", "name": "Silver Lakes Estate", "group": "Pretoria East", "kind": "estate",
        "image": "gardener.jpg",
        "headline": 'Trusted helpers for <span class="gold-text">Silver Lakes</span> homes.',
        "tagline": "Housekeepers, gardeners, nannies and caregivers for Silver Lakes Golf Estate in Pretoria East.",
        "intro": [
            "Silver Lakes homes often have generous gardens and plenty of living space, and keeping both in good order takes reliable help. We place housekeepers and gardeners who take pride in their work and know how to care for a larger property.",
            "Many Silver Lakes families also look for caregivers for older parents or nannies for young children. We take the time to understand your household so the person we send is the right fit.",
        ],
        "highlights": [
            ("Gardens kept beautiful", "Experienced gardeners for lawns, beds, pruning and general outdoor upkeep."),
            ("Care for every generation", "Nannies for little ones and compassionate caregivers for elderly family members."),
            ("Checked & verified", "Every candidate is ID and reference checked before they set foot in your home."),
        ],
        "top": ["gardeners", "housekeepers", "caregivers"],
        "local_faq": ("Can I hire a gardener for just one or two days a week?", "Yes. Part-time gardeners are popular in Silver Lakes. Tell us how many days you need and we'll match you with someone available on those days."),
        "nearby": ["the-hills", "mooikloof", "garsfontein"],
    },
    {
        "slug": "the-hills", "name": "The Hills Estate", "group": "Pretoria East", "kind": "estate",
        "image": "caregiver.jpg",
        "headline": 'Domestic staff for <span class="gold-text">The Hills Estate</span>.',
        "tagline": "Verified housekeepers, nannies, gardeners and caregivers for The Hills in Pretoria East.",
        "intro": [
            "The Hills is a peaceful estate where families value space, nature and security. We help residents find dependable domestic staff who respect that calm and treat your home with care.",
            "From daily housekeeping to live-in nannies and caregivers, we match you with candidates who have been verified, interviewed and prepared to meet the estate's access requirements.",
        ],
        "highlights": [
            ("Respectful of estate life", "Staff who understand estate rules, quiet hours and access procedures."),
            ("Live-in options", "Stay-in housekeepers, nannies and caregivers for families who need help around the clock."),
            ("Personal matching", "We get to know your household before recommending anyone."),
        ],
        "top": ["housekeepers", "caregivers", "gardeners"],
        "local_faq": ("Do you place stay-in staff at The Hills?", "Yes. If your home has staff accommodation, we can place stay-in housekeepers, nannies or caregivers. We'll confirm the details with you and make sure the candidate is comfortable with the arrangement."),
        "nearby": ["silver-lakes", "mooikloof", "garsfontein"],
    },
    {
        "slug": "mooikloof", "name": "Mooikloof Equestrian Estate", "group": "Pretoria East", "kind": "estate",
        "image": "gardener.jpg",
        "headline": 'Reliable help for <span class="gold-text">Mooikloof</span> homes &amp; grounds.',
        "tagline": "Gardeners, housekeepers and security for Mooikloof Equestrian Estate's large stands.",
        "intro": [
            "Mooikloof Equestrian Estate is known for its large stands, open space and country-style living. Properties like these need hard-working help, both inside the house and out on the grounds.",
            "We place experienced gardeners and general workers for bigger properties, housekeepers for spacious homes, and security guards for owners who want extra peace of mind on a large plot.",
        ],
        "highlights": [
            ("Big-property gardeners", "Gardeners used to large grounds, lawns, trees and general outdoor maintenance."),
            ("Extra security", "Trained security guards for owners who want added protection on a larger stand."),
            ("Whole-home support", "Housekeepers who keep spacious homes clean, tidy and running smoothly."),
        ],
        "top": ["gardeners", "security", "housekeepers"],
        "local_faq": ("Can you supply more than one worker for a large property?", "Yes. Many Mooikloof owners hire a housekeeper and a gardener together, and some add security. Tell us what your property needs and we'll put together the right team."),
        "nearby": ["the-hills", "silver-lakes", "garsfontein"],
    },
    {
        "slug": "sandton", "name": "Sandton", "group": "Johannesburg North", "kind": "suburb",
        "image": "chef.jpg",
        "headline": 'Domestic workers &amp; nannies in <span class="gold-text">Sandton</span>.',
        "tagline": "Verified housekeepers, nannies, chefs and drivers for Sandton homes and apartments.",
        "intro": [
            "Sandton moves fast, and so do the families and professionals who live here. Whether you're in a full house or a city apartment, we place reliable domestic staff who keep your home running while you focus on work and family.",
            "Our Sandton clients often look for a housekeeper who can also cook, a nanny for young children, or a private driver for school runs and business travel. We match you with someone who suits your lifestyle.",
        ],
        "highlights": [
            ("Homes & apartments", "Staff comfortable in large family homes, townhouses and high-rise apartments."),
            ("Cooking & catering", "Housekeepers who cook and private chefs for families who entertain."),
            ("Professional drivers", "Licensed, experienced drivers for school runs, errands and business travel."),
        ],
        "top": ["housekeepers", "chefs", "drivers"],
        "local_faq": ("Do you place part-time housekeepers for Sandton apartments?", "Yes. Many apartment owners only need help two or three days a week. We'll match you with a part-time housekeeper who's available on the days you choose."),
        "nearby": ["bryanston", "hyde-park", "rosebank"],
    },
    {
        "slug": "bryanston", "name": "Bryanston", "group": "Johannesburg North", "kind": "suburb",
        "image": "nanny.jpg",
        "headline": 'Trusted maids &amp; nannies in <span class="gold-text">Bryanston</span>.',
        "tagline": "Verified domestic workers, nannies and gardeners for Bryanston family homes.",
        "intro": [
            "Bryanston is home to leafy streets, big gardens and busy families. We help Bryanston households find dependable housekeepers, warm and capable nannies, and gardeners who keep the outdoors looking its best.",
            "Every helper we recommend has been ID and reference checked, so you can welcome them into your home with confidence.",
        ],
        "highlights": [
            ("Leafy-garden specialists", "Gardeners who care for established gardens, trees and lawns."),
            ("Nannies families love", "Caring nannies with verified references and real childcare experience."),
            ("Day-to-day housekeeping", "Cleaning, laundry and ironing done properly, week after week."),
        ],
        "top": ["nannies", "housekeepers", "gardeners"],
        "local_faq": ("How quickly can you place a nanny in Bryanston?", "It depends on your requirements, but we start sending suitable candidates as soon as we understand your needs. Contact us on WhatsApp and we'll get going straight away."),
        "nearby": ["sandton", "fourways", "dainfern"],
    },
    {
        "slug": "fourways", "name": "Fourways", "group": "Johannesburg North", "kind": "suburb",
        "image": "team.jpg",
        "headline": 'Domestic help for <span class="gold-text">Fourways</span> families.',
        "tagline": "Housekeepers, nannies, gardeners and drivers for Fourways homes, townhouses and estates.",
        "intro": [
            "Fourways has a mix of family homes, townhouse complexes and security estates, and we place staff across all of them. Whatever your home looks like, we'll find a helper who fits it.",
            "Young families in Fourways often need a nanny and housekeeper in one, while others want a part-time cleaner or a gardener. Tell us what you need and we'll do the searching for you.",
        ],
        "highlights": [
            ("Complex & estate friendly", "Staff ready for complex and estate access rules and registration."),
            ("Nanny-housekeepers", "Helpers who care for children and keep the home tidy too."),
            ("Flexible arrangements", "Full-time, part-time, stay-in or stay-out to suit your home."),
        ],
        "top": ["nannies", "housekeepers", "drivers"],
        "local_faq": ("Can one person do both childcare and housekeeping?", "Yes. A nanny-housekeeper is one of our most requested placements in Fourways. We'll agree on the duties with you upfront so expectations are clear from day one."),
        "nearby": ["dainfern", "steyn-city", "bryanston"],
    },
    {
        "slug": "hyde-park", "name": "Hyde Park", "group": "Johannesburg North", "kind": "suburb",
        "image": "chef.jpg",
        "headline": 'Premium domestic staff for <span class="gold-text">Hyde Park</span>.',
        "tagline": "Experienced housekeepers, private chefs and drivers for Hyde Park's prestigious homes.",
        "intro": [
            "Hyde Park's grand homes deserve staff who bring experience, polish and discretion. We place housekeepers who know how to care for fine furnishings, private chefs for families who love to host, and drivers who are professional on the road.",
            "We take extra care matching staff to premium households, looking closely at past experience and references before recommending anyone to you.",
        ],
        "highlights": [
            ("Fine-home care", "Housekeepers experienced with delicate surfaces, artwork, silverware and linen."),
            ("Private chefs", "Chefs for daily family meals, special diets and dinner parties."),
            ("Discretion first", "Staff who respect your privacy and household routines."),
        ],
        "top": ["housekeepers", "chefs", "drivers"],
        "local_faq": ("Can I hire a chef just for entertaining?", "Yes. Some Hyde Park clients want a chef full-time, while others need someone a few days a week or for regular entertaining. Tell us your plans and we'll find the right match."),
        "nearby": ["sandton", "rosebank", "houghton"],
    },
    {
        "slug": "houghton", "name": "Houghton Estate", "group": "Johannesburg North", "kind": "suburb",
        "image": "security.jpg",
        "headline": 'Trusted staff for <span class="gold-text">Houghton Estate</span> homes.',
        "tagline": "Housekeepers, gardeners, caregivers and security guards for Houghton's heritage homes.",
        "intro": [
            "Houghton Estate is known for its large heritage properties and established gardens. Homes like these need careful, experienced hands, from housekeepers who look after period features to gardeners who maintain mature grounds.",
            "Many Houghton families also want added security or a caregiver for older relatives. We'll help you build the right support team for your home.",
        ],
        "highlights": [
            ("Heritage-home care", "Housekeepers who treat older homes, wooden floors and antiques with care."),
            ("Established gardens", "Gardeners for mature trees, large lawns and formal beds."),
            ("Security guards", "Trained guards for added peace of mind on bigger properties."),
        ],
        "top": ["housekeepers", "gardeners", "security"],
        "local_faq": ("Do you supply security guards for private homes in Houghton?", "Yes. We place trained security guards for private residences. Tell us your hours and requirements and we'll match you with suitable candidates."),
        "nearby": ["hyde-park", "parkhurst", "rosebank"],
    },
    {
        "slug": "waterkloof", "name": "Waterkloof", "group": "Pretoria East", "kind": "suburb",
        "image": "housekeeper.jpg",
        "headline": 'Domestic workers &amp; nannies in <span class="gold-text">Waterkloof</span>.',
        "tagline": "Verified housekeepers, nannies, chefs and gardeners for Waterkloof homes in Pretoria.",
        "intro": [
            "Waterkloof is one of Pretoria's most established suburbs, with spacious homes, embassies and long-standing family residences. We place housekeepers, nannies, chefs and gardeners who meet the high standard Waterkloof homes expect.",
            "Whether you need daily help or a live-in housekeeper, we'll take the time to understand your home and recommend someone you can trust.",
        ],
        "highlights": [
            ("High-standard housekeeping", "Experienced housekeepers for large and formal homes."),
            ("Help for diplomatic homes", "Professional, discreet staff for official and diplomatic residences."),
            ("Cooks & chefs", "Staff who can prepare family meals or cater for guests."),
        ],
        "top": ["housekeepers", "chefs", "gardeners"],
        "local_faq": ("Do you place staff with embassy and diplomatic households?", "We can. Tell us about any specific requirements, such as languages, security clearance or formal service experience, and we'll only send candidates who meet them."),
        "nearby": ["waterkloof-ridge", "brooklyn", "lynnwood"],
    },
    {
        "slug": "waterkloof-ridge", "name": "Waterkloof Ridge", "group": "Pretoria East", "kind": "suburb",
        "image": "family.jpg",
        "headline": 'Trusted helpers for <span class="gold-text">Waterkloof Ridge</span>.',
        "tagline": "Housekeepers, nannies, caregivers and security for Waterkloof Ridge homes.",
        "intro": [
            "Waterkloof Ridge homes sit on the ridge with sweeping views over Pretoria, and many are large, multi-level properties. We place staff who are comfortable looking after bigger homes and busy households.",
            "From nannies for young families to caregivers for elderly parents, every person we recommend has been verified and interviewed before they meet you.",
        ],
        "highlights": [
            ("Large-home housekeepers", "Staff experienced with multi-level homes and bigger cleaning routines."),
            ("Elderly care", "Compassionate caregivers for parents and grandparents living at home."),
            ("Added security", "Security guards for owners who want extra protection."),
        ],
        "top": ["housekeepers", "caregivers", "security"],
        "local_faq": ("Can a caregiver live in with my elderly parent?", "Yes. We place stay-in caregivers who help with daily routines, companionship and light household tasks. We'll talk through your parent's needs before recommending anyone."),
        "nearby": ["waterkloof", "brooklyn", "menlyn"],
    },
    {
        "slug": "rosebank", "name": "Rosebank", "group": "Johannesburg North", "kind": "suburb",
        "image": "housekeeper.jpg",
        "headline": 'Reliable domestic help in <span class="gold-text">Rosebank</span>.',
        "tagline": "Part-time and full-time housekeepers, nannies and caregivers for Rosebank homes and apartments.",
        "intro": [
            "Rosebank combines busy apartment living with quiet residential streets. Many of our Rosebank clients want a trustworthy part-time housekeeper, while families look for nannies and older residents look for caregivers.",
            "Whatever your home, we'll find you dependable help that suits your schedule, with every candidate ID and reference checked.",
        ],
        "highlights": [
            ("Apartment cleaning", "Part-time housekeepers for flats and apartments, a few days a week."),
            ("Easy to reach", "Staff who can commute easily to Rosebank for reliable daily help."),
            ("Caregivers", "Kind, patient caregivers for older residents who want to stay independent."),
        ],
        "top": ["housekeepers", "nannies", "caregivers"],
        "local_faq": ("Is there a minimum number of days for a housekeeper?", "No. You can hire a housekeeper for as few or as many days as you need. Part-time arrangements of one to three days a week are common in Rosebank."),
        "nearby": ["parkhurst", "hyde-park", "sandton"],
    },
    {
        "slug": "parkhurst", "name": "Parkhurst", "group": "Johannesburg North", "kind": "suburb",
        "image": "nanny.jpg",
        "headline": 'Nannies &amp; housekeepers in <span class="gold-text">Parkhurst</span>.',
        "tagline": "Trusted nannies, housekeepers and gardeners for Parkhurst family homes.",
        "intro": [
            "Parkhurst is a close-knit, family-friendly suburb with charming homes and leafy streets. We help Parkhurst families find caring nannies, dependable housekeepers and gardeners for their homes.",
            "We know that inviting someone into your home is personal, so we take time to understand your family before recommending a helper.",
        ],
        "highlights": [
            ("Family-first nannies", "Warm, experienced nannies for babies, toddlers and school children."),
            ("Neat homes", "Housekeepers for cleaning, laundry, ironing and daily tidying."),
            ("Garden care", "Gardeners for small and medium gardens, weekly or as needed."),
        ],
        "top": ["nannies", "housekeepers", "gardeners"],
        "local_faq": ("Can I meet the nanny before I decide?", "Absolutely. We encourage you to interview candidates and we can arrange a trial so you can see how they fit with your family before committing."),
        "nearby": ["rosebank", "houghton", "hyde-park"],
    },
    {
        "slug": "lynnwood", "name": "Lynnwood", "group": "Pretoria East", "kind": "suburb",
        "image": "caregiver.jpg",
        "headline": 'Domestic staff &amp; caregivers in <span class="gold-text">Lynnwood</span>.',
        "tagline": "Verified housekeepers, nannies, caregivers and gardeners for Lynnwood homes in Pretoria East.",
        "intro": [
            "Lynnwood is a well-established Pretoria East suburb with spacious family homes and many long-time residents. We place housekeepers, nannies, gardeners and caregivers who are reliable and easy to work with.",
            "Many of our Lynnwood clients look for a caregiver to support an older family member at home, and we take special care with these placements.",
        ],
        "highlights": [
            ("Caregivers you can trust", "Experienced caregivers for elderly family members at home."),
            ("Family homes", "Housekeepers and nannies for busy family households."),
            ("Established gardens", "Gardeners for lawns, trees and flower beds."),
        ],
        "top": ["caregivers", "housekeepers", "gardeners"],
        "local_faq": ("Do your caregivers have nursing qualifications?", "Our caregivers are experienced in personal care, companionship and daily support. If you need someone with formal training or specific experience, tell us and we'll only send candidates who match."),
        "nearby": ["menlyn", "brooklyn", "garsfontein"],
    },
    {
        "slug": "brooklyn", "name": "Brooklyn", "group": "Pretoria East", "kind": "suburb",
        "image": "driver.jpg",
        "headline": 'Trusted domestic help in <span class="gold-text">Brooklyn, Pretoria</span>.',
        "tagline": "Housekeepers, nannies, drivers and caregivers for Brooklyn homes and apartments.",
        "intro": [
            "Brooklyn, close to the University of Pretoria and Brooklyn Mall, is home to families, professionals and long-time residents. We help Brooklyn households find dependable helpers for every need.",
            "Whether it's a housekeeper for your home, a nanny for your children, or a driver for school runs and errands, we'll match you with someone verified and reliable.",
        ],
        "highlights": [
            ("Drivers for errands", "Licensed drivers for school runs, appointments and daily errands."),
            ("Homes & apartments", "Housekeepers for both family homes and apartment living."),
            ("Childcare", "Nannies with verified references and real experience."),
        ],
        "top": ["housekeepers", "drivers", "nannies"],
        "local_faq": ("Can I hire a driver part-time?", "Yes. Some Brooklyn clients need a driver only for school runs or a few days a week. Tell us the hours and we'll find someone who fits."),
        "nearby": ["waterkloof", "lynnwood", "menlyn"],
    },
    {
        "slug": "garsfontein", "name": "Garsfontein", "group": "Pretoria East", "kind": "suburb",
        "image": "team.jpg",
        "headline": 'Maids &amp; nannies in <span class="gold-text">Garsfontein</span>.',
        "tagline": "Verified housekeepers, nannies and gardeners for Garsfontein family homes.",
        "intro": [
            "Garsfontein is a popular Pretoria East suburb for families, with good schools and plenty of homes and complexes. We help Garsfontein families find helpers who make busy weeks easier.",
            "From full-time nanny-housekeepers to weekly gardeners, every candidate is ID and reference checked before we recommend them.",
        ],
        "highlights": [
            ("For school-going families", "Nannies who help with homework, meals and after-school routines."),
            ("Complex friendly", "Staff ready for complex access rules and registration."),
            ("Weekly gardeners", "Reliable gardeners to keep your garden neat."),
        ],
        "top": ["nannies", "housekeepers", "gardeners"],
        "local_faq": ("Do you charge families a placement fee?", "No. There is no fee for employers. Contact us, tell us what you need, and we'll start matching you with suitable candidates."),
        "nearby": ["lynnwood", "menlyn", "the-hills"],
    },
    {
        "slug": "menlyn", "name": "Menlyn", "group": "Pretoria East", "kind": "suburb",
        "image": "housekeeper.jpg",
        "headline": 'Domestic help in <span class="gold-text">Menlyn</span>.',
        "tagline": "Housekeepers, nannies and caregivers for Menlyn homes, complexes and apartments.",
        "intro": [
            "Menlyn is one of Pretoria's busiest hubs, with modern apartments, townhouse complexes and family homes close to Menlyn Maine and Menlyn Park. We place dependable help for every type of home.",
            "Professionals living in Menlyn often want a part-time housekeeper, while families look for nannies. We'll find someone who suits your schedule.",
        ],
        "highlights": [
            ("Modern apartments", "Part-time housekeepers for apartments and townhouses."),
            ("Busy professionals", "Reliable help that keeps your home in order while you work."),
            ("Nannies & caregivers", "Caring staff for children and elderly family members."),
        ],
        "top": ["housekeepers", "nannies", "caregivers"],
        "local_faq": ("Can I get a housekeeper just once a week?", "Yes. Weekly or twice-weekly housekeeping is common for Menlyn apartments. Tell us your preferred day and we'll match you with an available housekeeper."),
        "nearby": ["lynnwood", "garsfontein", "waterkloof-ridge"],
    },
    {
        "slug": "kyalami-estates", "name": "Kyalami Estates", "group": "Midrand & Kyalami", "kind": "estate",
        "image": "gardener.jpg",
        "headline": 'Trusted staff for <span class="gold-text">Kyalami</span> estates.',
        "tagline": "Housekeepers, nannies, gardeners and security for Kyalami Estates and surrounding estates.",
        "intro": [
            "Kyalami's estates offer spacious homes, gardens and a relaxed semi-country lifestyle, while still being close to Midrand and Fourways. We place helpers who keep these homes and gardens in top shape.",
            "Whether you need a live-in housekeeper, a nanny, or a gardener for your property, we'll match you with verified candidates ready for estate access requirements.",
        ],
        "highlights": [
            ("Estate-ready", "Documents and references prepared for estate staff registration."),
            ("Home & garden", "Housekeepers and gardeners who can work together as a team."),
            ("Live-in help", "Stay-in staff for homes with staff accommodation."),
        ],
        "top": ["housekeepers", "gardeners", "nannies"],
        "local_faq": ("Do you place staff in the smaller estates around Kyalami too?", "Yes. We place staff across Kyalami Estates and the surrounding estates and smallholdings. Tell us where you are and we'll check the access requirements with you."),
        "nearby": ["steyn-city", "waterfall-estate", "fourways"],
    },
]


# KwaZulu-Natal pages (Pietermaritzburg, Hilton, Howick)
from areas_kzn import AREAS as _KZN_AREAS, GROUPS as _KZN_GROUPS

GROUPS += _KZN_GROUPS
AREAS += _KZN_AREAS
