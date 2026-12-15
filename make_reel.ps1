# 클립 여러 개를 이어 붙이고 하단에 큰 자막을 넣어 9:16 릴스로 만든다.
# 사용 예:
#   .\make_reel.ps1 -Clips "원본\A_변신.mp4","원본\B_이륙.mp4" -Caption "Iron Man" -Out "완성본\ironman_cat.mp4"
param(
    [Parameter(Mandatory)][string[]]$Clips,
    [string]$Caption = "Iron Man",
    [Parameter(Mandatory)][string]$Out,
    [int]$Width = 720,
    [int]$Height = 1280,
    [int]$Fps = 30,
    [string]$Font = "C:/Windows/Fonts/ariblk.ttf"
)

$ErrorActionPreference = "Stop"
$env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')

$inputs = @()
$filters = @()
$concatIn = ""
for ($i = 0; $i -lt $Clips.Count; $i++) {
    $c = $Clips[$i]
    if (-not (Test-Path $c)) { throw "클립 없음: $c" }
    $hasAudio = [bool](& ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 $c)
    $inputs += @("-i", $c)
    $filters += "[${i}:v]scale=${Width}:${Height}:force_original_aspect_ratio=increase,crop=${Width}:${Height},fps=${Fps},setsar=1,format=yuv420p[v$i]"
    if ($hasAudio) {
        $filters += "[${i}:a]aresample=44100,aformat=channel_layouts=stereo[a$i]"
    } else {
        $dur = & ffprobe -v error -show_entries format=duration -of csv=p=0 $c
        $filters += "anullsrc=r=44100:cl=stereo,atrim=0:$dur[a$i]"
    }
    $concatIn += "[v$i][a$i]"
}

$fontSize = [int][Math]::Min($Width / 6.5, (0.9 * $Width) / ([Math]::Max($Caption.Length, 1) * 0.72))
$border = [int]($fontSize / 12)
$text = $Caption.Replace("'", "\'").Replace(":", "\:")
$filters += "${concatIn}concat=n=$($Clips.Count):v=1:a=1[vc][ac]"
$filters += "[vc]drawtext=fontfile='$($Font.Replace(':','\:'))':text='$text':fontsize=${fontSize}:fontcolor=white:borderw=${border}:bordercolor=black:x=(w-text_w)/2:y=h*0.80-text_h/2[vout]"

$outDir = Split-Path $Out -Parent
if ($outDir -and -not (Test-Path $outDir)) { New-Item -ItemType Directory -Force $outDir | Out-Null }

& ffmpeg -y -hide_banner -loglevel error @inputs -filter_complex ($filters -join ";") -map "[vout]" -map "[ac]" -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k -movflags +faststart $Out
if ($LASTEXITCODE -ne 0) { throw "ffmpeg 실패" }
& ffprobe -v error -show_entries format=duration:stream=codec_type,width,height -of compact $Out
