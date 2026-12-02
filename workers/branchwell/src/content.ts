// The public pages: home, how to pull, how to contribute, how votes work, for apps, research, careers, privacy.
import { esc } from './html';
import { CHECKS_TEXT } from './checks';

export const DIAGRAM = `<div class="diagram"><svg viewBox="0 0 520 330" role="img" aria-labelledby="dg-t dg-d" xmlns="http://www.w3.org/2000/svg">
<title id="dg-t">How a branch grows on Branchwell</title><desc id="dg-d">Commits land on the main branch right away. Each one shows as new. Three votes up keep it for good. Three votes down take it back out. A side branch follows the same rule.</desc>
<style>.ln{stroke:currentColor;stroke-width:5;fill:none;stroke-linecap:round;opacity:.55}.t{font:600 14px system-ui,sans-serif;fill:currentColor}.s{font:13px system-ui,sans-serif;fill:currentColor;opacity:.75}</style>
<path class="ln" d="M40 70H480"/><path class="ln" d="M160 70c30 0 40 90 90 90h160"/>
<circle cx="70" cy="70" r="15" fill="#1f6b43"/><circle cx="160" cy="70" r="15" fill="#1f6b43"/><circle cx="300" cy="70" r="15" fill="#f2b84b"/>
<circle cx="400" cy="70" r="15" fill="none" stroke="#c4532d" stroke-width="4" stroke-dasharray="5 4"/><path d="M392 62l16 16M408 62l-16 16" stroke="#c4532d" stroke-width="4" stroke-linecap="round"/>
<circle cx="300" cy="160" r="15" fill="#f2b84b"/><circle cx="400" cy="160" r="15" fill="#f2b84b"/>
<text class="t" x="40" y="35">main</text><text class="t" x="250" y="200">your-idea</text>
<text class="s" x="40" y="112">3 up</text><text class="s" x="276" y="112">new</text><text class="s" x="366" y="112">3 down</text>
<g transform="translate(40 240)"><rect width="440" height="64" rx="18" fill="currentColor" opacity=".07"/>
<circle cx="30" cy="32" r="10" fill="#1f6b43"/><text class="s" x="48" y="37">kept for good</text>
<circle cx="170" cy="32" r="10" fill="#f2b84b"/><text class="s" x="188" y="37">new</text>
<circle cx="270" cy="32" r="10" fill="none" stroke="#c4532d" stroke-width="3" stroke-dasharray="4 3"/><text class="s" x="288" y="37">taken back out</text></g>
</svg></div>`;

export function home(stats: { repos: number; companies: number }) {
  return `<section class="hero"><div>
<div class="counter" data-visitor-odometer data-visitor-site="branchwell"></div>
<span class="eyebrow">Open Git hosting</span><h1>Every branch grows in the open.</h1>
<p class="lede">Branchwell hosts Git repositories that anyone can pull. Anyone signed in can push straight to a branch. There are no pull requests and no reviews. People vote on each commit instead.</p>
<div class="btns"><a class="btn" href="/research">Get the research</a><a class="btn ghost" href="/how-to-contribute">How to contribute</a></div>
</div>${DIAGRAM}</section>
<section class="sec"><h2>How it works</h2><p class="sub">Four steps, and nothing waits on a reviewer.</p>
<ol class="steps">
<li><b>Pull</b><span>Clone any repository with plain Git. No account needed.</span></li>
<li><b>Push</b><span>Sign in with BioLock, make a push key, and push straight to a branch.</span></li>
<li><b>Checks</b><span>Every push is checked first: no secrets, no huge files, valid data. If it passes, it lands.</span></li>
<li><b>Vote</b><span>Each new commit is open to votes. 3 up keeps it for good. 3 down takes it back out.</span></li>
</ol></section>
<section class="sec grid2"><div><h2>Every company, in the open</h2>
<p class="sub">${stats.companies ? stats.companies + ' companies' : 'Each company'} ha${stats.companies === 1 ? 's' : 've'} an account here, with projects inside. Every one starts with its research: the full plan, and every public source summarized in plain words with a link to the original. It is all public domain. Pull it, read it, add to it.</p>
<div class="copy"><code id="clone-research">git clone https://branchwell.ai/sunlaid/research.git</code><button class="btn sm" type="button" data-copy="clone-research">Copy</button></div>
<p><a href="/companies">See every company</a> · <a href="/research">All the research</a></p></div>
<div class="cards"><div class="card"><h3>No pull requests</h3><p>Your commit goes in as soon as it passes the checks. The people who use a branch decide what stays.</p></div>
<div class="card"><h3>BioLock only</h3><p>Sign in with the fingerprint or face reader on your own device. No passwords to steal or forget, and no codes to scan.</p></div>
<div class="card"><h3>History stays honest</h3><p>Nothing is rewritten. A voted-down commit is taken back out with a new commit anyone can see.</p></div></div></section>
<section class="sec"><div class="band"><div><h2>New features, voted in</h2><p>Apps built on our platform mark every new feature with a small New badge and thumbs up and down. 3 thumbs up and the feature stays for good. 3 thumbs down and it goes away.</p></div>
<div><a class="btn" href="/features">Add it to an app</a></div></div></section>
<section class="sec" id="branch"><h2>Open your own branch</h2><p class="sub">Anyone can open a branch here without asking, under any name they like. Our code, designs and research are public domain and free to use.</p>
<div class="btns"><a class="btn ghost" href="/branchwell/source">See our source</a><a class="btn ghost" href="/repos">All projects (${stats.repos})</a></div></section>`;
}

export const howToPull = `<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">How to pull</span><h1 class="sm">Get any repository in one line</h1>
<p class="lede">Every repository on Branchwell is public. You don't need an account to read or pull.</p>
<h2>1. Get Git</h2>
<p>Mac: open Terminal and type <code>git --version</code>. If it isn't there, your Mac offers to install it. Windows: install Git from <a href="https://git-scm.com/downloads" rel="noopener">git-scm.com</a>. Linux: use your package manager, for example <code>sudo apt install git</code>.</p>
<h2>2. Clone</h2>
<pre><code>git clone https://branchwell.ai/sunlaid/research.git
cd research</code></pre>
<p>Every project lives inside its owner, so the address is <code>branchwell.ai/owner/project.git</code>. Swap in any one you like. You'll find them all on the <a href="/companies">companies page</a> and the <a href="/repos">projects page</a>.</p>
<h2>3. Stay up to date</h2>
<pre><code>git pull</code></pre>
<p>Run it any time to get the newest commits, including any that votes have taken back out.</p>
<h2>Want just one branch?</h2>
<pre><code>git clone --branch your-idea --single-branch https://branchwell.ai/sunlaid/research.git</code></pre>
<h2>No Git?</h2>
<p>You can read every file right on the site. Open a repository, click through its folders, and use <b>Raw</b> on any file to download it.</p>
<p class="btns"><a class="btn" href="/how-to-contribute">Next: how to contribute</a></p>
</div></section>`;

export const howToContribute = `<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">How to contribute</span><h1 class="sm">Push straight to a branch</h1>
<p class="lede">No pull requests and no waiting for a reviewer. If your commit passes the checks, it lands right away. Then people vote on it.</p>
<h2>1. Sign in with BioLock</h2>
<p>Go to <a href="/signin">Sign in</a>, pick a name, and lock it with the fingerprint or face reader on your device. There is no password and no email. To add another device later, make a one-time link on your account page.</p>
<h2>2. Make a push key</h2>
<p>On <a href="/account">your account page</a>, make a push key for each computer. Git can't use BioLock, so this key is how Git proves the push is yours. We show it once. You can remove it any time.</p>
<h2>3. Let Git remember it</h2>
<pre><code># Mac
git config --global credential.helper osxkeychain
# Windows (Git for Windows)
git config --global credential.helper manager
# Linux
git config --global credential.helper store</code></pre>
<p>The first time you push, Git asks for a username and password. Type your Branchwell name and paste the push key as the password.</p>
<h2>4. Edit, commit, push</h2>
<pre><code>git clone https://branchwell.ai/stridewell/research.git
cd research
# edit a file, for example README.md
git add -A
git commit -m "Add a study on socket fit"
git push</code></pre>
<p>Git prints a link to the commits page, where people can vote on your work.</p>
<h2>Try something bigger on your own branch</h2>
<pre><code>git switch -c your-idea
git push -u origin your-idea</code></pre>
<p>Anyone can open a branch, under any name. Branches follow the same voting rule as commits.</p>
<h2>Start a new project</h2>
<p>Make one on the <a href="/new">new project page</a>, under your own name or a company you belong to. Or just push to a new name and it is made for you:</p>
<pre><code>git remote add origin https://branchwell.ai/your-name/my-project.git
git push -u origin main</code></pre>
<h2>What every push is checked for</h2>
<ul>${CHECKS_TEXT.map((t) => `<li>${esc(t)}</li>`).join('')}</ul>
<p>If a check fails, Git shows you why and nothing changes. Fix it and push again.</p>
<h2>Good research contributions</h2>
<ul><li>A real, public link anyone can open: a study, an official page, a dataset.</li><li>A short summary in your own words. No copied paragraphs.</li><li>No prices, no ads and no private personal details.</li></ul>
<p class="btns"><a class="btn" href="/rules">How votes work</a></p>
</div></section>`;

export const rules = `<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">How votes work</span><h1 class="sm">The whole system fits on one page</h1>
<p class="lede">There are no pull requests and no reviews. Anyone signed in can push commits straight to a branch. People vote on commits and branches. That's it.</p>
<h2>Commits</h2>
<ul><li>A commit lands as soon as it passes the checks. It shows as <span class="tag new">new</span>.</li>
<li><b>3 votes down</b> and it is taken back out of the branch, automatically. We add a new commit that restores the files it changed, so history stays honest. It shows as <span class="tag removed">removed</span>.</li>
<li><b>3 votes up</b> and it stays for good. It shows as <span class="tag kept">kept</span> and can't be voted out later.</li>
<li>Everything else stays in the branch.</li></ul>
<p>If a later commit already changed the same file again, the removal leaves that newer work alone and says so in the removal commit.</p>
<h2>Branches</h2>
<ul><li>Anyone can open a branch, under any name, without asking.</li>
<li><b>3 votes down</b> on a branch removes the whole branch. That name can't be pushed again, so pick a new one.</li>
<li><b>3 votes up</b> keeps the branch for good.</li>
<li>Each repository's main branch always stays. Its commits are still voted on one by one.</li></ul>
<h2>Fair votes</h2>
<ul><li>One vote per account on each commit or branch. You can change or take back your vote until it is decided.</li>
<li>New accounts can vote 24 hours after they're made.</li>
<li>You can vote your own work down, but not up. Others decide what stays.</li>
<li>Each network can make up to 3 new accounts a day.</li>
<li>Votes are public: each commit page lists who voted which way.</li></ul>
<h2>Checks come first</h2>
<ul>${CHECKS_TEXT.map((t) => `<li>${esc(t)}</li>`).join('')}</ul>
</div></section>`;

export const features = `<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">For apps</span><h1 class="sm">Let people vote on new features</h1>
<p class="lede">A new feature merges automatically once its checks pass. Then it shows a small <b>New</b> badge with thumbs up and thumbs down until people decide.</p>
<ul><li><b>3 thumbs up:</b> the feature stays for good and the badge goes away.</li>
<li><b>3 thumbs down:</b> the feature is switched off for everyone.</li>
<li>Until then it stays in the app, marked as new.</li></ul>
<h2>Add it to any app or site</h2>
<p>1. Load the widget once on every page. Pick a short id for your app.</p>
<pre><code>&lt;script src="https://branchwell.ai/widget/features.v1.js" data-app="yourapp" defer&gt;&lt;/script&gt;</code></pre>
<p>2. Mark each new feature with its own id. The badge appears next to it.</p>
<pre><code>&lt;button data-bw-feature="dark-mode"&gt;Dark mode&lt;/button&gt;
&lt;section data-bw-feature="weekly-summary"&gt;
  &lt;h2 data-bw-badge&gt;Weekly summary&lt;/h2&gt;  &lt;!-- optional: where the badge goes --&gt;
  ...
&lt;/section&gt;</code></pre>
<p>That's all. The first time the widget sees an id, the feature starts as new. When people vote it down, the widget hides that element. When they vote it up, the badge stops showing.</p>
<h2>Voting</h2>
<p>Tapping a thumb opens a small Branchwell window where people sign in with BioLock and vote. One vote per person per feature. The same fair-vote rules apply as for commits.</p>
<h2>Reading the results yourself</h2>
<pre><code>GET https://branchwell.ai/api/features?app=yourapp</code></pre>
<p>It returns each feature's status (<code>new</code>, <code>kept</code> or <code>removed</code>) and its votes. Native apps can call it at launch and switch features on or off the same way.</p>
</div></section>`;

export function research() {
  const S: [string, string, string, string, string][] = [
    ['Git HTTP transfer protocols', 'Git project documentation', '', 'https://git-scm.com/docs/http-protocol', 'How Git talks to a server over plain HTTPS: the "smart" protocol Branchwell speaks for clone, pull and push.'],
    ['Git on the Server: Smart HTTP', 'Pro Git, by Scott Chacon and Ben Straub', '2014', 'https://git-scm.com/book/en/v2/Git-on-the-Server-Smart-HTTP', 'Why one HTTPS address can serve anonymous reads and signed-in writes at the same time.'],
    ['Git pack format', 'Git project documentation', '', 'https://git-scm.com/docs/gitformat-pack', 'The file format Git uses to send many objects at once, with deltas. Branchwell reads and writes it directly.'],
    ['Web Authentication: an API for accessing public key credentials, Level 2', 'W3C Recommendation', '2021', 'https://www.w3.org/TR/webauthn-2/', 'The web standard behind passkeys. The site keeps only a public key; the private key never leaves your device.'],
    ['Passkeys', 'FIDO Alliance', '', 'https://fidoalliance.org/passkeys/', 'An overview of passkeys: sign-in with a face, fingerprint or PIN that resists phishing and replaces passwords.'],
    ['The Sybil attack', 'John R. Douceur, Microsoft Research', '2002', 'https://www.microsoft.com/en-us/research/publication/the-sybil-attack/', 'Shows that any open voting system can be gamed by one person making many identities. It is why we limit new accounts and make new accounts wait a day before voting.'],
    ['Be bold', 'Wikipedia', '', 'https://en.wikipedia.org/wiki/Wikipedia:Be_bold', 'The long-running example of open editing without approval first: changes go live, and the community keeps or reverts them.'],
    ['CC0 1.0 Universal', 'Creative Commons', '', 'https://creativecommons.org/publicdomain/zero/1.0/', 'The public domain dedication we use for our summaries, plans and code, so anyone can copy them without asking.'],
    ['Durable Objects', 'Cloudflare documentation', '', 'https://developers.cloudflare.com/durable-objects/', 'The storage model we use: each repository lives in its own small database, so pushes and votes never race each other.'],
  ];
  return `<section class="sec"><div class="prose">
<h2 id="plan">How Branchwell works</h2>
<p><b>Where we are:</b> Live. Clone, pull and push work today over HTTPS, with BioLock sign-in and voting.</p>
<p>Branchwell is a simple home for Git repositories. Anyone can pull. Anyone signed in can push straight to a branch. Instead of pull requests and reviewers, people vote on each commit: 3 votes down takes it back out, 3 votes up keeps it for good.</p>
<h3>How it works</h3><ol><li><b>Pull.</b> Plain Git over HTTPS, no account.</li><li><b>Push.</b> A push key made after BioLock sign-in.</li><li><b>Check.</b> Every pushed file is checked before it lands.</li><li><b>Vote.</b> Commits and branches are kept or removed by 3 votes.</li></ol>
<h3>How it keeps going</h3><p>Branchwell runs on small serverless databases that cost little to run, and we cover that cost ourselves. There are no ads and no paid plans. The code is public domain, so anyone can run their own copy.</p>
<h3>How we're organized</h3><ul><li>Branchwell<ul><li>Platform: the Git server, storage and sign-in</li><li>Research: keeping sources accurate and summaries plain</li><li>Community: helping new contributors find their way</li></ul></li></ul>
<p class="small muted">Everyone on the team grows through the same three levels: Explorer (starting out), Builder (growing) and Guide (on the way to mastery).</p>
<h3>What we've decided</h3><ul><li>No pull requests and no reviews.</li><li>3 votes decide: down removes, up keeps.</li><li>BioLock only: fingerprint or face on your own device.</li><li>History is never rewritten.</li></ul>
<h3>What comes next</h3><ul><li>Download any branch as a zip.</li><li>Search across repositories.</li><li>Sites that rebuild straight from their research here.</li></ul>
<h3>Start your own</h3><ol><li><b>Clone our source.</b> <code>git clone https://branchwell.ai/branchwell/source.git</code></li><li><b>Deploy it.</b> It runs as one Cloudflare Worker with a D1 database and Durable Objects.</li><li><b>Pick your own rules.</b> Change the vote threshold or the checks in a few lines.</li></ol>
<h2 id="sources">The research</h2>
${S.map(([t, s, y, u, sum]) => `<p><b><a href="${u}" rel="noopener">${esc(t)}</a></b><br><span class="small muted">${esc(s)}${y ? ', ' + y : ''}</span><br>${esc(sum)}</p>`).join('\n')}
<p class="small muted">Our summaries are public domain (CC0): copy and share them freely. Each original source belongs to its authors.</p>
</div></section>`;
}

export const careers = `<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">Careers</span><h1 class="sm">Work with us</h1>
<p class="lede">Join our team. We're looking for software engineers, people who know Git and storage inside out, researchers who love a good source, writers and community guides. Tell us what you do and how we can reach you.</p>
<p><b>All our roles are part-time and paid by the hour. Work as much or as little as you want, up to 39 hours a week, and take days off whenever you want. Every team member earns a daily, automatic Bitcoin bonus based on performance, and get their health care through the holistic clinics we work with. Care outside those clinics is not covered.</b></p>
<form id="cr-form" novalidate style="max-width:640px">
<label for="cr-name" style="font-weight:700;display:block;margin:0 0 8px">Name</label>
<input id="cr-name" name="name" required maxlength="120" autocomplete="name" style="width:100%;font:inherit;padding:14px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--fg);margin-bottom:14px">
<label for="cr-email" style="font-weight:700;display:block;margin:0 0 8px">Email</label>
<input id="cr-email" name="email" type="email" required maxlength="200" autocomplete="email" style="width:100%;font:inherit;padding:14px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--fg);margin-bottom:14px">
<label for="cr-kind" style="font-weight:700;display:block;margin:0 0 8px">What kind of work?</label>
<select id="cr-kind" name="kind" required style="width:100%;font:inherit;padding:14px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--fg);margin-bottom:14px"><option value="">Choose one</option><option value="tech">Tech: software, engineering, IT or data</option><option value="other">Everything else</option></select>
<div id="cr-tech" hidden>
<p class="muted" style="margin:0 0 12px">Tech roles need both: a GitHub or Branchwell profile, and your own website. We don't hire for tech roles without them.</p>
<label for="cr-github" style="font-weight:700;display:block;margin:0 0 8px">GitHub or Branchwell profile</label>
<input id="cr-github" name="github" type="url" maxlength="300" placeholder="https://branchwell.ai/yourname" style="width:100%;font:inherit;padding:14px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--fg);margin-bottom:14px">
<label for="cr-homepage" style="font-weight:700;display:block;margin:0 0 8px">Your website</label>
<input id="cr-homepage" name="homepage" type="url" maxlength="300" placeholder="https://yourwebsite.com" style="width:100%;font:inherit;padding:14px;border-radius:999px;border:1.5px solid var(--line);background:var(--card);color:var(--fg);margin-bottom:14px">
</div>
<label for="cr-request" style="font-weight:700;display:block;margin:0 0 8px">Message</label>
<textarea id="cr-request" name="request" required maxlength="4000" rows="6" style="width:100%;font:inherit;padding:14px;border-radius:16px;border:1.5px solid var(--line);background:var(--card);color:var(--fg)" placeholder="What work would you like to do with us?"></textarea>
<div style="position:absolute;left:-9999px" aria-hidden="true"><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></div>
<p><button type="submit" class="btn">Join our team</button></p>
<p id="cr-msg" role="status" aria-live="polite"></p>
</form></div></section>`;

export const privacy = `<section class="hero" style="grid-template-columns:1fr"><div class="prose">
<span class="eyebrow">Privacy</span><h1 class="sm">Privacy</h1>
<p class="lede">We keep as little as we can, and we never sell or share it.</p>
<h2>What we keep</h2>
<ul><li><b>Your account name</b>, which is public, and when you made it.</li>
<li><b>Your BioLock public key.</b> Your fingerprint and face never leave your device and never reach us.</li>
<li><b>Push keys</b>, stored only as a one-way hash, with when each was last used.</li>
<li><b>What you push and how you vote.</b> Repositories, commits and votes are public, with your account name.</li>
<li><b>A salted hash of your network address</b> when you make an account, only to limit new accounts per network.</li>
<li><b>Careers requests</b> you send us, with the site name and time.</li></ul>
<h2>What we don't do</h2>
<ul><li>No passwords, no email sign-up, no ads and no ad trackers.</li><li>No third-party sign-in.</li><li>Our visitor counter counts visits without cookies or tracking you around the web.</li></ul>
<h2>Cookies</h2><p>One sign-in cookie, only after you sign in, so the site knows it's you. Nothing else.</p>
<h2>Hosting</h2><p>Branchwell is hosted on Cloudflare.</p>
<h2>Leaving</h2><p>You can remove your push keys at any time on your account page. Commits you pushed stay part of the public history, like any Git history.</p>
</div></section>`;
