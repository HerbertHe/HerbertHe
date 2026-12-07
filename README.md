![Herbert He (@HerbertHe), AI Product R&D Engineer — Physics, Hardware, Software, and Product](./assets/engineering.svg)

I build AI products and solve practical problems across the stack, from how users enter and edit text to how agents execute, hand off, and ship work.

**[Résumé](https://resume.ibert.me) · [Email](mailto:hi@ibert.me)** · [Blog](https://ibert.me) · [Ideas](https://idea.ibert.me)

## Engineering case studies

### [canvas-editor](https://github.com/HerbertHe/canvas-editor) · A complete engine for rich-text editing on the web

I'm building canvas-editor to solve web rich-text editing end to end, from multilingual text layout and precise editing to responsive performance in large documents.

When someone edits a line that mixes left-to-right and right-to-left text, the caret has to follow the visual order while deletion acts on the underlying text. I use HarfBuzz and its glyph clusters to connect those behaviors. Explicit font registration and coverage reports help trace missing characters to the font used for layout.

In large documents, one edit could trigger layout work far beyond the changed text. I made the optimized layout bound reflow and reuse position and query data for unchanged lines. Typing and Backspace benefited most in documents with many paragraphs. A single long paragraph still took about 190 ms at the median handler in the published run, which gives me a concrete place to focus further work.

![Paired bars comparing six p50 editing benchmarks. Each pair is scaled to its own baseline, with actual times shown in milliseconds.](./assets/canvas-flow.svg)

[Benchmark setup and limits](https://github.com/HerbertHe/canvas-editor#benchmark) · [Rendering design](https://github.com/HerbertHe/canvas-editor#differences-from-upstream)

### [Hapin](https://github.com/ha-pin) · Kazakh input on a standard keyboard

Hapin makes it practical to type Kazakh on a standard US keyboard. Pinyin-inspired spellings make familiar keys useful across writing systems, but a sequence can admit more than one reading or lose distinctions in the source spelling.

The Rime scheme puts the rules under the user's fingers. The TypeScript toolkit parses letter units before rendering them in the target script, so an app can show the preferred result, inspect alternatives, or reject an ambiguous conversion in strict mode. It preserves whitespace and unknown characters, and keeps legacy segmentation available for existing integrations.

![Hello in Kazakh. Cyrillic сәлем converts to Hapin sxalyem, which converts to Arabic-script Kazakh سالەم.](./assets/hapin-flow.svg)

[Try the Rime input scheme](https://github.com/ha-pin/hapin-arabic) · [Conversion API and examples](https://github.com/ha-pin/hapin-utils#new-api)

### [open-agent-team](https://github.com/HerbertHe/open-agent-team) · An engineering team built from agents

![Start a company with a single sentence. Tasks move down from Admin to Leader to Workers. Test evidence and release proposals move back up. An example task board shows the handoff from assignment to review and approval.](./assets/agent-flow.svg)

I designed Open Agent Team around how an engineering team hands work off. The Admin owns the goal and release decision. A Leader breaks the goal into independent tasks, assigns them, and reviews the results. Workers implement and test in separate Git worktrees based on a pinned revision.

A Worker reports back with the commit, changed files, test evidence, and artifact path. The Leader reviews that handoff and sends a release proposal to the Admin. Those records, along with the final approval and merge commit, make it possible to follow a task in OAT Desktop from assignment through delivery. The coordinator serializes the final Git update and refuses to overwrite a branch that has moved.

[Git review and release workflow](https://github.com/HerbertHe/open-agent-team#git-reviewed-collaboration)

### [iptv-sources](https://github.com/HerbertHe/iptv-sources) · From upstream feeds to a self-updating service

Upstream playlist URLs and program guides change over time. The scheduled build regenerates M3U playlists from multiple feeds and publishes them to GitHub Pages. The same project can be self-hosted with Docker or Node.js, where operators can configure fallback URLs and enable a separate stream checker.

[Browse the playlists](https://m3u.ibert.me/) · [Scheduled build and deploy](https://github.com/HerbertHe/iptv-sources/blob/main/.github/workflows/schedule.yml)

## GitHub activity

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/github-activity.svg">
  <img src="./assets/github-snake.svg" alt="Animated snake collecting the squares from Herbert He's GitHub contribution calendar.">
</picture>

[View commits](https://github.com/search?q=author%3AHerbertHe&type=commits) · [Full contribution history](https://github.com/HerbertHe#year-list-container)

## Background

![B.Sc. in Applied Physics, North University of China. AI helps me explore and test faster, and years of R&D experience help me frame and validate problems. Together, they take products from user needs to reliable delivery. Toolkit: TypeScript, JavaScript, Python, Go, Rust, C, and C++.](./assets/background.svg)

## Contact

[hi@ibert.me](mailto:hi@ibert.me) · [Herbert.He0229@foxmail.com](mailto:Herbert.He0229@foxmail.com) · [Herbert.He0229@gmail.com](mailto:Herbert.He0229@gmail.com)

[Discord](https://discord.gg/uPGhwZyApZ) · [RSS](https://ibert.me/feed.xml) · [Sponsor](https://sponsor.ibert.me)
