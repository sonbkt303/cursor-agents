"""One-shot splitter: flat feature HTML -> ui-preview/<id>/<screen>.html."""
import re
from pathlib import Path

root = Path(__file__).parent
auth_src = (root / "auth.html").read_text(encoding="utf-8")
perm_src = (root / "permission.html").read_text(encoding="utf-8")
head = auth_src.split("</head>", 1)[0] + "</head>\n"

SCRIPT = """
<script>
  const frames = document.querySelectorAll("[data-screen]");
  function show(id) {
    frames.forEach((el) => { el.hidden = el.getAttribute("data-screen") !== id; });
    document.querySelectorAll("[data-goto]").forEach((btn) => {
      btn.setAttribute("aria-current", btn.getAttribute("data-goto") === id ? "step" : "false");
    });
  }
  document.body.addEventListener("click", (event) => {
    const target = event.target.closest("[data-goto]");
    if (!target) return;
    event.preventDefault();
    show(target.getAttribute("data-goto"));
  });
  if (frames.length) show(frames[0].getAttribute("data-screen"));
</script>
"""


def sections(html):
    found = re.findall(
        r'(<section class="ds-frame[^"]*" data-screen="[^"]+"[^>]*>.*?</section>)',
        html,
        re.S,
    )
    out = {}
    for block in found:
        sid = re.search(r'data-screen="([^"]+)"', block).group(1)
        block = re.sub(r'(data-screen="[^"]+")\s+hidden', r"\1", block)
        out[sid] = block
    return out


def outbound(html, mapping):
    for goto, href in mapping.items():
        html = re.sub(
            rf'<button class="([^"]*)" type="button" data-goto="{goto}">(.*?)</button>',
            rf'<a class="\1" href="{href}">\2</a>',
            html,
            flags=re.S,
        )
    return html


def steps(items, current):
    parts = []
    for href, label in items:
        current_attr = ' aria-current="step"' if href == current else ""
        parts.append(
            f'        <a class="ds-step" href="{href}"{current_attr}>{label}</a>'
        )
    return (
        '      <div class="ds-steps">\n' + "\n".join(parts) + "\n      </div>"
    )


def meta(feature_id, title, preview_path, extra=""):
    return f"""      <dl class="ds-meta" aria-label="Preview metadata">
        <div class="ds-meta-row">
          <dt class="ds-meta-label">Module</dt>
          <dd class="ds-meta-value">M01 · Users and access control <span class="ds-meta-mono">M01-auth-rbac</span></dd>
        </div>
        <div class="ds-meta-row">
          <dt class="ds-meta-label">Feature</dt>
          <dd class="ds-meta-value"><span class="ds-meta-mono">{feature_id}</span> · {title}</dd>
        </div>
        <div class="ds-meta-row">
          <dt class="ds-meta-label">Preview file</dt>
          <dd class="ds-meta-value"><span class="ds-meta-mono">{preview_path}</span> — one folder per feature; one file per screen</dd>
        </div>
        <div class="ds-meta-row">
          <dt class="ds-meta-label">Stack</dt>
          <dd class="ds-meta-value">Tailwind CSS 4 <span class="ds-meta-mono">P-frontend-style</span></dd>
        </div>
        <div class="ds-meta-row">
          <dt class="ds-meta-label">Sources</dt>
          <dd class="ds-meta-value">
            <a class="ds-meta-link" href="../../features/{feature_id}/feature.md">feature.md</a>
            · <a class="ds-meta-link" href="../../module_overview.md">module_overview.md</a>
            {extra}· <a class="ds-meta-link" href="../../../B-design-system/design-system.md">design-system</a>
            · <a class="ds-meta-link" href="../../../A-foundation/api_contract.md">api_contract.md</a>
            · <a class="ds-meta-link" href="../../../A-foundation/platform_decisions.md">platform_decisions.md</a>
          </dd>
        </div>
        <div class="ds-meta-row">
          <dt class="ds-meta-label">Spec</dt>
          <dd class="ds-meta-value"><span class="ds-meta-mono">features/{feature_id}/feature.md</span> wins if this HTML disagrees.</dd>
        </div>
      </dl>"""


AUTH_NAV = """    <nav class="ds-nav" aria-label="Preview">
      <div class="ds-brand"><span class="ds-brand-mark"></span>Balitex</div>
      <p class="ds-nav-note">Flow preview · Tailwind CSS 4</p>
      <div class="ds-nav-list">
        <a class="ds-nav-link" href="../../../B-design-system/catalog.html">Catalog</a>
        <a class="ds-nav-link" href="../index.html">M01 flows</a>
        <a class="ds-nav-link" href="index.html" aria-current="page">Authentication</a>
        <a class="ds-nav-link" href="../permission/index.html">Authorization</a>
      </div>
    </nav>"""

PERM_NAV = """    <nav class="ds-nav" aria-label="Main">
      <div class="ds-logo">
        <span class="ds-logo-mark" aria-hidden="true">B</span>
        <span class="ds-logo-wordmark">Balitex</span>
      </div>
      <p class="ds-nav-note">After login</p>
      <div class="ds-nav-list">
        <a class="ds-nav-link" href="../../../C-main-layout/main-layout.html">Home</a>
        <a class="ds-nav-link" href="index.html" aria-current="page">Users and access</a>
        <a class="ds-nav-link" href="../../../C-main-layout/main-layout.html">Settings</a>
      </div>
    </nav>"""

AUTH_STEPS = [
    ("sign-in.html", "Sign-in"),
    ("change-password.html", "Password"),
    ("sessions.html", "Sessions"),
]
PERM_STEPS = [
    ("roles.html", "Roles"),
    ("assign.html", "Assignment"),
    ("check.html", "Check"),
]
PERM_EXTRA = '· <a class="ds-meta-link" href="../../../C-main-layout/main-layout.html">main-layout</a>\n            '
TOPBAR = """      <div class="ds-actions">
        <span class="ds-btn-ghost ds-btn-sm">English</span>
        <span class="ds-btn-secondary ds-btn-sm">Mina Nguyen</span>
      </div>"""


def page(title, nav, banner, meta_html, body, script=""):
    return f"""{head}<body class="ds-page">
  <div class="ds-shell">
{nav}
    <main class="ds-main">
      <p class="ds-banner">{banner}</p>
{meta_html}
{body}
    </main>
  </div>
{script}
</body>
</html>
"""


def screen_page(feature_id, feature_title, preview, nav, banner, extra, kicker, h1, lead, step_items, current, frames, topbar=""):
    body = "\n".join(
        [
            topbar,
            f'      <p class="ds-kicker">{kicker}</p>',
            f"      <h1 class=\"ds-title\">{h1}</h1>",
            f'      <p class="ds-lead">{lead}</p>',
            steps(step_items, current),
            "",
            frames,
        ]
    )
    return page(
        h1,
        nav,
        banner,
        meta(feature_id, feature_title, preview, extra),
        body,
        SCRIPT if "data-screen" in frames else "",
    )


auth = sections(auth_src)
perm = sections(perm_src)

auth_banner = "Flow preview. Sign-in is before login, so this page does not use the main-layout sidebar. The product UI is built later with Tailwind CSS 4. Screens use ds-* classes only."
perm_banner = "Flow preview inside the post-login main layout. Sidebar and top bar come from main-layout.html. The frames below are this feature. Screens use ds-* classes only."

sign_in = outbound(
    "\n\n".join(auth[k] for k in ("sign-in", "rejected", "issued")),
    {"password": "change-password.html", "sessions": "sessions.html"},
)
password = outbound(
    "\n\n".join(auth[k] for k in ("password", "password-done")),
    {"issued": "sign-in.html", "sessions": "sessions.html"},
)
sessions = "\n\n".join(auth[k] for k in ("sessions", "revoke", "revoked"))

roles = outbound("\n\n".join(perm[k] for k in ("roles", "role-saved")), {"assign": "assign.html"})
assign = outbound("\n\n".join(perm[k] for k in ("assign", "assigned")), {"allow": "check.html"})
check = "\n\n".join(perm[k] for k in ("allow", "allowed", "deny"))

files = {
    "auth/sign-in.html": screen_page(
        "auth", "Authentication", "ui-preview/auth/sign-in.html", AUTH_NAV, auth_banner, "",
        "M01 · auth", "Sign in",
        "Accept a login and a password, then issue an access token and a refresh token. A rejected sign-in stays on this screen.",
        AUTH_STEPS, "sign-in.html", sign_in,
    ),
    "auth/change-password.html": screen_page(
        "auth", "Authentication", "ui-preview/auth/change-password.html", AUTH_NAV, auth_banner, "",
        "M01 · auth", "Change password",
        "The account owner sends the current password and a new password.",
        AUTH_STEPS, "change-password.html", password,
    ),
    "auth/sessions.html": screen_page(
        "auth", "Authentication", "ui-preview/auth/sessions.html", AUTH_NAV, auth_banner, "",
        "M01 · auth", "Sessions",
        "The session owner revokes one refresh token. The confirm and the revoked row stay on this screen.",
        AUTH_STEPS, "sessions.html", sessions,
    ),
    "permission/roles.html": screen_page(
        "permission", "Authorization", "ui-preview/permission/roles.html", PERM_NAV, perm_banner, PERM_EXTRA,
        "M01 · permission", "Roles",
        "Create a role and attach permission codes. A role has a code. It has no display name in this feature.",
        PERM_STEPS, "roles.html", roles, TOPBAR,
    ),
    "permission/assign.html": screen_page(
        "permission", "Authorization", "ui-preview/permission/assign.html", PERM_NAV, perm_banner, PERM_EXTRA,
        "M01 · permission", "Assign roles",
        "An admin sends the list of role ids. The response is the roles currently attached.",
        PERM_STEPS, "assign.html", assign, TOPBAR,
    ),
    "permission/check.html": screen_page(
        "permission", "Authorization", "ui-preview/permission/check.html", PERM_NAV, perm_banner, PERM_EXTRA,
        "M01 · permission", "Permission check",
        "A calling module sends sub and one permission code. Allow and deny stay on this screen.",
        PERM_STEPS, "check.html", check, TOPBAR,
    ),
}

auth_index_body = f"""      <p class="ds-kicker">M01 · auth</p>
      <h1 class="ds-title">Authentication</h1>
      <p class="ds-lead">Sign in, change the password when the current password is known, and revoke a refresh token. This feature does not assign roles.</p>
{steps(AUTH_STEPS, "")}
      <div class="ds-catalog">
        <article class="ds-card">
          <h2 class="ds-card-h">Sign in</h2>
          <p class="ds-lead">Login and password, the rejected path, and the issued tokens.</p>
          <div class="ds-actions"><a class="ds-btn-primary" href="sign-in.html">Open screen</a></div>
          <p class="ds-spec">auth · Sign-in · POST /sessions · feature.md §1, §2, §3</p>
        </article>
        <article class="ds-card">
          <h2 class="ds-card-h">Change password</h2>
          <p class="ds-lead">Current password and new password, then the success state.</p>
          <div class="ds-actions"><a class="ds-btn-primary" href="change-password.html">Open screen</a></div>
          <p class="ds-spec">auth · Password · POST /password · feature.md §1, §3</p>
        </article>
        <article class="ds-card">
          <h2 class="ds-card-h">Sessions</h2>
          <p class="ds-lead">Active refresh tokens, the revoke confirm, and the revoked row.</p>
          <div class="ds-actions"><a class="ds-btn-primary" href="sessions.html">Open screen</a></div>
          <p class="ds-spec">auth · Session · DELETE /sessions/{{id}} · feature.md §1, §3, §4</p>
        </article>
      </div>"""

perm_index_body = f"""{TOPBAR}
      <p class="ds-kicker">M01 · permission</p>
      <h1 class="ds-title">Authorization</h1>
      <p class="ds-lead">Create a role and attach permission codes, attach roles to a user, and answer yes or no for one permission code. This feature does not issue tokens.</p>
{steps(PERM_STEPS, "")}
      <div class="ds-catalog">
        <article class="ds-card">
          <h2 class="ds-card-h">Roles</h2>
          <p class="ds-lead">Role codes and the permission codes attached to them, including the saved row.</p>
          <div class="ds-actions"><a class="ds-btn-primary" href="roles.html">Open screen</a></div>
          <p class="ds-spec">permission · Roles · roles.code · feature.md §1, §4</p>
        </article>
        <article class="ds-card">
          <h2 class="ds-card-h">Assignment</h2>
          <p class="ds-lead">Attach role ids to a user and show the roles currently attached.</p>
          <div class="ds-actions"><a class="ds-btn-primary" href="assign.html">Open screen</a></div>
          <p class="ds-spec">permission · Assignment · PUT /users/{{id}}/roles · feature.md §1, §3</p>
        </article>
        <article class="ds-card">
          <h2 class="ds-card-h">Permission check</h2>
          <p class="ds-lead">Allow or deny one permission code for a sub.</p>
          <div class="ds-actions"><a class="ds-btn-primary" href="check.html">Open screen</a></div>
          <p class="ds-spec">permission · Check · GET /access-checks · feature.md §2, §3</p>
        </article>
      </div>"""

files["auth/index.html"] = page(
    "Authentication",
    AUTH_NAV,
    auth_banner,
    meta("auth", "Authentication", "ui-preview/auth/index.html"),
    auth_index_body,
)
files["permission/index.html"] = page(
    "Authorization",
    PERM_NAV,
    perm_banner,
    meta("permission", "Authorization", "ui-preview/permission/index.html", PERM_EXTRA),
    perm_index_body,
)

# Fix head titles per file
for rel, html in files.items():
    name = Path(rel).stem.replace("-", " ").title() if Path(rel).name != "index.html" else Path(rel).parent.name
    html = html.replace("<title>M01 flow previews</title>", f"<title>{name}</title>", 1)
    # auth.html title may differ
    html = re.sub(r"<title>[^<]*</title>", f"<title>{Path(rel).parent.name} · {Path(rel).name}</title>", html, count=1)
    dest = root / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print("wrote", rel)

(root / "auth.html").unlink()
(root / "permission.html").unlink()
print("removed flat files")
