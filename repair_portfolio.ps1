$path = 'c:\Users\acer\portfolio(1)\Baseportfolio.html'
$temp = $path + '.tmp'
$marker1 = '  .modal-close:hover { opacity: 1; }'
$marker2 = '    <div class="hero-text">'
$found1 = $false
$found2 = $false

Write-Output "Starting repair on $path..."

$lines = Get-Content $path
$newLines = New-Object System.Collections.Generic.List[string]

foreach ($line in $lines) {
    if ($line.Contains($marker1) -and -not $found1) {
        $newLines.Add($line)
        $newLines.Add('  .modal-title-overlay {')
        $newLines.Add('    position: absolute; bottom: 0; left: 0; right: 0;')
        $newLines.Add('    background: linear-gradient(transparent, rgba(0,0,0,0.8));')
        $newLines.Add('    padding: 1.5rem; border-radius: 0 0 8px 8px;')
        $newLines.Add('    font-family: var(--mono); font-size: 0.8rem; color: var(--neon2);')
        $newLines.Add('  }')
        $newLines.Add('</style>')
        $newLines.Add('</head>')
        $newLines.Add('<body>')
        $newLines.Add('')
        $newLines.Add('<nav>')
        $newLines.Add('  <div class="nav-logo">ATHUL SAJEEV</div>')
        $newLines.Add('  <ul class="nav-links">')
        $newLines.Add('    <li><a href="#home">Home</a></li>')
        $newLines.Add('    <li><a href="#projects">Projects</a></li>')
        $newLines.Add('    <li><a href="#achievements">Achievements</a></li>')
        $newLines.Add('    <li><a href="#certifications">Certifications</a></li>')
        $newLines.Add('    <li><a href="#contact">Contact</a></li>')
        $newLines.Add('    <li><a href="admin.html" title="Admin Login" style="opacity: 0.7; color: var(--neon2);">⚙️ Admin</a></li>')
        $newLines.Add('  </ul>')
        $newLines.Add('</nav>')
        $newLines.Add('')
        $newLines.Add('<section class="hero" id="home">')
        $newLines.Add('  <div class="hero-grid-bg"></div>')
        $newLines.Add('  <div class="hero-glow"></div>')
        $newLines.Add('  <div class="hero-glow2"></div>')
        $newLines.Add('  <div class="hero-inner">')
        $found1 = $true
    } elseif ($found1 -and -not $found2 -and $line.Contains($marker2)) {
        $newLines.Add($line)
        $found2 = $true
    } elseif ($found1 -and -not $found2) {
        # Skip
    } else {
        $newLines.Add($line)
    }
}

if ($found2) {
    $newLines | Set-Content $path -Encoding UTF8
    Write-Output "Repair successful"
} else {
    Write-Output "Marker not found"
}
