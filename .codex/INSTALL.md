# Install gigio-figures for Codex

## Preferred

```bash
npx --yes skills add 'gigio1023/gigio-figures#main' --skill gigio-figures --agent codex --global --yes
```

The scripts need Python 3.10+ and Google Chrome or Chromium; they install nothing. Pretendard is used when installed.

## Manual install

```bash
mkdir -p ~/.local/share ~/.agents/skills
git clone https://github.com/gigio1023/gigio-figures.git ~/.local/share/gigio-figures
ln -s ~/.local/share/gigio-figures/skills/gigio-figures ~/.agents/skills/gigio-figures
```

Restart Codex after linking.
