# Cài hoặc cập nhật bộ Video Đại Tấn Tài vào thư mục Claude đang mở. Không cần quyền quản trị.
# Chạy: irm https://raw.githubusercontent.com/giadungmophamnd-cpu/video-dai-tan-tai/main/cai.ps1 | iex
# Thử tại chỗ (không tải mạng): đặt $env:VDTT_NGUON = thư mục kho trên máy, $env:VDTT_DICH = thư mục cài,
# $env:VDTT_THU_MUC = tên các thư mục con thay cho mặc định, cách nhau bằng dấu phẩy.

& {
    $ErrorActionPreference = 'Stop'
    $ProgressPreference = 'SilentlyContinue'
    try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch {}

    $ten = 'video-dai-tan-tai'
    $zip = 'https://github.com/giadungmophamnd-cpu/video-dai-tan-tai/archive/refs/heads/main.zip'
    $dich = if ($env:VDTT_DICH) { $env:VDTT_DICH } else { (Get-Location).ProviderPath }

    $chinh = '.claude'; $phu = '.agents'; $dauHieu = 'CLAUDE.md'
    if ($env:VDTT_THU_MUC) { $chinh, $phu = $env:VDTT_THU_MUC.Split(','); $dauHieu = $chinh }

    if (-not (Test-Path -LiteralPath (Join-Path $dich $chinh)) -and
        -not (Test-Path -LiteralPath (Join-Path $dich $phu)) -and
        -not (Test-Path -LiteralPath (Join-Path $dich $dauHieu))) {
        Write-Host ''
        Write-Host "CHƯA CÀI. Thư mục này không phải thư mục Claude: $dich"
        Write-Host 'Bác mở thư mục Claude của bác, gõ powershell vào thanh địa chỉ, rồi dán lại câu cài.'
        return
    }

    $tam = Join-Path ([System.IO.Path]::GetTempPath()) ('vdtt_' + [guid]::NewGuid().ToString('N'))
    $dauGio = Get-Date -Format 'yyyyMMdd_HHmmss'
    try {
        New-Item -ItemType Directory -Force -Path $tam | Out-Null
        if ($env:VDTT_NGUON) {
            $nguon = Join-Path $env:VDTT_NGUON "skill\$ten"
        } else {
            Write-Host 'Đang tải bộ Video Đại Tấn Tài (vài chục giây)...'
            [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
            $tep = Join-Path $tam 'bo.zip'
            Invoke-WebRequest -Uri $zip -OutFile $tep -UseBasicParsing
            Expand-Archive -LiteralPath $tep -DestinationPath (Join-Path $tam 'giai')
            $goc = Get-ChildItem -LiteralPath (Join-Path $tam 'giai') -Directory | Select-Object -First 1
            $nguon = Join-Path $goc.FullName "skill\$ten"
        }
        if (-not (Test-Path -LiteralPath (Join-Path $nguon 'SKILL.md'))) {
            throw 'Bộ tải về thiếu tệp SKILL.md.'
        }
        $ban = (Get-Content -LiteralPath (Join-Path $nguon 'VERSION') -TotalCount 1).Trim()

        $noi = @($chinh)
        if ($phu -and (Test-Path -LiteralPath (Join-Path $dich $phu))) { $noi += $phu }

        foreach ($n in $noi) {
            $kho = Join-Path $dich "$n\skills"
            $cho = Join-Path $kho $ten
            New-Item -ItemType Directory -Force -Path $kho | Out-Null
            # chép bản mới ra chỗ tạm trước, chép xong mới đổi chỗ, để lỗi giữa chừng không hỏng bản đang dùng
            $moi = Join-Path $dich "$n\${ten}_dang-chep_$dauGio"
            Copy-Item -LiteralPath $nguon -Destination $moi -Recurse
            if (Test-Path -LiteralPath $cho) {
                $luu = Join-Path $dich "$n\skills-sao-luu"
                New-Item -ItemType Directory -Force -Path $luu | Out-Null
                $cu = Join-Path $luu "${ten}_$dauGio"
                $so = 1
                while (Test-Path -LiteralPath $cu) { $so++; $cu = Join-Path $luu "${ten}_${dauGio}_$so" }
                Move-Item -LiteralPath $cho -Destination $cu
                Write-Host "Bản cũ đã cất vào: $cu"
            }
            Move-Item -LiteralPath $moi -Destination $cho
            Write-Host "Đã cài bản $ban vào: $cho"
        }
        Write-Host ''
        Write-Host "ĐÃ CÀI XONG bộ Video Đại Tấn Tài, bản $ban."
        Write-Host 'Bác đóng hẳn Claude rồi mở lại ở thư mục này.'
    } catch {
        Write-Host ''
        Write-Host 'CHƯA CÀI ĐƯỢC. Bản đang dùng (nếu có) vẫn còn. Bác chụp màn hình gửi người hỗ trợ.'
        Write-Host ('Chi tiết: ' + $_.Exception.Message)
    } finally {
        if (Test-Path -LiteralPath $tam) { Remove-Item -LiteralPath $tam -Recurse -Force -ErrorAction SilentlyContinue }
    }
}
