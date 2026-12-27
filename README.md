<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/banner-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/banner-light.svg" />
  <img alt="Captain Universe — Recommender Systems, Information Retrieval, RAG &amp; LLM Agents" src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/main/assets/banner-light.svg" width="100%" />
</picture>

<br />

CS student focused on **Recommender Systems, Information Retrieval, RAG, and LLM Agent Systems**.  
I work on retrieval math, numerical stability, indexing and chunking edge cases, and locally verified upstream bug fixes.

---

### Selected Open-Source Contributions

<!-- MERGED_COUNT:START -->29<!-- MERGED_COUNT:END --> merged upstream pull requests across IR, RAG, RecSys, and LLM agent repositories — browse [all merged PRs](https://github.com/pulls?q=is%3Apr+is%3Amerged+author%3ATheCaptainUniverse) or [open PRs](https://github.com/pulls?q=is%3Apr+is%3Aopen+author%3ATheCaptainUniverse).

| Area | Repository | Merged Fix |
|---|---|---|
| **IR & Search** | [terrier-org/pyterrier](https://github.com/terrier-org/pyterrier) | Preserve right-only queries in the `Concatenate` (`^`) operator ([#696](https://github.com/terrier-org/pyterrier/pull/696)) |
| **IR & Search** | [neuml/txtai](https://github.com/neuml/txtai) | Guard empty scores and non-positive `maxscore` in `Normalize.default` ([#1971](https://github.com/neuml/txtai/pull/1971)) |
| **IR & Search** | [chunkhound/chunkhound](https://github.com/chunkhound/chunkhound) | Preserve non-cosine HNSW metrics across DuckDB compaction in Rust & Python ([#704](https://github.com/chunkhound/chunkhound/pull/704)) |
| **RAG & Memory** | [trustgraph-ai/trustgraph](https://github.com/trustgraph-ai/trustgraph) | Handle special token literals, empty multibyte slices & bounds in `TokenTextSplitter` ([#1436](https://github.com/trustgraph-ai/trustgraph/pull/1436)) |
| **RAG & Memory** | [doobidoo/mcp-memory-service](https://github.com/doobidoo/mcp-memory-service) | Fix inverted knee sign (`x - y`) in DBSCAN k-distance `eps` estimation ([#2317](https://github.com/doobidoo/mcp-memory-service/pull/2317)) |
| **LLM & Agents** | [gptme/gptme](https://github.com/gptme/gptme) | Validate effectiveness arm counters and overflow edge cases before scoring ([#7297](https://github.com/gptme/gptme/pull/7297)) |
| **LLM & Agents** | [SearchSavior/OpenArc](https://github.com/SearchSavior/OpenArc) | Translate Qwen3-Coder boundary token IDs & detect prompt think state for streaming ([#225](https://github.com/SearchSavior/OpenArc/pull/225)) |
| **RecSys & Eval** | [sb-ai-lab/RePlay](https://github.com/sb-ai-lab/RePlay) | Fix NDCG & MAP denominators for duplicate ground-truth items ([#105](https://github.com/sb-ai-lab/RePlay/pull/105) · [`34c8e90`](https://github.com/sb-ai-lab/RePlay/commit/34c8e9001e72bd9aad129b9d8aa5939392f9ae4e)) |
| **RecSys & Eval** | [DataScienceUIBK/Rankify](https://github.com/DataScienceUIBK/Rankify) | Guard generation metrics against empty datasets and empty references ([#144](https://github.com/DataScienceUIBK/Rankify/pull/144)) |
| **RecSys & Eval** | [OpenBMB/UltraEval-Audio](https://github.com/OpenBMB/UltraEval-Audio) | Enforce word boundaries in `ChoicesEval` and `MCQ` answer extraction ([#57](https://github.com/OpenBMB/UltraEval-Audio/pull/57)) |

<details>
<summary><strong>Recent Merged PRs</strong> (auto-updated daily)</summary>

<!-- RECENT_PRS:START -->
- `2026-12-27` — [**gptme/gptme#7297**](https://github.com/gptme/gptme/pull/7297): fix(lessons): validate effectiveness arm counters before scoring
- `2026-12-27` — [**StanislavV01/pdfctx#31**](https://github.com/StanislavV01/pdfctx/pull/31): fix(search,embed): guard non-positive limits and validate provider indices
- `2026-12-26` — [**sirkirby/unifi-mcp#1424**](https://github.com/sirkirby/unifi-mcp/pull/1424): fix(core): ignore non-finite metrics and boolean timestamps in stats_series
- `2026-12-25` — [**MotleyAI/slayer#847**](https://github.com/MotleyAI/slayer/pull/847): fix(search): deduplicate rankings and validate non-negative k in rrf_fuse
- `2026-12-25` — [**DemonDamon/AgenticX#544**](https://github.com/DemonDamon/AgenticX/pull/544): fix(evaluation): enforce 1-to-1 matching in TrajectoryMatcher ANY_ORDER mode
<!-- RECENT_PRS:END -->

</details>

---

### Focus & Stack

- **Algorithms & Research**: Recommender Systems, Generative Retrieval, Hybrid Search, Evaluation Metrics
- **AI Systems**: RAG Pipelines, Vector / HNSW Indexing, Agent Memory, MCP Servers
- **Engineering**: Python, PyTorch, NumPy, DuckDB, FAISS, `uv`, `pytest`, `ruff`

---

### Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/output/github-snake.svg" />
  <img alt="GitHub contribution grid snake animation" src="https://raw.githubusercontent.com/TheCaptainUniverse/TheCaptainUniverse/output/github-snake.svg" width="100%" />
</picture>
