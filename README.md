# XTROG

Aplicativo desktop para Windows, desenvolvido em Python com Tkinter.

## Baixar e abrir

1. Acesse a página **Releases** deste repositório.
2. Baixe o arquivo `XTROG.exe`.
3. Abra o executável no Windows.

**Não é necessário instalar Python, VS Code ou extensões para usar o aplicativo.**

## Estrutura do projeto

```text
XTROG/
├── .github/
│   └── workflows/
│       └── build-windows.yml
├── src/
│   └── xtrog/
│       └── main.py
├── build.bat
├── requirements.txt
└── README.md
```

## Gerar o executável manualmente

Se quiser compilar no seu próprio computador:

1. Instale Python 3.12 ou superior.
2. Execute `build.bat`.
3. O arquivo será criado em `dist/XTROG.exe`.

## Compilação automática

A cada atualização na branch `main`, o GitHub Actions compila o aplicativo em um ambiente Windows e publica o executável na página **Releases**, além de disponibilizá-lo como artefato da execução.

O código-fonte fica em `src/xtrog/`.
