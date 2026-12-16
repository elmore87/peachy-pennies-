#!/usr/bin/env python3
"""Builds the Peachy Pennies web pages into ./website (static HTML for GitHub Pages).

Edit the text below, then run: python3 website-build.py (from this folder)
"""
from pathlib import Path

OUT = Path(__file__).parent
CONTACT = "support@elmore87.co.uk"   # the address shown on every page
UPDATED = "16 December 2026"
APP_STORE_URL = ""                    # fill in once the app is live

NAV = [("Peachy Pennies", "/peachypennies/"), ("Support", "/peachypennies/support/"), ("Privacy", "/peachypennies/privacy/")]


def page(path, title, description, body, current):
    nav = "\n".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == current else ""}>{label}</a>'
        for label, href in NAV[1:]
    )
    html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" type="image/png" href="/favicon.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="site">
  <div class="wrap">
    <a class="brand" href="/peachypennies/"><img src="/assets/app-icon.png" alt="">Peachy Pennies</a>
    <nav aria-label="Main">
{nav}
    </nav>
  </div>
</header>
<main class="wrap">
{body}
</main>
<footer class="site">
  <div class="wrap">
    <div class="links">
      <a href="/peachypennies/">Peachy Pennies</a>
      <a href="/peachypennies/support/">Support</a>
      <a href="/peachypennies/privacy/">Privacy policy</a>
      <a href="mailto:{CONTACT}">{CONTACT}</a>
    </div>
    Peachy Pennies is a habit tracker. It doesn't move, hold or connect to real money.
  </div>
</footer>
</body>
</html>
"""
    # Root-relative links become page-relative, so the site works both at
    # elmore87.github.io/peachy-pennies-/ and at the root of a custom domain.
    prefix = "../" * path.count("/") or "./"
    html = html.replace('href="/', f'href="{prefix}').replace('src="/', f'src="{prefix}')
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(html)


store_button = (
    f'<a class="button" href="{APP_STORE_URL}">Download on the App Store</a>' if APP_STORE_URL
    else '<span class="button">Coming soon to the App Store</span>'
)

# ---------------------------------------------------------------- home
page("peachypennies/index.html", "Peachy Pennies: reward good habits, tap by tap",
     "Peachy Pennies turns good habits into a pot you can watch grow, on your own or with your partner.",
     f"""
<section class="hero">
  <img src="/assets/app-icon.png" alt="The Peachy Pennies app icon: a smiling peach with a coin">
  <h1>Reward good habits, tap by tap</h1>
  <p class="lede">Every gym session, packed lunch or skipped takeaway adds to your pot. Watch it grow week by week, on your own or with your partner.</p>
  <div class="buttons">
    {store_button}
    <a class="button secondary" href="/peachypennies/support/">Get help</a>
  </div>
</section>

<h2>How it works</h2>
<p>Pick the things you want to do more of and give each one a value. Tap it whenever you do it, and the amount goes into your pot. Peachy Pennies is a tracker: there's no bank account to link, and no real money moves.</p>

<ul class="features">
  <li><strong>One tap to log</strong>, with undo if you tap by mistake.</li>
  <li><strong>A calendar and reports</strong> for every week, month and year.</li>
  <li><strong>Widgets, Control Center and Siri</strong>, plus an Apple Watch app.</li>
  <li><strong>Share one pot with your partner</strong> through iCloud.</li>
  <li><strong>Export and import</strong> your entries as a spreadsheet.</li>
  <li><strong>Private by design:</strong> no accounts, no ads and no tracking.</li>
</ul>
""", "/peachypennies/")

# ---------------------------------------------------------------- privacy
page("peachypennies/privacy/index.html", "Privacy policy: Peachy Pennies",
     "Peachy Pennies doesn't collect any data. This page explains what the app stores and where.",
     f"""
<h1>Privacy policy</h1>
<p class="updated">Last updated {UPDATED}</p>

<div class="card summary">
  <p><strong>The short version:</strong> Peachy Pennies doesn't collect any data about you. There are no accounts, no ads, no analytics and no tracking, and the app contains no third-party code. Everything you enter stays on your devices and, if you turn it on, in your own iCloud account. We can't see any of it.</p>
</div>

<p>This policy covers the Peachy Pennies app for iPhone, iPad and Apple Watch, and its widgets. "We" means the developer of Peachy Pennies.</p>

<h2>What the app stores</h2>
<p>To work, the app keeps the following on your device:</p>
<ul>
  <li>the activities you set up (their names, symbols, colours and values);</li>
  <li>the entries you log (the activity, amount, date and time, time zone, and any note you add);</li>
  <li>your settings, such as currency, the start of your week, appearance and notifications.</li>
</ul>
<p>This information is shared between the app, its widgets and the Apple Watch app on your own devices. None of it is sent to us.</p>

<h2>iCloud sync (optional)</h2>
<p>If you turn on iCloud sync, your activities and entries are stored in your private iCloud database using Apple's CloudKit, so they stay up to date on your devices. This data belongs to your Apple Account. We have no access to it. Apple handles it under <a href="https://www.apple.com/legal/privacy/">Apple's privacy policy</a>.</p>
<p>To make sync quick, iCloud may send your devices silent notifications when your data changes. These come from Apple and contain no personal information.</p>

<h2>Sharing a pot with your partner (optional)</h2>
<p>If you share your pot, the people you invite can see and add to its activities and entries through iCloud. Sharing uses Apple's iCloud sharing, and you choose who to invite. The owner can stop sharing, and anyone invited can leave, at any time from <span class="path">Settings › Partner and iCloud › Manage sharing</span>.</p>

<h2>Face ID, Touch ID and passcode lock</h2>
<p>If you turn on the lock, iOS checks your face, fingerprint or passcode. The app only learns whether the check passed. It never sees or stores biometric data.</p>

<h2>Notifications</h2>
<p>Weekly and monthly summaries are created and scheduled on your device. If you share your pot and turn on notifications for when your partner logs, iCloud tells your device about their new entry and the notification is put together on your device. Nothing about your notifications is sent to us.</p>

<h2>Siri, Shortcuts and widgets</h2>
<p>Siri, Shortcuts, Control Center and widgets read your activities and pot from the app on your device so they can show and log them. Apple's handling of Siri requests is covered by Apple's privacy policy.</p>

<h2>Exporting and importing</h2>
<p>You can export your entries as a CSV file. The file goes wherever you choose to save or share it. When you import a CSV file, it's read on your device.</p>

<h2>Keeping and deleting your data</h2>
<p>Your data is kept until you delete it. You can:</p>
<ul>
  <li>undo or delete single entries in the app;</li>
  <li>remove every entry with <span class="path">Settings › Your data › Start a new pot</span>;</li>
  <li>delete the app, which removes the data on that device;</li>
  <li>delete the app's iCloud data from your device's iCloud storage settings.</li>
</ul>

<h2>Children</h2>
<p>Peachy Pennies doesn't collect personal information from anyone, including children.</p>

<h2>Your rights</h2>
<p>Under UK and EU data protection law you can ask what personal data we hold about you. We don't hold any, because the app sends us nothing. If you have a question, please get in touch.</p>

<h2>Changes to this policy</h2>
<p>If the app changes in a way that affects your privacy, we'll update this page and the date at the top.</p>

<h2>Contact</h2>
<p>Email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
""", "/peachypennies/privacy/")

# ---------------------------------------------------------------- support
faq = [
    ("Does Peachy Pennies use real money?",
     "<p>No. Peachy Pennies is a tracker. It doesn't move, hold or connect to real money, and there's no bank account to link. Your pot is a running tally of what you've decided to set aside yourself.</p>"),
    ("I tapped an activity by mistake. How do I undo it?",
     "<p>Tap <strong>Undo</strong> on the message that appears after you log, or swipe the entry left in Recent on the Pot tab. You can also tap any entry to edit it, or delete it from History.</p>"),
    ("How do I add a note or log something I did earlier?",
     "<p>Touch and hold an activity on the Pot tab, then choose to add a note or log it at an earlier time. To log on another day, open History and pick the day.</p>"),
    ("How do I share my pot with my partner?",
     '<p>Go to <span class="path">Settings › Partner and iCloud</span> and invite them. You each need your own Apple Account with iCloud turned on, and your partner needs Peachy Pennies installed.</p>'),
    ("My partner's entries, or my other devices, aren't updating.",
     '<p>Check that every device is online and signed in to iCloud, then open the app on each one. If entries still don\'t appear after a few minutes, go to <span class="path">Settings › Partner and iCloud › Troubleshooting</span> and choose <strong>Repair iCloud sync</strong>.</p>'),
    ("How do I back up or move my entries?",
     '<p>With iCloud sync on, your pot is kept in your iCloud account. You can also export everything from <span class="path">Settings › Your data › Export entries (CSV)</span> and bring it back with <strong>Import entries (CSV)</strong>.</p>'),
    ("How do I start again with an empty pot?",
     '<p>Go to <span class="path">Settings › Your data › Start a new pot</span>. It removes every entry but keeps your activities and settings. It offers to export your entries first. If your pot is shared, the entries are removed for your partner too.</p>'),
    ("How do I change the currency or the day my week starts?",
     '<p>Go to <span class="path">Settings › Money and weeks</span>.</p>'),
    ("How do I lock the app?",
     '<p>Go to <span class="path">Settings › Privacy</span> and turn on the Face ID, Touch ID or passcode lock. You can choose how soon it locks after you leave the app.</p>'),
    ("How do I add the widgets or use my Apple Watch?",
     "<p>Touch and hold your Home Screen or Lock Screen, tap <strong>Edit</strong>, then <strong>Add Widget</strong>, and choose Peachy Pennies. On Apple Watch, install Peachy Pennies from the App Store on your watch, then log from the app or a complication.</p>"),
]
faq_html = "\n".join(f"<details>\n  <summary>{q}</summary>\n  {a}\n</details>" for q, a in faq)

page("peachypennies/support/index.html", "Support: Peachy Pennies",
     "Help with Peachy Pennies: common questions and how to get in touch.",
     f"""
<h1>Help and support</h1>
<p class="lede">Answers to common questions, and how to reach us.</p>

<div class="card summary">
  <p><strong>Need a hand?</strong> Email <a href="mailto:{CONTACT}?subject=Peachy%20Pennies">{CONTACT}</a>. Please include your iPhone model and iOS version, and the app version from <span class="path">Settings › About</span>. We usually reply within a couple of working days.</p>
</div>

<h2>Common questions</h2>
{faq_html}

<h2>Privacy</h2>
<p>Peachy Pennies doesn't collect any data. Read the <a href="/peachypennies/privacy/">privacy policy</a>.</p>
""", "/peachypennies/support/")

# ---------------------------------------------------------------- root and 404
(OUT / "index.html").write_text("""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta http-equiv="refresh" content="0; url=peachypennies/">
<link rel="canonical" href="peachypennies/">
<title>Peachy Pennies</title>
</head>
<body><p><a href="peachypennies/">Peachy Pennies</a></p></body>
</html>
""")

print("Built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*.html")))
