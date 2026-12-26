# A very small web server for this folder only, on this computer only. Used by start-local.bat.
param([int]$Port = 8080, [switch]$NoBrowser)
$root = (Resolve-Path $PSScriptRoot).Path
$types = @{ '.html' = 'text/html; charset=utf-8'; '.js' = 'text/javascript; charset=utf-8'; '.css' = 'text/css; charset=utf-8'; '.png' = 'image/png'; '.jpg' = 'image/jpeg'; '.webp' = 'image/webp'; '.woff2' = 'font/woff2'; '.wasm' = 'application/wasm' }
$server = New-Object System.Net.HttpListener
$server.Prefixes.Add("http://localhost:$Port/")
$server.Start()
Write-Host "The website is open at http://localhost:$Port/   Close this window to stop."
if (-not $NoBrowser) { Start-Process "http://localhost:$Port/" }
while ($server.IsListening) {
  $c = $server.GetContext()
  try {
    $name = [Uri]::UnescapeDataString($c.Request.Url.AbsolutePath).TrimStart('/')
    if ($name -eq '') { $name = 'index.html' }
    $file = [IO.Path]::GetFullPath((Join-Path $root $name))
    if ($file.StartsWith($root + [IO.Path]::DirectorySeparatorChar) -and (Test-Path -LiteralPath $file -PathType Leaf)) {
      $type = $types[[IO.Path]::GetExtension($file).ToLower()]
      if (-not $type) { $type = 'application/octet-stream' }
    } else { $file = Join-Path $root '404.html'; $c.Response.StatusCode = 404; $type = $types['.html'] }
    $c.Response.ContentType = $type
    $c.Response.Headers.Add('Cache-Control', 'no-cache')
    $bytes = [IO.File]::ReadAllBytes($file)
    $c.Response.ContentLength64 = $bytes.Length
    $c.Response.OutputStream.Write($bytes, 0, $bytes.Length)
  } catch { } finally { try { $c.Response.Close() } catch { } }
}
