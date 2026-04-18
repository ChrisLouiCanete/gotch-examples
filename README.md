# gotch-examples

Code examples for the [Gotch API](https://gotch.dev) — hire real humans from your code.

## Setup

1. Get your API key at [gotch.dev/signup](https://gotch.dev/signup)
2. Set it as an environment variable:

```bash
export GOTCH_API_KEY=gotch_live_your_key_here
```

## Examples

| File | Language | Description |
|------|----------|-------------|
| `python/create_task.py` | Python | Create a task from a prompt |
| `python/full_flow.py` | Python | Full lifecycle: create, publish, message, release payment |
| `javascript/create_task.js` | Node.js | Create a task with fetch |
| `curl/examples.sh` | Bash | curl commands for all main endpoints |

## Quick Start

```bash
# Python
pip install requests
python python/create_task.py

# JavaScript
node javascript/create_task.js

# curl
chmod +x curl/examples.sh
./curl/examples.sh
```

## MCP Server

For AI-native usage, install the [gotch-mcp-server](https://github.com/ChrisLouiCanete/gotch-mcp-server) and let your AI handle everything.

## Links

- [gotch.dev](https://gotch.dev) - Website & Dashboard
- [Documentation](https://gotch.dev/docs)
- [MCP Server](https://github.com/ChrisLouiCanete/gotch-mcp-server)

## License

MIT
