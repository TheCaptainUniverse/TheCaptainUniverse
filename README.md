<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/banner-light.svg" />
  <img alt="Captain Universe — Recommender Systems, Information Retrieval, RAG &amp; LLM Agents" src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/banner-light.svg" width="100%" />
</picture>

### Open-Source Impact

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/oss-board-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/oss-board-light.svg" />
  <img alt="Open-Source Contribution Impact Board — auto-synced daily" src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/oss-board-light.svg" width="100%" />
</picture>

### Selected Contributions

<!-- SELECTED_PRS:START -->
| Domain | Repository | Contribution | Stars | PR |
|---|---|---|---:|---:|
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-green-dark.svg" /><img src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-green-light.svg" width="9" height="9" alt="" /></picture> **IR & Search** | [txtai](https://github.com/neuml/txtai) | Guard empty scores & non-positive `maxscore` in `Normalize` | 13.9k | [#1971](https://github.com/neuml/txtai/pull/1971) |
|  | [sentrysearch](https://github.com/ssrajadh/sentrysearch) | Align dedupe embeddings with sorted hits & guard `n_results` | 4.6k | [#112](https://github.com/ssrajadh/sentrysearch/pull/112) |
|  | [pyterrier](https://github.com/terrier-org/pyterrier) | Preserve right-only queries in `Concatenate` (`^`) | 522 | [#696](https://github.com/terrier-org/pyterrier/pull/696) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-blue-dark.svg" /><img src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-blue-light.svg" width="9" height="9" alt="" /></picture> **RAG & Memory** | [obsidian-second-brain](https://github.com/eugeniughelbur/obsidian-second-brain) | Keep body-prose supersedes inert and scope superseded_by to… | 5.8k | [#544](https://github.com/eugeniughelbur/obsidian-second-brain/pull/544) |
|  | [trustgraph](https://github.com/trustgraph-ai/trustgraph) | Fix special tokens, multibyte slices & overlap bounds | 3.7k | [#1436](https://github.com/trustgraph-ai/trustgraph/pull/1436) |
|  | [FlashRAG](https://github.com/RUC-NLPIR/FlashRAG) | Guard ROUGE / BLEU metrics against empty references | 3.6k | [#305](https://github.com/RUC-NLPIR/FlashRAG/pull/305) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-purple-dark.svg" /><img src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-purple-light.svg" width="9" height="9" alt="" /></picture> **LLM & Agents** | [gptme](https://github.com/gptme/gptme) | Validate effectiveness arm counters before scoring | 4.6k | [#7297](https://github.com/gptme/gptme/pull/7297) |
|  | [arxiv-mcp-server](https://github.com/blazickjp/arxiv-mcp-server) | Normalize naive & aware timestamps to UTC in alert checks | 3.4k | [#317](https://github.com/blazickjp/arxiv-mcp-server/pull/317) |
|  | [bub](https://github.com/bubbuild/bub) | Prioritize phrase windows in multi-word fuzzy search | 1.7k | [#478](https://github.com/bubbuild/bub/pull/478) |
| <picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-amber-dark.svg" /><img src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/dot-amber-light.svg" width="9" height="9" alt="" /></picture> **RecSys & Eval** | [OpenBiliClaw](https://github.com/whiteguo233/OpenBiliClaw) | Fix `datetime` parsing & temporal ranking `score_multiplier` | 4.0k | [#378](https://github.com/whiteguo233/OpenBiliClaw/pull/378) |
|  | [Tracely-ai](https://github.com/Jwuthri/Tracely-ai) | Clamp negative `limit` across ClickHouse & Postgres readers | 1.1k | [#175](https://github.com/Jwuthri/Tracely-ai/pull/175) |
|  | [RePlay](https://github.com/sb-ai-lab/RePlay) | Fix NDCG / MAP denominators for duplicate ground truth | 417 | [#105](https://github.com/sb-ai-lab/RePlay/pull/105) |
<!-- SELECTED_PRS:END -->

<details>
<summary>Recent merged PRs (<!-- MERGED_COUNT:START -->40<!-- MERGED_COUNT:END --> total)</summary>

<!-- RECENT_PRS:START -->
- `2027-01-02` — [**HarnessRouter/harnessrouter#1145**](https://github.com/HarnessRouter/harnessrouter/pull/1145): fix(memory): clear hr_title when revising Graphiti record with empty title
- `2027-01-01` — [**eugeniughelbur/obsidian-second-brain#544**](https://github.com/eugeniughelbur/obsidian-second-brain/pull/544): Keep body-prose supersedes inert and scope superseded_by to note path
- `2026-12-30` — [**aurelio-labs/semantic-router#939**](https://github.com/aurelio-labs/semantic-router/pull/939): fix(bm25): avoid NaN on empty docs in encode_documents
- `2026-12-30` — [**ssrajadh/sentrysearch#112**](https://github.com/ssrajadh/sentrysearch/pull/112): fix(search): align dedupe embeddings with sorted hits and guard non-positive limits
- `2026-12-30` — [**bubbuild/bub#478**](https://github.com/bubbuild/bub/pull/478): fix(store): prioritize phrase windows in multi-word fuzzy search
<!-- RECENT_PRS:END -->

[View all merged PRs →](https://github.com/search?q=is%3Apr+is%3Amerged+author%3ATheCaptainUniverse&type=pullrequests)

</details>

### Research & Engineering

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/research-stack-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/research-stack-light.svg" />
  <img alt="Research &amp; Engineering — Algorithms &amp; Research, AI Systems, and Engineering Stack" src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/research-stack-light.svg" width="100%" />
</picture>
