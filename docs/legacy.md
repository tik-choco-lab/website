# Earlier projects

These projects led to MistLib. They are kept for reference and existing users.
To start a new app, go back to the [home page](index.md).

| Year | Project | What it was |
| --- | --- | --- |
| 2022 | Decentralized Metaverse (Unity client) | A Unity metaverse client with worlds described in YAML files. See [Unity client setup](installation.md) and [World file format](documentation.md). |
| 2023 | fogverse | A Unity metaverse using WebRTC for real-time communication and IPFS for content. |
| 2024 | [MistNet](https://github.com/tik-choco-lab/mistnet) | Real-time communication from fogverse, split into a Unity-only P2P library. |
| 2024 – | [MistLib](https://github.com/tik-choco-lab/mistlib) | Current library. Written in Rust and runs in browsers, Unity, and native apps. |

## MistNet or MistLib?

| | MistNet | MistLib |
| --- | --- | --- |
| Platforms | Unity | Browsers, Unity, native apps |
| Finding peers | Signaling server | Public Nostr relays, no server to run |
| Recommended for | Existing MistNet projects | New projects |
