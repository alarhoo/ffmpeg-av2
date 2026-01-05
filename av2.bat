@echo off
setlocal

:: Use UTF-8 so the ® in the mic name works
chcp 65001 >nul

:: Output folder
if not exist "files" mkdir "files"

:: Robust timestamp: YYYYMMDD_HHMMSS (locale-independent)
for /f %%t in ('powershell -NoProfile -Command "Get-Date -Format yyyyMMdd_HHmmss"') do set "timestamp=%%t"

:: Device names (adjust only if needed)
set "CAM=Integrated Camera"
set "MIC=Microphone Array (2- Intel® Smart Sound Technology for Digital Microphones)"
:: If that MIC still fails, paste the Alternative name from -list_devices instead:
:: set "MIC=@device_cm_{33D9A762-90C8-11D0-BD43-00A0C911CE86}\wave_{5181BF29-8E1F-4354-BDFE-4FC06BCC0AF3}"

:: Record 2K H.264 + AAC, write MP4 with faststart (better thumbnails/seek)
ffmpeg -f dshow -video_size 2560x1440 -framerate 30 ^
  -i video="%CAM%":audio="%MIC%" ^
  -c:v libx264 -preset veryfast -crf 23 -pix_fmt yuv420p ^
  -c:a aac -b:a 128k ^
  -movflags +faststart ^
  "files\%timestamp%.mp4"

echo Saved: files\%timestamp%.mp4
pause
