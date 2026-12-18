<#
.SYNOPSIS
PowerShell runner for standalone skill repository fin-unit-economics-cac-ltv.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fin-unit-economics-cac-ltv'
)

$ErrorActionPreference = 'Stop'
$SkillId = '228'
$SkillSlug = 'fin-unit-economics-cac-ltv'
$RepoUrl = 'https://github.com/vbc-official/fin-unit-economics-cac-ltv.git'

$RequiredInputs = @(
    @{ Field = 'Chi phí thu hút khách hàng (S&M)'; Detail = 'Tổng chi phí quảng cáo, hoa hồng bán hàng, lương đội ngũ sales/marketing, khuyến mãi khách mới trong kỳ.' },
    @{ Field = 'Số lượng khách hàng mới'; Detail = 'Số khách hàng thực sự phát sinh giao dịch trả tiền lần đầu trong cùng kỳ tính chi phí.' },
    @{ Field = 'Giá trị đơn hàng & Tần suất mua'; Detail = 'AOV (Average Order Value), số lần mua lặp lại trung bình hoặc vòng đời khách hàng (Lifespan / Churn Rate).' },
    @{ Field = 'Biên lợi nhuận gộp & Biến phí'; Detail = 'Giá vốn hàng bán, phí sàn/thanh toán, phí vận chuyển, đóng gói, tỷ lệ hoàn hàng.' }
)
$Checklist = @(
    'Bảng tính Unit Economics chi tiết theo kênh bán hàng và theo nhóm khách hàng (Cohort).',
    'Thác nước Biên đóng góp (Contribution Margin Waterfall) từ Doanh thu gộp đến CM1, CM2, CM3.',
    'Bảng so sánh các chỉ số thực tế (CAC, LTV, LTV/CAC, Payback) với chuẩn ngành.',
    'Danh sách khuyến nghị tối ưu kênh marketing và chính sách giá/khuyến mãi.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Phân tích Unit Economics (CAC, LTV, Contribution Margin, Payback)'
            Category = 'Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn'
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
