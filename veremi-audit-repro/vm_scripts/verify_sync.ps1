# Verify every synced file against the VM-side SHA256SUMS_sync.txt (paths relative to the sync root)
param([string]$Root = (Split-Path -Parent $PSScriptRoot))
$ok = 0; $bad = @()
foreach ($line in Get-Content (Join-Path $Root "vm\SHA256SUMS_sync.txt")) {
  $hash, $rel = $line -split '\s+', 2
  $rel = $rel.TrimStart('*').Substring(2)
  $p = Join-Path $Root $rel
  if (-not (Test-Path -LiteralPath $p)) { $bad += "MISSING $rel"; continue }
  $h = (Get-FileHash -LiteralPath $p -Algorithm SHA256).Hash.ToLower()
  if ($h -eq $hash) { $ok++ } else { $bad += "MISMATCH $rel" }
}
"verified_ok=$ok failed=$($bad.Count)"
$bad
