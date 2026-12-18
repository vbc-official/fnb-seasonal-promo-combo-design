<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-seasonal-promo-combo-design.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-seasonal-promo-combo-design'
)

$ErrorActionPreference = 'Stop'
$SkillId = '323'
$SkillSlug = 'fnb-seasonal-promo-combo-design'
$RepoUrl = 'https://github.com/vbc-official/fnb-seasonal-promo-combo-design.git'

$RequiredInputs = @(
    @{ Field = 'Khung giờ/ngày thấp điểm cần kéo khách'; Detail = 'Khung giờ vắng khách cụ thể (ví dụ 14h-17h) và tệp khách hàng tiềm năng quanh khu vực vào giờ đó (nhân viên văn phòng, sinh viên, mẹ bỉm sữa).' },
    @{ Field = 'Danh sách món & biên lợi nhuận'; Detail = 'Giá vốn và lãi gộp của các món định đưa vào Combo (nên kết hợp món chính hút khách + món phụ/đồ uống có biên lãi cao).' },
    @{ Field = 'Mùa vụ hoặc dịp lễ mục tiêu'; Detail = 'Sự kiện/mùa cụ thể (Mùa xoài/vải, Mùa mưa, Mùa lễ hội cuối năm) và thời gian chạy chương trình.' },
    @{ Field = 'Ngân sách & mục tiêu doanh thu'; Detail = 'Mức Food Cost tối đa cho phép của Combo (thường <= 32-35%) và số lượng Combo kỳ vọng bán được.' }
)
$Checklist = @(
    'Bảng tính thiết kế Combo theo mùa & Giờ thấp điểm (tính sẵn Food Cost % và Lãi gộp bằng tiền).',
    'Lịch khuyến mãi 12 tháng gắn với các dịp lễ và mùa vụ nguyên liệu tại Việt Nam.',
    'Kịch bản chạy chương trình Happy Hour / Afternoon Tea tăng doanh thu giờ vắng.',
    'Checklist kiểm tra tuân thủ pháp lý xúc tiến thương mại trước khi tung chiến dịch.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thiết kế Combo theo mùa và chương trình khuyến mãi tăng khách giờ thấp điểm'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
