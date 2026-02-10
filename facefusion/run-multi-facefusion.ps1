for ($p=7861; $p -le 7865; $p++) {
    Start-Process -FilePath ".\.venv\Scripts\python.exe" 
        -ArgumentList "facefusion.py","run","--host","0.0.0.0","--port",$p 
        -WorkingDirectory "C:\Users\Admin\Desktop\faceswap\facefusion"
    Write-Host "Started FaceFusion on port $p"
}
