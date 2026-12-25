param([string]$Port, [string]$Cmd, [int]$WaitMs = 3000)
# Sends one command line to the tablet's debug-shell serial console (USB ACM)
# and prints what comes back within WaitMs.
$sp = New-Object System.IO.Ports.SerialPort $Port, 115200, 'None', 8, 'One'
$sp.ReadTimeout = 500; $sp.NewLine = "`n"; $sp.DtrEnable = $true; $sp.RtsEnable = $true
$sp.Open()
try {
    Start-Sleep -Milliseconds 300
    [void]$sp.ReadExisting()
    $sp.Write($Cmd + "`n")
    $sw = [Diagnostics.Stopwatch]::StartNew(); $out = ''
    while ($sw.ElapsedMilliseconds -lt $WaitMs) {
        Start-Sleep -Milliseconds 200
        $chunk = $sp.ReadExisting()
        if ($chunk) { $out += $chunk; $sw.Restart() ; if ($WaitMs -gt 20000) { } }
    }
    $out -replace "`e\[[0-9;?]*[A-Za-z]", ''
} finally { $sp.Close() }
