# Versões, publicação e retorno

| Versão | Branch | Situação |
| --- | --- | --- |
| 2.0 | `main` | Publicada em https://joao-victor-alves-carvalho.github.io/curriculum_vitae/ |
| 1.0 | `backup/v1.0` | Cópia do site anterior (commit `feca989`). Não apague esta branch |

O GitHub Pages publica o conteúdo da `main`. Cada envio para ela atualiza o site em 1 a 2 minutos.

## Voltar para a versão 1.0

**Pelo site do GitHub:** em **Settings → Pages → Branch**, troque `main` por `backup/v1.0` e salve. Para usar a versão nova outra vez, selecione `main`.

**Pelo terminal:** desfaça o commit de junção da V2, sem apagar o histórico.

```bash
git switch main
git pull
git revert -m 1 $(git log --merges --grep="Publica o portfólio V2" -1 --format=%H)
git push origin main
```

## Testar mudanças antes de publicar

1. Faça as mudanças em uma branch, nunca direto na `main`.
2. Gere as páginas com `python3 fonte/gerar.py`.
3. Veja no computador: rode `python3 -m http.server` na pasta do projeto e abra http://localhost:8000.
4. Com tudo certo, junte a branch à `main`.

O selo "Versão beta" aparece sozinho no computador e em endereços que contenham `portfolio-v2-beta`. No site publicado ele não aparece.

## Criar a tag v1.0.0

A branch de backup já guarda a versão. Para registrar também a tag: **Releases → Draft a new release → Choose a tag**, digite `v1.0.0`, clique em **Create new tag**, selecione o alvo `backup/v1.0` e publique.
