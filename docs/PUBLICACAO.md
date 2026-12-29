# Versões, publicação e retorno

| Versão | Branch | Situação |
| --- | --- | --- |
<<<<<<< Updated upstream
| 3.0 | `feat/portfolio-v3-immersive` | Beta. Só vai para a `main` com aprovação do João Victor |
| 2.0 | `main` | Publicada em https://joao-victor-alves-carvalho.github.io/curriculum_vitae/ |
| 2.0 | `backup/v2.0` | Cópia de segurança (commit `777e1b4`). Não apague |
| 1.0 | `backup/v1.0` | Cópia de segurança (commit `feca989`). Não apague |
=======
| 3.0 | `feat/portfolio-v3-immersive` | Branch de desenvolvimento da V3 |
| 1.0 | `backup/v1.0` | Cópia do site anterior (commit `feca989`). Não apague esta branch |
>>>>>>> Stashed changes

O GitHub Pages publica o conteúdo da `main`. Cada envio para ela atualiza o site em 1 a 2 minutos.

## Publicar a versão 3.0

Somente depois da aprovação:

```bash
git switch main
git pull
git merge --no-ff feat/portfolio-v3-immersive -m "Publica o portfólio V3"
git push origin main
```

Depois, confira o site em uma janela anônima, em português e em inglês.

## Voltar para uma versão anterior

**Pelo site do GitHub:** em **Settings → Pages → Branch**, troque `main` por `backup/v2.0` ou `backup/v1.0` e salve. Para desfazer, selecione `main`.

**Pelo terminal:** desfaça a junção da V3, sem apagar o histórico.

```bash
git switch main
git pull
git revert -m 1 $(git log --merges --grep="Publica o portfólio V3" -1 --format=%H)
git push origin main
```

## Testar mudanças antes de publicar

1. Faça as mudanças em uma branch, nunca direto na `main`.
2. Gere as páginas com `python3 fonte/gerar.py`.
3. Veja no computador: rode `python3 -m http.server` na pasta do projeto e abra http://localhost:8000.
4. Com tudo certo, junte a branch à `main`.

O selo "Versão beta" aparece no computador e no ambiente beta. No site publicado ele não aparece.

## Criar as tags

As branches de backup já guardam as versões. Para registrar também as tags: **Releases → Draft a new release → Choose a tag**, digite `v2.0.0`, clique em **Create new tag**, selecione o alvo `backup/v2.0` e publique. Repita com `v1.0.0` e `backup/v1.0`.
