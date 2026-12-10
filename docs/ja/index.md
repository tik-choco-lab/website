# tik-choco-lab

tik-choco-lab は、ブラウザー、Unity、ネイティブアプリで動く P2P 通信ライブラリ **MistLib** を開発しています。
ピアは公開の Nostr リレーで互いを見つけ、WebRTC で直接つながります。
ゲームサーバーやシグナリングサーバーを用意する必要はありません。

[ブラウザーで試す](https://tik-choco-lab.github.io/mistlib-examples/examples/web/tutorial/){ .md-button .md-button--primary }
[ソースと API（GitHub）](https://github.com/tik-choco-lab/mistlib){ .md-button }

[English](../index.md) · [中文](../zh/index.md)

## はじめに: 読む → 試す → 作る

| 段階 | 開くもの | 分かること |
| --- | --- | --- |
| 1. 読む | P2P マルチプレイゲームの作り方: [日本語](https://tik-choco.com/ja/p2p-multiplayer-game/) · [English](https://tik-choco.com/en/p2p-multiplayer-game/) · [中文](https://tik-choco.com/zh/p2p-multiplayer-game/) | ゲームサーバーなしで少人数のブラウザーゲームが動く仕組みと、向かない場合 |
| 2. 試す | [5 分チュートリアル](https://tik-choco-lab.github.io/mistlib-examples/examples/web/tutorial/)、続けて[共有ボードゲーム](https://tik-choco-lab.github.io/mistlib-examples/examples/web/game/) | 2 つのタブか端末でメッセージを送り合い、同じ盤面で駒を動かす。インストール不要 |
| 3. 作る | 下の[パッケージを選ぶ](#choose-a-package) | 自分の Web アプリ、Unity プロジェクト、Python ツールに MistLib を組み込む |

MistLib は、全員が同じルールで動ける少人数のルームに向いています（協力型のカジュアルゲーム、共有ボード、チャットなど）。
ランク戦、永続するワールド、公平な判定が必要なゲームには専用サーバーが向いています。

チュートリアルは日本語と英語です。ボードゲームと P2P マルチプレイの導入ガイドは英語のみです。

## パッケージを選ぶ { #choose-a-package }

作るものに合う行を選んでください。

| 作るもの | 使うもの | 最初に読む |
| --- | --- | --- |
| Web アプリ、ブラウザーゲーム（JavaScript / TypeScript） | npm パッケージ [`@tik-choco/mistlib-web`](https://www.npmjs.com/package/@tik-choco/mistlib-web) | [P2P マルチプレイゲームの導入ガイド](https://tik-choco-lab.github.io/mistlib-examples/examples/web/p2p-multiplayer.html)（英語）、続けて [Web ラッパーの README](https://github.com/tik-choco-lab/mistlib-examples/blob/main/wrappers/web/README.ja.md) |
| ブラウザーとつながる Unity のゲームやアプリ（Unity 6） | [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/unity) の Unity ラッパー（エンジン `0.8.0-beta.6`） | [Unity とブラウザでメッセージをやり取りする](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.ja.md#unity-とブラウザでメッセージをやり取りする) |
| Unity どうしだけでつながるアプリ | [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity)（Unity Package Manager、エンジン `0.7.1` 同梱） | [README](https://github.com/tik-choco-lab/mistlib-unity/blob/main/README.ja.md) のパッケージの選び方とインストール。ブラウザーのチュートリアルやデモとはつながりません |
| Python のツールや他のエンジン | [mistlib のリリース](https://github.com/tik-choco-lab/mistlib/releases/latest)のネイティブライブラリ。Python ラッパーは [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples/tree/main/wrappers/python) | [mistlib-examples の README](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.ja.md) |
| エンジンを直接呼ぶ | npm パッケージ [`@tik-choco/mistlib`](https://www.npmjs.com/package/@tik-choco/mistlib)（WebAssembly） | [mistlib の README](https://github.com/tik-choco-lab/mistlib/blob/main/README.ja.md) |

ピアどうしは同じエンジンのバージョンを読み込んだときだけつながります。チュートリアルとデモは
`@tik-choco/mistlib@0.8.0-beta.6` と `@tik-choco/mistlib-web@0.3.1-beta.7` を使うので、この版に固定して
（`npm install --save-exact`）インストールしてください。npm の `latest` タグの版はこれらとつながりません。
MistLib はベータ版で、API はまだ安定していません。Unity パッケージは試験版です。
2 つの Unity パッケージはどちらも `com.tik-choco.mistlib` という名前なので、1 つだけを入れてください。

MistLib はオープンソースです。エンジン（[mistlib](https://github.com/tik-choco-lab/mistlib)）は MPL-2.0、
ラッパーとサンプル（[mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples)）は Apache-2.0 です。

### 手元のコピーでチュートリアルを動かす

必要なのは Python 3、最新のブラウザー、インターネット接続だけです。ビルドやアカウントは不要です。

1. [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples) をクローンします。
2. リポジトリのルートで `python3 -m http.server 8000 --bind localhost` を実行します。
3. `http://localhost:8000/examples/web/tutorial/` を開き、**ルームリンク**で 2 つ目のタブを開きます。
4. 両方のタブに `Connected!` と表示されたら、片方から送信し、もう片方から返信します。

2 台の端末で試す手順を含む詳細は
[同じ PC の 2 つのタブでメッセージをやり取りする](https://github.com/tik-choco-lab/mistlib-examples/blob/main/README.ja.md#同じ-pc-の-2-つのタブでメッセージをやり取りする)にあります。

## 検証済みの範囲 { #what-has-been-tested }

測定結果は、測っていない範囲と一緒に公開します。

**1 台の PC での再接続（2026-12-10）。**
MistLib のネイティブ（Rust）エンジンを使うコマンドラインアプリ [mistl](https://github.com/tik-choco/mistl) で、
1 台の Linux PC 上の 2 つのプロセスを測りました。
シグナリングには同じ PC 上のリレーを使い、STUN と TURN は使っていません。各項目 10 回の試行です。

| 項目 | 修正前 | 修正後（中央値） |
| --- | --- | --- |
| 片方のピアを通常の手順で再起動した後、メッセージが再び届くまで | 約 29 秒 | 0.11 秒 |
| 片方のピアのネットワークを OFF にして ON に戻した後、メッセージが再び届くまで | 約 24 秒 | 0.11 秒 |
| 片方のピアを強制終了して再起動した後、メッセージが再び届くまで | 約 11 秒（10 回中 9 回成功） | 約 11 秒（10 回中 10 回成功） |

初回の接続は約 1 秒で、テストメッセージ 200 件はすべて届きました。
修正は mistl の `develop` ブランチ（コミット `ec15d20`）にあり、mistl のリリースにはまだ入っていません。
詳しくは[測定レポート](https://github.com/tik-choco/mistl/blob/develop/docs/connect-eval.md)（英語）を参照してください。

**まだ測っていないもの:** Web と Unity の SDK、2 台の PC、家庭用ルーターと NAT 越え、TURN、
公開の Nostr リレー、Windows と macOS、3 人以上、長時間の接続。
この結果が示すのは、1 台の PC 上で再起動後に通信が戻ることです。
別々の回線にいるプレイヤーがどのくらいの割合でつながるかは、まだ示していません。
自分の環境で確かめるには、別々の回線につないだ 2 台の端末でチュートリアルを開いてください。

## 使用例

[TC Home](https://tik-choco.github.io/tc-home/) に、MistLib で状態を P2P 共有するブラウザーアプリ
（TC Space、TC Town、TC Chat など）が並んでいます。これらのアプリは tik-choco が作っています。

## 製品の役割と関係 { #products }

MistLib がエンジンで、ほかの製品はそれを包むか、その上に機能を 1 つ足すものです。
エンジン以外のライブラリは、アプリに必要な場合だけ使ってください。チュートリアルには不要です。

| 製品 | 役割 | 依存先 |
| --- | --- | --- |
| [mistlib](https://github.com/tik-choco-lab/mistlib) | エンジン（Rust、WebAssembly、ネイティブの C ABI）。ルーム、ピアの発見、メッセージ、ストレージ、メディア | — |
| [mistlib-examples](https://github.com/tik-choco-lab/mistlib-examples) | Web・Python・Unity のラッパー、チュートリアル、デモ | mistlib（版を固定） |
| [mistlib-unity](https://github.com/tik-choco-lab/mistlib-unity) | Unity どうしだけのプロジェクト向けの Unity パッケージ | 同梱の mistlib `0.7.1` |
| [mistsign](https://github.com/tik-choco-lab/mistsign) | Web アプリ向けの電子署名、信頼、複数人の合意 | [mistseed](https://github.com/tik-choco/mistseed)。mistlib の接続はアプリが渡す |
| [mistvault](https://github.com/tik-choco-lab/mistvault) | TypeScript アプリ向けの、ブラウザーで暗号化する分散保管庫 | 接続はアプリが渡す。mistl が保管を担う |
| [mistai](https://github.com/tik-choco-lab/mistai) | AI モデルの共有接続と P2P の AI ルーム（チャット、音声） | 接続はアプリが渡す |
| [mistlib-mcp](https://github.com/tik-choco-lab/mistlib-mcp) | ブラウザーアプリの機能を MCP ツールとして mistl に公開する | アプリの既存のノード |
| [mistl](https://github.com/tik-choco/mistl)（tik-choco） | ネイティブエンジンで動くデスクトップのデーモンと CLI。`mistl mcp` のゲートウェイが、アプリの公開したツールを手元の AI エージェントに渡す | mistlib（ネイティブ） |
| [Protocol](https://tik-choco-lab.github.io/protocol/) | tik-choco のアプリ間で共有するデータの取り決め | — |

## AI エージェント向け { #for-ai-agents }

コーディングエージェントは [llms.txt](../llms.txt)（英語）から始められます。上の製品の一覧、インストールのコマンド、
固定する版、リンクをテキストでまとめています。エンジンの
[llms.txt](https://github.com/tik-choco-lab/mistlib/blob/main/llms.txt) と
[Agent Skills](https://github.com/tik-choco-lab/mistlib/blob/main/skills/README.md) は、版の固定、Unity パッケージの選び方、
最初のメッセージ交換の確かめ方を扱います。
ブラウザーを使わずに 2 つのピアを確かめるには、mistlib-examples の Python ピアを 2 つ動かします
（`just fetch 0.8.0-beta.6` のあと、`cli_client.py --remote-relays` を 2 つのプロセスで実行）。
動いているブラウザーアプリの機能をエージェントから呼ぶには、mistlib-mcp でアプリを
[mistl の MCP ゲートウェイ](https://github.com/tik-choco/mistl/blob/main/docs/mcp.md)とペアリングします。

## MistNet を使っていた方へ

[MistNet](https://github.com/tik-choco-lab/mistnet) は以前の Unity 専用ライブラリで、既存のプロジェクト向けに引き続き公開しています。
MistLib は現在のライブラリで、ブラウザーとネイティブアプリでも動きます。新しいプロジェクトは MistLib で始めてください。
経緯と MistLib の元になった研究は[これまでのプロジェクト](../legacy.md)（英語）にあります。

## コミュニティ

途中であきらめた場合も含めて、止まった箇所を [Discord](https://discord.gg/QYsED3sB8X) か
[mistlib-examples の Issue](https://github.com/tik-choco-lab/mistlib-examples/issues) で教えてください。
段階（読む・試す・作る）、ブラウザーか Unity のバージョン、パッケージのバージョンを添えてください。
エンジンの不具合は [mistlib の Issue](https://github.com/tik-choco-lab/mistlib/issues) に報告してください。
