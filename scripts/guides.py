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
        "slug": "claude-code-android-development",
        "title": "Claude Code for Android development: the best tools",
        "short": "The skills and MCP servers that help Claude Code build, test and ship Android apps.",
        "match": _re(r"\bclaude\b"),
        "intro": [
            "Claude Code works in your project folder and terminal, so it can already edit Kotlin and Gradle files and "
            "run Gradle tasks. The tools here fill the gaps: skills that teach it current Android and Compose practice, "
            "and MCP servers that let it install your app on an emulator or phone and check the result.",
        ],
        "choose": [
            "Start with one skill pack for Kotlin and Compose, so the code it writes follows current practice.",
            "Add one device MCP server so it can run the app and see the screen.",
            "Add release or Play Console tools only when you want it to help with publishing.",
        ],
        "faq": [
            ("Can Claude Code build Android apps?",
             "Yes. It edits the project files and runs Gradle from the terminal. With an Android MCP server it can also "
             "install the build on an emulator and check what is on screen."),
            ("How do I add an MCP server to Claude Code?",
             "Each server's README gives the command or JSON to add it; Claude Code's own docs describe the claude mcp add command."),
            ("Can I use Claude Code inside Android Studio?",
             "Yes. Android Studio is one of the JetBrains IDEs the Claude Code plugin supports. Install the Claude Code "
             "CLI first, then the plugin from the JetBrains Marketplace; it shows diffs and shares your selection with Claude Code."),
        ],
    },
    {
        "slug": "adb-mcp-servers",
        "title": "ADB MCP servers for Claude Code, Codex and Cursor",
        "short": "MCP servers that give your AI agent adb: install builds, tap, screenshot and read logcat.",
        "match": lambda t: t["category"] in ("device", "testing") and _re(r"\badb\b|android debug bridge")(t),
        "intro": [
            "adb (Android Debug Bridge) is how a computer talks to an Android phone or emulator. An adb MCP server "
            "wraps it as tools an AI agent can call, so the agent can install your APK, start activities, send taps "
            "and text, pull screenshots and read logcat without you copying output back and forth.",
        ],
        "choose": [
            "Breadth: some expose a handful of adb commands, others hundreds of tools; more tools cost more context.",
            "Safety: prefer servers that limit or confirm destructive commands such as uninstall or shell access.",
            "Setup: all of them need adb from Android SDK platform-tools on your PATH and USB debugging on the device.",
        ],
        "faq": [
            ("What is an adb MCP server?",
             "A Model Context Protocol server that turns adb commands into tools an AI agent can call, such as install, tap, screenshot or logcat."),
            ("Does an adb MCP server work with an emulator?",
             "Yes. adb treats a running Android emulator like a connected device, so the same tools work on both."),
            ("How do I check that adb can see my device before using an MCP server?",
             "Run adb devices in a terminal. A connected phone or running emulator shows up in the list with the state "
             "device; if it says unauthorized, accept the USB debugging prompt on the phone. adb comes with the Android SDK Platform-Tools."),
        ],
    },
    {
        "slug": "android-emulator-mcp",
        "title": "Android emulator MCP servers for AI agents",
        "short": "Let Claude Code, Codex or Cursor start, drive and check your app on the Android emulator.",
        "match": _re(r"emulator"),
        "intro": [
            "An emulator MCP server lets an AI agent run your app on the Android emulator and look at it: start the "
            "emulator, install the build, move through screens, take screenshots and read logs. It is the safest place "
            "for an agent to test, because nothing touches your own phone.",
        ],
        "choose": [
            "Control style: screenshots and taps, or the accessibility tree (fewer tokens, more reliable taps).",
            "Extras: some add GPS mocking, network conditions or video recording.",
            "Platforms: several also drive the iOS Simulator, useful for Kotlin Multiplatform or cross-platform apps.",
        ],
        "faq": [
            ("Can Claude Code use the Android emulator?",
             "Yes, through an MCP server listed here or by running adb and emulator commands in its terminal."),
            ("Do I need Android Studio to run the emulator for an agent?",
             "No. The emulator is part of the Android SDK and starts from the command line with emulator -avd followed by "
             "the name of a virtual device. Create the device once in Android Studio's Device Manager or with avdmanager."),
            ("How do I see which virtual devices I can start?",
             "Run emulator -list-avds. It prints the name of each virtual device, and you pass one of those names to emulator -avd. "
             "Add -no-window to run it without a window, for example on a build machine (source: Android developer docs, Start the emulator from the command line)."),
        ],
    },
    {
        "slug": "android-studio-mcp-servers",
        "title": "How to add MCP servers to Android Studio",
        "short": "Connect MCP servers to Gemini in Android Studio, and which Android servers can work there.",
        "match": lambda t: t["kind"] == "MCP server" and t["category"] in ("device", "testing", "build", "release", "docs", "money"),
        "intro": [
            "Android Studio's AI agent can use MCP servers. Open File (Android Studio on macOS) > Settings > Tools > AI > "
            "MCP Servers, then add a server from the marketplace or click Add via JSON to edit mcp.json. Each server "
            "entry needs an httpUrl: the full address of the server's streamable HTTP endpoint.",
            "Android Studio does not connect to MCP servers over stdio, and it does not support MCP resources or prompt "
            "templates. Most Android MCP servers below run locally over stdio for Claude Code, Codex or Cursor, so check "
            "a server's README for an HTTP endpoint before adding it to Android Studio.",
        ],
        "choose": [
            "Transport: Android Studio needs an HTTP endpoint; stdio-only servers will not connect.",
            "Sign-in: some remote servers need a token in the headers field of mcp.json; never commit a real token.",
            "Check the connection: Android Studio shows Successfully connected after you click OK, and /mcp in chat lists the tools.",
        ],
        "faq": [
            ("Does Android Studio support MCP servers?",
             "Yes. Add them under Settings > Tools > AI > MCP Servers, from the marketplace or through mcp.json, using each server's HTTP endpoint."),
            ("Why won't my local MCP server connect to Android Studio?",
             "Android Studio does not support the stdio transport, which most local MCP servers use. It needs a server with an HTTP endpoint."),
            ("Is it safe to add any MCP server to Android Studio?",
             "Only add servers you trust. An MCP server can run code with the permissions of your user account, so read the "
             "README and check who made it first (source: Google's Gemini Code Assist docs on MCP servers)."),
        ],
        "source": "https://developer.android.com/studio/gemini/add-mcp-server",
    },
    {
        "slug": "control-android-phone-with-ai-agent",
        "title": "Android MCP servers to control a phone with AI",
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
            ("How do I turn on USB debugging?",
             "Open Settings > About phone and tap Build number seven times to unlock Developer options. Then open "
             "Settings > System > Developer options and switch on USB debugging. Steps vary a little by phone brand."),
        ],
    },
    {
        "slug": "google-play-console-ai-agent",
        "title": "Google Play Console MCP servers and AI agent tools",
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
            ("Why can't I publish to production on a new Play Console account?",
             "Personal developer accounts created after 13 November 2023 must first run a closed test with at least 12 "
             "testers opted in for the previous 14 days, then apply for production access. Google's Play Console Help "
             "describes the rule. No tool here can skip it."),
        ],
    },
    {
        "slug": "jetpack-compose-agent-skills",
        "title": "Jetpack Compose skills for Claude Code and AI agents",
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
            ("Where do I put a skill so Claude Code finds it?",
             "In your project, put the skill folder under .claude/skills/, for example .claude/skills/compose/SKILL.md. "
             "Skills in ~/.claude/skills/ are available in all your projects. Other agents use their own folders, so check each README."),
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
            ("Which Gradle command runs Android tests?",
             "./gradlew test runs local unit tests on your computer. ./gradlew connectedAndroidTest runs instrumented "
             "tests on a connected device or emulator (source: Android developer docs, Build and run tests)."),
        ],
    },
    {
        "slug": "admob-play-billing-ai-agent",
        "title": "AdMob and Play Billing tools for AI agents",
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
            ("Can I click my own ads while testing AdMob?",
             "No. Clicking your own live ads counts as invalid activity and can get your AdMob account limited. "
             "Use Google's sample test ad units or register your phone as a test device, and tell your agent to do the same."),
            ("How do I test Play Billing purchases without paying?",
             "Add the tester's Google account under License testing in Play Console settings. Purchases made by "
             "license testers are not charged. The app must be installed from a Play track, such as internal testing "
             "(source: Android developer docs, Test your Google Play Billing Library integration)."),
        ],
    },
    {
        "slug": "gradle-mcp-servers",
        "title": "Gradle MCP servers and dependency tools for AI agents",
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
            ("Where are my dependency versions kept?",
             "Most current Android projects keep them in a Gradle version catalog, the file gradle/libs.versions.toml, "
             "which Android Studio's new project template creates. Point your agent at that file when you ask it to upgrade a library."),
        ],
    },
    {
        "slug": "kotlin-multiplatform-agent-skills",
        "title": "Kotlin Multiplatform skills for AI agents",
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
            ("Can my agent build the iOS app on Windows or Linux?",
             "No. Building and running the iOS side of a Kotlin Multiplatform app needs a Mac with Xcode. "
             "Your agent can still write and test the shared Kotlin code and the Android app on any system."),
        ],
    },
    {
        "slug": "android-agent-skill-collections",
        "title": "Android agent skills for Claude Code, Codex and Cursor",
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
