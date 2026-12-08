"""Static checks for the TOEFL Writing Coach package.

Usage: python3 tests/check_package.py [package_root]

Checks
1. Every package path mentioned in a Markdown file exists.
2. PROMPT.md contains every section heading of SKILL.md and the text of every example.
3. No rule in SKILL.md / PROMPT.md turns word counts, rebuttals or templates into deductions.
4. The three information layers are labelled in the rules.
5. SKILL.md frontmatter is valid.
"""
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1])
failures = []


def check(ok, message):
    print(("PASS  " if ok else "FAIL  ") + message)
    if not ok:
        failures.append(message)


md_files = sorted(root.rglob("*.md"))
skill = (root / "SKILL.md").read_text(encoding="utf-8")
prompt = (root / "PROMPT.md").read_text(encoding="utf-8")

# 1. referenced files exist
path_re = re.compile(r"`((?:examples|templates|references|tests|tools)/[\w\-./]+|(?:SKILL|PROMPT|README)\.md)`")
missing = []
for f in md_files:
    for ref in path_re.findall(f.read_text(encoding="utf-8")):
        if not (root / ref).exists():
            missing.append(f"{f.relative_to(root)} -> {ref}")
check(not missing, "all referenced package files exist" + ("" if not missing else ": " + "; ".join(sorted(set(missing)))))

# 2. PROMPT.md is self-contained
skill_body = re.sub(r"^---\n.*?\n---\n", "", skill, count=1, flags=re.S)
headings = [h for h in re.findall(r"^(#{2,3} .+)$", skill_body, flags=re.M) if "附带文件" not in h]
absent = [h for h in headings if h not in prompt]
check(not absent, f"PROMPT.md contains all {len(headings)} SKILL.md section headings" + ("" if not absent else ": missing " + ", ".join(absent)))
for ex in sorted((root / "examples").glob("*.md")):
    m = re.search(r"^> (.{40,}?)$", ex.read_text(encoding="utf-8"), flags=re.M)
    check(bool(m) and m.group(1) in prompt, f"PROMPT.md includes example {ex.name}")
check("附录" in prompt and "能力画像" in prompt, "PROMPT.md includes the learning-profile appendix")

# 3. no pseudo-official deduction rules
deduct = re.compile(r"(扣分|降档|扣\s*\d|减分|penal)")
trigger = re.compile(r"(\d+\s*词|字数|反驳|让步|模板|套路|As a result|Therefore|For example|Best regards|I'm writing)")
negation = re.compile(r"(不|禁止|没有|无需|不得|不能|并非|而不是)")
flagged = []
for name, text in (("SKILL.md", skill), ("PROMPT.md", prompt)):
    in_prohibition_list = False  # bullet items under a line that announces a ban
    for i, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if "禁止" in stripped and not stripped.startswith("-"):
            in_prohibition_list = True
            continue
        if in_prohibition_list and stripped and not stripped.startswith("-"):
            in_prohibition_list = False
        if in_prohibition_list:
            continue
        if deduct.search(line) and trigger.search(line) and not negation.search(line):
            flagged.append(f"{name}:{i}: {stripped[:80]}")
check(not flagged, "no rule turns word count, rebuttal or templates into a deduction" + ("" if not flagged else ": " + " | ".join(flagged)))

# 4. three layers labelled
for tag in ("【官方规定】", "【评分指南】", "【教学策略】"):
    check(tag in skill and tag in prompt, f"layer label {tag} present in SKILL.md and PROMPT.md")

# 5. frontmatter
fm = re.match(r"^---\nname: (.+)\ndescription: (.+)\n---\n", skill)
check(bool(fm), "SKILL.md has name and description frontmatter")
if fm:
    desc = fm.group(2)
    check(len(desc) <= 1024 and "<" not in desc and ">" not in desc, f"description is valid ({len(desc)} chars)")
    check(re.fullmatch(r"[a-z0-9-]+", fm.group(1).strip()) is not None, "name is kebab-case")

print()
print("RESULT:", "ALL CHECKS PASSED" if not failures else f"{len(failures)} CHECK(S) FAILED")
sys.exit(1 if failures else 0)
