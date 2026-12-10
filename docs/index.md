# tik-choco-lab

tik-choco-lab builds **MistLib**, a library for peer-to-peer apps in browsers, Unity, and native programs.
Peers find each other through public Nostr relays and connect directly over WebRTC.
You do not need to run a game server or signaling server.

[Try it in your browser](https://tik-choco-lab.github.io/mistlib-examples/examples/web/tutorial/){ .md-button .md-button--primary }
[Source and API (GitHub)](https://github.com/tik-choco-lab/mistlib){ .md-button }

[日本語](ja/index.md) · [中文](zh/index.md)

## Start here: read, try, build

| Step | Open | What you get |
| --- | --- | --- |
| 1. Read | How to build a P2P multiplayer game: [English](https://tik-choco.com/en/p2p-multiplayer-game/) · [日本語](https://tik-choco.com/ja/p2p-multiplayer-game/) · [中文](https://tik-choco.com/zh/p2p-multiplayer-game/) | How a small browser game works without a game server, and when it does not fit |
| 2. Try | [5-minute tutorial](https://tik-choco-lab.github.io/mistlib-examples/examples/web/tutorial/), then the [shared board game](https://tik-choco-lab.github.io/mistlib-examples/examples/web/game/) | Two tabs or devices exchange messages, then move pieces on one board. Nothing to install |
| 3. Build | [Choose a package](#choose-a-package) below | MistLib in your own web app, Unity project, or Python tool |

MistLib suits small rooms where every player can run the same rules, such as casual co-op games, shared boards, and chat.
Ranked matches, persistent worlds, and games that need a fair referee are better served by a dedicated server.

The tutorial is in English and Japanese. The board game and the P2P multiplayer guide are in English.

## Choose a package

Pick the row that matches your app.

| You are building | Use | Start here |
| --- | --- | --- |
| A web app or browser game (JavaScript / TypeScript) | npm package [`@tik-choco/mistlib-web`](https://www.npmjs.com/package/@tik-choco/mistlib-web) | [P2P multiplayer game guide](https://tik-choco-lab.github.io/mistlib-examples/examples/web/p2p-multiplayer.html), then the [Web wrapper README](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/web#readme) |
| A Unity game or app (Unity 6) that talks to browsers | Unity wrapper in [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/unity) (engine `0.8.0-beta.6`) | [Exchange messages between Unity and a browser](https://github.com/tik-choco-lab/mistlib-examples#exchange-messages-between-unity-and-a-browser) |
| A Unity app whose peers are all Unity | [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity) (Unity Package Manager, bundles engine `0.7.1`) | [Which MistLib package?](https://github.com/tik-choco-lab/mistlib-unity#which-mistlib-package), then [Install](https://github.com/tik-choco-lab/mistlib-unity#install). It does not connect to the browser tutorial or demos |
| A Python tool or another engine | Native library from [mistlib releases](https://github.com/tik-choco-lab/mistlib/releases/latest); Python wrapper in [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/python) | [mistlib-examples README](https://github.com/tik-choco-lab/mistlib-examples#readme) |
| Direct calls to the engine | npm package [`@tik-choco/mistlib`](https://www.npmjs.com/package/@tik-choco/mistlib) (WebAssembly) | [Install](https://github.com/tik-choco-lab/mistlib#install) in the mistlib README |

Peers connect only when they load the same engine version. The tutorial and demos use
`@tik-choco/mistlib@0.8.0-beta.6` with `@tik-choco/mistlib-web@0.3.1-beta.7`, so pin these exact versions
(`npm install --save-exact`). The npm `latest` tags do not connect to them.
MistLib is in beta and its API is not stable yet. The Unity packages are experimental.
Install only one of the two Unity packages: both are named `com.tik-choco.mistlib`.

MistLib is open source. The engine ([mistlib](https://github.com/tik-choco-lab/mistlib)) is licensed under MPL-2.0,
and the wrappers and samples ([mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples)) under Apache-2.0.

### Run the tutorial from your own copy

You need Python 3, a current browser, and internet access. No build step or account is required.

1. Clone [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples).
2. From the repository root, run `python3 -m http.server 8000 --bind localhost`.
3. Open `http://localhost:8000/examples/web/tutorial/` and select **Room link** to open a second tab.
4. When both tabs show `Connected!`, send a message from one tab and reply from the other.

The full steps, including two devices, are in
[Exchange messages in two tabs on one computer](https://github.com/tik-choco-lab/mistlib-examples#exchange-messages-in-two-tabs-on-one-computer).

## What has been tested

We publish measurements together with what they do not cover.

**Reconnection on one machine (2026-12-10).**
[mistl](https://github.com/tik-choco/mistl), a command-line app built on MistLib's native Rust engine,
measured two of its processes on one Linux computer.
Signaling used a relay on the same computer, without STUN or TURN, in 10 trials per item.

| Item | Before the fix | After the fix (median) |
| --- | --- | --- |
| Message flow resumes after a normal restart of one peer | about 29 s | 0.11 s |
| Message flow resumes after turning one peer's network off and on | about 24 s | 0.11 s |
| Message flow resumes after one peer is force-killed and restarted | about 11 s (9 of 10 succeeded) | about 11 s (10 of 10) |

First connection took about 1 s, and all 200 test messages were delivered.
The fix is on mistl's `develop` branch (commit `ec15d20`) and is not in a mistl release yet.
See the [full report](https://github.com/tik-choco/mistl/blob/develop/docs/connect-eval.md).

**Not tested yet:** the Web and Unity SDKs, two computers, home routers and NAT traversal, TURN,
public Nostr relays, Windows and macOS, more than two peers, and long sessions.
These results show that recovery after a restart works on one computer.
They do not show how often players on different networks connect.
To check your own conditions, run the tutorial on two devices on different networks.

## See it in use

[TC Home](https://tik-choco.github.io/tc-home/) lists browser apps that share state peer-to-peer with MistLib,
such as TC Space, TC Town, and TC Chat. These apps are built by tik-choco.

## Products and how they fit { #products }

MistLib is the engine. Everything else either wraps it or adds one feature on top.
Use the libraries below the engine only when your app needs them; the tutorial does not.

| Product | Role | Depends on |
| --- | --- | --- |
| [mistlib](https://github.com/tik-choco-lab/mistlib) | Engine (Rust, WebAssembly, native C ABI): rooms, peer discovery, messaging, storage, media | — |
| [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples) | Web, Python and Unity wrappers, the tutorial and the demos | mistlib, exact version |
| [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity) | Unity package for Unity-only projects | bundled mistlib `0.7.1` |
| [mistsign](https://github.com/tik-choco-lab/mistsign) | Electronic signatures, trust, and multi-party agreements for web apps | [mistseed](https://github.com/tik-choco/mistseed); mistlib connection passed in by the app |
| [mistvault](https://github.com/tik-choco-lab/mistvault) | Browser-encrypted distributed vaults for TypeScript apps | connection passed in by the app; served by mistl |
| [mistai](https://github.com/tik-choco-lab/mistai) | Shared AI model connections and peer-to-peer AI rooms (chat, speech) | connection passed in by the app |
| [mistlib-mcp](https://github.com/tik-choco-lab/mistlib-mcp) | Expose a browser app's functions as MCP tools to mistl | the app's existing node |
| [mistl](https://github.com/tik-choco/mistl) (tik-choco) | Desktop daemon and CLI on the native engine; its `mistl mcp` gateway gives local AI agents the tools apps publish | mistlib native |
| [Protocol](https://tik-choco-lab.github.io/protocol/) | Data contracts shared between tik-choco apps | — |

## For AI agents { #for-ai-agents }

Coding agents can start from [llms.txt](llms.txt), a plain-text index of the products above with
install commands, pinned versions and links. The engine's own
[llms.txt](https://github.com/tik-choco-lab/mistlib/blob/main/llms.txt) and
[Agent Skills](https://github.com/tik-choco-lab/mistlib/blob/main/skills/README.md) cover version pinning,
the Unity choice, and how to check a first exchange.
To check two peers without a browser, run two Python peers from mistlib-examples
(`just fetch 0.8.0-beta.6`, then `cli_client.py --remote-relays` in two processes).
To let an agent call functions of a running browser app, pair the app with
[mistl's MCP gateway](https://github.com/tik-choco/mistl/blob/main/docs/mcp.md) through mistlib-mcp.

## Coming from MistNet?

[MistNet](https://github.com/tik-choco-lab/mistnet) is the earlier Unity-only library and stays available for existing projects.
MistLib is the current library and also runs in browsers and native apps, so start new projects with MistLib.
See [Earlier projects](legacy.md) for the history and the research behind MistLib.

## Community

Tell us where you got stuck, even if you gave up, on [Discord](https://discord.gg/QYsED3sB8X)
or in the issues of [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/issues).
Mention the step (read, try, or build), your browser or Unity version, and the package versions.
Report engine bugs in [mistlib](https://github.com/tik-choco-lab/mistlib/issues).
