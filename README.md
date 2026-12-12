# XTROG

Aplicativo desktop para Windows, desenvolvido em Python com Tkinter.

## Quero apenas usar o aplicativo

A forma mais simples é baixar o executável pronto:

1. Abra a página [Releases](https://github.com/Zeddpe/XTROG/releases/latest).
2. Baixe **XTROG.exe**.
3. Dê dois cliques em **XTROG.exe** para abrir.

Não precisa instalar Python, VS Code ou extensões.

## Baixei o código-fonte (Code > Download ZIP)

O ZIP do botão **Code > Download ZIP** contém o código-fonte, não o executável pronto.

Para gerar o aplicativo a partir do código:

1. Extraia o ZIP para uma pasta do computador.
2. Instale Python 3.12 ou superior, se ainda não tiver.
3. Dê dois cliques em `build.bat`.
4. Aguarde a compilação. O processo cria `XTROG.exe` na pasta principal e tenta abri-lo automaticamente.

Depois disso, basta abrir `XTROG.exe` diretamente. Não é necessário executar o build novamente.

Se o Windows mostrar uma mensagem de erro durante a compilação, mantenha a janela aberta e leia a mensagem exibida.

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

## Compilação automática

A cada atualização na branch `main`, o GitHub Actions compila o aplicativo em um ambiente Windows e publica o executável na página [Releases](https://github.com/Zeddpe/XTROG/releases/latest).

O código-fonte fica em `src/xtrog/`.
