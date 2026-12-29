# Publicação e retorno à versão anterior

## Onde está cada versão

| Versão | Branch | Endereço |
| --- | --- | --- |
| Publicada | `main` | https://joao-victor-alves-carvalho.github.io/curriculum_vitae/ |
| Beta | `feat/portfolio-v2-beta` | https://raw.githack.com/Joao-Victor-Alves-Carvalho/curriculum_vitae/feat/portfolio-v2-beta/index.html |
| Cópia da versão 1.0 | `backup/v1.0` | commit `feca989` |

O GitHub Pages publica um único site por repositório, a partir da `main`. Por isso a beta usa o raw.githack.com, um serviço gratuito de terceiros que exibe os arquivos de uma branch pública. Ele não altera nada no GitHub Pages.

O selo "Versão beta" e a instrução para os buscadores não indexarem aparecem sozinhos quando o endereço contém `portfolio-v2-beta`. Na versão publicada eles não aparecem, e não é preciso remover nada.

## Publicar a versão definitiva

Somente com a aprovação de João Victor.

Pelo site do GitHub:

1. Abra https://github.com/Joao-Victor-Alves-Carvalho/curriculum_vitae/compare/main...feat/portfolio-v2-beta
2. Clique em **Create pull request** e depois em **Merge pull request**.
3. Espere de 1 a 2 minutos e abra o site publicado.

Pelo terminal:

```bash
git switch main
git pull
git merge --no-ff feat/portfolio-v2-beta
git push origin main
```

Depois de publicar, confira: página inicial, versão em inglês, um estudo de caso, download do currículo e ausência do selo da beta.

## Voltar para a versão 1.0

**Mais rápido:** em **Settings → Pages → Branch**, troque `main` por `backup/v1.0` e salve. O site volta em 1 a 2 minutos. Para usar a versão nova outra vez, selecione `main`.

**Desfazendo a publicação:** abra o pull request da V2, clique em **Revert** e faça o merge do novo pull request.

Não apague a branch `backup/v1.0`.

## Criar a tag v1.0.0

A branch de backup já guarda a versão. Para registrar também a tag: **Releases → Draft a new release → Choose a tag**, digite `v1.0.0`, clique em **Create new tag**, selecione o alvo `backup/v1.0` e publique.
