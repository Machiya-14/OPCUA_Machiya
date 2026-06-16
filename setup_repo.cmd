@echo off
REM Initialize git repo, add all files, and push to the provided remote
REM WARNING: You must have git installed and be authenticated to push.

if not exist .git (
  git init
) 

git add .

git commit -m "Initial simple OPC UA client" || echo "No changes to commit"

git remote remove origin 2>nul || echo ""

git remote add origin https://github.com/Machiya-14/OPCUA_Machiya.git

git branch -M main

echo "Attempting to push to origin main (authenticate if prompted)"

git push -u origin main

pause
