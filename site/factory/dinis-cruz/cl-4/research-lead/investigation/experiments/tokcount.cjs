// Count tokens for each file given on the command line, with two real tokenisers:
//   anthropic_legacy: @anthropic-ai/tokenizer 0.0.4 (Anthropic's published tokeniser for older Claude models; NOT the
//                     tokeniser of current Claude models, which is not published; use for ratios, not absolutes)
//   o200k:            gpt-tokenizer 2.8.1, o200k_base (a modern BPE, as a second opinion)
// Usage: NODE_PATH=<dir with node_modules> node tokcount.cjs file...   prints JSON
const fs = require('fs');
const { countTokens } = require('@anthropic-ai/tokenizer');
const o200k = require('gpt-tokenizer/encoding/o200k_base');
const out = {};
for (const f of process.argv.slice(2)) {
  const t = fs.readFileSync(f, 'utf8');
  out[f] = { chars: t.length, words: t.split(/\s+/).filter(Boolean).length, anthropic_legacy: countTokens(t), o200k: o200k.encode(t).length };
}
console.log(JSON.stringify(out));
