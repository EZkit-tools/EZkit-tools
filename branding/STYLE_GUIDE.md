# EZkit-tools Brand Style Guide

## Name
- **Full:** EZkit-tools
- **Short:** EZkit
- **GitHub org:** EZkit-tools
- **PyPI prefix:** ezkit-{toolname}
- **Docker prefix:** ezkittools/{toolname}

## Tagline
"Offensive security toolkits — built by hackers, for hackers."

## Colors
| Color | Hex | Use |
|-------|-----|-----|
| Primary | `#0D1117` | Backgrounds, dark theme |
| Accent | `#58A6FF` | Links, highlights |
| Success | `#3FB950` | Active/success states |
| Warning | `#D29922` | Warning indicators |
| Danger | `#F85149` | Errors, critical alerts |
| Text | `#C9D1D9` | Body text on dark bg |

## CLI Banner Style
All EZkit tools use a consistent banner:
```
╔══════════════════════════════════════╗
║  EZkit {toolname}  v{version}
║  github.com/EZkit-tools
╚══════════════════════════════════════╝
```

## Naming Convention
- Tool repos: `ezkit-{toolname}` (lowercase, hyphenated)
- Python packages: `ezkit_{toolname}` (underscored)
- CLI commands: `ezkit-{toolname}`
- Docker images: `ezkittools/{toolname}`

## README Badge Order
1. PyPI version
2. Docker pulls
3. License
4. GitHub stars

## Tool Categories
- 🔍 Recon
- 🎯 Exploitation
- 🛡️ Defense
- 🔧 Utility
- 💀 Red Team

## Footer
All tool READMEs end with:
"Part of [EZkit-tools](https://github.com/EZkit-tools) — Built by EZ 💀"
