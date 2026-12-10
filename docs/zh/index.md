# tik-choco-lab

tik-choco-lab 开发 **MistLib**，一个可在浏览器、Unity 和原生应用中运行的 P2P 通信库。
对等端通过公共 Nostr 中继互相发现，并通过 WebRTC 直接连接。
无需运行游戏服务器或信令服务器。

[在浏览器中试用](https://tik-choco-lab.github.io/mistlib-examples/examples/web/tutorial/){ .md-button .md-button--primary }
[源代码与 API（GitHub）](https://github.com/tik-choco-lab/mistlib){ .md-button }

[English](../index.md) · [日本語](../ja/index.md)

## 从这里开始：阅读 → 试用 → 开发

| 步骤 | 打开 | 你会了解到 |
| --- | --- | --- |
| 1. 阅读 | 如何制作 P2P 多人游戏：[中文](https://tik-choco.com/zh/p2p-multiplayer-game/) · [English](https://tik-choco.com/en/p2p-multiplayer-game/) · [日本語](https://tik-choco.com/ja/p2p-multiplayer-game/) | 小型浏览器游戏如何在没有游戏服务器的情况下运行，以及哪些场景不适合 |
| 2. 试用 | [5 分钟教程](https://tik-choco-lab.github.io/mistlib-examples/examples/web/tutorial/)，然后是[共享棋盘游戏](https://tik-choco-lab.github.io/mistlib-examples/examples/web/game/) | 两个标签页或设备互发消息，然后在同一棋盘上移动棋子。无需安装 |
| 3. 开发 | 下方的[选择软件包](#choose-a-package) | 把 MistLib 加入你自己的 Web 应用、Unity 项目或 Python 工具 |

MistLib 适合所有玩家运行同一套规则的小型房间，例如休闲合作游戏、共享棋盘和聊天。
排位赛、持久世界以及需要公正裁决的游戏更适合使用专用服务器。

教程提供英文和日文版。棋盘游戏和 P2P 多人游戏指南目前只有英文版。

## 选择软件包 { #choose-a-package }

选择与你的应用相符的一行。

| 你要开发的是 | 使用 | 从这里开始 |
| --- | --- | --- |
| Web 应用或浏览器游戏（JavaScript / TypeScript） | npm 包 [`@tik-choco/mistlib-web`](https://www.npmjs.com/package/@tik-choco/mistlib-web) | [P2P 多人游戏指南](https://tik-choco-lab.github.io/mistlib-examples/examples/web/p2p-multiplayer.html)（英文），然后阅读 [Web 封装的 README](https://github.com/tik-choco-lab/mistlib-examples/blob/main/wrappers/web/README.zh-CN.md) |
| 与浏览器互连的 Unity 游戏或应用（Unity 6） | [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/unity) 中的 Unity 封装（引擎 `0.8.0-beta.6`） | [在 Unity 和浏览器之间收发消息](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.zh-CN.md#在-unity-和浏览器之间收发消息) |
| 只在 Unity 之间连接的应用 | [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity)（Unity Package Manager，内置引擎 `0.7.1`） | [README](https://github.com/tik-choco-lab/mistlib-unity/blob/main/README.zh.md) 中的包选择和安装。它无法连接浏览器教程和演示 |
| Python 工具或其他引擎 | [mistlib 发布页](https://github.com/tik-choco-lab/mistlib/releases/latest)中的原生库。Python 封装位于 [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/python) | [mistlib-examples 的 README](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.zh-CN.md) |
| 直接调用引擎 | npm 包 [`@tik-choco/mistlib`](https://www.npmjs.com/package/@tik-choco/mistlib)（WebAssembly） | [mistlib 的 README](https://github.com/tik-choco-lab/mistlib/blob/main/README.zh.md) |

只有加载相同引擎版本的对等端才能互相连接。教程和演示使用
`@tik-choco/mistlib@0.8.0-beta.6` 和 `@tik-choco/mistlib-web@0.3.1-beta.7`，安装时请固定为这些版本
（`npm install --save-exact`）。npm `latest` 标签的版本无法与它们连接。
MistLib 处于 beta 阶段，API 尚未稳定。Unity 包为实验版。
两个 Unity 包都叫 `com.tik-choco.mistlib`，只安装其中一个。

MistLib 是开源软件。引擎（[mistlib](https://github.com/tik-choco-lab/mistlib)）采用 MPL-2.0 许可，
封装和示例（[mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples)）采用 Apache-2.0 许可。

### 在本地副本中运行教程

只需要 Python 3、较新的浏览器和网络连接。无需构建，也无需账号。

1. 克隆 [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples)。
2. 在仓库根目录运行 `python3 -m http.server 8000 --bind localhost`。
3. 打开 `http://localhost:8000/examples/web/tutorial/`，点击 **Room link** 打开第二个标签页。
4. 两个标签页都显示 `Connected!` 后，从一个标签页发送消息，再从另一个标签页回复。

包括两台设备在内的完整步骤见
[在同一台电脑的两个标签页中收发消息](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.zh-CN.md#在同一台电脑的两个标签页中收发消息)。

## 已验证的范围 { #what-has-been-tested }

我们公开测量结果时，会同时说明没有测量的范围。

**单台电脑上的重新连接（2026-12-10）。**
在使用 MistLib 原生（Rust）引擎的命令行应用 [mistl](https://github.com/tik-choco/mistl) 中，
测量了同一台 Linux 电脑上的两个进程。
信令使用同一台电脑上的中继，未使用 STUN 和 TURN。每项试验 10 次。

| 项目 | 修复前 | 修复后（中位数） |
| --- | --- | --- |
| 一方对等端正常重启后，消息恢复送达 | 约 29 秒 | 0.11 秒 |
| 一方对等端关闭网络再打开后，消息恢复送达 | 约 24 秒 | 0.11 秒 |
| 一方对等端被强制终止并重启后，消息恢复送达 | 约 11 秒（10 次中成功 9 次） | 约 11 秒（10 次中成功 10 次） |

首次连接约 1 秒，200 条测试消息全部送达。
该修复位于 mistl 的 `develop` 分支（提交 `ec15d20`），尚未包含在 mistl 的发布版本中。
详见[测量报告](https://github.com/tik-choco/mistl/blob/develop/docs/connect-eval.md)（英文）。

**尚未测量：** Web 和 Unity SDK、两台电脑、家用路由器与 NAT 穿透、TURN、
公共 Nostr 中继、Windows 和 macOS、三个以上的对等端，以及长时间连接。
这些结果说明的是：在单台电脑上，重启后通信能够恢复。
它们尚不能说明处于不同网络的玩家能以多高的比例连接成功。
要在你自己的环境中确认，请在连接不同网络的两台设备上打开教程。

## 使用实例

[TC Home](https://tik-choco.github.io/tc-home/) 列出了使用 MistLib 以 P2P 方式共享状态的浏览器应用，
例如 TC Space、TC Town 和 TC Chat。这些应用由 tik-choco 开发。

## 产品的作用与关系 { #products }

MistLib 是引擎，其他产品要么封装它，要么在它之上增加一项功能。
引擎以外的库仅在你的应用需要时使用。教程不需要它们。

| 产品 | 作用 | 依赖 |
| --- | --- | --- |
| [mistlib](https://github.com/tik-choco-lab/mistlib) | 引擎（Rust、WebAssembly、原生 C ABI）：房间、对等端发现、消息、存储、媒体 | — |
| [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples) | Web、Python 和 Unity 封装，教程和演示 | mistlib（固定版本） |
| [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity) | 面向纯 Unity 项目的 Unity 包 | 内置 mistlib `0.7.1` |
| [mistsign](https://github.com/tik-choco-lab/mistsign) | 面向 Web 应用的电子签名、信任和多方协议 | [mistseed](https://github.com/tik-choco/mistseed)；mistlib 连接由应用传入 |
| [mistvault](https://github.com/tik-choco-lab/mistvault) | 面向 TypeScript 应用、在浏览器中加密的分布式保管库 | 连接由应用传入；由 mistl 负责保管 |
| [mistai](https://github.com/tik-choco-lab/mistai) | 共享 AI 模型连接和 P2P AI 房间（聊天、语音） | 连接由应用传入 |
| [mistlib-mcp](https://github.com/tik-choco-lab/mistlib-mcp) | 将浏览器应用的功能作为 MCP 工具提供给 mistl | 应用已有的节点 |
| [mistl](https://github.com/tik-choco/mistl)（tik-choco） | 基于原生引擎的桌面守护进程和 CLI。其 `mistl mcp` 网关把应用发布的工具交给本地 AI 代理 | mistlib（原生） |
| [Protocol](https://tik-choco-lab.github.io/protocol/) | tik-choco 应用之间共享的数据约定 | — |

## 面向 AI 代理 { #for-ai-agents }

编程代理可以从 [llms.txt](../llms.txt)（英文）开始。它以纯文本列出上述产品、安装命令、固定的版本和链接。
引擎自己的 [llms.txt](https://github.com/tik-choco-lab/mistlib/blob/main/llms.txt) 和
[Agent Skills](https://github.com/tik-choco-lab/mistlib/blob/main/skills/README.md) 说明版本固定、Unity 包的选择，
以及如何确认第一次消息交换。
不使用浏览器确认两个对等端时，运行 mistlib-examples 中的两个 Python 对等端
（先执行 `just fetch 0.8.0-beta.6`，再在两个进程中运行 `cli_client.py --remote-relays`）。
要让代理调用正在运行的浏览器应用的功能，请通过 mistlib-mcp 将应用与
[mistl 的 MCP 网关](https://github.com/tik-choco/mistl/blob/main/docs/mcp.md)配对。

## 从 MistNet 迁移？

[MistNet](https://github.com/tik-choco-lab/mistnet) 是早期的 Unity 专用库，仍为现有项目保留。
MistLib 是当前的库，也能在浏览器和原生应用中运行。新项目请使用 MistLib。
历史沿革和 MistLib 背后的研究见[早期项目](../legacy.md)（英文）。

## 社区

即使你中途放弃了，也请在 [Discord](https://discord.gg/QYsED3sB8X) 或
[mistlib-examples 的 Issue](https://github.com/tik-choco-lab/mistlib-examples/issues) 中告诉我们卡在了哪里。
请注明步骤（阅读、试用或开发）、浏览器或 Unity 的版本，以及软件包的版本。
引擎的缺陷请报告到 [mistlib 的 Issue](https://github.com/tik-choco-lab/mistlib/issues)。
