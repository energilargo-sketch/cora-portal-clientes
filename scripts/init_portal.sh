#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

# Hardened setup script for PORTAL RS MOTOS
# Usage: scripts/init_portal.sh [--force]

FORCE=0
while [[ ${1-} != "" ]]; do
  case "$1" in
    --force) FORCE=1; shift ;;
    *) echo "Unknown arg: $1"; exit 1 ;;
  esac
done

GITHUB_USER="energilargo-sketch"
REPO="portal-rs-motos"
PROJECT_DIR="$REPO"

check_cmd() {
  command -v "$1" >/dev/null 2>&1 || return 1
}

echo "Preflight checks..."
check_cmd node || { echo "Node not found. Install Node.js."; exit 1; }
check_cmd npx || { echo "npx not found. Install a recent npm."; exit 1; }
check_cmd git || { echo "git not found. Install git."; exit 1; }

if ! check_cmd gh; then
  echo "Warning: gh (GitHub CLI) not found. Repo creation will be skipped or must be done manually." >&2
fi

if ! check_cmd vercel; then
  echo "Warning: vercel CLI not found. Vercel deploy step will be interactive or skipped." >&2
fi

if [[ -d "$PROJECT_DIR" ]]; then
  if [[ $FORCE -eq 1 ]]; then
    echo "Removing existing directory $PROJECT_DIR"
    rm -rf "$PROJECT_DIR"
  else
    echo "Directory $PROJECT_DIR already exists. Use --force to overwrite or remove it first." >&2
    exit 1
  fi
fi

echo "Scaffolding Next.js app in $PROJECT_DIR..."
mkdir -p "$PROJECT_DIR"
cd "$PROJECT_DIR"

cat > package.json <<'JSON'
{
  "name": "portal-rs-motos",
  "version": "0.1.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start",
    "lint": "next lint"
  },
  "dependencies": {
    "next": "14.2.5",
    "react": "18.3.1",
    "react-dom": "18.3.1"
  },
  "devDependencies": {
    "@types/node": "20.14.2",
    "@types/react": "18.3.4",
    "@types/react-dom": "18.3.0",
    "eslint": "8.57.0",
    "eslint-config-next": "14.2.5",
    "typescript": "5.6.2"
  }
}
JSON

cat > tsconfig.json <<'JSON'
{
  "compilerOptions": {
    "target": "es2020",
    "lib": ["dom", "dom.iterable", "esnext"],
    "allowJs": false,
    "skipLibCheck": true,
    "strict": true,
    "forceConsistentCasingInFileNames": true,
    "noEmit": true,
    "esModuleInterop": true,
    "module": "esnext",
    "moduleResolution": "node",
    "resolveJsonModule": true,
    "isolatedModules": true,
    "jsx": "react-jsx"
  },
  "include": ["next-env.d.ts", "**/*.ts", "**/*.tsx"],
  "exclude": ["node_modules"]
}
JSON

cat > next-env.d.ts <<'TS'
/// <reference types="next" />
/// <reference types="next/image-types/global" />

// NOTE: This file should not be edited
TS

cat > .eslintrc.json <<'JSON'
{
  "extends": ["next/core-web-vitals"]
}
JSON

cat > .gitignore <<'TEXT'
node_modules/
.next/
.env.local
.env.*.local
dist/
coverage/
*.log
.DS_Store
TEXT

mkdir -p src/pages/api
cat > src/pages/api/health.ts <<'TS'
import type { NextApiRequest, NextApiResponse } from 'next'

type Data = { status: string; service: string }

export default function handler(req: NextApiRequest, res: NextApiResponse<Data>) {
  if (req.method !== 'GET') {
    res.setHeader('Allow', 'GET')
    return res.status(405).json({ status: 'method_not_allowed', service: 'PORTAL RS MOTOS' })
  }
  res.status(200).json({ status: 'ok', service: 'PORTAL RS MOTOS' })
}
TS

cat > src/pages/index.tsx <<'TSX'
import React, { useEffect, useState } from 'react'

export default function Home(): JSX.Element {
  const [health, setHealth] = useState<any>(null)

  useEffect(() => {
    fetch('/api/health')
      .then((r) => r.json())
      .then(setHealth)
      .catch(() => setHealth({ status: 'error' }))
  }, [])

  return (
    <main style={{ padding: 32, fontFamily: 'system-ui, sans-serif' }}>
      <h1>PORTAL RS MOTOS</h1>
      <p>Bem-vindo ao portal.</p>
      <pre>{JSON.stringify(health, null, 2)}</pre>
    </main>
  )
}
TSX

npm install --quiet

# Overwrite API route and index page with stable, typed implementations
mkdir -p src/pages/api
cat > src/pages/api/health.ts <<'TS'
import type { NextApiRequest, NextApiResponse } from 'next'

type Data = { status: string; service: string }

export default function handler(req: NextApiRequest, res: NextApiResponse<Data>) {
  if (req.method !== 'GET') {
    res.setHeader('Allow', 'GET')
    return res.status(405).json({ status: 'method_not_allowed', service: 'PORTAL RS MOTOS' })
  }
  res.status(200).json({ status: 'ok', service: 'PORTAL RS MOTOS' })
}
TS

mkdir -p src/pages
cat > src/pages/index.tsx <<'TSX'
import React, { useEffect, useState } from 'react'

export default function Home(): JSX.Element {
  const [health, setHealth] = useState<any>(null)

  useEffect(() => {
    fetch('/api/health')
      .then((r) => r.json())
      .then(setHealth)
      .catch(() => setHealth({ status: 'error' }))
  }, [])

  return (
    <main style={{ padding: 32, fontFamily: 'system-ui, sans-serif' }}>
      <h1>PORTAL RS MOTOS</h1>
      <p>Bem-vindo ao portal.</p>
      <pre>{JSON.stringify(health, null, 2)}</pre>
    </main>
  )
}
TSX

# Ensure package.json scripts exist (use npm pkg set when available)
if npm pkg set scripts.dev="next dev" scripts.build="next build" scripts.start="next start" >/dev/null 2>&1; then
  echo "Updated package.json scripts via npm pkg set"
else
  node -e "const f=require('fs'); const p=JSON.parse(f.readFileSync('package.json','utf8')); p.scripts = Object.assign({dev:'next dev',build:'next build',start:'next start'}, p.scripts||{}); f.writeFileSync('package.json', JSON.stringify(p,null,2));"
  echo "Updated package.json scripts via node fallback"
fi

# Initialize git repo and commit
if [ ! -d .git ]; then
  git init --initial-branch=main
fi

# Ensure local git user config
git config user.name >/dev/null 2>&1 || git config user.name "Automated Script"
git config user.email >/dev/null 2>&1 || git config user.email "actions@local"

git add .
if git diff --staged --quiet; then
  echo "Nothing to commit"
else
  git commit -m "chore: init Next.js PORTAL RS MOTOS"
fi

# Create GitHub repo if gh is available and authenticated
if check_cmd gh; then
  if gh repo view "${GITHUB_USER}/${REPO}" >/dev/null 2>&1; then
    echo "GitHub repo ${GITHUB_USER}/${REPO} already exists; adding remote and pushing"
    git remote remove origin 2>/dev/null || true
    git remote add origin "https://github.com/${GITHUB_USER}/${REPO}.git" || true
    git push -u origin main || true
  else
    echo "Creating GitHub repo ${GITHUB_USER}/${REPO} (public)"
    gh repo create "${GITHUB_USER}/${REPO}" --public --source=. --remote=origin --push --confirm || {
      echo "gh repo create failed; please create the repository manually and add remote origin." >&2
    }
  fi
else
  echo "Skipping GitHub repo creation; gh CLI unavailable." >&2
fi

# Deploy to Vercel (prefer non-interactive when VERCEL_TOKEN provided)
if check_cmd vercel; then
  if [ -n "${VERCEL_TOKEN-}" ]; then
    echo "Deploying to Vercel (non-interactive)"
    vercel --prod --token "$VERCEL_TOKEN" --confirm || echo "Vercel deploy failed"
  else
    echo "Deploying to Vercel (interactive)"
    vercel --prod --confirm || echo "Vercel deploy failed or was cancelled"
  fi
else
  echo "Vercel CLI not available; skipping deploy." >&2
fi

echo "Done. If deployment succeeded, Vercel printed the URL above. Verify /api/health responds with JSON."
