# tik-choco-lab

tik-choco-lab builds **MistLib**, a library for peer-to-peer apps in browsers, Unity, and native programs.
Peers find each other through public Nostr relays and connect directly over WebRTC.
You do not need to run a game server or signaling server.

[MistLib product page](https://tik-choco-lab.github.io/mistlib/){ .md-button .md-button--primary }
[Source and API (GitHub)](https://github.com/tik-choco-lab/mistlib){ .md-button }

## Try it in five minutes

You need Python 3, a current browser, and internet access. No build step or account is required.

1. Clone [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples).
2. From the repository root, run `python3 -m http.server 8000 --bind localhost`.
3. Open `http://localhost:8000/examples/web/tutorial/` and select **Room link** to open a second tab.
4. When both tabs show `Connected!`, send a message from one tab and reply from the other.

The full steps, including two devices, are in
[Exchange messages in two tabs on one computer](https://github.com/tik-choco-lab/mistlib-examples#exchange-messages-in-two-tabs-on-one-computer).

## Choose a package

Pick the row that matches your app. Every peer in one app must run the same MistLib version,
so pin a version when you install.

| You are building | Use | Start here |
| --- | --- | --- |
| A web app (JavaScript / TypeScript) | npm package [`@tik-choco/mistlib`](https://www.npmjs.com/package/@tik-choco/mistlib) (WebAssembly) | [Usage](https://github.com/tik-choco-lab/mistlib#usage) in the mistlib README |
| A Unity game or app (Unity 6) | [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity) (Unity Package Manager) | [Install](https://github.com/tik-choco-lab/mistlib-unity#install), then the [Unity and browser sample](https://github.com/tik-choco-lab/mistlib-examples#exchange-messages-between-unity-and-a-browser) |
| A Python tool or another engine | Native library from [mistlib releases](https://github.com/tik-choco-lab/mistlib/releases/latest); Python wrapper in [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/python) | [mistlib-examples README](https://github.com/tik-choco-lab/mistlib-examples#readme) |

MistLib is under active development and its API is not stable yet. The Unity package is experimental.
Check the [mistlib README](https://github.com/tik-choco-lab/mistlib#readme) for the current status and versions.

## See it in use

[TC Home](https://tik-choco.github.io/tc-home/) lists browser apps that share state peer-to-peer with MistLib,
such as TC Space, TC Town, and TC Chat.

## Related libraries

Use these only when your app needs them. They are not required for the tutorial.

| Library | Purpose |
| --- | --- |
| [mistsign](https://github.com/tik-choco-lab/mistsign) | Electronic signatures, trust, and multi-party agreements for web apps |
| [mistvault](https://github.com/tik-choco-lab/mistvault) | Browser-encrypted distributed vaults for TypeScript apps |
| [mistlib-mcp](https://github.com/tik-choco-lab/mistlib-mcp) | Expose a browser app's functions as MCP tools to mistl |
| [Protocol](https://tik-choco-lab.github.io/protocol/) | Data contracts shared between tik-choco apps |

## Coming from MistNet?

[MistNet](https://github.com/tik-choco-lab/mistnet) is the earlier Unity-only library and stays available for existing projects.
MistLib is the current library and also runs in browsers and native apps, so start new projects with MistLib.
See [Earlier projects](legacy.md) for the history.

## Community

Ask questions and share what you build on [Discord](https://discord.gg/QYsED3sB8X).
Report bugs in the issues of the relevant repository.
