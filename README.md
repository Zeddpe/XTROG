# XTROG

Aplicativo desktop para Windows, desenvolvido em Python com Tkinter.

## Quero apenas usar o aplicativo

1. Abra [Releases](https://github.com/Zeddpe/XTROG/releases/latest).
2. Baixe **XTROG.exe**.
3. Abra com dois cliques. Nao precisa instalar Python.

## Extrair links dos episodios

O XTROG pode analisar uma pagina publica de anime, localizar temporadas e episodios e procurar o player incorporado do Blogger em cada pagina de episodio. Os resultados sao organizados por temporada e numero do episodio; episodios com o mesmo numero em temporadas diferentes permanecem separados.

1. Abra o XTROG.
2. Cole o endereco da pagina do anime no campo.
3. Clique em **Analisar anime**.
4. Aguarde a leitura das paginas dos episodios.
5. Use **Copiar todos os links** para copiar os enderecos Blogger encontrados.

A extracao depende de o site disponibilizar os episodios e o endereco do player no HTML acessivel. Se o site mudar sua estrutura, exigir verificacao ou carregar o player somente por scripts protegidos, alguns links podem nao ser identificados. O XTROG nao contorna DRM, login ou protecoes de acesso.

## Compilar o codigo-fonte sem instalar Python

O ZIP de **Code > Download ZIP** contem o codigo-fonte. Para compilar:

1. Extraia o ZIP.
2. Execute `build.bat`.
3. Na primeira execucao, o script baixa o gerenciador de ferramentas e prepara um Python 3.12 portatil dentro da pasta do projeto.
4. Instala as dependencias, compila e abre `XTROG.exe`.

Nao e necessario instalar Python no Windows. A primeira compilacao exige internet. O Python portatil fica na pasta `.xtrog-python` e as ferramentas auxiliares em `.xtrog-tools`.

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

A cada atualizacao na branch `main`, o GitHub Actions compila o aplicativo para Windows e publica o executavel em [Releases](https://github.com/Zeddpe/XTROG/releases/latest).
