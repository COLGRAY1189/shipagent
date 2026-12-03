"""Guide pages: short answers to the questions Android developers ask search engines and AI chatbots.

Each guide picks its tools from the live list with `match`, so it stays current as the list changes.
Copy is kept general and true of every tool it lists; specifics live on each tool's own page.
"""
import re


def _re(pattern):
    rx = re.compile(pattern, re.I)
    return lambda t: bool(rx.search(f"{t['repo']} {t['description']} {' '.join(t.get('topics', []))}"))


GUIDES = [
    {
        "slug": "control-android-phone-with-ai-agent",
        "title": "MCP servers that let an AI agent control an Android phone",
        "short": "Let Claude Code, Codex or Cursor tap, swipe, read the screen and take screenshots on a phone or emulator.",
        "match": lambda t: t["category"] == "device" and t["kind"] == "MCP server",
        "intro": [
            "An Android MCP server connects an AI coding agent to a phone or emulator. Most of them talk to the device "
            "through adb, so the agent can install your build, open it, tap and type, read what is on screen and save "
            "screenshots, then fix what it sees.",
            "They are the quickest way to let an agent check its own work on a real screen instead of guessing from code.",
        ],
        "choose": [
            "Emulator, real phone or both: check which the README says it supports.",
            "How it reads the screen: some send screenshots, others read the accessibility tree, which costs fewer tokens.",
            "How it connects: most run over stdio, which works with Claude Code and Cursor; check before using it from an IDE plugin.",
            "Setup: most need adb (Android SDK platform-tools) installed and USB debugging switched on.",
        ],
        "faq": [
            ("What is an Android MCP server?",
             "A small program that follows the Model Context Protocol and gives an AI agent tools for an Android device, "
             "such as taking a screenshot, tapping a point or reading logcat."),
            ("Do I need a rooted phone?",
             "The servers listed here are used over adb with USB debugging switched on; check each tool's README for its own requirements."),
        ],
    },
    {
        "slug": "google-play-console-ai-agent",
        "title": "AI agent tools for Google Play Console and app releases",
        "short": "Upload builds, manage tracks, write store listings and track ASO from your agent.",
        "match": lambda t: t["category"] == "release",
        "intro": [
            "These tools connect an AI agent to the work around shipping: Google Play Console releases and tracks, store "
            "listings, screenshots and keyword research. Several wrap the Google Play Developer API, so the agent works "
            "with the same data you see in Play Console.",
        ],
        "choose": [
            "API access: tools that use the Google Play Developer API need a service account with access to your app.",
            "Read or write: decide whether the agent may only read (reviews, vitals, listings) or also upload and roll out.",
            "Keep a person on the final step: review a release before it goes to production.",
        ],
        "faq": [
            ("Can an AI agent publish my app to Google Play?",
             "Tools here can prepare and upload releases through the Google Play Developer API. Production roll-outs are "
             "best left to a person who reviews the release first."),
            ("What do these tools need to work?",
             "Most need a Google Cloud service account linked to your Play Console account, with permissions for the app."),
        ],
    },
    {
        "slug": "jetpack-compose-agent-skills",
        "title": "Agent skills for Jetpack Compose and Material 3",
        "short": "Teach your agent current Compose patterns, performance rules and Material 3 design.",
        "match": lambda t: t["category"] in ("ui", "code", "testing") and _re(r"\bcompose\b|material")(t),
        "intro": [
            "Agent skills are folders of instructions (usually a SKILL.md file) that teach an agent one job. Compose "
            "skills give Claude Code, Codex, Cursor or Gemini up-to-date guidance on state, recomposition, layout and "
            "Material 3, so the code it writes matches how Compose is used today.",
        ],
        "choose": [
            "Focus: some skills cover all of Compose, others one topic such as performance or Material 3 Expressive.",
            "Agent support: check the README lists the agent you use; most follow the open agent skills format.",
            "Size: large skill packs cost context; a router skill or a focused skill keeps it lean.",
        ],
        "faq": [
            ("What is an agent skill?",
             "A folder with instructions and optional scripts that an AI agent loads when a task needs it, such as writing or reviewing Compose code."),
            ("Does Google publish Android skills?",
             "Yes. Google's Android developer site has its own catalogue of Android skills; the community skills here add more topics."),
        ],
    },
    {
        "slug": "android-testing-with-ai-agents",
        "title": "Test and debug Android apps with an AI agent",
        "short": "Agents that run UI tests, read logcat and crashes, and lint Compose code.",
        "match": lambda t: t["category"] == "testing",
        "intro": [
            "These tools let an agent run your tests and look at the results: UI flows with Appium or Maestro, logcat "
            "and crash output, and static checks for Compose and Kotlin. The agent can then fix what failed and run the "
            "test again.",
        ],
        "choose": [
            "Test framework: pick the tool that matches what you already use (Appium, Maestro, Espresso).",
            "Where it runs: emulator only, or real devices as well.",
            "Output: tools that return short, structured results keep the agent's context small.",
        ],
        "faq": [
            ("Can an AI agent write and run Android UI tests?",
             "Yes. With a testing MCP server or skill, the agent can write a flow, run it on an emulator and read the result."),
        ],
    },
    {
        "slug": "admob-play-billing-ai-agent",
        "title": "AI agent tools for AdMob, Play Billing and subscriptions",
        "short": "Set up ad units, in-app purchases and subscriptions with your agent's help.",
        "match": lambda t: t["category"] == "money",
        "intro": [
            "Monetisation code is easy to get subtly wrong. These skills and MCP servers give an agent the current "
            "setup steps for Google Play Billing, subscription services and the AdMob API.",
        ],
        "choose": [
            "Billing route: Play Billing directly, or a subscription service such as RevenueCat or Adapty.",
            "Test first: use test ad units and Play's test purchases while the agent works.",
        ],
        "faq": [
            ("Can an AI agent set up Google Play Billing?",
             "Billing skills give the agent step-by-step integration guidance; test every purchase flow with Play's test accounts before release."),
        ],
    },
    {
        "slug": "gradle-mcp-servers",
        "title": "Gradle and dependency tools for AI agents",
        "short": "Let your agent read your Gradle build, look up libraries and upgrade dependencies safely.",
        "match": lambda t: t["category"] in ("build", "docs"),
        "intro": [
            "Build errors and version mismatches are where agents most often guess. These tools give the agent real "
            "answers: the dependency graph from Gradle, the actual API of a library version, and Maven Central metadata.",
        ],
        "choose": [
            "Lookup or action: some only answer questions about the build, others run tasks or change versions.",
            "Local caches: tools that index your local Gradle cache work offline and match your exact versions.",
        ],
        "faq": [
            ("Why give an agent a Gradle MCP server?",
             "So it reads the real dependency graph and library APIs instead of guessing versions from memory."),
        ],
    },
    {
        "slug": "kotlin-multiplatform-agent-skills",
        "title": "Agent skills for Kotlin Multiplatform",
        "short": "Skills for shared Kotlin code, Compose Multiplatform and the Swift bridge.",
        "match": _re(r"\bkmp\b|multiplatform"),
        "intro": [
            "Kotlin Multiplatform projects mix Android, iOS and shared code, which makes them harder for an agent to "
            "get right. These skills teach the project structure, expect/actual, Compose Multiplatform and the Swift "
            "side.",
        ],
        "choose": [
            "UI: Compose Multiplatform or native UI on each platform.",
            "Scope: architecture guidance, or a narrow topic such as the Swift bridge.",
        ],
        "faq": [
            ("Do Android agent skills work for Kotlin Multiplatform?",
             "Partly. Shared Kotlin advice carries over; the skills here add KMP structure and iOS interop."),
        ],
    },
    {
        "slug": "android-agent-skill-collections",
        "title": "Android agent skill collections for Claude Code, Codex and Cursor",
        "short": "Ready-made packs of Android skills: architecture, Kotlin, Compose, testing and more.",
        "match": lambda t: t["category"] == "code" and t["kind"] in ("Skill", "Plugin"),
        "intro": [
            "Skill collections bundle many Android skills in one install, covering architecture, Kotlin style, Compose, "
            "testing and release work. They are a fast way to give a new project good defaults.",
        ],
        "choose": [
            "Agent support: the open skills format works across Claude Code, Codex, Cursor and others; check the README.",
            "Opinions: collections encode one team's choices (for example Hilt, MVVM); pick one that matches your app.",
        ],
        "faq": [
            ("How do I install Android skills in Claude Code?",
             "Each collection's README gives the install command; most copy a skills folder into your project or install as a plugin."),
        ],
    },
]
