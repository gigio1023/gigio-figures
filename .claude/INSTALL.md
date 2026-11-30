# Install gigio-figures for Claude Code

## Preferred

```bash
npx --yes skills add 'gigio1023/gigio-figures#main' --skill gigio-figures --agent claude-code --global --yes
```

The scripts need Python 3.10+ and Google Chrome or Chromium; they install nothing. Pretendard is used when installed.

## Manual install

```bash
git clone https://github.com/gigio1023/gigio-figures.git ~/.claude/gigio-figures
mkdir -p ~/.claude/skills
ln -s ~/.claude/gigio-figures/skills/gigio-figures ~/.claude/skills/gigio-figures
```

Claude Code normally detects `SKILL.md` changes live. Restart only if the skills directory was created after the session started or the skill does not appear.
