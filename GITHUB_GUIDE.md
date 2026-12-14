# Push to GitHub
1. Sign in at github.com. Click **+ > New repository**, name it `phonepe-pulse-dashboard`, choose Public or Private, and do NOT add a README. Create.
2. Unzip the project, open a terminal inside the folder, and run (use your own name, email and username):

        git config --global user.name "Your Name"
        git config --global user.email "you@example.com"
        git init
        git add .
        git commit -m "PhonePe Pulse dashboard project"
        git branch -M main
        git remote add origin https://github.com/YOUR_USERNAME/phonepe-pulse-dashboard.git
        git push -u origin main

3. A browser sign-in window usually opens. If the terminal asks for a password, paste a Personal Access Token (Settings > Developer settings > Personal access tokens), not your account password.

## Later changes
    git add .
    git commit -m "Describe the change"
    git push

## Common errors
- `remote origin already exists`: `git remote set-url origin <url>`
- `rejected (fetch first)`: `git pull --rebase origin main`, then push
- A .pbix over 100 MB is refused: use Git LFS

## Optional: put the HTML dashboard online
Repository **Settings > Pages > Deploy from a branch > main / (root)**. After a few minutes it opens at `https://YOUR_USERNAME.github.io/phonepe-pulse-dashboard/`. The page is public. Free accounts need a public repository for this.
