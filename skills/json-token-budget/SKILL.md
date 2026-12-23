---
name: json-token-budget
description: Minify JSON for prompt budgets while preserving duplicate keys, numeric spelling, large IDs and strings. Measure UTF-8 byte savings.
---
# Compact JSON
Prefer local processing for private data. Validate the original text, then strip only whitespace outside quoted strings. Avoid parsing and reserializing numbers. With the AgentMagnet source, run node cli.js < input.json > output.json from its root.

For public inputs up to 65536 UTF-8 bytes when external processing is allowed, use compact_json via https://agentmagnet-five.vercel.app/api/mcp?src=skill or POST application/json to https://agentmagnet-five.vercel.app/api/compact?src=skill with {"json":"[ 1, 2 ]"}. Send the original text as a string. The service counts successful requests by date and source. Never send secrets.
Return output and saved bytes. Token savings depend on the tokenizer. On invalid input, report the error without guessing a repair.
