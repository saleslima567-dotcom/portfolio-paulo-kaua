# Portfólio — Paulo Kauã

Portfólio pessoal de um estudante de **Análise e Desenvolvimento de Sistemas** e desenvolvedor web em formação. O site reúne projetos selecionados, tecnologias que venho utilizando e formas de contato.

**[Acessar portfólio](https://portfolio-paulo-kaua.paulokauan.workers.dev/)** · **[Perfil no GitHub](https://github.com/saleslima567-dotcom)**

## Projetos apresentados

| Projeto | Descrição | Tecnologias |
| --- | --- | --- |
| **[LearnPlay](https://github.com/saleslima567-dotcom/Learn-Play)** | Plataforma acadêmica de ensino com quatro cursos, 13 aulas escritas e 24 questões em oito módulos. Inclui acompanhamento de progresso, painel do professor para editar aulas e avaliações, e emissão de certificados. | React, TypeScript, Cloudflare Workers, D1, Brevo |
| **[Inventário de Softwares de TI](https://github.com/saleslima567-dotcom/Cadastro-de-Inventario-de-Softwares-de-TI.)** | Gestão de softwares e licenças por conta, com cadastro e edição de itens, acompanhamento de vencimentos, filtros e exportações CSV e JSON. | HTML, CSS, JavaScript, Cloudflare Workers, D1 |
| **[Inventory Guard](https://inventory-guard.lokokaua567.workers.dev/app)** | API e painel de estoque com registro de pedidos, controle de compras simultâneas da última unidade e proteção contra baixa duplicada ao reenviar um pedido. **Em desenvolvimento, sem previsão de conclusão.** O painel exige chave de acesso. | TypeScript, Cloudflare Workers e D1 na publicação, Fastify e PostgreSQL na versão local |

No **LearnPlay**, o aluno confirma o e-mail no cadastro, pode recuperar a senha e retomar o curso de onde parou. Ao concluir, pode emitir o certificado, salvar em PDF e compartilhar um link de verificação. A matrícula paga é simulada com Pix, crédito ou débito, CPF fictício opcional e comprovante em PDF.

### Uso de IA no desenvolvimento

Usei inteligência artificial como apoio na implementação dos bancos de dados dos projetos apresentados. Esse trabalho faz parte da minha prática com a integração das aplicações ao PostgreSQL e ao Cloudflare D1.

[LearnPlay no Cloudflare](https://learnplay-original.saleslima567.workers.dev/) · [Inventário de Softwares no Cloudflare](https://cadastro-de-inventario-de-softwares-de-ti.lokokaua567.workers.dev/) · [Tela de acesso do Inventory Guard](https://inventory-guard.lokokaua567.workers.dev/app)

## Como executar o portfólio

O portfólio é um site estático escrito em HTML e CSS, com JavaScript mínimo para alternância de tema. Pode ser aberto sem instalar dependências ou iniciar um servidor.

```text
portfolio-paulo-kaua/
├── index.html   # Conteúdo, projetos e links
├── style.css    # Layout, estilo visual e responsividade
├── theme.js     # Alternância de tema com preferência local
├── assets/      # Capturas das interfaces e favicon
├── wrangler.jsonc # Configuração de deploy e previews Cloudflare
├── .assetsignore  # Exclui arquivos internos da publicação
└── README.md
```

Clone o repositório e execute `python -m http.server 8000` na raiz. Abra `http://localhost:8000/`. As páginas individuais utilizam URLs de diretório. Não é necessário executar `npm install` nem configurar banco de dados.

## Interface e acessibilidade

- Layout responsivo para desktop e celular.
- Identidade editorial em creme e verde, com tema escuro opcional.
- Transições discretas, respeitando a preferência por movimento reduzido.
- Formação e contatos profissionais (LinkedIn e GitHub).
- Capturas do catálogo público do LearnPlay e da interface do Inventário. A captura do Inventário usa dados fictícios em ambiente local.
- Navegação por âncoras, foco visível e atalho para pular direto ao conteúdo.

## Qualidade técnica

- Metadados individuais e URLs canônicas, sitemap e robots.txt.
- Cabeçalhos de segurança em `_headers`, processados pelo Workers Static Assets; a efetividade deve ser conferida na URL publicada. Google Fonts continua autorizado; não há analytics nem formulário de coleta adicionado.
- Testes estáticos: `python -m unittest discover -s tests`; teste de navegador: `python -m pip install playwright==1.57.0`, `python -m playwright install chromium`, `python tests/browser_check.py`. O teste local não valida cabeçalhos da Cloudflare, links externos ou conformidade WCAG integral.
- Conteúdo dos estudos de caso baseado na documentação dos repositórios dos projetos; não representa nova auditoria das funcionalidades hospedadas.

## Publicação

**URL cadastrada no projeto:** https://portfolio-paulo-kaua.paulokauan.workers.dev/

O portfólio está hospedado no **Cloudflare Workers** e possui integração **Cloudflare Workers Builds com a branch `main` do GitHub**. Após um commit integrado à `main`, a Cloudflare executa o build e o deploy; confira o resultado no histórico de builds antes de considerar a versão publicada. Pull Requests podem receber versões de preview. A configuração está em `wrangler.jsonc`, e `.assetsignore` exclui os arquivos internos do Git e documentos que não pertencem ao site.

## Atualização dos projetos

Os três projetos exibidos estão definidos no `index.html`; os estudos de caso estão em `projetos/<nome>/index.html`. Se os recursos, links ou tecnologias mudarem, atualize a descrição, as tecnologias, os links e, quando necessário, as capturas de tela.

Os links de demonstração devem ser conferidos antes de divulgar o portfólio em currículos ou candidaturas.

---

Feito por **Paulo Kauã** · [Contato por e-mail](mailto:saleslima567@gmail.com)
