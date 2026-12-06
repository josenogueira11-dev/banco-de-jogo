# Banco de Jogo — ambiente de testes

Versão de navegador do jogo de gestão de futebol (v2.6).

## Publicar a primeira versão

1. Na página principal do repositório, seleciona **Add file → Upload files**.
2. Carrega **`Banco-de-Jogo-v2.6-Codigo-Fonte.zip`**, com este nome exato, na raiz do repositório e escolhe **Commit changes** na branch `main`.
3. Vai a **Settings → Pages → Build and deployment → Source** e escolhe **GitHub Actions**.
4. Consulta **Actions** e espera que o processo *Publicar Banco de Jogo no browser* termine com sucesso.
5. Abre: https://josenogueira11-dev.github.io/banco-de-jogo/

O fluxo `.github/workflows/pages.yml` extrai apenas os ficheiros de `dist/` do ZIP e publica-os como site estático. Para republicar uma versão com o mesmo nome, substitui o ZIP e faz commit; em alternativa, altera a referência no workflow para o nome da nova versão.

**Atenção:** Este repositório é público. Não publiques palavras-passe nem chaves privadas. Confirma os direitos de utilização e distribuição dos sprites incluídos no ZIP antes de o tornares público.

As gravações de carreira no navegador ficam guardadas localmente pelo browser, por domínio; as carreiras do site anterior não são transferidas automaticamente.
