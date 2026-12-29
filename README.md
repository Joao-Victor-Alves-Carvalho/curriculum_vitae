# Portfólio — João Victor Alves Carvalho

Portfólio profissional de engenharia, em português e inglês.

- **Português:** https://joao-victor-alves-carvalho.github.io/curriculum_vitae/
- **English:** https://joao-victor-alves-carvalho.github.io/curriculum_vitae/en/

## Como mudar o conteúdo

Os textos ficam em `fonte/conteudo.py`, com o português e o inglês lado a lado. Depois de editar, gere as páginas (precisa só do Python 3):

```bash
python3 fonte/gerar.py
```

Não edite os arquivos `.html` diretamente: a próxima geração apaga a mudança.

| O que mudar | Onde |
| --- | --- |
| Textos, projetos, experiência, links | `fonte/conteudo.py` |
| Demonstrações, simulações e visuais dos projetos | `fonte/cenas.py` |
| Diagramas, tabelas e fotos dos estudos de caso | `fonte/evidencias.py` |
| Ilustrações de "Além da engenharia" | `fonte/ilustracoes.py` |
| Estrutura das páginas e metadados | `fonte/gerar.py` |
| Aparência | `style.css` |
| Interações | `script.js` |

## Trocar a foto

Substitua `img/joao-victor.jpg` por uma imagem quadrada com o mesmo nome (800 × 800 px ou mais, até 200 KB). As imagens `img/compartilhar.jpg` e `img/share.jpg`, que aparecem ao enviar o link, também mostram a foto e precisam ser refeitas.

## Adicionar vídeos

Envie para a pasta `media/` um arquivo `.mp4`, `.webm`, `.gif` ou `.webp`. Com o nome `meridian`, ele aparece na página principal. Com o nome `automacao-sap`, substitui a ilustração no estudo de caso. Use somente dados fictícios e até 10 MB.

## Documentos

- [Publicação e retorno à versão anterior](docs/PUBLICACAO.md)
- [Informações pendentes](docs/PENDENCIAS.md)
