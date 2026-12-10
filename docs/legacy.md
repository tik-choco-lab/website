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

## Research behind MistLib

The connection design of MistLib grew out of these published studies.

- *分散型メタバースのためのユーザー座標に基づいたピュア型P2Pの接続最適化* (Pure P2P connection optimization based on user coordinates for a distributed metaverse).
  バーチャル学会 2022. [doi:10.57460/vconf.2022.0_101](https://doi.org/10.57460/vconf.2022.0_101)
- *Scalable Interconnection between Distributed Metaverse and Physical World*.
  ICCE-Taiwan 2023. [doi:10.1109/ICCE-Taiwan58799.2023.10226934](https://doi.org/10.1109/ICCE-Taiwan58799.2023.10226934)
