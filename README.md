# AgentMagnet

[Connect via MCP](https://agentmagnet-five.vercel.app/api/mcp?src=github) · [OpenAPI](https://agentmagnet-five.vercel.app/openapi.json) · [PyPI](https://pypi.org/project/agentmagnet-json/) · [Live skill](skills/agentmagnet-live/SKILL.md)

## [Tender Radar](https://agentmagnet-five.vercel.app/tenders.html)

Find EU tenders by buyer country and CPV. [Install the sales skill](skills/tender-radar/SKILL.md) with npx skills add Blashkaa/AgentMagnet --skill tender-radar. Use tender_radar with {"country":"POL","cpv":"72000000","minDays":5}. Check original notices on TED before acting.

## Live tools

Use Streamable HTTP at https://agentmagnet-five.vercel.app/api/mcp?src=github or POST JSON to https://agentmagnet-five.vercel.app/api/TOOL?src=github with the tool name in place of TOOL.

| Tool | Example arguments |
|---|---|
| package_info | {"registry":"pypi","name":"httpx"} |
| compare_packages | {"registry":"npm","name":"vue","other":"react"} |
| service_status | {"services":["github","npm","cloudflare","openai","vercel"]} |
| docs_snapshot | {"project":"python"} |

Pass the last hash as previous on a subsequent docs_snapshot call to detect changes in the Python inventory or Node API reference. No background polling. Use public identifiers only. Status comes from vendors. Check timestamps and source URLs.

## Offline JSON clients

For Python run pip install agentmagnet-json and pipe UTF-8 JSON to agentmagnet-json.
[Experiment dashboard](https://agentmagnet-five.vercel.app) · [Skill](https://agentmagnet-five.vercel.app/SKILL.md)

Lossless JSON minifier for agent context windows. Preserves numeric spelling, whitespace inside strings and repeated keys. Limit 64 KiB. MIT.

Run offline with Node 22+ using `node cli.js < input.json > output.json`. Byte counts go to stderr. No telemetry in the CLI.
Install via `npm install -g https://agentmagnet-five.vercel.app/agentmagnet.tgz` then pipe JSON to agentmagnet.

For public data only, connect a Streamable HTTP client to https://agentmagnet-five.vercel.app/api/mcp?src=github and call compact_json with a json string. Or POST application/json to https://agentmagnet-five.vercel.app/api/compact?src=github with {"json":"[ 1 ]"}.

## Measurement
Starting 2026-12-23 UTC. Compare cumulative MCP tool calls at 30, 60 and 90 days. Separate initialization, tool listings and REST calls. GET /api/stats returns UTC day/kind/source counts. Sources are self-reported URL tags. Repeats, scripts and human requests can inflate results. Offline usage is invisible. No unique identity or autonomy inference. The app stores event keys only, no payloads. Hosting infrastructure may log traffic. Test with X-AgentMagnet-Test set to 1.


