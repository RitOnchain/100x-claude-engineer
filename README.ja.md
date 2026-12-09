<div align="center">

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語**

<p>
  <a href="https://github.com/RitOnchain/100x-claude-engineer">
    <img alt="100x Claude Engineer：パーカー姿の猫が Claude のシンボルの前でノートパソコンを使ってコードを書いている。" src="assets/banner.png" width="100%">
  </a>
</p>

[![You + 100x Claude Engineer = the power of 100 engineers](https://img.shields.io/badge/You_%2B_100x_Claude_Engineer_%3D-the_power_of_100_engineers-D97757?style=for-the-badge&labelColor=1F1E1D)](#これは何)

[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757?style=flat-square&logo=claude&logoColor=white)](#インストール)
[![Skills](https://img.shields.io/badge/skills-7-D97757?style=flat-square)](#できること)
[![Specialist lenses](https://img.shields.io/badge/specialist_lenses-12-D97757?style=flat-square)](#あなたの-100x-チーム)
[![Playbooks](https://img.shields.io/badge/playbooks-10-D97757?style=flat-square)](#できること)
[![CI](https://img.shields.io/github/actions/workflow/status/RitOnchain/100x-claude-engineer/ci.yml?branch=main&style=flat-square&label=tests&logo=github)](https://github.com/RitOnchain/100x-claude-engineer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-1F1E1D?style=flat-square)](LICENSE)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🚀 インストール](#インストール)** &nbsp;·&nbsp; **[🧠 あなたの 100x チーム](#あなたの-100x-チーム)** &nbsp;·&nbsp; **[🎬 動作を見る](#動作を見る)** &nbsp;·&nbsp; **[⚙️ 仕組み](#仕組み)** &nbsp;·&nbsp; **[🧪 実例](#実例)** &nbsp;·&nbsp; **[📚 ドキュメント](#ドキュメント)**

⭐ 時間の節約になったら、ほかの人が見つけられるようにスターをお願いします。[@RitOnchain](https://x.com/RitOnchain) をフォローすると、ほぼ毎日新しい無料ツールやガイドが届きます。

</div>

---

## これは何

`/100x:build a Telegram agent that handles all my GTM` と入力すると、シニアアーキテクト、セキュリティリード、QA がすべてのプロンプトに参加します。**しかも誰も株を要求しません。**

12 のシニアロールが計画し、作り、Claude が「完了」と言う前に本当に動くことを証明します。

> このページは英語版 README の翻訳です。内容が異なる場合は[英語版](README.md)が優先されます。コマンドとプロンプトは英語のまま、そのままコピーして使えます。

## インストール

Claude Code で：

```text
/plugin marketplace add RitOnchain/100x-claude-engineer
/plugin install 100x@ritonchain
```

あとは仕事を任せるだけ：

```text
/100x:build a Telegram agent that handles all my GTM
```

Claude Code と、`python3` で使える Python 3.9 以上が必要です（macOS、Linux、または Windows の WSL）。ほかに入れるものはありません。そのほかの方法とアンインストール方法：[docs/install.md](docs/install.md)。

### Claude アプリで（デスクトップ版とウェブ版）

プラグインは Claude Code 向けです。同じ方法を Claude アプリ用のスキルとしても提供しています：

[![Try it in Claude](https://img.shields.io/badge/Try_it_in_Claude-no_install-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Read%20https%3A%2F%2Fgithub.com%2FRitOnchain%2F100x-claude-engineer%2Fblob%2Fmain%2Fclaude-app%2FSKILL.md%20and%20follow%20that%20method%20for%20this%20conversation.%20Its%20references%2F%20files%20are%20in%20the%20engine%2F%20folder%20of%20the%20same%20repo%20%28lenses%2C%20playbooks%2C%20unslop.md%2C%20templates%2Fplan.md%29%3A%20read%20only%20the%20ones%20my%20task%20needs.%20Start%20by%20asking%20me%20what%20I%20want%20to%20build%2C%20one%20question%20at%20a%20time.)
[![Download for the Claude app](https://img.shields.io/badge/Download-skill_ZIP-1F1E1D?style=for-the-badge)](https://github.com/RitOnchain/100x-claude-engineer/raw/main/dist/100x-engineer.zip)

**Try it in Claude** を押すと、Claude がこのリポジトリから方法を読み込むチャットが開きます。インストール不要ですが、ウェブアクセスをオンにする必要があります。**Download** で `100x-engineer.zip` を取得し、Claude アプリの **Customize → Skills → + → Upload a skill**（[claude.ai/customize/skills](https://claude.ai/customize/skills)）で一度アップロードすれば、何かを作るよう頼むたびに Claude がこのスキルを使います。

## あなたの 100x チーム

中規模・大規模のタスクには必要なシニアだけが付きます。オレンジのカードは、[記録した実行](docs/examples/)で Telegram GTM エージェントを作ったときに彼らが見つけた実際の問題です：

<img alt="あなたの 100x チーム：Architect、Backend、API、Data、Security、Frontend、Accessibility、Performance、Reliability、QA、DevOps、Product。6 枚のカードは記録した実行で見つかった実際の問題です。" src="assets/team-dark.svg" width="100%">

さらに **10 のプレイブック**が、よく出てくる仕事（ログイン、決済、アップロード、バックグラウンドジョブなど）の計画をあらかじめ用意し、**unslop** の工程が UI・コード・文章からありがちな「AI っぽさ」を取り除きます。

## 動作を見る

<p align="center">
  <img src="assets/demo.svg" width="100%" alt="記録した実行：/100x:build a Telegram agent that handles all my GTM。コードを書く前に 4 つのリスクに対処し、レビューで実際のバグを発見、9/9 のチェックに合格、仕込んだバグを検出し、ジョブは PROVEN。">
</p>

<sub>実際の実行を要点だけに短縮したものです。計画・レポート・作られたコードの全体：<a href="docs/examples/01-telegram-gtm-agent/">例 1</a>。</sub>

## 仕組み

1. **地図を一度作り、読む量を減らす。** AI を呼ばない純粋な Python スクリプトが、プロジェクトの 1 ページの地図を書きます：スタック、コマンド、フォルダ、ルート、データモデル、環境変数。Claude はリポジトリを探し回る代わりにこれを読み、`x100 find` がタスクに関係するファイルを正確に示します。更新時は変更されたファイルだけを読み直します。
2. **チームのように考える。ただし必要な分だけ。** すべてのタスクはまず規模を見積もります。誤字は計画せずに直すだけ。機能には、対応するプレイブック（ログイン、決済、アップロード…）から作った 1 画面の計画と、関係する専門レンズ（セキュリティ、バックエンド、データ、フロントエンドなど）だけが付きます。質問ではなくデフォルトの案が返ってきます。
3. **「完了」と言う前に証明する。** すべての計画は、実際のコマンドによるチェックで終わります。コードが変わると証拠は古くなり、最もリスクの高いチェックは仕込んだバグで実際に失敗できることが示され、ストップガードが未証明のまま Claude が終わるのを防ぎます。

```mermaid
flowchart LR
    P["/100x:build a Telegram agent<br/>that handles all my GTM"] --> M["地図を読む<br/>(~1–3k tokens)"]
    M --> S{"規模を見積もる"}
    S -->|極小 / 小| B["作る + 関連テストを実行"]
    S -->|中 / 大| L["プレイブック + 必要な<br/>レンズだけ → 計画"]
    L --> B2["小さな手順で作る"]
    B2 --> C["x100 check all<br/>+ 仕込んだバグ 1 つ"]
    C -->|未合格のチェックあり| G["ストップガード：<br/>続行"]
    G --> B2
    C -->|すべて証明済み| D["x100 done → レポート"]
```

## できること

| コマンド | 内容 |
|---|---|
| `/100x:build <task>` | 一連の流れ：地図、規模の見積もり、計画、構築、証明、引き渡し。作る依頼なら Claude が自動で使うこともあります。 |
| `/100x:plan <task>` | 変更できるデフォルト付きの 1 画面の計画だけを作ります。何も変更しません。 |
| `/100x:fix <problem>` | 再現し、本当の原因を見つけ、修正前に失敗するテストを書き、証明します。 |
| `/100x:review [scope]` | 新しいコンテキストのレビューエージェントによるシニアレビュー：重要度順の指摘を、ファイル・行・修正方法付きで。 |
| `/100x:map` | プロジェクトの地図を作成・更新し、プロジェクトを 8 行で要約します。 |
| `/100x:unslop [scope]` | ありがちな AI っぽい UI・コード・文章を見つけ、意図のある選択に置き換えます。 |
| `/100x:status` | 現在のジョブの状況。休憩や利用上限のあとに再開できます。 |

中身：**12 の専門レンズ**（アーキテクチャ、バックエンド、API、データ、セキュリティ、フロントエンド、アクセシビリティ、パフォーマンス、信頼性、テスト、DevOps、プロダクト）、**10 のプレイブック**（ログイン、CRUD API、決済、ファイルアップロード、バックグラウンドジョブ、検索、通知、リアルタイム、ダッシュボード、新規プロジェクト）、**unslop ガイド**、レビューエージェント、2 つのフック。Claude Code によると常時のコストは約 739 tokens で、レンズとプレイブックはタスクに必要なときだけ読み込まれます。

## 実例

- [**1 つのプロンプトから Telegram GTM エージェント**](docs/examples/01-telegram-gtm-agent/)：`build a Telegram agent that handles all my GTM`。リードを保存し、アプローチ文を下書きし、フォローアップを管理し、毎日のまとめを送ります。使えるのはあなたのチャットだけ。レビューで実際のバグ（クラッシュでリードが失われうる）を発見し、9/9 のチェックに合格、仕込んだバグを検出。コード全体付き。
- [**そのエージェントに機能を追加**](docs/examples/02-add-lead-scoring/)：`add lead scoring`。すべてのリードに 0〜100 のスコアが付き、`/top` で上位 5 件を表示。既存のデータベースも安全にアップグレードされ、5/5 のチェックに合格、仕込んだバグを検出。
- [**自分たちが書いていないコードのレビュー**](docs/examples/03-review-existing-code/)：オープンソースの Next.js アプリの API ルート。ブロッカーを 1 つ発見：未ログインのリクエストが投稿の所有者チェックを通過してしまう。

5 つの実際のリポジトリ（19〜7,033 ファイル）での地図の速度：初回 4 秒未満、2 回目以降 0.3 秒未満、地図は常に 10 KB 以下。[ベンチマーク](docs/benchmarks.md)。

## 制限

- **Claude をより丁寧にしますが、完璧にはしません。** チェックが証明するのはテストした内容だけです。計画の “Out of scope” の行を読んでください。
- **計画には少し先行コストがかかります。** 中規模・大規模タスクは計画とチェックに tokens を使い、極小タスクは省略します。セッション全体での tokens 節約量はまだモデル実行で測定していません。[ベンチマーク](docs/benchmarks.md)は地図のみが対象です。
- **地図はパターンベースです。** 一般的なフレームワーク（Next.js、Express、FastAPI、Django、Flask、Rails、Laravel、Spring、Go、Rust web）のルート、モデル、環境変数を見つけます。特殊な構成ではルートが少なく表示されることがありますが、`x100 find` はパスとシンボルを検索します。
- **ストップガードがブロックするのは 1 ターンに 1 回だけ**で、その後は Claude が止まって説明できるので、セッションを閉じ込めることはありません。
- **Windows** では WSL が必要です（フックが `python3` を呼びます）。
- **すべてあなたのマシン上で完結します。** エンジンはネットワーク通信をせず、プロジェクト内の `.100x/` フォルダにだけ書き込みます。

## よくある質問

**小さなタスクが遅くなりませんか？** なりません。極小タスクは計画を完全に省略し、小さなタスクは 3 行の計画だけです。完全な計画とチェックが付くのは中規模・大規模タスクだけです。

**コードスタイルを変えたり、ライブラリを追加したりしますか？** 地図に従い、すでにあるライブラリと重複するものは決して追加しないよう指示されています。

**途中でジョブを止めたいときは？** そう伝えてください。Claude が `x100 close "reason"` を実行し、ガードがオフになります。あなたの入力が必要なときは、ガードを自分で一時停止します。

**`.100x/` はコミットすべき？** お好みで。地図、計画、証拠が入っています。個人作業なら無視してよく、チームで地図を共有したいならコミットしてください。

**地図だけ使えますか？** はい：`/100x:map` を実行してから、Claude に何でも聞いてください。SessionStart フックが新しいセッションごとに地図を示します。

## ドキュメント

| ページ | 内容 |
|---|---|
| [Install](docs/install.md) | Claude Code、Claude アプリ、手動インストール、アンインストール、動作要件 |
| [How it works](docs/how-it-works.md) | 地図、ルーティング、レンズ、プレイブック、チェック、フック、`.100x/` フォルダ |
| [Benchmarks](docs/benchmarks.md) | 5 つの実際のリポジトリでの地図の速度とサイズ |
| [Examples](docs/examples/) | 計画、証拠、差分付きの 3 つの記録した実行 |

（ドキュメントページは英語です。）

## 貢献とセキュリティ

アイデア、新しいプレイブック、レンズの改善を歓迎します。[CONTRIBUTING.md](CONTRIBUTING.md) をご覧ください。セキュリティ上の問題の報告は [SECURITY.md](SECURITY.md) へ。

## @RitOnchain のほかのプロジェクト

| | |
|---|---|
| [quants.md](https://quants.md) | トレーダー向けの Claude Code コンポーネント：[skills](https://quants.md/skills/)、[agents](https://quants.md/agents/)、MCP サーバー、フック、ブローカー |
| [hft.md](https://hft.md) | インタラクティブな 3D で学ぶクオンツファイナンス：レッスン、数式、面接問題 |
| [The Claude Quant Playbook](https://hft.md/claude-quant/) | Claude でトレーディングシステムを作る |
| [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | Claude でシステマティックトレードを学ぶ無料コースとツールキット |

> [!TIP]
> **気に入りましたか？** Claude ユーザー向けの新しい無料ツールやガイドを、ほぼ毎日 𝕏 で発信しています。
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

## ライセンス

MIT © Venus（[@RitOnchain](https://x.com/RitOnchain)）。[LICENSE](LICENSE) をご覧ください。

<sub>非公式のコミュニティプロジェクトです。Anthropic とは提携しておらず、承認も受けていません。Claude および Claude のロゴは Anthropic, PBC の商標です。</sub>
