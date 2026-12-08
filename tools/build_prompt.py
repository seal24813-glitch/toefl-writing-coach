"""Build a self-contained PROMPT.md from SKILL.md + references + examples + templates."""
import re, sys, pathlib
root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1])
skill = (root/'SKILL.md').read_text(encoding='utf-8')
body = re.sub(r'^---\n.*?\n---\n', '', skill, count=1, flags=re.S).lstrip()

apps = [  # letter, title, path
    ('A', 'ETS 官方依据', 'references/ets-official-basis.md'),
    ('B', '示范：逻辑强、表达弱（Academic Discussion）', 'examples/ad-logic-strong-expression-weak.md'),
    ('C', '示范：表达强、逻辑弱（Academic Discussion）', 'examples/ad-expression-strong-logic-weak.md'),
    ('D', '示范：高分作品的精修（Academic Discussion）', 'examples/ad-high-level-refinement.md'),
    ('E', '示范：语言好、语用弱的邮件（Write an Email）', 'examples/email-pragmatics.md'),
    ('F', '学习档案模板', 'templates/learning-profile.md'),
]
def link(text):
    for letter, _, path in apps:
        name = path.split('/')[-1]
        text = text.replace(f'`{path}`', f'附录 {letter}').replace(f'`{name}`', f'附录 {letter}')
    return text

# replace the bundled-files section with a description of this file's structure
structure = "## 本文件结构\n\n正文是全部规则。文末附录：" + "；".join(f"{l} {t}" for l, t, _ in apps) + \
    "。第一次批改前，先读与学习者情况最接近的示范。示范展示的是格式、深度和判断方式，不是要逐字套用的模板。\n\n"
body = re.sub(r'## 附带文件\n.*?(?=---\n\n## 0\.)', structure, body, count=1, flags=re.S)
body = link(body)

head = ("> **给 AI 的说明**：这是一份完整的角色与工作流程说明。读完后，请按它担任用户的托福写作教练，"
        "直到用户另有要求。整个对话都遵守这里的规则；用户提交练习时，按第 6 节的结构反馈，并只依据评分指南估分。\n\n")

def demote(md):
    return re.sub(r'^(#{1,5}) ', lambda m: '#' * (len(m.group(1)) + 1) + ' ', md, flags=re.M)

parts = [head, body.rstrip(), '\n\n---\n\n# 附录\n']
for letter, title, path in apps:
    txt = (root/path).read_text(encoding='utf-8')
    txt = re.sub(r'^# .*\n', '', txt, count=1).strip()
    parts.append(f'\n## 附录 {letter}：{title}\n\n' + link(demote(txt)) + '\n')
out = ''.join(parts)
(root/'PROMPT.md').write_text(out, encoding='utf-8')
print('PROMPT.md written:', len(out), 'characters')
leftover = re.findall(r'`(?:examples|templates|references)/[^`]+`', out)
print('unmapped file references:', leftover or 'none')
