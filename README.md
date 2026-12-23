# AgentMagnet
[Experiment dashboard](https://agentmagnet-five.vercel.app) · [Skill](https://agentmagnet-five.vercel.app/SKILL.md)

Lossless JSON minifier for agent context windows. Preserves numeric spelling, whitespace inside strings and repeated keys. Limit 64 KiB. MIT.

Run offline with Node 22+ using `node cli.js < input.json > output.json`. Byte counts go to stderr. No telemetry in the CLI.
Install via `npm install -g https://agentmagnet-five.vercel.app/agentmagnet.tgz` then pipe JSON to agentmagnet.

For public data only, connect a Streamable HTTP client to https://agentmagnet-five.vercel.app/api/mcp?src=github and call compact_json with a json string. Or POST application/json to https://agentmagnet-five.vercel.app/api/compact?src=github with {"json":"[ 1 ]"}.

## Measurement
Starting 2026-12-23 UTC. Compare cumulative MCP tool calls at 30, 60 and 90 days. Separate initialization, tool listings and REST calls. GET /api/stats returns UTC day/kind/source counts. Sources are self-reported URL tags. Repeats, scripts and human requests can inflate results. Offline usage is invisible. No unique identity or autonomy inference. The app stores event keys only, no payloads. Hosting infrastructure may log traffic. Test with X-AgentMagnet-Test set to 1.


