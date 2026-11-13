# インスタAI 全部入りパック

「スキル」は、AIに渡す手順書のことです。このパックには、その手順書と、リール動画の編集の指示文が入っています。
上から順に、押す・打つ・貼るだけで始められます。動画を見る必要はありません。

## 目次

1. はじめ方（AIごと。Claude Code・Codex の人は A・B・C の3つ。Mac・Windows 両対応）
2. AIに聞かれたら、こう返す
3. 中身一覧
4. 動画編集の使い方
5. 詰まったとき3点
6. 置き場所が違うとき

## 1. はじめ方

先に、使うAIを1つ選びます。迷ったら「ChatGPT・Claude のアプリ」で始めてください。あとから切り替えても無駄になりません。
Claude Code と Codex は、Mac でも Windows でも使えます。どちらも、パソコンに文字で指示を出す画面（Mac は「ターミナル」、Windows は「PowerShell」）にコマンドを貼って進めます。打ち間違えても壊れません。サイトの「はじめる」と同じ順・同じ言葉です。

| | Mac | Windows |
|---|---|---|
| 文字で指示を出す画面 | ターミナル（command＋スペース →「ターミナル」） | PowerShell（スタートボタン →「PowerShell」） |
| 貼り付け | command＋V | Ctrl＋V（PowerShell は右クリックでも可） |
| AI を止めて元の画面に戻る | control＋C を2回 | Ctrl＋C を2回 |
| 作業フォルダ | `~/insta-ai` | `%USERPROFILE%\insta-ai`（例：`C:\Users\あなたの名前\insta-ai`） |

### Claude Code を使う人

やることは A・B・C の3つです。どれも「コピーして、ターミナル（Windows は PowerShell）に貼って、Enter」です。

**A. Claude Code を入れる（初回だけ）**

すでに Claude Code が入っている人は B へ進みます。

Mac：command＋スペースを押し、「ターミナル」と打って Enter。次の1行を貼ります。
```bash
curl -fsSL https://claude.ai/install.sh | bash && claude --version
```
「command not found: claude」や「~/.local/bin is not in your PATH」と出たら、次の1行を貼って Enter し、ターミナルを開き直してから、もう一度貼ります。
```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
```

Windows：スタートボタンを押して「PowerShell」と打ち、「Windows PowerShell」を開きます（管理者として実行する必要はありません）。次の1行を貼ります。
```powershell
irm https://claude.ai/install.ps1 | iex
```
終わったら PowerShell を閉じて開き直し、`claude --version` を貼ります。「claude は認識されません」と出たら、もう一度 PowerShell を開き直します。Git for Windows は入れなくても動きます。

うまくいった印：最後に数字（バージョン）が出ます。

**B. zip を受け取って、手順書を入れる**

サイトの「全部入りzipをダウンロード」を押します（開かなくて大丈夫です）。次の1行をそのまま貼ります。作業フォルダを作り、zip を開き、手順書を置くところまで自動でやります（「insta-ai-all (1).zip」のような名前でも動きます）。

Mac（Safari が先に zip を開いてしまった場合も動きます。「“ターミナル”が“ダウンロード”フォルダ内のファイルにアクセスしようとしています」と出たら「許可」を押します）：
```bash
mkdir -p ~/insta-ai && cd ~/insta-ai && Z=$(ls -t ~/Downloads | grep "^insta-ai-all.*\.zip$" | head -1); D=$(ls -t ~/Downloads | grep "^insta-ai-all" | grep -v "\.zip$" | head -1); if [ -n "$Z" ]; then unzip -oq ~/Downloads/"$Z" -d insta-ai-all; elif [ -n "$D" ]; then rm -rf insta-ai-all && cp -R ~/Downloads/"$D" insta-ai-all; fi; if [ -d insta-ai-all/insta-ai-create ]; then mkdir -p .claude/skills && cp -R insta-ai-all/insta-ai-create .claude/skills/ && sh insta-ai-all/insta-ai-safety/apply.sh && ls .claude/skills; else echo "zip が見つかりません。ダウンロードし直してください"; fi
```
Windows：
```powershell
$W="$HOME\insta-ai"; New-Item -ItemType Directory -Force $W | Out-Null; Set-Location $W; $Z=Get-ChildItem "$HOME\Downloads" -Filter "insta-ai-all*.zip" | Sort-Object LastWriteTime -Descending | Select-Object -First 1; if ($Z) { Expand-Archive -LiteralPath $Z.FullName -DestinationPath "$W\insta-ai-all" -Force; $S="$W\.claude\skills"; New-Item -ItemType Directory -Force $S | Out-Null; if (Test-Path "$S\insta-ai-create") { $B="$S\insta-ai-backup-$(Get-Date -Format yyyyMMddHHmmss)"; New-Item -ItemType Directory $B | Out-Null; Move-Item "$S\insta-ai-create" $B }; Copy-Item -Recurse "$W\insta-ai-all\insta-ai-create" $S; powershell -NoProfile -ExecutionPolicy Bypass -File "$W\insta-ai-all\insta-ai-safety\apply.ps1"; Get-ChildItem $S | Select-Object -ExpandProperty Name } else { Write-Host "zip が見つかりません。ダウンロードし直してください" }
```
うまくいった印：「安全設定：OK」と `insta-ai-create` が出ます。作業フォルダ内で進めるためのルールと設定ファイルを配置します。「安全設定：OK」は配置完了の表示です。有効な権限は、起動したAIの権限画面でも確認してください。「zip が見つかりません」と出たら、zip をダウンロードし直して、同じ1行を貼り直します。

**C. 起動して、ログインして、最初の1行を貼る**

Mac：
```bash
cd ~/insta-ai && claude
```
Windows：
```powershell
cd ~\insta-ai; claude
```
初回は案内に沿ってログインします。「Do you trust the files in this folder?」と出たら Enter（Yes）。起動したら、次の1行を貼ります。
```
インスタAIのスキル（/insta-ai-create）で、私のプロフィールの、表示名と紹介文を作って。質問せず、足りないところは要確認と書いて仮置きで、そのまま案まで出して。
```
出てくるもの：この1行はプロフィール用なので、表示名と紹介文の案と、選んだ理由が出ます。台本（日付とタイトル・台本の本文・撮影メモ）、フィード投稿（ページごとの見出し・本文・配置）、ストーリー（1枚ごとの本文・使う素材）を作る人は、サイトの「はじめる」で作りたいものを選ぶと、言葉と「出てくるもの」が切り替わります。AIが「要確認」と書いた所は、あなたの本当のことに書き換える場所です。
次の日に続きをやるときは、ターミナル（Windows は PowerShell）を開いて C の1行だけを貼れば始められます。

### Codex を使う人

やることは A・B・C の3つです。どれも「コピーして、ターミナル（Windows は PowerShell）に貼って、Enter」です。

**A. Codex を入れる（初回だけ）**

すでに Codex が入っている人は B へ進みます。

Mac：command＋スペースを押し、「ターミナル」と打って Enter。Codex には Node.js が要ります。先に `node -v` と打ち、数字が出なければ https://nodejs.org から LTS を入れて、ターミナルを開き直します。次の1行を貼ります。「EACCES」「permission denied」と出たら、`sudo npm install -g @openai/codex` を貼り、Mac のパスワード（画面には出ません）を打ちます。
```bash
npm install -g @openai/codex && codex --version
```

Windows：スタートボタンを押して「PowerShell」と打ち、「Windows PowerShell」を開きます。Windows では Node.js は要りません。OpenAI 公式のインストーラーを使う次の1行を貼ります。
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"
```
終わったら PowerShell を閉じて開き直し、`codex --version` を貼ります。

うまくいった印：最後に数字（バージョン）が出ます。

**B. zip を受け取って、手順書を入れる**

サイトの「全部入りzipをダウンロード」を押します（開かなくて大丈夫です）。次の1行をそのまま貼ります。作業フォルダを作り、zip を開き、手順書を置くところまで自動でやります（「insta-ai-all (1).zip」のような名前でも動きます）。

Mac（Safari が先に zip を開いてしまった場合も動きます。「“ターミナル”が“ダウンロード”フォルダ内のファイルにアクセスしようとしています」と出たら「許可」を押します）：
```bash
mkdir -p ~/insta-ai && cd ~/insta-ai && Z=$(ls -t ~/Downloads | grep "^insta-ai-all.*\.zip$" | head -1); D=$(ls -t ~/Downloads | grep "^insta-ai-all" | grep -v "\.zip$" | head -1); if [ -n "$Z" ]; then unzip -oq ~/Downloads/"$Z" -d insta-ai-all; elif [ -n "$D" ]; then rm -rf insta-ai-all && cp -R ~/Downloads/"$D" insta-ai-all; fi; if [ -d insta-ai-all/insta-ai-create ]; then mkdir -p ~/.agents/skills && cp -R insta-ai-all/insta-ai-create ~/.agents/skills/ && sh insta-ai-all/insta-ai-safety/apply.sh && ls ~/.agents/skills; else echo "zip が見つかりません。ダウンロードし直してください"; fi
```
Windows：
```powershell
$W="$HOME\insta-ai"; New-Item -ItemType Directory -Force $W | Out-Null; Set-Location $W; $Z=Get-ChildItem "$HOME\Downloads" -Filter "insta-ai-all*.zip" | Sort-Object LastWriteTime -Descending | Select-Object -First 1; if ($Z) { Expand-Archive -LiteralPath $Z.FullName -DestinationPath "$W\insta-ai-all" -Force; $S="$HOME\.agents\skills"; New-Item -ItemType Directory -Force $S | Out-Null; if (Test-Path "$S\insta-ai-create") { $B="$S\insta-ai-backup-$(Get-Date -Format yyyyMMddHHmmss)"; New-Item -ItemType Directory $B | Out-Null; Move-Item "$S\insta-ai-create" $B }; Copy-Item -Recurse "$W\insta-ai-all\insta-ai-create" $S; powershell -NoProfile -ExecutionPolicy Bypass -File "$W\insta-ai-all\insta-ai-safety\apply.ps1"; Get-ChildItem $S | Select-Object -ExpandProperty Name } else { Write-Host "zip が見つかりません。ダウンロードし直してください" }
```
うまくいった印：「安全設定：OK」と `insta-ai-create` が出ます。作業フォルダ内で進めるためのルールと設定ファイルを配置します。「安全設定：OK」は配置完了の表示です。有効な権限は、起動したAIの権限画面でも確認してください。古い版の Codex で「スキルが見つからない」と言われたときだけ、Mac は `mkdir -p ~/.codex/skills && cp -R ~/insta-ai/insta-ai-all/insta-ai-create ~/.codex/skills/`、Windows は `New-Item -ItemType Directory -Force "$HOME\.codex\skills" | Out-Null; Copy-Item -Recurse -Force "$HOME\insta-ai\insta-ai-all\insta-ai-create" "$HOME\.codex\skills\"` も貼ります。「zip が見つかりません」と出たら、zip をダウンロードし直して、同じ1行を貼り直します。

**C. 起動して、ログインして、最初の1行を貼る**

Mac：
```bash
cd ~/insta-ai && codex
```
Windows：
```powershell
cd ~\insta-ai; codex
```
初回は案内に沿ってログインします。「Do you trust the files in this folder?」と出たら Enter（Yes）。Windows で初回に「サンドボックス（安全に作業する仕組み）」の設定を聞かれたら、案内どおりに進めます。起動したら、次の1行を貼ります。
```
insta-ai-create のスキルで、私のプロフィールの、表示名と紹介文を作って。質問せず、足りないところは要確認と書いて仮置きで、そのまま案まで出して。
```
出てくるもの：この1行はプロフィール用なので、表示名と紹介文の案と、選んだ理由が出ます。台本（日付とタイトル・台本の本文・撮影メモ）、フィード投稿（ページごとの見出し・本文・配置）、ストーリー（1枚ごとの本文・使う素材）を作る人は、サイトの「はじめる」で作りたいものを選ぶと、言葉と「出てくるもの」が切り替わります。AIが「要確認」と書いた所は、あなたの本当のことに書き換える場所です。
次の日に続きをやるときは、ターミナル（Windows は PowerShell）を開いて C の1行だけを貼れば始められます。

### ChatGPT・Claude のアプリを使う人

**① 手順書をコピーする**（サイトの「はじめる」で「ChatGPT・Claudeのアプリ」を選び、手順3で作りたいものを選んでから、「手順書をコピー」ボタンを押します。迷ったら「手順書を全部コピー」でも使えますが、長いので入力欄に入らないことがあります）

**② AIを開く**（新しいチャットを開きます）

**③ 貼る**
1. 入力欄に貼って送ります。長いので、AIの返事が出るまで待ちます。
2. 返事が出たら、次の1行を貼って送ります。
```
いま貼った手順書を使って、私のプロフィールの、表示名と紹介文を作って。質問せず、足りないところは要確認と書いて仮置きで、そのまま案まで出して。
```
出てくるもの：この1行はプロフィール用なので、表示名と紹介文の案と、選んだ理由が出ます。台本（日付とタイトル・台本の本文・撮影メモ）、フィード投稿（ページごとの見出し・本文・配置）、ストーリー（1枚ごとの本文・使う素材）を作る人は、サイトの「はじめる」で作りたいものを選ぶと、言葉と「出てくるもの」が切り替わります。AIが「要確認」と書いた所は、あなたの本当のことに書き換える場所です。

サイトを開けない人は、zip の中の `全部入り_アプリ用.md` を開いて全文をコピーし、①のかわりに使います（ボタンと同じ内容です）。`SKILL.md` だけを貼ると、AIが読めない参照資料が出るので、使わないでください。

## 2. AIに聞かれたら、こう返す

質問が来たときの返し方です。3点まとめて来ることもあります。まとめて返してOKです。そのままコピーして、（ ）や〇〇のところだけ書き換えて送ります。

**3点まとめて返す**
```
ジャンルは〇〇です。見る人は、（どんな場面で何に）困っている人です。使える素材は、スマホで撮れる手元の動画と写真です。ないものは作らないでください。私が実際に試したことは（ここに書く）です。ない場合は、見る人への呼びかけで作ってください。
```

**聞かれたこと：ジャンル・見る人・経験（どんな人に、何を届けたいか）**
```
ジャンルは〇〇です。見る人は、（どんな場面で何に）困っている人です。私が実際に試したことは（ここに書く）です。ない場合は、見る人への呼びかけで作ってください。
```

**聞かれたこと：何を作りたいか・どこまで決まっているか**
```
まだ何も決まっていません。まず、いちばん簡単なものから1つ一緒に作ってください。
```

**聞かれたこと：実績・画像・動画など、私が持っていないもの**
```
それは持っていません。ないものは作らず、今ある材料だけでできる形にしてください。
```

## 3. 中身一覧

```
README.md
全部入り_アプリ用.md   アプリに貼る連結済みの1ファイル（サイトの「手順書を全部コピー」と同じ内容。スキルのフォルダの外に置いてあります）
insta-ai-safety/        作業フォルダ用のルール・設定（Mac は apply.sh、Windows は apply.ps1 が作業フォルダに入れます）
insta-ai-create/        手順書の本体（SKILL.md と references/ の36本、合計37ファイル）。これだけを cp -R します
video-edit/            （動画編集用）
  howto_<形式>.md       形式ごとの作り方（6形式：アフレコ・VLOG・トーク・抽象マーケ・ランキング・比較）
  prompt_<形式>.md      AIに貼る指示文（6本）
  examples.md           作例の題名・形式・こんな人に
  howto_mystyle.md      自分の動画の型を作る（外注している編集の再現）の作り方
  prompt_mystyle.md     その指示文（①測って型の初版 ②再現して比べる ③型を直す（くり返す） ④仕上げ ⑤新しい素材 ⑥次回の一言）
```

- `video-edit/prompt_voiceover.md`：顔を出さず、あとから録った自分の声で、生活映像を合わせて作りたい人。
- `video-edit/prompt_vlog.md`：朝から外出までなど、日常を撮って説明につなげたい人。
- `video-edit/prompt_talk.md`：自分が話す映像があり、実績などを部品として差し込みたい人。
- `video-edit/prompt_abstract.md`：身近な題材を入口に、人が反応する理由を解説し、権威性や実績を部品として差し込みたい人。
- `video-edit/prompt_ranking.md`：紹介したいもの（ツール・商品・方法）が複数あり、順位をつけて見せたい人。
- `video-edit/prompt_comparison.md`：2つの考え方や2人を並べて、違いを見せたい人。

## 4. 動画編集の使い方

編集ソフトは使いません。AIが動画を組み立てます。動画の書き出しまでできるのは、パソコン（Mac・Windows）の Claude Code か Codex です（スマホ・iPad の人は、アプリで編集指示書の表まで作り、CapCut などで並べます）。Claude Code か Codex を、素材を置いたフォルダで開いて使います。動画の書き出しには ffmpeg という無料の動画ツールを使います。入っていなければ、AI に「ffmpeg を入れて」と頼めば入れてくれます（Mac は Homebrew、Windows は winget を使います）。

1. `video-edit/examples.md` の「こんな人に」を読んで、形式を1つ選びます。
2. `video-edit/howto_<形式>.md` の「用意するもの」を見て、素材を1つのフォルダに集めます。
3. `video-edit/prompt_<形式>.md` を開き、全文をコピーして、AIに貼ります。
4. 素材の名前や、出したい場面を聞かれたら、上の「こう返す」を使って答えます。
5. 出てくるもの：編集指示書（何秒に何を出すかの表）と、動画を書き出す手順です。手順どおりに実行すると、mp4 ができます。

## 4-2. 自分の動画の型を作る（外注している編集を AI で再現）

すでに同じ作り方で投稿している人は、`video-edit/howto_mystyle.md` を読み、`video-edit/prompt_mystyle.md` の①から順に Claude Code か Codex に貼ります。見本1本を測って型を作り、同じ素材から再現して見本との差を埋めるのをくり返して型を磨きます。仕上がったら、次からは一言で同じ作りの動画を書き出せます。

## 5. 詰まったとき3点

1. **貼ったのに動かない**：置き場所が違う場合が多いです。Claude Code は `.claude/skills/insta-ai-create/SKILL.md`、Codex は `~/.agents/skills/insta-ai-create/SKILL.md`（古い版の Codex は `~/.codex/skills/insta-ai-create/SKILL.md`）があるか、作業フォルダ（`~/insta-ai`）の中で、次で確認します（Mac はターミナル、Windows は PowerShell）。
```bash
ls .claude/skills/insta-ai-create/SKILL.md ~/.agents/skills/insta-ai-create/SKILL.md
```
Windows：
```powershell
Test-Path .claude\skills\insta-ai-create\SKILL.md, "$HOME\.agents\skills\insta-ai-create\SKILL.md"
```
（Windows では、見つかった方が True と表示されます）
2. **アプリで手順書として動かない**：ファイルの添付と、手順書としての登録は別です。サイトの「手順書を全部コピー」ボタン（または `全部入り_アプリ用.md` の全文）を、入力欄に貼って始めてください。
3. **動画編集で動画ツールが見つからない**：次を打って、エラーになったら、AIに「このパソコンに ffmpeg を入れて」と頼みます（Mac は `brew install ffmpeg`、Windows は `winget install Gyan.FFmpeg` で入ります。Windows は入れたあと PowerShell と AI を開き直します）。
```bash
ffmpeg -version
```

## 6. 置き場所が違うとき

お使いの版で場所が違う場合は、Claude Code・Codex それぞれのドキュメントの skills の項を見てください。

それでも「insta-ai-create のスキルで」が効かないときは、アプリを使う人と同じ方法に切り替えます。サイトの「手順書を全部コピー」ボタン（または `全部入り_アプリ用.md` の全文）を、AIの入力欄に貼って送ってから、最初の1行を「いま貼った手順書を使って、」で始めて送ります。
