# Install gigio-figures for Gemini CLI

## Preferred

```bash
npx --yes skills add 'gigio1023/gigio-figures#main' --skill gigio-figures --agent gemini-cli --global --yes
```

The scripts need Python 3.10+ and Google Chrome or Chromium; they install nothing. Pretendard is used when installed.

## Manual install

```bash
git clone https://github.com/gigio1023/gigio-figures.git ~/.gemini/gigio-figures
mkdir -p ~/.gemini/skills/gigio-figures
cp -R ~/.gemini/gigio-figures/skills/gigio-figures/. ~/.gemini/skills/gigio-figures/
```

Restart Gemini CLI after copying.
