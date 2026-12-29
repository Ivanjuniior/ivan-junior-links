# Ivan Junior — Portfólio

Portfólio pessoal de Ivan Junior, publicado em **https://ivanjr.eti.br/** com GitHub Pages.

## Estrutura

- `index.html`: página inicial
- `projetos.html`: catálogo de projetos
- `projetos/`: estudos de caso de projetos
- `laboratorio.html`: índice de artigos e anotações técnicas
- `laboratorio/`: artigos do laboratório
- `trajetoria.html`: experiência e formação
- `conquistas.html`: resultados em competições e premiações
- `curriculo.html`: currículo com opção de impressão / salvar em PDF
- `contato.html`: canais públicos
- `certificacoes.html`: premiações e formação complementar
- `publicacoes.html`: publicações acadêmicas e produção técnica
- `pesquisa.html`: projetos de pesquisa Aquamind
- `galeria.html`: galeria de projetos e competições
- `github.html`: repositórios públicos carregados pela API do GitHub
- `en/`: apresentação em inglês
- `sitemap.xml` e `robots.txt`: indexação
- `assets/css/style.css`: identidade visual e temas automáticos
- `assets/js/main.js`: navegação mobile e ano dinâmico

## Tema

O site respeita automaticamente `prefers-color-scheme` do dispositivo. Não há seletor manual de tema. A página GitHub consulta a API pública do GitHub em tempo real; o laboratório oferece busca local de artigos.

## Publicação

GitHub Pages: branch `main`, pasta raiz `/`.
Domínio personalizado: `ivanjr.eti.br` (arquivo `CNAME`).

Currículo Lattes: http://lattes.cnpq.br/8185628072909364. As imagens institucionais de competições estão ligadas às publicações do IFBA e identificadas com suas fontes. O currículo pode ser exportado pelo navegador usando **Salvar como PDF**.

## Tecnologias

HTML, CSS e JavaScript puros, sem dependências de build.

## Gerador do site (pt-BR e en)

O conteúdo fica em `tools/site_data.py` (fonte única: perfil, experiência, formação, certificações, pesquisa, artigos, projetos, conquistas). Os templates ficam em `tools/build_site.py`. Para regenerar:

```
python3 tools/build_site.py
```

Textos sem tradução para inglês usam o português e exibem um aviso na página em inglês. Para traduzir uma parte, preencha o campo `en` do texto correspondente em `site_data.py`.

