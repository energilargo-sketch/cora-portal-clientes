#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

PROJECT_DIR="/Users/geovannialvesdossantosjunior/Jarvis/Projetos/cora-portal-clientes/portal-rs-motos"
GITHUB_REPO="energilargo-sketch/portal-rs-motos"

check_cmd(){ command -v "$1" >/dev/null 2>&1; }

echo "1/7 — Detectando package manager..."
USE_BREW=0
if check_cmd brew; then
  USE_BREW=1
  echo "Homebrew detectado."
else
  echo "Homebrew não detectado. Usarei npm para vercel se possível."
fi

echo "2/7 — Pulando verificação do GitHub CLI (gh) ..."
# gh not available, skipping GitHub repo creation steps.
echo "gh não disponível. Pulando operações do GitHub."

echo "3/7 — Configurando Vercel CLI ..."
VERCEL_CMD="vercel"
if check_cmd vercel; then
  echo "vercel já instalado."
else
  if check_cmd npx; then
    echo "vercel CLI não encontrado. Usarei npx para executar vercel temporariamente."
    VERCEL_CMD="npx --yes vercel"
  elif check_cmd npm; then
    echo "vercel CLI não encontrado. Usarei npm exec para executar vercel temporariamente."
    VERCEL_CMD="npm exec --yes vercel"
  elif [ $USE_BREW -eq 1 ]; then
    brew install node
    if check_cmd npx; then
      echo "vercel CLI não encontrado. Usarei npx para executar vercel temporariamente."
      VERCEL_CMD="npx --yes vercel"
    else
      echo "vercel CLI não encontrado. Usarei npm exec para executar vercel temporariamente."
      VERCEL_CMD="npm exec --yes vercel"
    fi
  else
    echo "npm/Homebrew não disponíveis para executar vercel. Instale npm ou Homebrew."
    exit 1
  fi
fi

#echo "4/7 — Autenticando no GitHub (gh)..."
#gh auth status >/dev/null 2>&1 || gh auth login

echo "5/7 — Autenticando no Vercel..."
eval "$VERCEL_CMD whoami" >/dev/null 2>&1 || eval "$VERCEL_CMD login"

echo "6/7 — Criando repositório GitHub e enviando código (interativo se necessário)..."
if [ -d "$PROJECT_DIR" ]; then
  cd "$PROJECT_DIR"
else
  echo "Diretório do projeto não encontrado: $PROJECT_DIR"
  exit 1
fi

git remote remove origin 2>/dev/null || true
# gh not available, skipping GitHub repo setup and push.
echo "Pulando criação/envio de repositório GitHub porque gh não está disponível."

echo "7/7 — Fazendo deploy no Vercel (interativo ou não)..."
if [ -n "${VERCEL_TOKEN-}" ]; then
  eval "$VERCEL_CMD --prod --token \"$VERCEL_TOKEN\" --confirm"
else
  eval "$VERCEL_CMD --prod --confirm"
fi

echo "Pronto. Se o deploy foi bem-sucedido, o Vercel mostrou a URL. Verifique /api/health na URL ou em http://localhost:3000 (npm run dev)."