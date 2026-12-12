# XTROG

Aplicativo desktop para Windows, desenvolvido em Python com Tkinter.

## Quero apenas usar o aplicativo

A forma mais simples e baixar o executavel pronto:

1. Abra a pagina [Releases](https://github.com/Zeddpe/XTROG/releases/latest).
2. Baixe **XTROG.exe**.
3. De dois cliques em **XTROG.exe** para abrir.

Nao precisa instalar Python, VS Code ou extensoes.

## Baixei o codigo-fonte (Code > Download ZIP)

O ZIP do botao **Code > Download ZIP** contem o codigo-fonte, nao o executavel pronto.

Para gerar o aplicativo a partir do codigo:

1. Extraia o ZIP para uma pasta do computador.
2. De dois cliques em `build.bat`.
3. Na primeira execucao, o script baixa automaticamente o gerenciador de ferramentas e o Python 3.12 portatil para dentro da pasta do projeto. Depois instala as dependencias e compila o aplicativo.
4. Ao terminar, o script cria e abre `XTROG.exe` na pasta principal.

**Nao e necessario ter Python instalado no Windows.** A primeira compilacao exige conexao com a internet. Os arquivos do Python portatil ficam na pasta oculta `.xtrog-python`; as ferramentas auxiliares ficam em `.xtrog-tools`.

Depois da compilacao, basta abrir `XTROG.exe` diretamente. Nao e necessario executar o build novamente.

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

As pastas `.xtrog-python`, `.xtrog-tools` e `build` sao criadas automaticamente durante a compilacao.

## Compilacao automatica

A cada atualizacao na branch `main`, o GitHub Actions compila o aplicativo em um ambiente Windows e publica o executavel na pagina [Releases](https://github.com/Zeddpe/XTROG/releases/latest).

O codigo-fonte fica em `src/xtrog/`.
