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
| Unity 游戏或应用（Unity 6） | [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity)（Unity Package Manager） | [安装](https://github.com/tik-choco-lab/mistlib-unity/blob/main/README.zh.md)，然后阅读[在 Unity 和浏览器之间收发消息](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.zh-CN.md#在-unity-和浏览器之间收发消息) |
| Python 工具或其他引擎 | [mistlib 发布页](https://github.com/tik-choco-lab/mistlib/releases/latest)中的原生库。Python 封装位于 [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/python) | [mistlib-examples 的 README](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.zh-CN.md) |
| 直接调用引擎 | npm 包 [`@tik-choco/mistlib`](https://www.npmjs.com/package/@tik-choco/mistlib)（WebAssembly） | [mistlib 的 README](https://github.com/tik-choco-lab/mistlib/blob/main/README.zh.md) |

只有加载相同引擎版本的对等端才能互相连接。安装时请固定为 Web 封装 README 中给出的版本。
MistLib 处于 beta 阶段，API 尚未稳定。Unity 包为实验版。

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

## 相关库

仅在你的应用需要时使用。教程不需要它们。

| 库 | 用途 |
| --- | --- |
| [mistsign](https://github.com/tik-choco-lab/mistsign) | 面向 Web 应用的电子签名、信任和多方协议 |
| [mistvault](https://github.com/tik-choco-lab/mistvault) | 面向 TypeScript 应用、在浏览器中加密的分布式保管库 |
| [mistlib-mcp](https://github.com/tik-choco-lab/mistlib-mcp) | 将浏览器应用的功能作为 MCP 工具提供给 mistl |
| [Protocol](https://tik-choco-lab.github.io/protocol/) | tik-choco 应用之间共享的数据约定 |

## 从 MistNet 迁移？

[MistNet](https://github.com/tik-choco-lab/mistnet) 是早期的 Unity 专用库，仍为现有项目保留。
MistLib 是当前的库，也能在浏览器和原生应用中运行。新项目请使用 MistLib。
历史沿革和 MistLib 背后的研究见[早期项目](../legacy.md)（英文）。

## 社区

即使你中途放弃了，也请在 [Discord](https://discord.gg/QYsED3sB8X) 或
[mistlib-examples 的 Issue](https://github.com/tik-choco-lab/mistlib-examples/issues) 中告诉我们卡在了哪里。
请注明步骤（阅读、试用或开发）、浏览器或 Unity 的版本，以及软件包的版本。
引擎的缺陷请报告到 [mistlib 的 Issue](https://github.com/tik-choco-lab/mistlib/issues)。
