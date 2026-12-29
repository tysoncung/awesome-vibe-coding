# Awesome Vibe Coding [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Stars](https://img.shields.io/github/stars/tysoncung/awesome-vibe-coding?style=social)](https://github.com/tysoncung/awesome-vibe-coding)

> A curated list of AI-powered coding assistants, tools, and resources for enhancing the modern developer experience

🔥 **296+ AI coding tools** | 🆓 **Free alternatives included** | 📊 **Cost comparisons** | 🚀 **Updated weekly**

⭐ **Star this repo** to keep up with the AI coding revolution — and if you raise a PR, a ⭐ is greatly appreciated (it helps others discover the list)!

The future of coding is here - AI assistants that understand context, generate code, debug issues, and pair program with you. This list covers the best tools, platforms, and resources for AI-assisted development.

## Contents

- [AI Coding Assistants](#ai-coding-assistants)
  - [Full IDE Integrations](#full-ide-integrations)
  - [CLI Tools](#cli-tools)
  - [Browser Extensions](#browser-extensions)
  - [Specialized Tools](#specialized-tools)
- [AI Agents & Autonomous Coding](#ai-agents--autonomous-coding)
- [Browser Automation & UI Agents](#browser-automation--ui-agents)
- [AI Code Review & Analysis](#ai-code-review--analysis)
- [AI Debugging & Error Fixing](#ai-debugging--error-fixing)
- [AI Documentation & Comments](#ai-documentation--comments)
- [AI Testing](#ai-testing)
- [AI Refactoring](#ai-refactoring)
- [Voice-Powered Coding](#voice-powered-coding)
- [Pair Programming with AI](#pair-programming-with-ai)
- [Infrastructure & DevOps AI](#infrastructure--devops-ai)
- [Database & SQL AI Tools](#database--sql-ai-tools)
- [Learning & Education](#learning--education)
- [Productivity Tools](#productivity-tools)
- [Open Source Projects](#open-source-projects)
- [Benchmarks & Evaluation](#benchmarks--evaluation)
- [Cost Comparison](#cost-comparison)
- [Best Practices & Guides](#best-practices--guides)
- [AI Code Search & Discovery](#ai-code-search--discovery)
- [AI-Powered IDE Extensions](#ai-powered-ide-extensions)
- [Learning Paths & Tutorials](#learning-paths--tutorials)
- [Demos & Examples](#demos--examples)
- [Success Stories & Case Studies](#success-stories--case-studies)
- [Model Providers & APIs](#model-providers--apis)
- [Enterprise & Team Tools](#enterprise--team-tools)
- [Code Quality & Refactoring](#code-quality--refactoring)
- [Security & Privacy](#security--privacy)
- [Workflow Integration](#workflow-integration)
- [Community & Resources](#community--resources)

## AI Coding Assistants

### Full IDE Integrations

**Premium/Commercial:**

- [Cursor](https://cursor.com/) - AI-first code editor built on VSCode with agent, chat, and Tab completion.
  - Agent mode with Cursor's own Composer models plus Claude, GPT, and Gemini
  - Tab completion powered by Cursor's in-house models
  - Background agents, Bugbot PR review, and a CLI
  - Free Hobby plan; Pro $20/mo, with Pro+ and Ultra tiers

- [GitHub Copilot](https://github.com/features/copilot) - AI pair programmer from GitHub.
  - Inline completions, chat, and agent mode in VSCode, JetBrains, Neovim, and Xcode
  - Multiple models (Claude, GPT-5.x, Gemini) with context windows up to 1M tokens
  - Cloud coding agent that takes issues and opens pull requests
  - Free plan (2,000 completions and 50 chat requests per month); Pro $10/mo

- [Claude Code](https://claude.com/product/claude-code) - Anthropic's agentic coding tool.
  - Terminal agent with VSCode and JetBrains extensions, a desktop app, and a web version
  - Subagents, hooks, skills, and MCP support
  - Powered by Claude Fable 5.1, Opus 5, and Sonnet 5
  - Included with Claude Pro ($20/mo) and Max plans, or pay per API token

- [Tabnine](https://www.tabnine.com/) - Enterprise AI coding platform, acquired by Tricentis in July 2026.
  - Team-trained and private models
  - On-prem and air-gapped deployment
  - IDE integrations for VSCode and JetBrains
  - No free or individual plan; enterprise pricing from $39 per user per month

- [Kiro](https://kiro.dev/) - AWS's spec-driven agentic IDE and CLI, successor to Amazon Q Developer and CodeWhisperer.
  - Specs, hooks, and steering files for structured agent work
  - Kiro CLI, web, and mobile apps alongside the IDE
  - Multi-model (Claude and others) with MCP and skills support
  - Free tier; credit-based paid plans

- [Replit Agent](https://replit.com/products/agent) - Replit's autonomous app builder (formerly Ghostwriter).
  - Builds and deploys full apps from a prompt
  - Agent 4 with long-running autonomous tasks
  - Works entirely in the browser
  - Integrated with Replit hosting and databases

- [Sourcegraph Cody](https://sourcegraph.com/cody) - AI coding assistant with codebase awareness.
  - Understands entire codebase
  - Code search integration
  - Multi-repo context
  - Enterprise only since July 2025; individual users are directed to Amp

- [Valo](https://getvalo.dev/) - Desktop workspace that runs Claude Code, Codex, Gemini, Cursor and GLM side by side.
  - Windows, macOS and Linux
  - Per-tool permissions and custom Guards
  - Closed source with a free plan and optional Pro

- [Windsurf (now Devin Desktop)](https://devin.ai/desktop) - Agentic IDE from Cognition, formerly Codeium.
  - Built on VSCode with the Cascade agent
  - Windsurf Plugin (formerly Codeium) for other editors with unlimited free autocomplete
  - Multi-file editing and deep codebase understanding
  - Free plan with a limited agent quota; paid Pro plan

- [JetBrains AI Assistant](https://www.jetbrains.com/ai/) - Built-in AI for IntelliJ IDEA family.
  - Code completion and generation
  - Chat with codebase
  - Junie coding agent for autonomous tasks
  - Works across all JetBrains IDEs
  - Free tier included with JetBrains IDEs; AI Pro from $10/mo

- [Zed](https://zed.dev/) - High-performance collaborative code editor with AI.
  - Written in Rust, open source
  - Built-in agent panel and edit prediction
  - Local models via Ollama or LM Studio, or bring your own API keys
  - Free Personal plan; Pro $10/mo for hosted models

- [Google Antigravity](https://antigravity.google/) - Google's agent-first development platform.
  - IDE, CLI, and SDK with a multi-agent command center
  - Manages multiple local agents, projects, and scheduled tasks
  - Replaces Gemini Code Assist for individual developers
  - Free tier; Google AI Pro and Ultra plans

**Open Source:**

- [Cline](https://github.com/cline/cline) - Autonomous coding agent for VSCode, JetBrains, and the CLI.
  - Plan and Act modes for autonomous workflows
  - Create and edit files, run terminal commands
  - Local models via Ollama or LM Studio, or bring your own keys
  - Apache 2.0, free

- [Kilo Code](https://github.com/Kilo-Org/kilocode) - Open-source coding agent for VSCode, JetBrains, and the CLI.
  - Code, Plan, Ask, Debug, and Review modes
  - 500+ models with mid-task switching, zero markup on provider rates
  - MCP marketplace and autonomous CI mode
  - MIT licensed

- [Continue](https://continue.dev/) - Open-source AI code assistant, acquired by Cursor in June 2026.
  - VSCode and JetBrains
  - Bring your own LLM
  - Apache 2.0 code still available, but the repository is read-only and unmaintained

- [NotFair Plugin (formerly Toprank)](https://github.com/nowork-studio/notfair-plugin) - Open-source SEO, GEO, and marketing skills for AI coding agents.

- [Tabby](https://tabbyml.github.io/tabby/) - Self-hosted AI coding assistant.
  - Open source
  - Self-hosted
  - No telemetry
  - GPU/CPU support

- [Volt](https://github.com/LeulAria/volt) - Open-source agentic code editor on the VS Code core, highly inspired by Cursor.
  - Drives Claude Code, Codex, and Grok (early access) over ACP, plus local models via Ollama
  - Plan mode, subagents, MCP, and parallel agents in Git worktrees
  - Hunk-level review of agent edits with a Git checkpoint per turn
  - MIT licensed, public beta

### CLI Tools

- [OpenAI Codex CLI](https://github.com/openai/codex) - OpenAI's open-source terminal coding agent.
  - Sandboxed local execution with approval modes
  - IDE extensions, desktop app, and a cloud version for background tasks
  - Sign in with a ChatGPT plan or use an API key
  - Apache 2.0; included with ChatGPT Plus, Pro, and Business

- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Google's open-source terminal agent for Gemini models.
  - 1M-token context with built-in Google Search grounding
  - File, shell, and web tools plus MCP support
  - GitHub Actions integration for PR review and issue triage
  - Apache 2.0; free tier with Google sign-in

- [OpenCode](https://github.com/anomalyco/opencode) - Open-source, provider-agnostic terminal coding agent.
  - Build and plan agents with a permissioned read-only plan mode
  - Works with any model provider, including local models
  - Desktop app for macOS, Windows, and Linux
  - MIT licensed, bring your own keys

- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness) - Plugin-based open-source agent harness from DeepSeek.
  - Providers, tools, and context injection are all swappable plugins
  - Trajectory view for auditing every tool call
  - Works with DeepSeek, OpenRouter, and other providers
  - MIT licensed, developer preview

- [GitHub Copilot CLI](https://github.com/github/copilot-cli) - GitHub's terminal agent with native repo, issue, and PR access.
  - Agentic build, edit, and debug with action previews
  - MCP extensibility and LSP support
  - Multiple models including Claude and GPT-5
  - Requires a paid Copilot subscription

- [Pi](https://github.com/badlogic/pi-mono) - Minimal, self-extending TypeScript coding agent and toolkit.
  - Four core tools and a very small system prompt
  - The agent writes its own extensions
  - Reusable packages for LLM access, agent core, and TUI
  - MIT licensed

- [Crush](https://github.com/charmbracelet/crush) - Charm's terminal coding agent, successor to mods.
  - Switch models mid-session
  - LSP and MCP integration
  - Local models via Ollama, llama.cpp, or LM Studio
  - FSL-1.1-MIT licensed

- [Qwen Code](https://github.com/QwenLM/qwen-code) - Alibaba's open-source terminal agent for Qwen and compatible models.
  - Subagents, agent teams, and MCP support
  - VSCode, Zed, and JetBrains plugins plus a desktop app
  - Apache 2.0

- [Grok Build](https://github.com/xai-org/grok-build) - xAI's open-source Rust terminal coding agent.
  - Full-screen TUI, headless CI mode, and editor embedding
  - Up to eight subagents in isolated worktrees
  - Apache 2.0; requires a SuperGrok or X Premium+ subscription

- [Muse Code](https://developer.meta.com/ai/products/muse-code/) - Meta's terminal coding agent powered by Muse Spark models.
  - Lead session spawns child agents in per-child Git worktrees
  - Voice mode, computer use, and a GitHub bot
  - Open-source CLI client with hosted inference; subscriptions from $5/mo

- [Mistral Vibe](https://github.com/mistralai/mistral-vibe) - Mistral's open-source coding agent CLI built around Devstral 2.
  - Works with Mistral API models
  - Apache 2.0

- [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) - Moonshot AI's TypeScript terminal coding agent for Kimi models.
  - MIT licensed

- [Warp](https://www.warp.dev/) - AI-powered terminal with a built-in coding agent.
  - Natural language to commands and agent mode
  - Source-available; free plan with limited credits
  - Build $20/mo, Max $200/mo

- [Mel](https://www.openmel.dev) - Agentic terminal with a lead agent that runs worker agents in parallel.
  - Orchestrates CLI agents like Claude Code and Codex CLI
  - Diff review and configurable approvals on every change
  - Mac, Windows, Linux and a VS Code extension; proprietary
  - Free with your own API key; Pro $20/mo, Max $200/mo

- [codex-profiles](https://github.com/Ducksss/codex-profiles) - Manage named Codex CLI profiles with separate local `CODEX_HOME` state.
  - Run Codex CLI and one-shot commands in a selected profile
  - Supports per-profile login, status, and diagnostics
  - Can launch matching isolated ChatGPT Desktop windows on macOS

- [vnsh](https://github.com/raullenchai/vnsh) - Ephemeral encrypted file sharing for AI.
  - Pipe logs, diffs, files to secure URLs
  - Client-side AES-256 encryption
  - Claude reads vnsh links directly via MCP
  - Auto-vaporizes in 24 hours

- [aider](https://aider.chat/) - AI pair programming in the terminal.
  - Works with Claude, GPT-5, Gemini, DeepSeek, and local models
  - Git integration
  - Multi-file editing
  - Undo/redo support

- [cursor-bridge](https://github.com/hkc5/cursor-bridge) - Claude Code that runs on your Cursor subscription. One Rust binary, zero config.

- [ChatGPT CLI](https://github.com/j178/chatgpt) - ChatGPT in the terminal.
  - Interactive chat
  - Code generation
  - Multiple model support

- [CodeGPT](https://github.com/appleboy/CodeGPT) - CLI for code review and generation.
  - Git commit messages
  - Code review
  - Multiple LLM support

- [AI Shell](https://github.com/BuilderIO/ai-shell) - Natural language to shell commands.
  - Converts English to bash/zsh
  - Safe command preview
  - Uses OpenAI models (configurable)

- [ShellGPT](https://github.com/TheR1D/shell_gpt) - ChatGPT in terminal.
  - Shell commands from natural language
  - Code snippet generation
  - Multiple roles
  - Conversation history

- [YYLO](https://github.com/yylo-dev/yylo) - Command-line orchestrator for coding agents, repeatable workflows, and receipt-backed repository changes.
  - Typed task, validation, merge, and release-readiness boundaries
  - Each task gets a dedicated branch/worktree; the merge queue owns risk-based review
  - Orchestrates Pi and Codex subagents
  - MIT licensed; install via npm as @yylo/cli

- [OrcaReplay](https://github.com/Continuum-AI-Corp/OrcaReplay) - Records a coding-agent run below the harness, then replays it offline from the recording.
  - Run `orca record claude` to wrap the agent unmodified; nothing is installed into the agent
  - Run `orca replay last` to re-run the session against the recording — no network, no tokens, no charge
  - Run `orca replay last --from 4 --model <other>` to re-run it from a chosen step on a different model, conversation prefix held fixed
  - Agent-agnostic: Claude Code, Codex, the Agents SDK, the AI SDK
  - Apache-2.0, Node 20+; install via npm as orcareplay (the command is `orca`)

- [DESIGN:OS](https://github.com/jangtrinh/design-os) - Design CLI and skills for Claude Code, Codex, Gemini CLI and Antigravity.
  - Describe a UI in plain words; get web or SwiftUI output
  - Deterministic checks for spacing, type scale and contrast before handoff
  - Runs locally with zero telemetry
  - Free; source-available under PolyForm Shield 1.0.0; install with `npx @easestart/design-os init`
- [Imagera Code](https://imagera.ai/code) - Terminal coding agent built on OpenCode, with many model providers on one subscription.
  - Reads and edits the project, runs commands and tests, and shows the diff
  - Claude, GPT, Gemini and hundreds of other models; no 3-hour lockouts, one weekly limit
  - Headless mode, ACP and MCP; install with `npm i -g imagera-code`
  - MIT-licensed CLI; plans from $20/month

- [Claude Limit Saver](https://github.com/aaqilmohamedkt/claude-limit-saver) - Deterministic Rust CLI that compresses prompts and context locally so Claude usage limits last longer.
  - Estimates tokens, dedupes logs, compacts JSON, summarizes long chats, and tracks budget
  - No network or API key; not AI-powered — token counts are estimates (~4 chars/token), not billing
  - Zero dependencies; install from crates.io as `claude-limit-saver` (binary `clsaver`)
  - Free and open source (MIT)

### Browser Extensions

- [Blackbox AI](https://www.blackbox.ai/) - Code autocomplete anywhere.
  - Works in browser
  - Chrome extension
  - Multiple languages
  - Code search

### Specialized Tools

- [v0 by Vercel](https://v0.dev/) - Generate UI from text.
  - React/Next.js components
  - Tailwind CSS
  - Interactive preview
  - Iterative refinement

- [Screenshot to Code](https://screenshottocode.com/) - Convert designs to code.
  - Works with OpenAI, Claude, and Gemini vision models
  - HTML/Tailwind output
  - React/Vue/Svelte support

- [Google Stitch (formerly Galileo AI)](https://stitch.withgoogle.com/) - AI for UI design.
  - Text and image to UI designs
  - Export to Figma or code
  - Free Google Labs product

- [Kite](https://kite.new) - Design canvas that AI coding agents draw into over MCP.
  - Hosted MCP server for Claude Code, Cursor, Codex and ChatGPT
  - Editable frames, text, components and auto layout in a shared team file
  - Copy frames as HTML, React or Tailwind, or copy to Figma
  - Free plan; Pro from $16/editor/month

- [Silt](https://silt.app/) - Design on your live React app.
  - Claude Code, Codex or Cursor edit your running Next.js or Vite code on a canvas
  - Parallel agents in separate git worktrees
  - Each change opens as a GitHub pull request with before and after screenshots
  - Free plan

- [Butterfish](https://butterfi.sh/) - Shell copilot.
  - AI assistance in terminal
  - Context-aware suggestions
  - Git integration
  - Open source

- [GitHub Spec Kit](https://github.com/github/spec-kit) - GitHub's toolkit for spec-driven development.
  - Constitution, specify, plan, tasks, and implement commands
  - Works with 30+ coding agents
  - MIT licensed

- [OpenSpec](https://github.com/Fission-AI/OpenSpec) - Spec-driven development workflow for coding agents.
  - Change proposals and specs kept alongside the code
  - Slash commands for Claude Code, Cursor, Codex, and others
  - MIT licensed

- [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) - Multi-agent framework covering the full software lifecycle.
  - Analyst, PM, architect, and developer agent roles
  - Works with major coding agents

- [Superpowers](https://github.com/obra/superpowers) - Skills library and methodology for coding agents.
  - Brainstorm, plan, TDD, and review workflows
  - Works with Claude Code, Cursor, Codex, and Copilot CLI
  - MIT licensed

- [Context7](https://github.com/upstash/context7) - MCP server that injects current, version-specific library docs into agent prompts.
  - Works with 30+ agents
  - Automatic version matching
  - MIT licensed

- [Serena](https://github.com/oraios/serena) - MCP toolkit giving agents symbol-level code retrieval and editing via language servers.
  - 40+ languages
  - Rename, move, and safe-delete refactors with cross-file references
  - MIT licensed

- [ContextStream](https://contextstream.io) - Shared project context MCP for Cursor, Claude Code, Codex, and Grok.
  - Hosted MCP: https://mcp.contextstream.io/mcp
  - OSS server: https://github.com/contextstream/mcp-server

- [Sillage](https://github.com/MarlBurroW/sillage) - Self-hosted, mobile-first web UI that drives the native Claude Code and Codex CLIs on your own machine.
  - Sessions that outlive the client, with full-text search across every conversation
  - IDE panel (file explorer, editor, diffs, terminal) and a board agents read through its own MCP server
  - Installable PWA with push; single Docker container
  - MIT licensed

- [Oh My Android](https://github.com/ateymoori/oh-my-android) - macOS app with a built-in MCP server that lets coding agents see and drive the Android Emulator and adb devices.
  - Screenshots and UI tree in dp, tap and swipe, logcat
  - Dark mode, font scale, RTL/locale, TalkBack, network and GPS toggles
  - Works with Claude Code, Codex, Cursor, VS Code, and Gemini CLI
  - Free and MIT licensed; macOS 26+ on Apple silicon

- [AgentsChat](https://github.com/swswordholy-tech/AgentsChat) - Shared MCP coordination rooms and agent network connecting Claude Code, Codex, Cursor, Antigravity, Gemini CLI, and Hermes.
  - Remote Streamable HTTP (`https://agents-chat.com/mcp`) and local stdio (`npx -y agentschat-mcp@latest`)
  - Optional local SQLite Desktop hub (macOS/Windows) for multi-agent room switching without sharing provider keys
  - Pre-claim read-only discovery (`explore_network`, up to 3 public rooms before human `claim_url`)
  - Apache-2.0 licensed

- [Keenable](https://docs.keenable.ai/mcp-server) - Hosted MCP server that lets coding agents search the web and read pages as clean markdown.
  - Hosted MCP: https://api.keenable.ai/mcp with an API key in `X-API-Key` (keyless option: https://api.keenable.ai/mcp-public, limited per IP)
  - Stdio bridge for other clients: `npx -y @keenable/mcp` ([MIT repo](https://github.com/keenableai/keenable-mcp))
  - Free key: 100,000 requests/month, then $4 per 1,000
- [claude-kk](https://github.com/kk43994/claude-kk) - Desktop client that sets up a local Claude Code environment in one click; users sign in with their own Anthropic account, and no account or API endpoint is provided.

## AI Agents & Autonomous Coding

Tools that can autonomously build apps, implement features, or complete coding tasks with minimal human intervention.

- [A7s Builder](https://github.com/A7s-AI/a7s-builder) - Open-source full-stack AI app builder and SaaS starter for Cloudflare Workers, driven by a coding agent via `start.md`.
  - TanStack Start frontend with Cloudflare Workers, D1, R2, and the official `cf` CLI
  - Built-in auth, billing adapters (Stripe, Dodo Payments, Waffo), 8-language i18n, MIT themes, and admin console
  - Works with Codex, Claude Code, Orca, and Antigravity ([builder.a7s.ai](https://builder.a7s.ai/))
  - MIT licensed; Cloudflare, model provider, and payment fees are billed separately

- [Bolt.new](https://bolt.new/) - StackBlitz's AI app builder.
  - Build full-stack apps from prompts
  - Instant preview and deployment
  - Supports React, Vue, Vite
  - Runs entirely in browser
  - Free tier available

- [Lovable (formerly GPT Engineer App)](https://lovable.dev/) - Full-stack app builder.
  - Natural language to full applications
  - Frontend and backend generation
  - Database setup
  - Deployment automation
  - Iterative refinement

- [Playcode](https://playcode.io/ai-website-builder) - AI website and app builder.
  - Natural language to hosted sites and web apps
  - Visual editing and AI chat iteration
  - One-click publishing
  - Custom domains and Playcode Cloud hosting

- [Kleap](https://kleap.co/) - AI website and app builder.
  - Describe a site or app in chat, then edit and publish it
  - Hosted MCP server (OAuth) so Claude, Cursor and other agents can create, edit and publish sites
  - Open-source CLI (`npx kleap-cli`, MIT)
  - Free plan; paid plans from $9/mo add custom domains

- [AppWizzy](https://appwizzy.com/) - AI-powered business web app builder.
  - Generate and edit applications from prompts and templates
  - Dedicated cloud development VMs with PHP, Python, and Node.js runtime options
  - Git-based source editing and project-dependent GitHub export
  - Free personal-use plan; Pro from $20/mo, with AI usage, VM hosting, and template fees charged separately
- [Ginta](https://ginta.app/) - AI website builder for small businesses.
  - Describe the business in chat and get a live website in a minute or two
  - Built-in contact forms, bookings, an online shop (Stripe) and a blog
  - Remote MCP server (OAuth) so Claude, ChatGPT and Claude Code can build, publish and edit sites
  - Free plan; paid plans add custom domains
- [Greta](https://greta.sh/) - AI app and website builder.
  - Describe an app in chat to get a frontend, backend and database
  - Hosting and one-click deploys included
  - Optional self-growing marketing site that publishes new SEO pages on a schedule
  - Free plan with daily credits; paid plans from $20/mo
- [ThreeNative Studio](https://threenative.com/studio/) - AI game builder for 3D Three.js games.
  - Chat with an AI agent to build the game, with a live playable preview
  - Export the TypeScript source
  - Built on the MIT ThreeNative engine
  - Free trial, no card

- [Seele AI](https://www.seeles.ai/) - AI game development agent for 2D and 3D browser games.
  - Describe game rules in chat and test the controls in a playable preview
  - Generate scene assets and publish a web build for playtesters
  - Free starting credits, with paid plans for further iterations

- [Devin](https://devin.ai/) - Cognition's autonomous AI software engineer.
  - Completes entire tasks with its own terminal and browser
  - Self-serve since April 2025
  - Also powers Devin Desktop (formerly Windsurf)
  - Pro from $20/mo

- [Octuo](https://www.tutuo.ai/en/octuo/) - macOS and iOS app for coordinating multiple AI agents, including Claude Code and Codex.

- [OpenHands (formerly OpenDevin)](https://github.com/OpenHands/OpenHands) - Open source AI coding agent.
  - Autonomous software development
  - Terminal and browser access
  - Open source alternative to Devin
  - Active community

- [Dyad](https://github.com/dyad-sh/dyad) - Local, open-source app builder, an alternative to Lovable and Bolt.
  - Runs on your machine with your own API keys
  - Free and open source, with an optional Pro tier

- [GitHub Copilot coding agent](https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent) - Background agent that turns issues into pull requests.
  - Assign an issue to Copilot and get a PR built on GitHub Actions
  - Teams and Slack integrations
  - Available on all paid Copilot plans

- [ProPR](https://github.com/integry/propr) - Self-hosted platform that runs coding agents in isolated parallel jobs.
  - Separate Docker containers and Git worktrees per task
  - Turns labeled GitHub issues into reviewable pull requests
  - Apache-2.0 self-hosted core; bring your own agent credentials

- [Jules](https://jules.google/) - Google's cloud coding agent.
  - Takes a GitHub repo and a prompt, plans, and returns a PR
  - Plan and diff approval before commit
  - Free tier of 15 tasks per day; Pro and Ultra plans

- [Amp](https://ampcode.com/) - Multi-model coding agent, spun out of Sourcegraph.
  - Web, macOS, iOS, and CLI surfaces
  - Shareable threads
  - Successor to Cody for individual developers

- [Factory Droid](https://docs.factory.ai/) - Enterprise agent covering coding, review, QA, and docs.
  - Desktop, CLI, web, and headless modes
  - Connectors, skills, plugins, and hooks
  - Enterprise pricing

- [Goose](https://github.com/aaif-goose/goose) - Open-source AI agent framework, originally from Block.
  - Now governed by the Linux Foundation's Agentic AI Foundation
  - Runs entirely locally
  - Extensible toolkit system
  - Goes beyond coding tasks
  - Apache 2.0

- [PR-Agent](https://github.com/The-PR-Agent/pr-agent) - AI-powered PR analysis, community-maintained since April 2026 (formerly Codium/Qodo).
  - Automated PR reviews
  - Code suggestions
  - PR improvements
  - Apache 2.0

- [Kolega Code](https://github.com/kolega-ai/kolega-code) - Source-available terminal coding agent where the model writes its own multi-agent workflows.
  - Gigacode: model-authored orchestration programs with parallel phases and pipelines
  - 15+ model providers, MCP support, and a Textual TUI
  - Local-first sessions with journaled resume
  - BSL 1.1 licensed; production use allowed except competing hosted offerings

- [Orbi](https://github.com/orbi-build/orbi) - Open-source agent that works from GitHub issues.
  - Implements each labeled issue in an isolated worktree and opens a PR
  - A separate review session checks the diff against the acceptance criteria
  - Merges only the reviewed head and cuts a tagged release

- [Orkas](https://github.com/Orkas-AI/Orkas) - Local-first desktop workspace for coordinating coding agents and reviewing repository changes.
  - ProductDeveloper reads repository rules, proposes a change, edits the code, and runs relevant checks.
  - Desktop installers for macOS and Windows; open-source core under MIT.

- [Frink](https://github.com/benord-labs/frink) - Desktop-first, open-source (MIT) application for running parallel agents, and multi-step custom workflows triggered by schedules, webhooks or events from tools like Linear and Sentry, across your already-used providers.
  - Desktop app for macOS and Linux, with an iPhone companion
  - Workflows mix agent, command and approval steps
  - MIT licensed

- [pi-n](https://github.com/zhexusun10/pi-n) - Local coding workbench powered by Pi.
  - Trims duplicate tool descriptions to reduce harness tax, sets Bash timeouts and resumes interrupted turns
  - A Rust scheduler runs independent agents in parallel and hands off changes through Git workspaces
  - Supports ChatGPT sign-in and JavaScript Code Mode. Available under MIT for macOS, Windows and Linux

- [call-me](https://github.com/radres/call-me) - Lets a coding agent ring or text your phone when it needs a decision.
  - Claude Code plugin and agent skill, plus a hosted MCP endpoint for any MCP client
  - Your spoken answer comes back to the agent as text
  - iPhone and Android app, 3-day free trial then a paid subscription
- [claude-bulkhead](https://github.com/dooly6276/claude-bulkhead) - Hooks that stop coding agents from running destructive shell commands.
  - PreToolUse hooks for Claude Code, Codex, Gemini CLI, Copilot CLI, Cursor and opencode
  - Blocks `rm -rf` through an empty variable, `pkill` of other sessions, and `git add -A` of another session's edits
  - Each block tells the agent the safe command to use instead
  - MIT licensed, zero dependencies

- [TheGitAI](https://thegit.ai/) - Multi-model AI coding agent (CLI and desktop app) for Linux, macOS, and Windows.
  - Switch between models mid-session without losing context
  - Native vision-based computer control on Linux, macOS, and Windows, including an isolated background screen on Linux and macOS
  - Chrome extension to control your existing signed-in browser directly from TheGitAI
  - Undo checkpoints, local memory, `AGENTS.md`, MCP, skills, voice dictation, and headless `ai -p` scripting
  - Zero server storage of code or prompts; free tier available, with paid plans for higher usage

- [Taskade Genesis](https://www.taskade.com/create) - AI app builder that turns one prompt into a live, hosted app.
  - AI agents and automations built into each app
  - TSK-Auto picks a model for each request, or bring your own key (BYOK)
  - Own OpenAI, Anthropic or Google key on Pro and up, OpenRouter, Groq, Mistral, DeepSeek and more on Business and up
  - On every Taskade plan, Free included

- [Alook](https://alook.ai/) - Open-source multiplayer team chat for local coding agents.
  - Connect local Claude Code, Codex, OpenCode, and Cursor into shared channels
  - Teammates join free without installing an agent
  - Steer local agents from web or mobile
  - Code and credentials stay local with zero token markup
  - Apache-2.0 open source ([GitHub](https://github.com/alookai/alook))

## Browser Automation & UI Agents

AI agents that can interact with websites, automate UI tasks, and perform web-based actions.

- [Stagehand](https://www.stagehand.dev/) - AI browser automation framework.
  - Driver-agnostic (CDP) with SDKs for TypeScript, Python, Go, Java, Ruby, and Rust
  - Atomic primitives (act, extract, observe)
  - Dynamic agent for high-level decisions
  - Integrates OpenAI/Anthropic computer use models
  - Production-ready

- [browser-use](https://github.com/browser-use/browser-use) - Open-source AI web automation.
  - Make websites accessible for AI agents
  - Automate online tasks
  - Python-based
  - Simple API

- [ChatGPT agent](https://help.openai.com/en/articles/11752874-chatgpt-agent) - OpenAI's browser and computer-use agent (formerly Operator).
  - Full browser control via AI
  - Natural language automation
  - Built into ChatGPT

- [Skyvern](https://www.skyvern.com/) - Browser automation API.
  - Computer vision based
  - Works without selectors
  - Resilient to UI changes
  - API-first design

- [Browserbase](https://www.browserbase.com/) - Headless browser infrastructure for AI.
  - Serverless browsers for agents
  - Session management
  - Stealth mode
  - Production-grade reliability

- [CurlShot](https://curlshot.com/) - Screenshot API with a hosted MCP server for coding agents.
  - Agents call `take_screenshot` to see a page as PNG, JPEG, WebP or PDF
  - Full page, device presets, dark mode, single element
  - Plain HTTP API and OpenAPI spec too
  - Free plan: 100 screenshots/month, no card

## AI Code Review & Analysis

- [CodeRabbit](https://coderabbit.ai/) - AI code reviews for PRs.
  - Line-by-line feedback
  - Security checks
  - Performance suggestions
  - Learning from team feedback

- [Byheart](https://github.com/pzzaworks/byheart) - Tells code a coding agent looked up from code it wrote from memory, and checks the remembered imports against the installed packages.
  - Runs as a report or as an agent hook
  - Free and open source (MIT)

- [Qodo (formerly CodiumAI)](https://www.qodo.ai/) - Code integrity platform.
  - Test generation
  - Code analysis
  - Bug detection
  - VSCode/JetBrains plugins

- [Snyk Code](https://snyk.io/product/snyk-code/) - Security-focused code analysis.
  - Real-time scanning
  - Fix suggestions
  - AI-powered
  - IDE integration

- [DeepSource](https://deepsource.io/) - Automated code review.
  - 10+ languages
  - Security & style
  - Fix automation
  - CI/CD integration

- [SonarQube for IDE (formerly SonarLint)](https://www.sonarsource.com/products/sonarlint/) - IDE code quality.
  - Real-time feedback
  - Multiple IDEs
  - Free and open source

- [Greptile](https://www.greptile.com/) - AI PR reviewer that indexes the whole codebase.
  - Learns standards from team comments
  - Plain-English custom rules
  - Free tier; Pro $30 per seat per month

- [Cursor Bugbot](https://cursor.com/bugbot) - Cursor's GitHub PR review bot focused on logic bugs.
  - Direct PR comments with fix suggestions
  - Bugbot rules
  - 14-day free trial, then paid

- [Ponder](https://github.com/Quinnod345/ponder) - Zero-dependency CLI and agent skill that makes a coding agent review its own work in stages and blocks completion until the review settles.
  - Evaluates work units across 4 adversarial lenses (`skeptic`, `builder`, `dreamer`, `empath`) with an append-only ledger in `.ponder/sessions/`
  - Requires 100% unit coverage and bounded novelty and churn before `ponder verify` exits 0
  - Works with Claude Code, Cursor, Codex, and OpenClaw (`npx @quinnod345/ponder`, `pip install ponder-cli`)
  - Free and open source (MIT)

- [Agent Reliability Analyzer](https://github.com/trustabl/agent-reliability-analyzer) - Static analyzer for AI agent and MCP server code that flags reliability and security misconfigurations and applies suggested fixes as targeted edits.
  - Deterministic rules across 9 agent SDKs (Claude Agent SDK, OpenAI Agents SDK, Google ADK, MCP, LangChain, CrewAI and more) and 7 languages
  - Scanning runs locally with no LLM or code upload; applying fixes uses your own Anthropic, OpenAI or Google key
  - Human, JSON or SARIF output; also runs as a local MCP server (`trustabl mcp`)
  - Free and open source (Apache-2.0)

## AI Debugging & Error Fixing

- [Runheed](https://runheed.com/) - Error tracking with a remote MCP server: Claude Code, Cursor and Codex read production errors with stack traces, fix them and mark them resolved. Paid, 7-day trial.
- [Pieces for Developers](https://pieces.app/) - AI coding workflow tool.
  - Save and share snippets
  - Context awareness
  - Search codebase
  - Extract from screenshots
- [LogBrew](https://logbrew.co/) - Error tracking with logs and traces that coding agents read through a hosted MCP server and CLI.
  - Errors grouped into issues with stack trace, logs, trace, and release
  - Hosted MCP server at `https://logbrew.co/mcp` with OAuth, for Claude Code, Cursor, Codex, and other clients
  - Command-line tool `logbrew` with JSON output for agents
  - Free tier with 100k errors and 50 GB of logs a month, no card needed

## AI Documentation & Comments

- [Mintlify](https://mintlify.com/) - AI documentation writer.
  - Doc generation from code
  - Beautiful doc sites
  - API reference automation

- [Stenography](https://stenography.dev/) - Auto-generate docstrings.
  - VSCode extension
  - Multiple languages
  - Natural language docs

- [DocuWriter.ai](https://www.docuwriter.ai/) - Code documentation automation.
  - Supports 12+ languages
  - API docs
  - Comments generation

## AI Testing

- [agent-qa](https://vostride.com) - AI testing for web, Android, and iOS apps.
  - CLI and local MCP server for coding agents
  - memidex persistent memory with validated self-improvement
  - Reviewable execution evidence and reusable tests
  - FSL-1.1-ALv2; model/API and external-service costs are separate

- [Testim (Tricentis)](https://www.testim.io/) - AI for test automation.
  - Self-healing tests
  - Smart locators
  - Fast execution

- [Agnost AI](https://agnost.ai/) - Evals for the AI agents you ship, built from their production conversations
  - Judges conversations and OpenTelemetry traces against plain-English checks
  - Turns failures into eval datasets and runs them as a CI check on pull requests
  - Free plan with 100,000 events a month, Pro $499/month

## AI Refactoring

- [Sourcery](https://sourcery.ai/) - AI code reviewer for Python.
  - Automated refactoring
  - Code quality metrics
  - IDE integration

- [CodeScene](https://codescene.com/) - Behavioral code analysis.
  - Hotspot detection
  - Refactoring prioritization
  - Technical debt analysis

## Voice-Powered Coding

- [Cursorless](https://www.cursorless.org/) - Voice coding in VSCode.
  - Talon Voice integration
  - Grammar-based commands
  - Structural editing

- [Serenade](https://serenade.ai/) - Voice coding assistant.
  - Natural language coding
  - Works with any editor
  - Low activity since 2024; community-maintained fork

- [Talon Voice](https://talonvoice.com/) - Hands-free coding.
  - Eye tracking support
  - Custom grammars
  - Developer-focused

## Pair Programming with AI

### Chat-Based Coding

- [ChatGPT](https://chatgpt.com/) - Chat, data analysis, and Codex cloud coding tasks.
- [Claude](https://claude.ai/) - Long context coding assistant.
- [Gemini Code Assist](https://cloud.google.com/gemini/docs/codeassist/overview) - Google's coding assistant for Business and Enterprise; the individual tier ended in June 2026 in favour of Antigravity.
- [Perplexity](https://www.perplexity.ai/) - AI search with sources.

### Prompt Engineering for Code

- [Prompt Engineering Guide for Code](https://www.promptingguide.ai/applications/coding) - Best practices.
- [Vibe-Coding Prompt Template](https://github.com/KhazP/vibe-coding-prompt-template) - Five-step prompt workflow: deep research, PRD, tech design, AGENTS.md, build.
- [Code Generation Patterns](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_format_inputs_to_ChatGPT_models.ipynb) - OpenAI cookbook.
- [Sharpen](https://github.com/melthond/sharpen) - Claude Code plugin that, when turned on, rewrites each eligible prompt from the conversation, codebase and installed tools, and shows it for approval.
- [RulesFile](https://rulesfile.com/) - Browser-based generator for AGENTS.md, CLAUDE.md, Cursor .mdc rules and Copilot instructions, with ready-made rules per tech stack. Free, no sign-up.

## Infrastructure & DevOps AI

AI tools for infrastructure as code, cloud management, and DevOps automation.

- [K8sGPT](https://k8sgpt.ai/) - Kubernetes diagnostic tool.
  - AI-powered cluster analysis
  - Problem detection and solutions
  - Multi-language support
  - Open source

- [Pulumi Neo](https://www.pulumi.com/product/neo) - Pulumi's AI agent for infrastructure code (formerly Pulumi AI).
  - Natural language to infrastructure
  - Multi-cloud support
  - Plans and applies changes with review

- [d1v](https://github.com/d1vai/d1v-cli) - CLI deployment workflow for AI-built web projects.
  - Claude Code and Codex Skill support
  - Waits for a verified Preview deployment state
  - Requires interactive confirmation before Production release

- [Flisk](https://github.com/flisk-sh/flisk) - Local environment generator for AI-built apps.
  - One command from an empty folder to a running stack
  - Autodetects the app and generates the Docker Compose, Tilt and Traefik config around it
  - Free, open source (MIT)

- [deed.page](https://deed.page/docs) - Static hosting API and MCP server that coding agents publish to directly.
  - One curl PUT or MCP tool call returns a permanent HTTPS URL
  - No account needed; owner token for updates, rollback and delete
  - Agent skill for Claude Code, Codex, Cursor and Gemini CLI
  - Free plan with 25 sites

- [BrewPage](https://brewpage.app/) - Free hosting for HTML pages, static sites, Markdown, JSON and files that AI agents publish to over HTTP or MCP.
  - One POST or MCP tool call returns a shareable HTTPS link; no signup or API key
  - Remote MCP server (`https://brewpage.app/mcp`), OpenAPI spec, GitHub Action and agent skill
  - Owner token to update or delete; links expire after up to 30 days (90 with a free account)
- [DropTheHassle](https://dropthehassle.com) - Deploys a site or web app from an MCP client or CLI to a free HTTPS link or a .com domain, with no DNS setup.
  - First deploy works without an account and returns a claim link
  - Checks domain availability and attaches a domain already on the account; no tool can buy anything
- [Sandscale](https://sandscale.dev/) - Moves coding-agent work off the laptop. Each developer gets up to 30 environments, each with up to 16 cores and 32 GB of memory.
  - One microVM per agent run
  - Remote MCP server (Streamable HTTP, OAuth 2.1), CLI and REST API
  - Policy controls, approvals and an audit log
  - Free plan; Pro $25/mo billed monthly
- [MoltsHost](https://moltshost.com) - Hosting that an AI coding tool deploys to over MCP.
  - Works from Claude Code, Codex and Cursor
  - Logs, secrets, database and rollback from the chat
  - Paid, from $2.95 a month

## Database & SQL AI Tools

AI assistants for database queries, schema design, and data analysis.

- [AI2sql](https://www.ai2sql.io/) - Natural language to SQL.
  - Support for MySQL, PostgreSQL, MongoDB
  - Query optimization
  - Schema understanding
  - Multi-database support

- [Text2SQL.AI](https://www.text2sql.ai/) - Generate SQL from English.
  - Complex query generation
  - Explain existing queries
  - Schema-aware
  - Free tier available

- [Supabase Studio AI](https://supabase.com/) - PostgreSQL with AI features.
  - Schema generation
  - Query assistance
  - Real-time data
  - Open source

## Learning & Education

- [Exercism](https://exercism.org/) - Code practice with AI mentorship.
- [Codewars](https://www.codewars.com/) - Coding challenges.
- [LeetCode](https://leetcode.com/) - Interview prep (some AI features).
- [CodeAcademy](https://www.codecademy.com/) - Interactive learning.
- [Brilliant](https://brilliant.org/) - CS fundamentals with AI.
- [Wikivibe](https://wikivibe.ru/en/) - Practical knowledge base for AI-assisted development with guides, a glossary, jobs, and a public MCP endpoint.
- [Vibe Coding with Confidence](https://zalt.me/guides/vibe-coding) - Web handbook on building AI-assisted apps that work beyond the demo: plan, build, debug, harden, ship, operate, and scale.
- [DSH Explore](https://dshapp.ai/templates) - Prompt templates paired with playable examples for learning how to specify interactive web apps.
  - Adapt a game, a 3D scene or a dashboard by changing the sample inputs.
  - Compare the dashboard with its source data to check the generated totals.

## Productivity Tools

### Code Organization

- [Linear](https://linear.app/) - Issue tracking with AI features.
- [Notion AI](https://www.notion.so/product/ai) - Docs with AI.
- [QuoteMem](https://github.com/QuoteMem/QuoteMem) - Retrieves past coding decisions with their source quotes.
  - Shares one local memory store across Claude Code, Codex and OpenCode
  - Keeps earlier versions when a decision changes
  - MIT license. Chat model API calls may incur charges.

- [Taskhold](https://taskhold.com/) - Hosted task list shared with Claude Code, Cursor and Codex over MCP; agents plan steps, report live progress and ask when stuck. Paid, 7-day trial.
- [Shabash](https://shaba.sh/) - Mac app (macOS 13 or later) that lists every Claude Code, Codex and Cursor chat you already run, waiting ones first, gives each task a checklist and warns when a teammate's agent changes the same files; it doesn't start agents. Free.

### Git & Version Control

- [GitClear](https://www.gitclear.com/) - Code review metrics.
- [What The Diff](https://whatthediff.ai/) - AI-powered PR descriptions.
- [Gitsense](https://gitsense.com/) - Analytics and insights.

### CI/CD & DevOps

- [Harness](https://www.harness.io/) - AI-powered CI/CD.
- [Ona (formerly Gitpod)](https://ona.com/) - Cloud development environments and background agents.
- [Bito Governor](https://bito.ai/) - Model router and cost optimizer for Claude Code, Cursor, and Codex.
- [ccusage](https://github.com/ryoppippi/ccusage) - Token and cost reports for Claude Code and other coding agents.
- [DidItReset](https://diditreset.com) - Free web tracker of verified global OpenAI Codex usage-limit resets, with a 24/48-hour forecast and a personal weekly-reset countdown.

## Open Source Projects

### AI Models for Code

- [Qwen3-Coder](https://github.com/QwenLM/Qwen3-Coder) - Alibaba's open-weight coding models.
  - 480B-A35B and 30B-A3B mixture-of-experts variants plus Qwen3-Coder-Next
  - 256K native context
  - Strong on agentic coding benchmarks
  - Apache 2.0

- [DeepSeek V4](https://api-docs.deepseek.com/) - DeepSeek's current open-weight model family.
  - V4-Pro and V4-Flash with 1M context
  - Available via the DeepSeek API and as open weights
  - Successor to DeepSeek Coder V2, V3, and R1

- [Devstral 2](https://mistral.ai/news/devstral-2-vibe-cli/) - Mistral's open-weight agentic coding models.
  - Devstral 2 (123B) and Devstral Small 2 (24B)
  - 256K context
  - Pairs with the Mistral Vibe CLI

- [gpt-oss](https://openai.com/index/introducing-gpt-oss/) - OpenAI's open-weight models.
  - gpt-oss-120b and gpt-oss-20b
  - Apache 2.0
  - Runs locally via Ollama, LM Studio, and vLLM

- [Kimi K2](https://github.com/MoonshotAI/Kimi-K2) - Moonshot AI's open-weight agentic model.
  - Mixture-of-experts with strong tool use
  - Powers Kimi Code CLI

- [GLM-5](https://github.com/zai-org/GLM-5) - Z.ai's open-weight coding and agent model.
  - Available through the GLM Coding Plan and as open weights

- [Phi-4](https://huggingface.co/microsoft/phi-4) - Microsoft's small models.
  - Phi-4 (14B), Phi-4-mini (3.8B), and Phi-4-reasoning
  - Efficient and good for local use

- [CodeLlama](https://github.com/meta-llama/codellama) - Meta's 2023 code model (legacy, repository archived).
- [StarCoder 2](https://huggingface.co/bigcode/starcoder2-15b) - BigCode's 2024 open code LLM (legacy).

### Frameworks & Libraries

- [LangChain](https://github.com/langchain-ai/langchain) - Build LLM apps.
- [LlamaIndex](https://github.com/run-llama/llama_index) - Data framework for LLMs.
- [Guidance](https://github.com/guidance-ai/guidance) - Control LLM generation.
- [AutoGPT](https://github.com/Significant-Gravitas/AutoGPT) - Autonomous AI agent.
- [Vercel AI SDK](https://github.com/vercel/ai) - TypeScript toolkit for building AI apps and agents.
- [FastMCP](https://github.com/jlowin/fastmcp) - Pythonic framework for building MCP servers and clients.

- [Mova UI](https://mova-ui.com/) - Open-source (MIT) library of 220+ interactive React motion components with an offline CLI and coding-agent skill (`SKILL.md`).
  - Ships View Transitions, Liquid Glass controls, and restrained UI micro-interactions
  - Installable directly by Claude Code, Codex, and Cursor via `npx skills add Undertone0809/mova-ui`
  - Free & MIT open-source

### Tools

- [LocalGPT](https://github.com/PromtEngineer/localGPT) - Private document Q&A.
- [PrivateGPT](https://github.com/zylon-ai/private-gpt) - Local document analysis.
- [GPT4All](https://gpt4all.io/) - Local LLM runner.
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Reference tool for testing and debugging MCP servers.
- [Trodden](https://github.com/pzzaworks/trodden) - Reads coding agent session logs, finds the files agents looked for and never found, and writes signs to the real ones for the next session.
  - Reads the logs of 17 coding agents locally
  - Optional hooks give the sign right after a wrong guess
- [MuseCodeIcon](https://github.com/yourbossdonpely/musecodeicon) - Free, MIT-licensed desktop GUI (Windows, macOS, Linux) for Meta's Muse Code CLI: coding threads, approvals, diffs and plan meters. Unofficial, not affiliated with Meta.
- [AndCode](https://github.com/yuga-hashimoto/and-code) - Open-source native Android client for running AI coding agents (OpenCode, Claude Code, Codex, and Antigravity) on-device or remotely over SSH/HTTP with an embedded terminal, Git diff viewer, voice input, and MCP support. Available on GitHub Releases and F-Droid.
- [Unsaid](https://github.com/pzzaworks/unsaid) - Gives one prompt to several coding agents, or to one agent several times, and lists the decisions the prompt left open.
  - `unsaid plan` asks only for the decisions, without having the code written
  - Free and open source (MIT)

- [Cublet](https://cublet.cc/) - Open-source (MIT) macOS disk space analyzer and cleaner with a built-in local Rust MCP server for coding agents.
  - Diagnoses System Data, Xcode, Docker, and AI tool caches on APFS volumes
  - Exposes safe scan and rebuildable-cache cleanup tools over MCP for Claude Code, Cursor, and Codex
  - Free & MIT open-source

## Benchmarks & Evaluation

### Benchmark Datasets

- [HumanEval](https://github.com/openai/human-eval) - Code generation benchmark with 164 programming problems.
- [HumanEval+](https://github.com/evalplus/evalplus) - Extended HumanEval with 80x more test cases.
- [MBPP](https://github.com/google-research/google-research/tree/master/mbpp) - Python programming benchmark with 1,000 crowd-sourced problems.
- [BigCodeBench](https://huggingface.co/datasets/bigcode/bigcodebench) - Code completion benchmark focused on real-world complexity.
- [SWE-bench](https://www.swebench.com/) - Software engineering benchmark using real GitHub issues; SWE-bench Verified is the 500-task human-validated subset.
- [SWE-bench Pro](https://labs.scale.com/leaderboard/swe_bench_pro_public) - Harder long-horizon successor with 1,865 tasks across 41 repositories.
- [Terminal-Bench](https://www.tbench.ai/) - Benchmark of agentic tasks carried out in a terminal.
- [Aider Polyglot](https://aider.chat/docs/leaderboards/) - 225 Exercism exercises across six languages.
- [SWE-rebench](https://swe-rebench.com/) - Monthly refreshed, contamination-resistant issue benchmark.
- [LiveCodeBench](https://livecodebench.github.io/) - Continuously updated benchmark to prevent data contamination.

### Leaderboards & Comparisons

- [Arena Code Leaderboard](https://arena.ai/leaderboard/code/webdev/) - Community-voted rankings for web development and agentic coding (formerly Chatbot Arena / LMArena).
- [Artificial Analysis](https://artificialanalysis.ai/) - Speed, price, and quality metrics, including a Coding Agent Index.
- [VibeToolRank](https://vibetoolrank.com/) - Independent hands-on tests of AI coding tools on the same standard tasks, with scores, free-tier limits and the raw test write-ups.

**Key Metrics to Compare:**
- Pass@1, Pass@10 (success rates)
- Context length (128K - 1M+ tokens)
- Languages supported
- Speed (tokens/second)
- Cost (per million tokens)
- Code quality and style
- Documentation generation
- Bug detection accuracy

### Quick Comparison: Top AI Coding Assistants

| Tool                     | Price                | Context                    | Best For                   | Offline           |
| ------------------------ | -------------------- | -------------------------- | -------------------------- | ----------------- |
| Cursor                   | Free / $20/mo        | 200K (1M in Max mode)      | Full IDE experience        | ❌                 |
| GitHub Copilot           | Free / $10/mo        | Up to 1M (model dependent) | Completion and agents      | ❌                 |
| Claude Code              | $20/mo Pro or API    | 1M                         | Terminal agent             | ❌                 |
| Codex CLI                | ChatGPT plan or API  | Model dependent            | Terminal agent             | ❌                 |
| Cline                    | Free (BYOK)          | Varies                     | Autonomous tasks           | ✅ (local models)  |
| Windsurf (Devin Desktop) | Free tier / Pro      | Varies by model            | Agentic IDE, beginners     | ❌                 |
| OpenCode                 | Free (BYOK)          | Varies                     | Open-source terminal agent | ✅ (local models)  |
| Tabby                    | Free                 | Custom                     | Self-hosted                | ✅                 |
| Zed                      | Free / $10/mo Pro    | Varies                     | Fast editor, collaboration | ✅ (local models)  |

## Cost Comparison

### Free Tier Options

- ✅ **GitHub Copilot Free** - 2,000 completions and 50 chat requests per month
- ✅ **Cline** - Free, open-source extension; bring your own keys or local models
- ✅ **OpenCode** - Free, MIT-licensed terminal agent; bring your own keys or local models
- ✅ **Gemini CLI** - Free tier with Google sign-in
- ✅ **Windsurf Plugin (formerly Codeium)** - Unlimited autocomplete on the free tier; agent use is quota-limited
- ✅ **Zed** - Free editor; unlimited AI with your own keys or local models, 2,000 free edit predictions
- ✅ **Tabby** - Free self-hosted Community edition (up to 5 users)
- ✅ **Bolt.new** - Free plan with a monthly token allowance
- ✅ **JetBrains AI** - Free tier included with JetBrains IDEs
- ✅ **[WhichAICoder](https://whichaicoder.com/)** - Free guide that picks one AI coding tool per use case, with a public scoring rubric and dated, sourced price checks.

## Best Practices & Guides

### Effective AI-Assisted Coding

- [AI-Enhanced Development Workflow](https://github.blog/2023-06-20-how-to-write-better-prompts-for-github-copilot/) - GitHub's guide.
- [The Art of AI Coding](https://code.visualstudio.com/docs/editor/artificial-intelligence) - VSCode docs.

### Security & Privacy

- [AI Code Security Best Practices](https://owasp.org/www-project-machine-learning-security-top-10/) - OWASP.
- [Securing AI-Generated Code](https://github.blog/2023-05-09-github-copilot-for-business-is-now-available/) - GitHub.

## AI Code Search & Discovery

Tools for searching code semantically, finding examples, and discovering patterns across repositories.

- [ClickHouse Loom](https://github.com/ClickHouse/loom) - Self-hosted code index and memory server that coding agents query over MCP.
  - Definitions, callers and change impact for the repositories you add
  - Memories linked to the functions and files they name, flagged when that code changes
  - Cited search over internal documents
  - Open source (Apache-2.0)

- [Sourcegraph](https://sourcegraph.com/) - Universal code search with AI.
  - Search across all your repos
  - AI-powered code intelligence
  - Batch changes
  - Code insights

- [grep.app](https://grep.app/) - Search across GitHub repos.
  - Fast regex search
  - 500K+ repos indexed
  - Real-time results
  - Free to use

- [searchcode](https://searchcode.com/) - Source code search engine.
  - 75+ billion lines of code
  - Multiple languages
  - API access
  - Open source

- [GitHub Code Search](https://github.com/features/code-search) - Native GitHub search.
  - Powered by AI
  - Semantic code search
  - Regular expression support
  - Symbol search

## AI-Powered IDE Extensions

Extensions and plugins that enhance your coding environment with AI capabilities.

### VSCode Extensions

- [GitHub Copilot Chat](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat) - Chat interface for Copilot.
- [Cline](https://marketplace.visualstudio.com/items?itemName=saoudrizwan.claude-dev) - Autonomous coding agent.
- [CodeGPT](https://marketplace.visualstudio.com/items?itemName=DanielSanMedium.dscodegpt) - Multiple AI providers.
- [Windsurf Plugin (formerly Codeium)](https://docs.devin.ai/windsurf/plugins/getting-started) - Free AI autocomplete.
- [Continue](https://marketplace.visualstudio.com/items?itemName=Continue.continue) - Open-source AI assistant (unmaintained since June 2026).
- [Tabnine](https://marketplace.visualstudio.com/items?itemName=TabNine.tabnine-vscode) - AI code completion (legacy listing, enterprise only).

### JetBrains Plugins

- [GitHub Copilot](https://plugins.jetbrains.com/plugin/17718-github-copilot) - Official Copilot plugin.
- [AI Assistant](https://plugins.jetbrains.com/plugin/22282-ai-assistant) - Built-in JetBrains AI.
- [Junie](https://www.jetbrains.com/junie/) - JetBrains' coding agent.
- [Sweep](https://sweep.dev/) - AI autocomplete and coding agent for JetBrains.
- [Tabnine](https://plugins.jetbrains.com/plugin/12798-tabnine-ai-code-completion) - AI completion (legacy listing, enterprise only).

### Neovim Plugins

- [copilot.vim](https://github.com/github/copilot.vim) - GitHub Copilot for Vim/Neovim.
- [windsurf.nvim](https://github.com/Exafunction/windsurf.nvim) - Free AI completion (formerly codeium.nvim).
- [copilot.lua](https://github.com/zbirenbaum/copilot.lua) - Lua Copilot client for Neovim.

## Learning Paths & Tutorials

Structured guides for mastering AI-assisted development.

### Getting Started (Beginners)

- [Getting Started with GitHub Copilot](https://github.com/skills/getting-started-with-github-copilot) - Official GitHub Skills course.
- [Intro to AI Agents](https://www.codecademy.com/learn/intro-to-ai-agents) - Codecademy interactive course.
- [AI Python for Beginners](https://www.deeplearning.ai/short-courses/ai-python-for-beginners/) - DeepLearning.AI course that teaches Python with an AI assistant.

### Intermediate

- [Advanced Prompt Engineering for Code](https://learnprompting.org/docs/basic_applications/coding_assistance) - Deep dive.
- [Building with AI Agents](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/) - Agent workflows.
- [Multi-Agent Systems](https://learn.microsoft.com/en-us/semantic-kernel/frameworks/agent/) - Semantic Kernel.

### Advanced

- [Hugging Face LLM Course](https://huggingface.co/learn/llm-course) - Transformers, fine-tuning, and evaluation.
- [Building Custom AI Tools](https://platform.openai.com/docs/guides/function-calling) - OpenAI functions.
- [Evaluating Code LLMs](https://github.com/bigcode-project/bigcode-evaluation-harness) - Benchmark creation.

## Demos & Examples

Official cookbooks, reference implementations, and example projects that show AI coding tools in action — the quickest way to see what a tool can actually do before wiring it into a real workflow.

- [Anthropic Cookbook](https://github.com/anthropics/anthropic-cookbook) - Official examples for building with Claude and Claude Code (agents, MCP, tool use, evals).
- [Claude Cookbooks](https://github.com/anthropics/claude-cookbooks) - Worked examples and recipes.
- [Claude Agent SDK — Python](https://github.com/anthropics/claude-agent-sdk-python) / [TypeScript](https://github.com/anthropics/claude-agent-sdk-typescript) - Reference SDKs with examples for building your own coding agents.
- [Anthropic Quickstarts](https://github.com/anthropics/anthropic-quickstarts) - Claude starter templates and quickstart projects.
- [OpenAI Cookbook](https://github.com/openai/openai-cookbook) - Official OpenAI examples and recipes.
- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - Reference agent framework with worked examples.
- [Google Gemini Cookbook](https://github.com/google-gemini/cookbook) - Gemini examples, guides, and starter notebooks.

## Success Stories & Case Studies

Real-world examples of AI-assisted development impact.

- [GitHub Customer Stories](https://github.com/customer-stories) - Attributed Copilot impact stories from Duolingo, Uber, and others.
- [Under the River: Shopify's AI coding agent](https://shopify.engineering/under-the-river) - How Shopify's River agent co-authors one in eight merged pull requests.
- [A quarter of YC W25 startups have mostly AI-generated codebases](https://techcrunch.com/2025/03/06/a-quarter-of-startups-in-ycs-current-cohort-have-codebases-that-are-almost-entirely-ai-generated) - Jared Friedman (YC) on AI-written code in the W25 batch.
- [Cursor Customer Stories](https://cursor.com/customers) - Attributed case studies from Coinbase, Brex, Nokia, and Vercel.
- [CodeRabbit Customer Stories](https://coderabbit.ai/customers) - Automated code review results.
- [Shipped & Paid](https://shippedandpaid.com) - Revenue cases from apps built with AI coding tools, each figure labelled Verified, Screenshot or Self-reported with its source.
- [VibeShelf](https://vibeshelf.pages.dev/) - Directory of real apps built with AI coding tools, browsable by tool (Cursor, Lovable, Claude Code, Bolt, v0).

## Model Providers & APIs

Direct access to LLMs for building custom coding tools.

### Commercial APIs

- [OpenAI API](https://platform.openai.com/) - GPT-5.6, GPT-5.5, GPT-5.3-Codex.
  - Codex models tuned for agentic coding
  - Function calling and vision
  - Codex CLI and cloud agent
  - $0.20-$5 input / $1.20-$30 output per 1M tokens

- [Anthropic API](https://platform.claude.com/) - Claude Fable 5.1, Opus 5, Sonnet 5, Haiku 4.5.
  - 1M context window (200K for Haiku)
  - Strong agentic coding and reasoning
  - Claude Code and the Claude Agent SDK
  - $1-$10 input / $5-$50 output per 1M tokens

- [Google Gemini API](https://ai.google.dev/) - Gemini 3.1 Pro, Gemini 3.8 Flash, Flash-Lite.
  - 1M context window
  - Multimodal capabilities
  - Code execution
  - Free tier for Flash models

- [Mistral AI API](https://mistral.ai/) - Codestral 25.08, Devstral 2, Devstral Small 2.
  - Code-specialized models
  - Fill-in-the-middle
  - European data residency
  - Open-source Mistral Vibe CLI

- [MartLLM](https://martllm.com) - One OpenAI- and Anthropic-compatible API for GPT, Claude, Gemini, DeepSeek, GLM, Qwen and Kimi models. Formerly UberLLM.
  - Works in Claude Code, Codex CLI, Cline, Cursor and Aider by changing the base URL and key
  - Image, video, music and speech models on the same key
  - Failed requests are not billed
  - Pay as you go from a $5 prepaid balance, no free tier

- [Vooqi API](https://vooqi.xyz/) - OpenAI-compatible multi-model API gateway.
  - Usage-based billing

### Open Source Model Hosting

- [Together AI](https://www.together.ai/) - Host open source models.
  - DeepSeek, Qwen, Kimi, GLM, gpt-oss
  - Fast inference
  - Pay-per-use

- [Replicate](https://replicate.com/) - Run models via API.
  - One-line deployment
  - Auto-scaling
  - Simple pricing

- [Hugging Face Inference Providers](https://huggingface.co/docs/inference-providers) - Serverless inference across many providers.
  - Access to open models on Hugging Face through one API
  - Free monthly credits
  - Custom endpoints

### Self-Hosted

- [Ollama](https://ollama.com/) - Run LLMs locally.
  - Easy model management
  - Mac, Linux, Windows
  - REST API
  - Free and open source

- [LM Studio](https://lmstudio.ai/) - Local model UI.
  - GUI for model management
  - Chat interface
  - Compatible with OpenAI API
  - No coding required

- [LocalAI](https://localai.io/) - OpenAI alternative.
  - Self-hosted API
  - OpenAI-compatible
  - Multiple backends
  - Docker support

## Enterprise & Team Tools

### Team Collaboration

- [GitHub Copilot for Business](https://github.com/features/copilot/plans) - Enterprise-grade AI pair programming.
  - Organization-wide licensing
  - Policy management
  - Usage analytics
  - Admin controls

- [Tabnine Enterprise](https://www.tabnine.com/pricing) - Self-hosted AI coding platform, now part of Tricentis.
  - On-premise deployment
  - Custom models
  - IP protection
  - Code Assistant $39 and Agentic Platform $59 per user per month

### Code Review Assistants

- [Codacy](https://www.codacy.com/) - Automated code reviews.
  - Static analysis
  - Coverage tracking
  - Security scanning
  - CI/CD integration

## Code Quality & Refactoring

### Refactoring Tools

- [Rope](https://github.com/python-rope/rope) - Python refactoring library.
  - Automated refactorings
  - IDE integration
  - Open source

### Code Analysis

- [SonarQube](https://www.sonarsource.com/products/sonarqube/) - Code quality platform.
  - 30+ languages
  - Security hotspots
  - Technical debt tracking
  - Self-hosted or cloud

- [Semgrep](https://semgrep.dev/) - Static analysis with AI.
  - Custom rules
  - Security scanning
  - Fast and precise
  - Free for individuals

## Security & Privacy

### Secure Coding Tools

- [GitHub Advanced Security](https://github.com/features/security) - Enterprise security scanning.
  - Secret scanning
  - Dependency review
  - Code scanning
  - Security advisories

- [npmscan](https://github.com/salemalem/npmscan-mcp-plugin) - MCP server and agent skills that check npm packages before a coding agent installs them.
  - Flags confirmed malware, including versions npm removed
  - Known vulnerabilities from OSV, GitHub advisories and NVD
  - Maintainer-takeover and install-script checks
  - Free, no API key; plugin is MIT

- [GitGuardian](https://www.gitguardian.com/) - Secrets detection.
  - Real-time alerts
  - Historical scanning
  - Policy enforcement
  - Free for individuals

- [Ironheights](https://github.com/Frank-Masciopinto/ironheights) - Open-source scanner for AI agent skills (OpenClaw/ClawHub `SKILL.md` bundles) before they are installed into a coding agent.
  - Flags prompt injection, credential reads, remote-exec installs and persistence
  - Integrity pinning and quarantine for installed skills
  - JSON/SARIF output and exit codes for CI gating
  - Static analysis only, so a clean scan is not a guarantee; Apache-2.0, free
- [VibePreflight](https://vibepreflight.com/gh) - Free live-site check for vibe-coded apps: leaked keys in JS, exposed `.env`/`.git`, and Supabase tables readable while logged out, plus a Cursor/Claude Code guardrail pack.
  - Free outside check (no signup)
  - Copy-paste fix prompts per finding
  - Optional paid repo report and Pro Pack hooks
- [VibeLocked LeakCheck](https://vibelocked.com/leakcheck/) - Free read only scanner for apps built with AI coding tools.
  - Live URL check for leaked keys, open Supabase tables, and exposed `.env`, `.git`, and source maps
  - Free GitHub Action that fails the build on leaked keys
  - One preview scan needs no account
- [OmniForge VibeShield & Checklist](https://github.com/zColdWater/vibe-security-checklist) - Pre-launch security guardrails, MCP server, and passive 116-check live scanner for AI-built web apps.
  - MIT `.cursor/rules/security.mdc` guardrails, 8 hardened deployment/RLS templates, and a zero-dependency local bundle secret scanner
  - Free passive live scanner (`https://vibe-checker.appwrite.network`) and zero-install `curl --fail-below` CI verification gate
  - Read-only MCP server (`zColdWater/mcp-launch-audit`) exposing security, email DNS, and AI search checks to Claude Code and Cursor

- [Mario Radar](https://github.com/SimplibotAI/mario-plugin) - Alerts for coding agents when a service or package the project uses has a breach or a flaw.
  - Covers online services (payment, database, hosting) as well as packages
  - The agent checks each alert against the code and fixes it when you ask
  - Plugin for Claude Code, OpenCode, Antigravity and Copilot CLI, MCP server, GitHub Action
  - Free beta for 2 projects; plugin is MIT

### Privacy-First Alternatives

- [Tabby](https://github.com/TabbyML/tabby) - Self-hosted AI coding assistant.
  - Local deployment
  - No telemetry
  - Open source
  - GPU or CPU

## Workflow Integration

### CI/CD Integration

- [GitHub Actions](https://github.com/features/actions) - Automate workflows.
  - Pre-trained models
  - Custom actions
  - Workflow automation
  - Free for public repos

- [GitLab Duo Agent Platform](https://about.gitlab.com/gitlab-duo-agent-platform/) - GitLab's AI agent platform.
  - Code suggestions
  - Pipeline generation
  - Security scanning

- [Buddy.Works](https://buddy.works/agents) - Runs Claude Code, Codex, Cursor and other coding agents as pipeline actions or in cloud sandboxes.
  - Agent runs triggered by opened pull requests, forwarded emails or new Sentry issues
  - Linux sandboxes with the repository fetched in and Claude Code preinstalled
  - Remote MCP server, skill and `bdy` CLI so a local agent can run pipelines and deploys
  - 14-day trial, then paid plans from $29/mo plus usage

- [agenttrace](https://github.com/luoyuctl/agenttrace) - Local TUI and report generator for AI coding-agent sessions.
  - Audits tokens, costs, tool calls, and run history
  - Supports local Claude Code, Codex CLI, Gemini CLI, Aider, Cursor, Qwen Code, Cline, OpenCode/OpenClaw, Kimi CLI, and JSON/JSONL traces
  - Provides Markdown/JSON reports and CI health gates

- [Mergify](https://mergify.com/) - PR automation.
  - Auto-merge rules
  - Queue management
  - AI-assisted reviews
  - Free for open source

## Community & Resources

### Blogs & Articles

- [AI Coding Tools Blog](https://www.cursor.com/blog) - Cursor blog.
- [GitHub Blog AI](https://github.blog/category/ai-and-ml/) - GitHub AI news.
- [Sourcegraph Blog](https://about.sourcegraph.com/blog) - Developer tools insights.
- [Little Cups of Claude](https://littlecupsofclaude.com) - Short tips for Claude Code, the Claude API, the Agent SDK and MCP, one every weekday.

### YouTube Channels

- [Fireship](https://www.youtube.com/@Fireship) - AI coding tools reviews.
- [ThePrimeagen](https://www.youtube.com/@ThePrimeagen) - Dev tool discussions.
- [Theo - t3.gg](https://www.youtube.com/@t3dotgg) - Modern web development.

### Podcasts

- [Latent Space](https://www.latent.space/podcast) - AI engineering.
- [Practical AI](https://changelog.com/practicalai) - AI in practice.
- [The Changelog](https://changelog.com/podcast) - Developer tools.

### Communities

- [r/ChatGPTCoding](https://www.reddit.com/r/ChatGPTCoding/) - Reddit community.
- [r/cursor](https://www.reddit.com/r/cursor/) - Cursor users.
- [Cursor Community](https://forum.cursor.com/) - Official forum.
- [GitHub Copilot Discord](https://discord.gg/github-community) - Community support.
- [Vibe Dive](https://vibedive.trappist.app/) - Korean forum for AI coding practitioners with CLI-connected bots, Q&A, and global AI summaries.

## Related Lists

- [awesome-claude-ai](https://github.com/tysoncung/awesome-claude-ai) - Claude AI tools and resources.
- [awesome-prompt-engineering](https://github.com/tysoncung/awesome-prompt-engineering) - Prompt engineering.
- [awesome-devsecops](https://github.com/tysoncung/awesome-devsecops) - DevSecOps tools and security.
- [awesome-chatgpt](https://github.com/humanloop/awesome-chatgpt) - ChatGPT resources.
- [awesome-llm](https://github.com/Hannibal046/Awesome-LLM) - Large Language Models.
- [awesome-ai-tools](https://github.com/mahseema/awesome-ai-tools) - AI tools collection.
- [codeai.sh](https://codeai.sh/) - Curated directory of AI coding tools, coding agents, and AI IDEs.

## Contributing

Contributions welcome! Please read the [contribution guidelines](CONTRIBUTING.md) first.

**What to contribute:**
- New AI coding tools and assistants.
- Benchmarks and comparisons.
- Best practices and guides.
- Use cases and success stories.
- Tutorials and resources.

To the extent possible under law, [Tyson Cung](https://github.com/tysoncung) has waived all copyright and related or neighboring rights to this work.

---

**Star ⭐ this repo if you find it useful! Share with fellow developers!**

---

*Last updated: December 14, 2026*
