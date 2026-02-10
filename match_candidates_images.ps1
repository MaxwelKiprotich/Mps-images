# Match candidates to MP images, governor images, and party images
$candidates = Get-Content -Path "data/candidates data.json" -Raw | ConvertFrom-Json

# Build MP image map keyed by constituency (lowercase)
$mpImages = @{}
Get-ChildItem -Path "mps" | ForEach-Object {
    $name = $_.Name
    $constituency = $name -replace '\\s*[–-].*$',''
    $constituency = $constituency -replace '\\s*\(.*$',''
    $constituency = $constituency.Trim()
    if ($constituency) {
        $mpImages[$constituency.ToLower()] = "mps/$name"
    }
}

# Build Governor image map keyed by county (lowercase)
$governorImages = @{}
$counties = @('mombasa','kwale','kilifi','tana river','lamu','taita taveta','garissa','wajir','mandera','marsabit','isiolo','meru','tharaka nithi','embu','kitui','machakos','makueni','nyandarua','nyeri','kirinyaga',"murang'a",'kiambu','turkana','west pokot','pokot','samburu','trans nzoia','uasin gishu','elgeyo marakwet','nandi','baringo','laikipia','nakuru','narok','kajiado','kericho','bomet','kakamega','vihiga','bungoma','busia','siaya','kisumu','homa bay','homabay','migori','kisii','nyamira','nairobi')
Get-ChildItem -Path "governors" -File | ForEach-Object {
    $lower = $_.Name.ToLower()
    foreach ($county in $counties) {
        if ($lower -like "*$county*") {
            $normalized = $county
            if ($county -eq 'homabay') { $normalized = 'homa bay' }
            if ($county -eq 'pokot') { $normalized = 'west pokot' }
            $governorImages[$normalized] = "governors/$($_.Name)"
            break
        }
    }
}

# Party abbreviation to image map
$partyImages = @{
    'ODM'    = 'parties/orange democratic movement.jpg'
    'UDA'    = 'parties/united democratic alliance party.png'
    'Jubilee'= 'parties/jubilee party.png'
    'Wiper'  = 'parties/wiper patriotic party front.png'
    'ANC'    = 'parties/democratic national alliance party.jpg'
    'KANU'   = 'parties/Kenya-African-National-Union.jpg'
    'PAA'    = 'parties/pamoja african alliance party.jpg'
    'UDM'    = 'parties/united democratic movement.png'
    'Ford-K' = 'parties/forum for restoration of democracy kenya.png'
    'DAP-K'  = 'parties/democratic action party.jpg'
    'UPIA'   = 'parties/united party of independent alliance.png'
    'Ind'    = $null
    'NAP-K'  = 'parties/national agenda party of kenya.jpg'
    'TSP'    = 'parties/the service party.png'
    'DP'     = 'parties/democratic party of kenya.png'
    'NOPEU'  = 'parties/national ordinary people empowernment union.jpg'
    'KUP'    = 'parties/kenya union party.jpg'
    'MDG'    = 'parties/movement for democracy and growth.jpg'
    'MCCP'   = 'parties/maendeleo chap chap party.jpg'
    'MCC'    = 'parties/maendeleo chap chap party.jpg'
    'NRA'    = 'parties/national reconstruction alliance party.jpg'
    'UBP'    = $null
    'UPA'    = 'parties/united progressive alliance party.jpg'
    'CCM'    = 'parties/chama cha mashinani party.jpg'
    'N/A'    = $null
    'Ind/UDA'= 'parties/united democratic alliance party.png'
}

$results = @()
$mpMatched = 0
$govMatched = 0
$partyMatched = 0
$unmatchedMps = @()
$unmatchedGovs = @()
$unmatchedParties = New-Object System.Collections.Generic.HashSet[string]

foreach ($c in $candidates) {
    $item = [ordered]@{}
    $c.PSObject.Properties | ForEach-Object { $item[$_.Name] = $_.Value }
    $item['mp_image'] = $null
    $item['governor_image'] = $null
    $item['party_image'] = $null

    $position = $c.position
    $constituency = $c.constituency
    $county = ($c.county -as [string]).ToLower()
    $party = $c.party

    if ($position -eq 'MP' -and $constituency) {
        $key = $constituency.ToLower()
        $key = $key -replace '\\s*\(.*$',''
        $key = ($key -replace '\\s+',' ').Trim()
        if ($mpImages.ContainsKey($key)) {
            $item['mp_image'] = $mpImages[$key]
            $mpMatched++
        } else {
            $found = $false
            foreach ($k in $mpImages.Keys) {
                if ($k -like "*$key*" -or $key -like "*$k*") {
                    $item['mp_image'] = $mpImages[$k]
                    $mpMatched++
                    $found = $true
                    break
                }
            }
            if (-not $found) { $unmatchedMps += "$constituency ($($c.name))" }
        }
    }

    if ($position -eq 'Governor') {
        $norm = $county
        if ($governorImages.ContainsKey($norm)) {
            $item['governor_image'] = $governorImages[$norm]
            $govMatched++
        } else {
            $found = $false
            foreach ($k in $governorImages.Keys) {
                if ($k -like "*$norm*" -or $norm -like "*$k*") {
                    $item['governor_image'] = $governorImages[$k]
                    $govMatched++
                    $found = $true
                    break
                }
            }
            if (-not $found) { $unmatchedGovs += "$($c.county) ($($c.name))" }
        }
    }

    if ($partyImages.ContainsKey($party)) {
        $item['party_image'] = $partyImages[$party]
        if ($partyImages[$party]) { $partyMatched++ }
    } else {
        if ($party -and $party -ne 'Ind' -and $party -ne 'N/A') { $null = $unmatchedParties.Add($party) }
    }

    $results += $item
}

$output = [ordered]@{
    country = 'Kenya'
    term = '2022-2027'
    total_candidates = $results.Count
    matching_stats = [ordered]@{
        mps_with_images = $mpMatched
        governors_with_images = $govMatched
        candidates_with_party_images = $partyMatched
    }
    candidates = $results
}

$output | ConvertTo-Json -Depth 6 | Set-Content -Path 'data/candidates-with-images.json' -Encoding UTF8

Write-Host '✓ candidates-with-images.json created'
Write-Host "  - Total: $($results.Count)"
Write-Host "  - MPs matched: $mpMatched"
Write-Host "  - Governors matched: $govMatched"
Write-Host "  - Party images matched: $partyMatched"

if ($unmatchedMps.Count -gt 0) {
    Write-Host '\nUnmatched MPs (by constituency):'
    $unmatchedMps | Sort-Object | ForEach-Object { Write-Host ('  - ' + $_) }
}
if ($unmatchedGovs.Count -gt 0) {
    Write-Host '\nUnmatched Governors:'
    $unmatchedGovs | Sort-Object | ForEach-Object { Write-Host ('  - ' + $_) }
}
if ($unmatchedParties.Count -gt 0) {
    Write-Host '\nUnmatched parties:'
    $unmatchedParties | Sort-Object | ForEach-Object { Write-Host ('  - ' + $_) }
}
