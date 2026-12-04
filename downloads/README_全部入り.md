# インスタAI 手順書パック

「スキル」は、AIに渡す手順書のことです。このパックで、リール台本・プロフィール・フィード・ストーリー・動画編集の相談を、自分の題材で進められます。

## 中身

```
README.md              このファイル
全部入り_アプリ用.md    ChatGPT・Claude のアプリに添付する1枚（約1.1万字）
insta-ai-create/       手順書の本体（SKILL.md と references/）。Claude Code・Codex 用
insta-ai-safety/       作業フォルダの外を読まないためのルールと設定
```

## はじめ方

先に使うAIを1つ選びます。迷ったら「アプリ」で始めてください。あとから切り替えても無駄になりません。

### A. ChatGPT・Claude のアプリ（スマホ・パソコン）

1. AIで新しいチャットを開き、`全部入り_アプリ用.md` を添付して送ります。
2. 添付できないときは、ファイルを開いて全文をコピーし、入力欄に貼って送ります。
3. 返事が出たら、続けて次の1行を送ります。
```
いま渡した手順書を使って、リールの台本を作って。ジャンルは〇〇。見る人は（どんな場面で何に）困っている人。質問せず、足りないところは要確認と書いて仮置きで、そのまま台本まで出して。
```
`SKILL.md` だけを渡すと、AIが読めない参照が出るので使いません。

### B. Claude Code（Mac・Windows）

| | Mac | Windows |
|---|---|---|
| 指示を打つ画面 | ターミナル | PowerShell |
| 作業フォルダ | `~/insta-ai` | `%USERPROFILE%\insta-ai` |

1. 入れる（初回だけ）
   - Mac：`curl -fsSL https://claude.ai/install.sh | bash`
   - Windows：`irm https://claude.ai/install.ps1 | iex`（終わったら PowerShell を開き直す）
2. zip を ~/Downloads に保存して、手順書と安全設定を置く
   - Mac：
```bash
mkdir -p ~/insta-ai && cd ~/insta-ai && unzip -oq "$(ls -t ~/Downloads/insta-ai-all*.zip | head -1)" -d insta-ai-all && mkdir -p .claude/skills && cp -R insta-ai-all/insta-ai-create .claude/skills/ && sh insta-ai-all/insta-ai-safety/apply.sh
```
   - Windows：
```powershell
$W="$HOME\insta-ai"; New-Item -ItemType Directory -Force $W | Out-Null; Set-Location $W; $Z=Get-ChildItem "$HOME\Downloads" -Filter "insta-ai-all*.zip" | Sort-Object LastWriteTime -Descending | Select-Object -First 1; Expand-Archive -LiteralPath $Z.FullName -DestinationPath "$W\insta-ai-all" -Force; New-Item -ItemType Directory -Force "$W\.claude\skills" | Out-Null; Copy-Item -Recurse -Force "$W\insta-ai-all\insta-ai-create" "$W\.claude\skills\"; powershell -NoProfile -ExecutionPolicy Bypass -File "$W\insta-ai-all\insta-ai-safety\apply.ps1"
```
   「安全設定：OK」と出たら完了です。
3. 起動して、最初の1行を貼る
   - Mac：`cd ~/insta-ai && claude`　Windows：`cd ~\insta-ai; claude`
```
/insta-ai-create でリールの台本を作って。ジャンルは〇〇。質問せず、足りないところは要確認と書いて仮置きで、そのまま台本まで出して。
```

### C. Codex（Mac・Windows）

1. 入れる（初回だけ）
   - Mac：`npm install -g @openai/codex`（Node.js が必要。`node -v` で数字が出なければ https://nodejs.org から LTS を入れる）
   - Windows：`powershell -ExecutionPolicy ByPass -c "irm https://chatgpt.com/codex/install.ps1 | iex"`
2. 手順書を置く場所が `~/.agents/skills` になる以外は、B の 2 と同じです。
   - Mac：
```bash
mkdir -p ~/insta-ai && cd ~/insta-ai && unzip -oq "$(ls -t ~/Downloads/insta-ai-all*.zip | head -1)" -d insta-ai-all && mkdir -p ~/.agents/skills && cp -R insta-ai-all/insta-ai-create ~/.agents/skills/ && sh insta-ai-all/insta-ai-safety/apply.sh
```
   - Windows：
```powershell
$W="$HOME\insta-ai"; New-Item -ItemType Directory -Force $W | Out-Null; Set-Location $W; $Z=Get-ChildItem "$HOME\Downloads" -Filter "insta-ai-all*.zip" | Sort-Object LastWriteTime -Descending | Select-Object -First 1; Expand-Archive -LiteralPath $Z.FullName -DestinationPath "$W\insta-ai-all" -Force; New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null; Copy-Item -Recurse -Force "$W\insta-ai-all\insta-ai-create" "$HOME\.agents\skills\"; powershell -NoProfile -ExecutionPolicy Bypass -File "$W\insta-ai-all\insta-ai-safety\apply.ps1"
```
3. 起動して、最初の1行を貼る
   - Mac：`cd ~/insta-ai && codex`　Windows：`cd ~\insta-ai; codex`
```
insta-ai-create のスキルでリールの台本を作って。ジャンルは〇〇。質問せず、足りないところは要確認と書いて仮置きで、そのまま台本まで出して。
```

## 出てくるもの

リール台本は「日付とタイトル」「読み上げる本文」の2つのブロックと、その外に撮影メモ（話す1文｜映すもの｜撮れる／要確認）と選んだ理由が出ます。プロフィール・フィード・ストーリーは、それぞれに合った形で出ます。「要確認」と書かれた所は、あなたの本当のことに書き換える場所です。

## 困ったとき

- スキルが効かない：Claude Code は `~/insta-ai/.claude/skills/insta-ai-create/SKILL.md`、Codex は `~/.agents/skills/insta-ai-create/SKILL.md` があるか確かめます。古い版の Codex は `~/.codex/skills/` に置きます。
- それでも効かないときは、A のアプリと同じく `全部入り_アプリ用.md` を添付してから始めます。
- 持っていない実績や素材をAIに聞かれたら「それは持っていません。今ある材料だけでできる形にしてください」と返します。
