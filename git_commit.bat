@echo off
cd /d "C:\AsusWebStorage\ran@benhur.co\MySyncFolder\python\investingAnalysis\SVMP"
echo.
echo === Git Status ===
git status
echo.
echo === Adding all changes ===
git add .
echo.
echo === Committing changes ===
git commit -m "Enhanced stock viewer with sortable columns and fixed dialog button visibility"
echo.
echo === Pushing to GitHub ===
git push origin main
echo.
echo === Done! ===
pause
