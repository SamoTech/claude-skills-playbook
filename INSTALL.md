# Installing & Using the 60 Claude Skills

Every Skill in this repository is **100% instruction-only Markdown**—no code, no scripts, and no external network calls. You can use them in **two ways**, depending on your Claude plan and interface.

---

## Option 1: Upload a Ready-to-Upload ZIP (Fastest)

1. Open the [`ready-to-upload/`](./ready-to-upload/) folder and choose any Skill (for example, `meeting-notes-to-actions.zip`).
2. In Claude, open **Settings → Capabilities** and turn on **Code execution and file creation** (some versions label this **Create and edit files**).
3. Open your Skills menu (**Customize → Skills → + → Upload a skill**, or **Plugins → Add → Upload plugin**; interface labels evolve, so search Settings for "Skills" if the menu moved).
4. Upload the `.zip` file and toggle the Skill **On**.
5. Test it using the matching `fixtures/sample-input.md` file inside its category folder.

> **Free Plan Note (verified December 2026):** Built-in Anthropic Skills are available on all plans, while custom Skill ZIP uploads vary across official Anthropic documentation and plan rollouts (Pro, Max, Ultra, Team, and Enterprise support custom uploads; Free-plan availability has differed across Anthropic help pages). **If your account does not show the custom upload button on the Free plan, use Option 2 below—every single Skill works 100% on the Free plan.**

---

## Option 2: Guaranteed Free-Plan Method (Claude Projects or Paste)

Every Skill works identically without uploading a ZIP:

- **In a Claude Project (Free plan supports up to 5 Projects):**
  1. Create a Project (for example, *Client Email Desk* or *Weekly Admin*).
  2. Open the Skill's `SKILL.md` file, copy everything below the top `---` YAML header, and paste it into **Project Instructions**.
  3. Start any chat in that Project and paste your raw notes, invoice, or email.
- **In a normal chat (zero setup):**
  1. Attach `SKILL.md` to a new chat (or paste its contents) and say: *"Follow these instructions on the input below."*
  2. Paste your raw material (or the sample input from `fixtures/sample-input.md`).

---

## Using with Claude Code (Optional — Paid Plans)

If you use Claude Code, copy any skill folder (for example, `01-administration/meeting-notes-to-actions`) into:
- Personal skills: `~/.claude/skills/<skill-name>/SKILL.md`
- Project skills: `.claude/skills/<skill-name>/SKILL.md`

Then invoke directly with `/<skill-name>` or let Claude trigger it automatically.

---

## Need the Complete Playbook?

Each Skill in this repo has a full chapter entry in ***Claude Skills for Small Business*** by **Ossama Hashim**—including when to use it, worked examples, verification checklists, common failure modes + exact repairs, human decision boundaries, and a 30-day rollout plan.

- **Kindle Edition on Amazon:** https://www.amazon.com/dp/B0HY6LR1L5
- **Paperback Edition on Amazon (ISBN 9798158516283):** https://www.amazon.com/dp/B0HY6RGRTZ
- **Official Book Page & 60-Skill Index:** https://ossama-hashim.cv/books/claude-skills-for-small-business/
- **All companion links & downloads:** https://ossama-hashim.cv/links/
- **Author page on Amazon:** https://www.amazon.com/author/ossama.hashim
