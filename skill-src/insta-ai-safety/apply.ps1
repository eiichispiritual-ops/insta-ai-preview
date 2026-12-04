# インスタAI：外のフォルダを読まない設定を ~/insta-ai に入れる（Windows 用。既存の設定は消さずに足す）
# 使い方：powershell -NoProfile -ExecutionPolicy Bypass -File apply.ps1
$ErrorActionPreference = 'Stop'
$S = Split-Path -Parent $MyInvocation.MyCommand.Path
$W = if ($env:INSTA_AI_SETUP_DIR) { $env:INSTA_AI_SETUP_DIR } else { Join-Path $HOME 'insta-ai' }
$Enc = New-Object System.Text.UTF8Encoding($false)
try {
  New-Item -ItemType Directory -Force -Path (Join-Path $W '.claude'), (Join-Path $W '.codex') | Out-Null
} catch { Write-Host '作業フォルダを作れませんでした'; exit 1 }

$T = Join-Path $W '.claude\settings.json'
$N = Join-Path $S 'claude-settings.json'
if (-not (Test-Path -LiteralPath $T) -or (Get-Item -LiteralPath $T).Length -eq 0) {
  Copy-Item -LiteralPath $N -Destination $T
} else {
  try {
    $cur = [IO.File]::ReadAllText($T) | ConvertFrom-Json
    $add = [IO.File]::ReadAllText($N) | ConvertFrom-Json
    if (-not $cur.PSObject.Properties['permissions']) {
      $cur | Add-Member -NotePropertyName 'permissions' -NotePropertyValue ([pscustomobject]@{})
    }
    $p = $cur.permissions
    foreach ($prop in $add.permissions.PSObject.Properties) {
      if ($prop.Name -eq 'deny') {
        $d = New-Object System.Collections.ArrayList
        if ($p.PSObject.Properties['deny']) { foreach ($x in @($p.deny)) { [void]$d.Add($x) } }
        foreach ($x in $prop.Value) { if (-not $d.Contains($x)) { [void]$d.Add($x) } }
        $p | Add-Member -NotePropertyName 'deny' -NotePropertyValue ([object[]]$d.ToArray()) -Force
      } else {
        $p | Add-Member -NotePropertyName $prop.Name -NotePropertyValue $prop.Value -Force
      }
    }
    [IO.File]::WriteAllText($T, ($cur | ConvertTo-Json -Depth 32), $Enc)
  } catch { Write-Host '設定の合成に失敗しました'; exit 1 }
}

$C = Join-Path $W '.codex\config.toml'
if (-not (Test-Path -LiteralPath $C) -or (Get-Item -LiteralPath $C).Length -eq 0) {
  Copy-Item -LiteralPath (Join-Path $S 'codex-config.toml') -Destination $C
} else {
  $toml = [IO.File]::ReadAllText($C)
  $h = ''
  if ($toml -notmatch '(?m)^ *sandbox_mode') { $h += "sandbox_mode = `"workspace-write`"`n" }
  if ($toml -notmatch '(?m)^ *approval_policy') { $h += "approval_policy = `"on-request`"`n" }
  $tail = ''
  if ($toml -notmatch '(?m)^\[sandbox_workspace_write\]') { $tail = "`n[sandbox_workspace_write]`nnetwork_access = false`n" }
  [IO.File]::WriteAllText($C, $h + $toml + $tail, $Enc)
}

foreach ($f in 'AGENTS.md', 'CLAUDE.md') {
  $dst = Join-Path $W $f
  $src = Join-Path $S $f
  if (-not (Test-Path -LiteralPath $dst)) {
    Copy-Item -LiteralPath $src -Destination $dst
  } elseif (-not ([IO.File]::ReadAllText($dst)).Contains('インスタAI 作業フォルダのルール')) {
    [IO.File]::AppendAllText($dst, "`n" + [IO.File]::ReadAllText($src), $Enc)
  }
}
Write-Host '安全設定：OK'
Write-Host 'この表示は設定ファイルの配置完了です。起動したAIの権限設定は、アプリの画面でも確認してください。'
exit 0
