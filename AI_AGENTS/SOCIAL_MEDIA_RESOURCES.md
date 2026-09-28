# Social Media & Research Data Resources

> **Purpose:** Resources for collecting data from social media platforms and for finding research literature. Consult this list before building a custom scraper or searching for related work.

---

## Social Media Data Collection

### 4CAT — Capture and Analysis Toolkit
**URL:** https://4cat.nl/

Open-source research tool for collecting and analysing data from online platforms, developed by the Digital Methods Initiative / OILab at the University of Amsterdam.

- **What it does:** Builds datasets from platforms (e.g. Reddit, Telegram, 4chan, TikTok, Instagram) and runs analysis processors on them — word frequencies, co-occurrence and co-tag networks, timelines, image walls, exports to CSV and to network formats (GEXF) for Gephi.
- **Data capture:** Some sources are collected directly via APIs; others are imported from the companion browser extension **Zeeschuimer**, which records what you browse on platforms such as TikTok and Instagram.
- **How to use:** Self-hosted (Docker install from the GitHub repository) or through an institutional instance.
- **Relevance here:** Building real interaction networks and datasets to compare with simulated social dynamics.

### minet
**URL:** https://github.com/medialab/minet

Web-mining command-line tool and Python library from the médialab at Sciences Po.

- **What it does:** Collects and extracts data from raw web pages and from platforms such as YouTube, Facebook and Media Cloud.
- **Design:** Writes to plain CSV files, so no database is needed. Long-running commands can be resumed if they stop, and the commands can be piped together with standard Unix tools.
- **How to use:** `pip install minet`, then use it from the terminal or import it in Python.

### OSoMe — Observatory on Social Media (Indiana University)
**URL:** https://osome.iu.edu/

Research centre that publishes open-source tools and data for studying social media.

- **Data:** An archive of the Bluesky firehose (every public event on the network) since August 2023, and a Mastodon archive streamed from more than 50 active servers. Both are updated daily.
- **Relevance here:** Large, ready-made datasets from open, decentralised platforms.

### Bluesky (AT Protocol) public API
**URL:** https://docs.bsky.app/

Bluesky runs on an open protocol, and its public data can be read without applying for access.

- **Access:** A public read API (profiles, follows, posts, feeds) and the **firehose**, a real-time stream of all public activity on the network.
- **Existing datasets:** For example, [one-million-bluesky-posts](https://huggingface.co/datasets/bluesky-community/one-million-bluesky-posts) on Hugging Face. Post-level datasets like this one have drawn criticism from Bluesky users, so check the ethics of reusing them.
- **Relevance here:** The easiest current route to a full follower network and interaction data.

---

## Official Platform Research Programs

Most large platforms now give researchers data only through programs you apply to. They usually require an academic affiliation, a written research proposal and often an ethics (IRB) approval.

| Program | Platforms | Key conditions |
|---|---|---|
| [Meta Content Library & API](https://transparency.meta.com/researchtools/meta-content-library) | Facebook, Instagram | Apply through ICPSR (University of Michigan). Open to academic and non-profit researchers. Capped at 500k records per rolling 7 days. Since January 2026 the SOMAR secure data enclave (a controlled computing environment) charges per team per month. |
| [TikTok Research API](https://developers.tiktok.com/products/research-api/) | TikTok | Free for researchers at non-profit academic institutions in eligible regions. Every application is reviewed by hand. |
| [YouTube Researcher Program](https://research.youtube/how-it-works/) | YouTube | Researchers at accredited higher-education institutions. Apply with your institutional email. |
| [Reddit for Researchers](https://support.reddithelp.com/hc/en-us/articles/49381918834964-Reddit-for-Researchers-Program) | Reddit | Accredited university only. Requires a proposal naming the subreddits you want, plus ethics approval. All data must be deleted when the project ends and may not be shared. |

---

## Network Datasets

### SNAP — Stanford Large Network Dataset Collection
**URL:** https://snap.stanford.edu/data/

About 80 real-world network datasets: online social networks, networks with known ("ground-truth") communities, communication and email networks, and citation and collaboration networks. They range from tens of thousands to tens of millions of nodes and edges. The SNAP graph-analysis library (C++ and Python) is available from the same site.

- **Relevance here:** Benchmark networks for running simulations on real network structures.

---

## Research Literature

### dblp — Computer Science Bibliography
**URL:** https://dblp.org/

Open bibliographic database of computer science publications, maintained by Schloss Dagstuhl – Leibniz Center for Informatics.

- **What it does:** Indexes journal articles, conference papers and author profiles across computer science, with curated author disambiguation and venue (conference/journal) listings.
- **Access:** Web search, a public search API (`https://dblp.org/search/publ/api?q=...&format=json`), BibTeX export per entry, and full XML/RDF data dumps.
- **Relevance here:** Finding related work (multi-agent systems, game theory, social network analysis) and exporting citations; its co-authorship data is also a ready-made social network dataset.

### OpenAlex
**URL:** https://openalex.org/

Fully open catalogue of over 250 million scholarly works, linked to their authors, institutions, venues and topics. It succeeded Microsoft Academic Graph, which was shut down in 2021.

- **Access:** A free API that needs no key, plus full database snapshots. The data is openly licensed (effectively CC0).
- **Relevance here:** Literature search across all fields, and citation or collaboration networks at scale.

### Semantic Scholar
**URL:** https://www.semanticscholar.org/

AI-assisted literature search engine from the Allen Institute for AI, covering over 200 million papers in most scientific fields.

- **Access:** A free JSON API for papers, authors, citations and venues. Without a key it allows about 100 requests per 5 minutes; a free API key raises the limit.
- **Relevance here:** Finding related work, following citation trails and getting paper recommendations.
