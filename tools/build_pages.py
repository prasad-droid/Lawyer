"""Builds the static inner pages from the shared shell in index.html.
Run after editing the <main> content in this file: python tools/build_pages.py
Generated pages are standalone HTML and can be edited directly afterwards.
"""
import os
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
index = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()

header = index[index.index('  <a class="skip-link"'):index.index("  <main ")]
footer = index[index.index("  <footer "):index.index("  <a class=\"whatsapp-float\"")]
whatsapp = index[index.index("  <a class=\"whatsapp-float\""):index.index("</body>")]

FONTS = ('  <link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">\n')


def head(title, description, scripts=(), extra=""):
    s = ('<!doctype html>\n<html lang="en" data-base="">\n<head>\n'
         '  <meta charset="utf-8">\n'
         '  <meta name="viewport" content="width=device-width, initial-scale=1">\n'
         '  <title>' + title + ' | Iustitia Law Chambers LLP</title>\n'
         '  <meta name="description" content="' + description + '">\n'
         '  <meta name="robots" content="index,follow">\n'
         '  <meta property="og:type" content="website">\n'
         '  <meta property="og:title" content="' + title + ' | Iustitia Law Chambers LLP">\n'
         '  <meta property="og:description" content="' + description + '">\n'
         '  <meta property="og:image" content="assets/images/banners/hero-columns.svg">\n'
         '  <!-- Add a canonical link once the final production domain is confirmed. -->\n'
         '  <link rel="icon" type="image/svg+xml" href="assets/images/logo/iustitia-mark.svg">\n'
         '  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css">\n' + FONTS +
         '  <link rel="stylesheet" href="css/style.css">\n'
         '  <link rel="stylesheet" href="css/responsive.css">\n'
         '  <link rel="stylesheet" href="css/animations.css">\n'
         '  <script src="js/data.js" defer></script>\n'
         '  <script src="js/main.js" defer></script>\n')
    for script in scripts:
        s += '  <script src="js/' + script + '" defer></script>\n'
    if extra:
        s += extra
    return s + "</head>\n<body>\n"


def cta(title, text):
    return ('    <section class="cta-band">\n      <div class="container" data-reveal>\n'
            '        <h2>' + title + '</h2><p>' + text + '</p>\n'
            '        <a class="btn btn--gold" href="contact.html"><span>Contact Us</span></a>\n'
            '      </div>\n    </section>\n')


def write(name, title, description, main, scripts=(), extra=""):
    html = head(title, description, scripts, extra) + header + "  <main id=\"mainContent\">\n" + main + cta(
        "Speak with the chamber",
        "For general enquiries or to request an appointment, please use our contact page. Accessing this website does not create an advocate-client relationship."
    ) + "  </main>\n\n" + footer + "\n" + whatsapp + "</body>\n</html>\n"
    path = os.path.join(ROOT, name)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(html)
    print("built", name)


def banner(eyebrow, title, description, breadcrumb=None):
    crumb = ""
    if breadcrumb:
        crumb = ('<nav class="breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a>'
                 '<span aria-hidden="true">/</span><span>' + breadcrumb + '</span></nav>')
    return ('    <section class="page-banner" aria-labelledby="pageTitle">\n'
            '      <div class="container page-banner__inner">\n'
            '        <span class="eyebrow">' + eyebrow + '</span>\n'
            '        <h1 id="pageTitle">' + title + '</h1>\n'
            '        <p>' + description + '</p>' + crumb + '\n'
            '      </div>\n    </section>\n')


# ---------------- About Us ----------------
about = banner("About Us", "Our identity, history and philosophy",
               "Learn how Iustitia Law Chambers LLP approaches legal practice, professional conduct and service across its Mumbai, Bengaluru and Delhi offices.", "About Us")
about += '''
    <section class="section" aria-labelledby="firmTitle">
      <div class="container split">
        <div data-reveal>
          <span class="eyebrow">About the Firm</span>
          <h2 id="firmTitle" style="margin-top:1.2rem">An Indian chamber built on careful counsel</h2>
          <hr class="gold-rule">
          <p class="lead">Iustitia Law Chambers LLP is an Indian law chamber with offices in Mumbai, Bengaluru and Delhi. The firm's professionals handle litigation, advisory work, research, drafting and documentation across multiple jurisdictions.</p>
          <p class="muted">The firm's work, as described in the professional profiles supplied to us, includes civil and criminal litigation, commercial disputes, corporate advisory, banking and financial matters, family and property matters, and film, media and entertainment-related legal work.</p>
        </div>
        <div class="visual-frame" data-reveal data-delay="100">
          <img src="assets/images/offices/office-placeholder.svg" alt="Illustration of the firm's offices and working environment" loading="lazy" width="1200" height="900">
          <p class="visual-frame__caption">Chamber environment</p>
        </div>
      </div>
    </section>

    <section class="section section--paper" aria-labelledby="historyTitle">
      <div class="container">
        <div class="section-intro" data-reveal>
          <span class="eyebrow eyebrow--dark">Our History</span>
          <h2 id="historyTitle" style="margin-top:1.2rem">The story of the chamber</h2>
          <hr class="gold-rule" style="border-color:#b08d57">
          <p>Historical milestones are not published on this website.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="visionTitle">
      <div class="container grid grid--2">
        <div class="card" data-reveal><span class="eyebrow">Our Vision</span><h3 id="visionTitle" style="margin-top:1.2rem">A professional legal environment</h3><p>To contribute towards a legal environment that emphasizes quality legal research, effective advocacy, ethical practice, commercial awareness and client-oriented solutions.</p></div>
        <div class="card" data-reveal data-delay="90"><span class="eyebrow">Our Mission</span><h3 style="margin-top:1.2rem">Counsel with diligence</h3><p>To handle each matter with careful consideration, professional diligence and respect for the law, while communicating clearly with those we assist.</p></div>
      </div>
    </section>

    <section class="section section--paper" aria-labelledby="valuesTitle">
      <div class="container split">
        <div data-reveal>
          <span class="eyebrow eyebrow--dark">Our Values</span>
          <h2 id="valuesTitle" style="margin-top:1.2rem">Principles that guide the practice</h2>
          <p style="margin-top:1.2rem">These principles are drawn from the professional philosophy expressed in the advocate profiles supplied by the firm.</p>
        </div>
        <ol class="value-list" data-reveal data-delay="100">
          <li><span class="num" style="color:#896b3e">01</span><div><h3>Knowledge and preparation</h3><p>Legal work demands knowledge, research and thoughtful preparation before advice is given or a matter is presented.</p></div></li>
          <li><span class="num" style="color:#896b3e">02</span><div><h3>Integrity</h3><p>Professional conduct, fairness and honesty are central to how the chamber approaches its work.</p></div></li>
          <li><span class="num" style="color:#896b3e">03</span><div><h3>Dedication</h3><p>Each matter receives careful attention, diligent drafting and clear communication at every stage.</p></div></li>
          <li><span class="num" style="color:#896b3e">04</span><div><h3>Practical solutions</h3><p>Advice is centred on practical legal solutions while safeguarding the interests of those assisted.</p></div></li>
        </ol>
      </div>
    </section>

    <section class="section" aria-labelledby="approachTitle">
      <div class="container">
        <div class="section-intro" data-reveal>
          <span class="eyebrow">Our Approach</span>
          <h2 id="approachTitle" style="margin-top:1.2rem">Approach to legal practice</h2>
          <hr class="gold-rule">
          <p>The chamber's approach combines traditional legal principles with an understanding of commercial and procedural realities. Work is organised around careful fact analysis, legal research, clear drafting and responsible representation before the appropriate forum.</p>
          <p class="muted">No claim of guaranteed outcomes, rankings or special success rates is made on this website.</p>
        </div>
        <div class="grid grid--3" style="margin-top:2.5rem" data-reveal>
          <div class="card"><span class="card__index">01</span><h3>Understand</h3><p>Establish the facts, documents and legal questions before advising on a course of action.</p></div>
          <div class="card"><span class="card__index">02</span><h3>Prepare</h3><p>Conduct research, draft with care and prepare for the procedure appropriate to the forum.</p></div>
          <div class="card"><span class="card__index">03</span><h3>Represent</h3><p>Present matters responsibly and communicate developments clearly throughout the process.</p></div>
        </div>
      </div>
    </section>

    <section class="section section--subtle" aria-labelledby="presenceTitle">
      <div class="container">
        <div class="section-head">
          <div class="section-intro" data-reveal>
            <span class="eyebrow">Geographical Presence</span>
            <h2 id="presenceTitle" style="margin-top:1.2rem">Mumbai, Bengaluru and Delhi</h2>
            <p>Offices across Mumbai, Bengaluru and Delhi support work across multiple jurisdictions in India. Full addresses and map links are on the contact page.</p>
          </div>
          <a class="text-link" href="contact.html#offices">View All Offices <span class="arrow" aria-hidden="true">→</span></a>
        </div>
        <div class="grid grid--3" data-reveal>
          <div class="office-card"><h3>Mumbai</h3><address>Andheri Office · Malad Office · Malwani Office 1 · Malwani Office 2</address></div>
          <div class="office-card"><h3>Bengaluru</h3><address>Bangalore Office, No. 26, 1st Floor, 5th Cross, Sampige Road, Malleshwaram, Bangalore-03.</address></div>
          
        </div>
      </div>
    </section>
'''
write("about.html", "About Us", "About Iustitia Law Chambers LLP — our identity, philosophy, approach to legal practice and geographical presence in Mumbai, Bengaluru and Delhi.", about)

# ---------------- Practice Areas ----------------
practice = banner("Practice Areas", "Our Practice Areas",
                  "Areas of legal work drawn from the professional profiles supplied by the firm.", "Practice Areas")
practice += '''
    <section class="section" aria-labelledby="areaListTitle">
      <div class="container">
        <div class="section-head">
          <div class="section-intro" data-reveal>
            <span class="eyebrow">Areas of Practice</span>
            <h2 id="areaListTitle" style="margin-top:1.2rem">Areas of legal work</h2>
            <p>Each card has its own detail page describing the work drawn from the professional profiles supplied by the firm.</p>
          </div>
        </div>
        <div class="grid grid--3" id="practiceGrid"></div>
      </div>
    </section>

'''
write("practice-areas.html", "Our Practice Areas", "Practice areas of Iustitia Law Chambers LLP, with individual detail pages for every area.", practice, ["practice-areas.js"])

# ---------------- Team ----------------
team = banner("Our Team", "Our Team",
              "Leadership, advocates and interns associated with Iustitia Law Chambers LLP. Profiles are sourced from documents supplied by the firm.", "Our Team")
team += '''
    <section class="section" aria-labelledby="leadershipTitle">
      <div class="container">
        <div class="section-head">
          <div class="section-intro" data-reveal>
            <span class="eyebrow">Leadership</span>
            <h2 id="leadershipTitle" style="margin-top:1.2rem">The chamber's leadership</h2>
            <p>Adv. I. M. Pathan, Adv. Roshani Shrinath Kharvar and Dharmesh Sangani lead the firm's legal and operational work.</p>
          </div>
        </div>
        <div class="grid grid--3" id="leadershipGrid"></div>
      </div>
    </section>

    <section class="section section--paper" aria-labelledby="associatesTitle">
      <div class="container">
        <div class="section-head">
          <div class="section-intro" data-reveal>
            <span class="eyebrow eyebrow--dark">Associates</span>
            <h2 id="associatesTitle" style="margin-top:1.2rem">Advocates working with the firm</h2>
            <p>Profiles below are reproduced from the information supplied by the firm. Qualifications, enrolment details and experience are shown only where they were provided.</p>
          </div>
        </div>
        <div class="grid grid--3" id="associatesGrid"></div>
      </div>
    </section>

    <section class="section section--subtle" aria-labelledby="internTitle">
      <div class="container">
        <div class="section-head">
          <div class="section-intro" data-reveal>
            <span class="eyebrow">Interns</span>
            <h2 id="internTitle" style="margin-top:1.2rem">Legal intern</h2>
            <p>Interns are listed separately from advocates. Personal contact details from source documents are not published.</p>
          </div>
        </div>
        <div class="grid grid--3" id="internGrid"></div>
      </div>
    </section>

'''
write("team.html", "Our Team", "Meet the leadership, advocates and legal intern associated with Iustitia Law Chambers LLP in Mumbai, Bengaluru and Delhi.", team, ["team.js"])

# ---------------- Publications ----------------
pubs = banner("Publications", "Publications",
              "Legal articles, updates, research notes and editorial contributions approved by the firm.", "Publications")
pubs += '''
    <section class="section" aria-labelledby="articleListTitle">
      <div class="container">
        <div class="section-head">
          <div class="section-intro" data-reveal>
            <span class="eyebrow">Articles &amp; Notes</span>
            <h2 id="articleListTitle" style="margin-top:1.2rem">Latest entries</h2>
            <p>General legal information and updates for public awareness. More entries will be added in future.</p>
          </div>
        </div>
        <div id="publicationsList"></div>
      </div>
    </section>

    <section class="section section--paper" aria-labelledby="policyTitle">
      <div class="container section-intro" data-reveal>
        <span class="eyebrow eyebrow--dark">Publication Policy</span>
        <h2 id="policyTitle" style="margin-top:1.2rem">Editorial standards</h2>
        <hr class="gold-rule" style="border-color:#b08d57">
        <p>Articles should be prepared or approved by the firm's legal professionals, include accurate publication dates and avoid client-confidential information. Nothing on this website should be treated as legal advice for a specific matter.</p>
      </div>
    </section>
'''
write("publications.html", "Publications", "Legal articles, research notes and editorial contributions for Iustitia Law Chambers LLP, with a clearly marked disclaimer.", pubs, ["publications.js"])

# ---------------- Contact ----------------
OFFICES = [
    ("Andheri Office", "7th Floor, Blue Wave Building, Off New Link Rd, Veera Desai Industrial Estate, Andheri West, Mumbai, Maharashtra 400053.", "Mumbai", "400053", "Maharashtra"),
    ("Malad Office", "Building A, Flat No. 4, Plot No. 371, S.V. Road, Malad West, Mumbai – 400064.", "Mumbai", "400064", "Maharashtra"),
    ("Malwani Office 1", "66/528A, MHB Colony, Gate No. 08, Gaikwad Nagar, Malad West, Mumbai – 400095.", "Mumbai", "400095", "Maharashtra"),
    ("Malwani Office 2", "84/669, MHB Colony, Gate No. 08, Gaikwad Nagar, Malad West, Mumbai – 400095.", "Mumbai", "400095", "Maharashtra"),
    ("Bangalore Office", "No. 26, 1st Floor, 5th Cross, Sampige Road, Malleshwaram, Bangalore-03.", "Bengaluru", "560003", "Karnataka"),
]

office_cards = ""
for name, address, city, pin, region in OFFICES:
    q = quote(address)
    is_placeholder = "to be added" in address.lower()
    office_cards += '''          <article class="office-card">
            <h3>''' + name + '''</h3>
            <address>''' + address + '''</address>'''
    if not is_placeholder:
        office_cards += '''
            <div class="map-frame">
              <iframe title="Map showing ''' + name + '''" src="https://www.google.com/maps?q=''' + q + '''&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
            </div>
            <p style="margin-top:1rem"><a class="text-link" href="https://www.google.com/maps/dir/?api=1&amp;destination=''' + q + '''" target="_blank" rel="noopener noreferrer">Get Directions <span class="arrow" aria-hidden="true">→</span></a></p>'''
    else:
        office_cards += '''
            <p style="margin-top:1rem" class="muted">Office details will be updated shortly.</p>'''
    office_cards += '''
          </article>\n'''

jsonld = '''  <script type="application/ld+json">
  {
    "@context": "https://schema.org",
    "@type": "LegalService",
    "name": "Iustitia Law Chambers LLP",
    "description": "Indian law chamber with offices in Mumbai, Bengaluru and Delhi.",
    "address": ['''
for name, address, city, pin, region in OFFICES:
    jsonld += '''
      {"@type": "PostalAddress", "name": "''' + name + '''", "streetAddress": "''' + address.replace('"', '\\"') + '''", "addressLocality": "''' + city + '''", "addressRegion": "''' + region + '''", "postalCode": "''' + pin + '''", "addressCountry": "IN"},'''
jsonld = jsonld.rstrip(",") + '''
    ]
  }
  </script>
'''

contact = banner("Contact Us", "Contact the Chamber",
                 "Offices across Mumbai, Bengaluru and Delhi. Reach the chamber by phone, WhatsApp or email.", "Contact Us")
contact += '''
    <section class="section" aria-labelledby="enquiryTitle">
      <div class="container contact-layout">
        <div data-reveal>
          <span class="eyebrow">Enquiry Form</span>
          <h2 id="enquiryTitle" style="margin-top:1.2rem">Send an enquiry</h2>
          <hr class="gold-rule">
          <form class="form-card" id="enquiryForm" novalidate>
            <div class="form-grid">
              <div class="field">
                <label for="fullName">Full Name <span class="req" aria-hidden="true">*</span></label>
                <input id="fullName" name="fullName" type="text" autocomplete="name" required aria-describedby="fullNameError">
                <span class="error" id="fullNameError" aria-live="polite"></span>
              </div>
              <div class="field">
                <label for="email">Email Address <span class="req" aria-hidden="true">*</span></label>
                <input id="email" name="email" type="email" autocomplete="email" required aria-describedby="emailError">
                <span class="error" id="emailError" aria-live="polite"></span>
              </div>
              <div class="field">
                <label for="phone">Contact Number <span class="req" aria-hidden="true">*</span></label>
                <input id="phone" name="phone" type="tel" autocomplete="tel" required aria-describedby="phoneError">
                <span class="error" id="phoneError" aria-live="polite"></span>
              </div>
              <div class="field">
                <label for="subject">Subject <span class="req" aria-hidden="true">*</span></label>
                <input id="subject" name="subject" type="text" required aria-describedby="subjectError">
                <span class="error" id="subjectError" aria-live="polite"></span>
              </div>
              <div class="field field--full">
                <label for="office">Office Preference <span class="req" aria-hidden="true">*</span></label>
                <select id="office" name="office" required aria-describedby="officeError">
                  <option value="">Select an office</option>
                  <option>Andheri Office, Mumbai</option>
                  <option>Malad Office, Mumbai</option>
                  <option>Malwani Office 1, Mumbai</option>
                  <option>Malwani Office 2, Mumbai</option>
                  <option>Bangalore Office, Bengaluru</option>
                  <option>No preference</option>
                </select>
                <span class="error" id="officeError" aria-live="polite"></span>
              </div>
              <div class="field field--full">
                <label for="message">Message <span class="req" aria-hidden="true">*</span></label>
                <textarea id="message" name="message" required aria-describedby="messageError"></textarea>
                <span class="error" id="messageError" aria-live="polite"></span>
              </div>
            </div>
            <p class="form-note">Fields marked * are required. Please do not send confidential or sensitive information through this form. Submission does not create an advocate-client relationship.</p>
            <button class="btn btn--gold" type="submit" style="margin-top:1.5rem"><span>Submit Enquiry</span></button>
            <div class="form-status" id="formStatus" role="status" hidden></div>
          </form>
          <p class="muted" style="margin-top:1.2rem;font-size:0.8rem"><strong>Implementation note:</strong> no form service is connected. Validation runs in the browser and a draft email is opened for the visitor to review and send. See <code>js/form.js</code> for the documented integration point.</p>
        </div>
        <aside class="contact-aside" data-reveal data-delay="100">
          <h2>Contact information</h2>
          <p>Contact details are held in <code>js/data.js</code> and should be verified once more before publication.</p>
          <div class="contact-detail"><span>Official contact number</span><p data-contact="phone">+91 7975336256</p></div>
          <div class="contact-detail"><span>Official WhatsApp number</span><p data-contact="whatsapp">+91 7975336256</p></div>
          <div class="contact-detail"><span>Official email address</span><p><a data-contact-href="email" href="mailto:iustitialawchambers@gmail.com"><span data-contact="email">iustitialawchambers@gmail.com</span></a></p></div>
          <p class="muted" style="margin-top:1.5rem;font-size:0.82rem">For general information only. Accessing this page or sending an enquiry does not create an advocate-client relationship.</p>
        </aside>
      </div>
    </section>

    <section class="section section--subtle" id="offices" aria-labelledby="officesTitle">
      <div class="container">
        <div class="section-head">
          <div class="section-intro" data-reveal>
            <span class="eyebrow">Our Offices</span>
            <h2 id="officesTitle" style="margin-top:1.2rem">Five locations</h2>
            <p>Each map uses the exact office address as a search query. No unverified map coordinates are hard-coded.</p>
          </div>
        </div>
        <div class="grid grid--2" data-reveal>
''' + office_cards + '''        </div>
      </div>
    </section>
'''
write("contact.html", "Contact Us", "Contact Iustitia Law Chambers LLP across offices in Mumbai, Bengaluru and Delhi, with an enquiry form and location maps.", contact, ["form.js"], extra=jsonld)

# ---------------- Disclaimer ----------------
disc = banner("Legal Notice", "Website Disclaimer",
              "Important information about the use of this website and the limits of its content.", "Disclaimer")
disc += '''
    <section class="section" aria-labelledby="generalTitle">
      <div class="container split">
        <div data-reveal>
          <span class="eyebrow">General Information</span>
          <h2 id="generalTitle" style="margin-top:1.2rem">Purpose of this website</h2>
          <hr class="gold-rule">
          <p>This website is intended for general informational purposes only. It provides information about Iustitia Law Chambers LLP, its team, offices and areas of work.</p>
          <p>The content is presented in summary form and may not reflect the law as applied to any particular set of facts.</p>
        </div>
        <div class="card" data-reveal data-delay="100">
          <h3>Visitor acknowledgement</h3>
          <p>By using this website, you acknowledge that the material provided here is general information, is not legal advice, and is subject to review and update. If you do not agree, please do not rely on the content.</p>
        </div>
      </div>
    </section>

    <section class="section section--paper" aria-labelledby="adviceTitle">
      <div class="container grid grid--2">
        <div class="card card--paper" data-reveal>
          <span class="eyebrow eyebrow--dark">No Legal Advice</span>
          <h3 id="adviceTitle" style="margin-top:1.2rem">Not legal advice</h3>
          <p>Nothing on this website constitutes legal advice. Reading an article, profile or practice-area page, or downloading information from the site, does not create an advocate-client relationship.</p>
        </div>
        <div class="card card--paper" data-reveal data-delay="90">
          <span class="eyebrow eyebrow--dark">Independent Advice</span>
          <h3 style="margin-top:1.2rem">Seek independent advice</h3>
          <p>You should seek independent legal advice from a qualified advocate about your specific matter. Do not act or refrain from acting solely on the basis of this website's content.</p>
        </div>
      </div>
    </section>

    <section class="section" aria-labelledby="relationshipTitle">
      <div class="container section-intro" data-reveal>
        <span class="eyebrow">Relationship &amp; Confidentiality</span>
        <h2 id="relationshipTitle" style="margin-top:1.2rem">No advocate-client relationship</h2>
        <p>Accessing this website, using the enquiry form or contacting the chamber does not by itself create an advocate-client relationship. Such a relationship arises only after the firm expressly agrees to act and the required professional formalities are completed.</p>
        <p>Please do not send confidential, privileged or sensitive information through the enquiry form or by email until an advocate-client relationship has been established.</p>
      </div>
    </section>

    <section class="section section--subtle" aria-labelledby="contentTitle">
      <div class="container split">
        <div data-reveal>
          <span class="eyebrow">Content Standards</span>
          <h2 id="contentTitle" style="margin-top:1.2rem">Accuracy and review</h2>
          <hr class="gold-rule">
          <p>Information on this website is drawn from material supplied to the firm. No claim is made regarding guaranteed outcomes, rankings, success rates or testimonials.</p>
          <p>All content should be reviewed and approved by the firm's legal professionals for compliance with applicable Bar Council of India rules and professional conduct requirements before publication.</p>
        </div>
        <div class="card" data-reveal data-delay="100">
          <h3>Website details</h3>
          <p>Contact number: <span data-contact="phone">+91 7975336256</span></p>
          <p>WhatsApp: <span data-contact="whatsapp">+91 7975336256</span></p>
          <p>Email: <a data-contact-href="email" href="mailto:iustitialawchambers@gmail.com"><span data-contact="email">iustitialawchambers@gmail.com</span></a></p>
        </div>
      </div>
    </section>
'''
write("disclaimer.html", "Website Disclaimer", "Disclaimer for Iustitia Law Chambers LLP: general information only, no legal advice, no advocate-client relationship and no confidential submissions.", disc)

print("Inner page build complete.")
