"""Builds bookley.ai: a free online library of public domain books (Brad, 2026-12-03).

Run `python3 tools/sites-gen/bookley.py`, then `python3 tools/research-gen/build.py bookley.ai`,
`python3 tools/careers-template/apply.py bookley.ai` (strips careers: Bookley is not hiring), push main.
The books live in R2 (atom-data, under bookley/) and are served by domain-sites/functions/bookley-api.js.
Only books that are public domain in the USA are copied or shown. Public domain (Unlicense)."""
import os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
_src = open(os.path.join(HERE, "newbrands.py")).read()
exec(_src[:_src.index("# ====================================================================== STOCKLEY")])

S = dict(domain="bookley.ai", name="Bookley",
    icon=icon("#2f4a2b", '<path d="M12 14c5-2 9-1 12 2v20c-3-3-7-4-12-2z" fill="#f3efe1"/><path d="M36 14c-5-2-9-1-12 2v20c3-3 7-4 12-2z" fill="#d9e8c9"/>'),
    c=colors("#3d6b35", "#f8f6ef", "#1b1d16", "#58594d", "#ebeedf", "#a9d49b", "#11130e", "#1b2117"),
    nav=[("/", "Library"), ("/about/", "About the books"), ("/how-to-read/", "How to read")],
    desc="Bookley is a free online library of public domain books. Read in your browser or download any book. No account, no ads, no tracking.",
    careers="")
s = Site(S, "bookley")

SHELF = [(1342, "Pride and Prejudice", "Jane Austen"), (84, "Frankenstein", "Mary Wollstonecraft Shelley"), (11, "Alice's Adventures in Wonderland", "Lewis Carroll"),
         (1661, "The Adventures of Sherlock Holmes", "Arthur Conan Doyle"), (2701, "Moby Dick", "Herman Melville"), (98, "A Tale of Two Cities", "Charles Dickens"),
         (345, "Dracula", "Bram Stoker"), (1260, "Jane Eyre", "Charlotte Brontë"), (174, "The Picture of Dorian Gray", "Oscar Wilde"),
         (2600, "War and Peace", "Leo Tolstoy"), (1400, "Great Expectations", "Charles Dickens"), (120, "Treasure Island", "Robert Louis Stevenson"),
         (1184, "The Count of Monte Cristo", "Alexandre Dumas"), (76, "Adventures of Huckleberry Finn", "Mark Twain"), (2554, "Crime and Punishment", "Fyodor Dostoyevsky"),
         (35, "The Time Machine", "H. G. Wells"), (205, "Walden", "Henry David Thoreau"), (1232, "The Prince", "Niccolò Machiavelli"),
         (16328, "Beowulf", ""), (1080, "A Modest Proposal", "Jonathan Swift"), (64317, "The Great Gatsby", "F. Scott Fitzgerald"),
         (4300, "Ulysses", "James Joyce"), (2814, "Dubliners", "James Joyce"), (5200, "Metamorphosis", "Franz Kafka")]

LIB_CSS = """<style>
.lib-search{display:flex;gap:10px;flex-wrap:wrap;margin:6px 0 10px;max-width:720px}.lib-search input{flex:1 1 280px;font:inherit;font-size:18px;padding:14px 20px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--fg)}
.lib-search button{font:inherit;font-weight:700;border:0;border-radius:999px;padding:14px 26px;background:var(--a);color:var(--aT);cursor:pointer}
.books{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:14px;margin:14px 0 0}
.bk{display:flex;flex-direction:column;gap:6px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;text-decoration:none;color:inherit;min-height:150px}
.bk:hover{border-color:var(--a)}.bk .cv{height:6px;border-radius:999px;background:var(--a);opacity:.7}.bk b{font-size:17px;line-height:1.3}.bk span{color:var(--mut);font-size:14px}
.stat{color:var(--mut);font-size:15px;margin:0}
#rd-bar{position:sticky;top:0;z-index:5;display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:var(--bg);padding:10px 0;border-bottom:1px solid var(--line)}
#rd-bar button,#rd-bar a{font:inherit;font-size:15px;font-weight:700;border:1.5px solid var(--line);background:var(--card);color:var(--fg);border-radius:999px;padding:8px 16px;cursor:pointer;text-decoration:none}
#rd-bar button:disabled{opacity:.4;cursor:default}#rd-pos{color:var(--mut);font-size:14px;margin-left:auto}
#rd-frame{width:100%;min-height:80vh;border:0;border-radius:18px;background:var(--card);margin-top:12px}
</style>"""

LIB_JS = r"""(() => {
  const $ = (s) => document.querySelector(s);
  const esc = (t) => String(t || '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const card = (b) => `<a class="bk" href="/book/?id=${b.id}"><span class="cv"></span><b>${esc(b.title)}</b><span>${esc(b.author)}</span></a>`;
  fetch('/api/stats').then((r) => r.json()).then((s) => {
    const el = $('#lib-stat'); if (!el || !s.books) return;
    el.textContent = `${s.books.toLocaleString()} books in the catalog. ${s.copied.toLocaleString()} copied into our library so far, and more every minute.`;
  }).catch(() => {});
  const f = $('#lib-form');
  if (f) f.addEventListener('submit', async (e) => {
    e.preventDefault();
    const q = $('#lib-q').value.trim(); if (!q) return;
    const out = $('#lib-results'); out.innerHTML = '<p class="stat">Searching...</p>';
    history.replaceState(null, '', '/?q=' + encodeURIComponent(q));
    try {
      const r = await fetch('/api/search?q=' + encodeURIComponent(q)).then((r) => r.json());
      out.innerHTML = r.results && r.results.length ? `<p class="stat">${r.results.length} books found</p><div class="books">${r.results.map(card).join('')}</div>` : '<p class="stat">No books found. Try fewer words.</p>';
    } catch (err) { out.innerHTML = '<p class="stat">Search is not ready yet. Please try again soon.</p>'; }
  });
  const q0 = new URLSearchParams(location.search).get('q');
  if (q0 && f) { $('#lib-q').value = q0; f.requestSubmit(); }
  const bk = $('#book');
  if (bk) {
    const id = (new URLSearchParams(location.search).get('id') || '').replace(/\D/g, '');
    fetch('/api/book/' + id).then((r) => r.ok ? r.json() : Promise.reject()).then((b) => {
      document.title = b.title + ' | Bookley';
      bk.innerHTML = `<span class="eyebrow">${esc(b.subject || 'Book')}</span><h1 class="sm">${esc(b.title)}</h1><p class="lede">${esc(b.author || 'Unknown author')}</p>
        <div class="btns"><a class="btn" href="/read/?id=${b.id}">Read it now</a><a class="btn ghost" href="/api/book/${b.id}.epub?download">Download the book file</a></div>
        <p class="stat" style="margin-top:18px">Public domain in the USA. Free to read, copy and share.</p>`;
    }).catch(() => { bk.innerHTML = '<h1 class="sm">Book not found</h1><p class="lede"><a href="/">Back to the library</a></p>'; });
  }
})();"""


def pgx(title, desc, body, path, js=None):
    out = s.pg(title, desc, body, path).replace("</head>", LIB_CSS + "</head>", 1)
    if js:
        out = out.replace("</body>", f'<script src="/{js}" defer></script></body>', 1)
    return out


def Wx(path, title, desc, body, js="library.js"):
    dest = os.path.join(s.out, "index.html") if path == "/" else os.path.join(s.out, path.strip("/"), "index.html")
    write(dest, pgx(title, desc, body, path, js))


def build():
    shutil.rmtree(s.out, ignore_errors=True)
    shelf = "".join(f'<a class="bk" href="/book/?id={i}"><span class="cv"></span><b>{esc(t)}</b><span>{esc(a)}</span></a>' for i, t, a in SHELF)
    home = f"""<section class="hero" style="grid-template-columns:1fr;padding-bottom:28px"><div><div class="visitor-welcome" data-visitor-odometer data-visitor-site="bookley"></div>
<span class="eyebrow">A free library for everyone</span><h1>Every free book, in one library.</h1>
<p class="lede">Bookley is a free online library of public domain books. Read any book in your browser or download it. No account, no ads, no tracking.</p>
<form id="lib-form" class="lib-search" role="search"><input id="lib-q" type="search" placeholder="Search by title, author or subject" aria-label="Search books"><button type="submit">Search</button></form>
<p id="lib-stat" class="stat"></p><div id="lib-results"></div></div></section>
<section class="sec"><h2>Start here</h2><p class="sub">Books people have loved for generations, free forever.</p><div class="books">{shelf}</div></section>
<section class="sec"><h2>How Bookley works</h2>
{cards([("Only free books", "Every book here is public domain in the USA: its copyright has ended, so it belongs to everyone."),
        ("Read anywhere", "Our reader works in any modern browser, on a phone or a computer. Your place is saved on your device."),
        ("Keep a copy", "Download any book as a standard e-book file and read it with any e-book reader."),
        ("Growing every minute", "We are copying every public domain e-book we can find into our own library, a few each minute.")])}</section>"""
    Wx("/", "Bookley | A free library of public domain books", S["desc"], home)

    Wx("/book/", "Book | Bookley", "A book in the Bookley library.", '<section class="hero" style="grid-template-columns:1fr"><div id="book" class="prose"><p class="stat">Loading...</p></div></section>')

    reader = """<section style="padding:18px 0 40px"><h1 id="rd-title" class="sm" style="font-size:clamp(26px,4vw,40px)">Reading</h1><p id="rd-msg" class="stat"></p>
<div id="rd-bar" hidden><button id="rd-prev">Back</button><button id="rd-next">Next</button><button id="rd-smaller" aria-label="Smaller text">A-</button><button id="rd-bigger" aria-label="Bigger text">A+</button><button id="rd-theme">Light or dark</button><a id="rd-dl" href="#">Download</a><span id="rd-pos"></span></div>
<iframe id="rd-frame" title="Book text" sandbox="allow-same-origin"></iframe></section>"""
    Wx("/read/", "Reading | Bookley", "Read a public domain book in your browser.", reader, js="read/reader.js")
    shutil.copy(os.path.join(HERE, "bookley_reader.js"), os.path.join(s.out, "read", "reader.js"))

    about = hero("About the books", "What's in the library", "Bookley holds only books that belong to everyone.")
    about += sec("pd", "Public domain", "Public domain only",
                 "<p>A book enters the public domain when its copyright ends. In the USA that covers, for example, books published before 1930, and many older works from around the world. "
                 "Before we copy a book, we check its rights line. If a book isn't public domain in the USA, we don't copy it and we don't show it.</p>"
                 "<p>If you live outside the USA, copyright rules where you live may differ, so check before you download.</p>")
    about += sec("where", "Where they come from", "Where the books come from",
                 "<p>For decades, volunteers have typed, scanned and checked public domain books and published them as free e-books. We copy those free e-books into our own library, "
                 "keep every file in our own storage, and check back every week for new ones.</p>")
    about += sec("grow", "Growing", "Growing every minute",
                 "<p>Our library copies a few books every minute, all day, until it holds every public domain e-book in the catalog. If you open a book we haven't copied yet, we copy it right then.</p>")
    Wx("/about/", "About the books | Bookley", "Bookley holds only books that are public domain in the USA. Here is how we check and where the books come from.", about)

    how = hero("How to read", "How to read", "Three ways to read a Bookley book.")
    how += sec("browser", "In your browser", "In your browser", ul(["Open any book and choose Read it now.", "Use Back and Next to move through the book, or the arrow keys on a keyboard.", "Make the text bigger or smaller, and switch between light and dark.", "We remember your place on your own device."]))
    how += sec("ereader", "On an e-book reader", "On an e-book reader", "<p>Choose Download the book file. You get a standard e-book file that works with nearly every e-book reader and reading app.</p>")
    how += sec("share", "Share it", "Share it", "<p>Public domain books are free to copy and share. Send a friend the link, or the file itself.</p>")
    Wx("/how-to-read/", "How to read | Bookley", "Read Bookley books in your browser, on an e-book reader, or share them.", how)

    priv = hero("Privacy", "Privacy", "Bookley has no accounts, no ads and no tracking cookies.") + """<section class="priv"><div class="prose">
<h2>What you read</h2><p>We don't keep a list of what you search for or read. Your place in a book is saved only in your own browser.</p>
<h2>Visitor count</h2><p>The home page shows a simple visitor count. It stores a running total and a number in your own browser, nothing about who you are.</p>
<h2>Sign-in</h2><p>Bookley needs no sign-in. Any sign-in we add will use BioLock only: your fingerprint or face, with no passwords.</p>
<h2>Hosting</h2><p>This site and every book file are stored and served by Cloudflare, which processes standard request data to deliver and protect it.</p></div></section>"""
    Wx("/privacy/", "Privacy | Bookley", "How Bookley handles privacy: no accounts, no reading history kept.", priv, js=None)
    nf = hero("Not found", "This page doesn't exist", 'Try the <a href="/">library</a>.')
    write(os.path.join(s.out, "404.html"), pgx("Not found | Bookley", "Page not found.", nf, "/404"))
    write(os.path.join(s.out, "library.js"), LIB_JS)
    write(os.path.join(s.out, "robots.txt"), "User-agent: *\nAllow: /\n")
    os.makedirs(os.path.join(s.out, "assets"), exist_ok=True)
    for f in ("visitor-odometer.v1.css", "visitor-odometer.v1.js"):
        shutil.copy(os.path.join(ROOT, "..", "tools", "visitor-welcome", f), os.path.join(s.out, "assets", f))
    print("bookley.ai built")


if __name__ == "__main__":
    build()
