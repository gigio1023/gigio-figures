# Install gigio-figures for Cursor

## Preferred

```bash
npx --yes skills add 'gigio1023/gigio-figures#main' --skill gigio-figures --agent cursor --global --yes
```

The scripts need Python 3.10+ and Google Chrome or Chromium; they install nothing. Pretendard is used when installed.

## Manual install

```bash
git clone https://github.com/gigio1023/gigio-figures.git ~/.cursor/gigio-figures
mkdir -p ~/.cursor/skills/gigio-figures
cp -R ~/.cursor/gigio-figures/skills/gigio-figures/. ~/.cursor/skills/gigio-figures/
```

Restart Cursor after copying.
