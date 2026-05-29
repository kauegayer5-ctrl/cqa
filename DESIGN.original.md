# Design System — Instituto CQA

Este documento é a fonte única de verdade de direção visual para o projeto da landing do Instituto CQA. Ele define o atlas de decisão — paleta, tipografia, atmosfera, anti-padrões, direção de componentes. NÃO substitui as SKILL.md instaladas: elas são ferramentas, este documento é o briefing que as orienta.

---

## 1. Natureza do projeto

Não é uma landing de curso de espiritualidade. Não é uma landing de app de meditação. É a apresentação pública de um **instituto independente de pesquisa vibracional e neurociência aplicada** que comercializa um método proprietário (Protocolo CQA) na forma de um app interativo com 635 códigos.

A interface deve projetar:
- Credibilidade científica (referenciável, não místico-vago)
- Calma autoritativa (não urgência febril de marketing)
- Acolhimento do cético (não exaltação do convertido)
- Premium silencioso (luxury quieto, não bling)

A estética vive num terceiro caminho entre brutalist tech e minimalism editorial. Nem o rigor frio do primeiro, nem a suavidade estéril do segundo. Penso em: um artigo da revista The Atavist, diagramação de um documento desclassificado, o site do Waking Up (Sam Harris), a identidade do Museum of Modern Art do Rio reinterpretada em tela.

---

## 2. Paleta — "Observatório" (inegociável)

Essas três cores formam o sistema inteiro. Nenhuma outra cor é permitida na interface exceto para estados sistêmicos mínimos (erro, sucesso) quando estritamente necessários.

- **Carvão Profundo** `#0B0B0E` — Fundo primário. Quase preto, levemente azulado para afastar de preto puro. Todo o site respira nesse tom.
- **Off-White Pergaminho** `#EDEAE3` — Texto principal, superfícies de destaque, contraste. Cor de papel de documento antigo, nunca branco clínico.
- **Âmbar Manuscrito** `#B8823C` — Accent ÚNICO. Usado com extrema parcimônia: CTAs primários, links ativos, marcadores de seção-chave, spotlight em cards de demo. Se estiver em dúvida se usa âmbar ou não em algum elemento, a resposta é não.

### Tons auxiliares derivados (permitidos)
- **Carvão +1** `#14141A` — Variações sutis de fundo entre seções quando for preciso indicar hierarquia sem quebrar o tom. Use `-1` também, se precisar de algo ainda mais profundo (`#08080B`).
- **Pergaminho -1** `#A8A39A` — Texto secundário, metadados, legendas.
- **Pergaminho -2** `#6B665D` — Texto terciário, desabilitados, timestamps.
- **Âmbar -1** `#8C6630` — Hover state ou versão dessaturada do âmbar quando ele aparece em áreas secundárias.

### O que NÃO é permitido sob nenhuma hipótese
- Qualquer roxo, violeta, magenta, lavanda
- Qualquer gradiente neon (roxo→rosa, azul→violeta, etc.)
- Preto puro `#000000`
- Branco puro `#FFFFFF` (exceto se exigido por componente externo técnico)
- Mais de uma cor accent por página
- Cores saturadas acima de 70% de saturação HSL
- Combinação warm + cool gray na mesma tela

---

## 3. Tipografia

O projeto exige hierarquia editorial. Duas famílias em diálogo:

### Serif editorial — headlines, destaque, peças de autoridade
- **Fontes preferidas (nessa ordem):** `Instrument Serif`, `Fraunces`, `GT Sectra`, `Editorial New`
- Letter-spacing negativo `-0.02em` em tamanhos grandes, `-0.01em` em médios, `0` em corpo
- Line-height `1.05–1.15` em headlines massivas, `1.3–1.4` em parágrafos destaque
- Italic disponível e encorajado para ênfases — italic aqui adiciona autoridade, não decoração

### Mono técnica — números, metadados, IDs de código, dados
- **Fontes preferidas (nessa ordem):** `JetBrains Mono`, `IBM Plex Mono`, `Berkeley Mono`
- Uppercase em metadados (`CIA-RDP96-00788R001700210016-5`, `396 · 528 · 741`)
- Tracking positivo `+0.05em` em labels mono pequenos
- Usa mono em TODOS os números que aparecem na interface (códigos, Hz, quantidades, durações, timestamps de áudio)

### Sans neo-grotesque — corpo, UI, parágrafos longos
- **Fontes preferidas (nessa ordem):** `Geist`, `Söhne`, `Inter Display` (só Display — nunca Inter padrão), `Cabinet Grotesk`
- Weight 400 corpo, 500 subheads, 600 CTAs
- Line-height `1.55–1.65` em corpo
- Max-width `62ch–68ch` em blocos de texto longo

### Escala de exemplo (ajustável por seção)
- Headline hero: `clamp(3.2rem, 6.5vw, 6rem)` em serif
- Headline seção: `clamp(2rem, 4vw, 3.4rem)` em serif
- Subhead: `1.125rem` em sans, weight 400, cor pergaminho -1
- Corpo: `1rem` sans weight 400
- Mono metadata: `0.8125rem` em mono uppercase tracking `+0.06em`

### O que NÃO fazer
- `Inter` regular (usa Geist ou Inter Display)
- `Times New Roman`, `Georgia`, `Garamond`, `Palatino` — qualquer serif default de sistema
- Mais de três famílias na mesma página
- All-caps em blocos de texto (uppercase é ferramenta, não estilo padrão)
- Letter-spacing positivo em títulos grandes

---

## 4. Atmosfera & princípios de composição

### Espaço
Macro-whitespace agressivo. Padding vertical entre seções ≥ `6rem` desktop, `3.5rem` mobile. Seções têm que se sentir como capítulos de um documento, não parágrafos coladinhos.

### Ritmo
Variância intencional. Alternar entre densidade e respiro. Uma seção densa (tipo a grade de dimensões) seguida de uma seção com muito ar (testemunho citado isolado, tipografia grande). Nunca três seções seguidas com a mesma densidade visual.

### Profundidade
Superfícies cuidadosamente elevadas. Nada flutuando num vácuo. Cards do Spotlight têm sombra tingida de âmbar (`0 30px 80px -30px rgba(184,130,60,0.15)`), não sombra preta genérica. Divisores sutis com pergaminho -2 a 15% de opacidade, não linhas cinzas default.

### Textura
O site deve ter grão. Aplica um overlay SVG de noise sutil (opacidade 0.03–0.05) fixo no body, `pointer-events: none`. Quebra a perfeição digital. Sugere papel, fotografia antiga, filme de documentário.

### Movimento
Já detalhado no Artefato 3. Princípio: motion como respiração, não como show. Cubic-bezier natural (`cubic-bezier(0.32, 0.72, 0, 1)` ou similar), nunca `ease-in-out` padrão. Entrada de elementos sempre stagger, nunca tudo de uma vez.

### Asimetria & hierarquia
Layouts com centralização total são proibidos, exceto em CTA-de-fechamento-de-seção. Headline no hero pode estar no canto inferior esquerdo com muito ar acima. Testemunhos podem ser grandes e isolados em uma coluna só. A grade vira ferramenta, não sentença.

---

## 5. Anti-padrões específicos deste projeto

Além das proibições das skills instaladas (que continuam valendo), atenção aos padrões comuns do nicho de espiritualidade que destruiriam a credibilidade:

- **Símbolos místicos genéricos como decoração** — flor da vida, merkaba, chakras coloridos, olho de hórus estilizado, mandalas. Proibido. Se for usar grafismo esotérico, use referências históricas precisas (diagramas de manuscritos antigos, reconstituições acadêmicas de símbolos alquímicos reais) ou nada.
- **Fotografias de mulher meditando em pôr do sol, mãos recebendo luz, ondas energéticas, cosmos com estrelas** — banidas. Stock espiritual é instante-morte.
- **"Energia" / "vibração" / "elevação" escritas em degradê ou com brilho** — banido.
- **Confetes, brilho, partículas flutuando** — banido.
- **Tipografia manuscrita (cursiva tipo "aura", "divino")** — banida.
- **Ilustrações soltas de IA** (especialmente mulher de cabelo voando, figura meditando em silhueta) — banidas.
- **"AS FREQUÊNCIAS QUE VOCÊ ACABOU DE SENTIR" em caps-lock-grito** — o conteúdo verbal pode permanecer igual, mas o tratamento visual não é shout. É afirmação serena em serif italic quiet.
- **Timer de contagem regressiva agressivo no topo** — se houver urgência, ela é textual e discreta, nunca relógio piscando.

---

## 6. Diretrizes para uso das skills instaladas

O projeto tem múltiplas skills em `~/.claude/skills/`. Algumas se sobrepõem e algumas conflitam entre si. É esperado.

Princípio de uso: **escolha a skill certa para o momento certo**. Pense nas skills como ferramentas numa caixa — não precisa usar todas, e não deve usar uma quando outra serve melhor.

Orientação geral:
- **redesign-skill** é a mais próxima da natureza deste trabalho (projeto existente → upgrade). Consulte-a primeiro no ciclo de auditoria.
- **taste-skill (padrão)** e **stitch-design-taste** trazem princípios mais amplos e dialogam bem com este DESIGN.md. Use como bússola geral.
- **emil-motion** é a autoridade final em qualquer decisão de animação/transição. Sempre consulte antes de adicionar motion.
- **impeccable** é o acabamento. Use no final, nunca no começo.
- **output-skill (full-output-enforcement)** está sempre ativa em background.

Onde houver conflito entre skills (ex: uma skill pede uppercase all-caps em labels, outra pede sentence case), a hierarquia de decisão é:

1. Paleta, tipografia e princípios deste DESIGN.md (inegociáveis)
2. redesign-skill (pelo contexto ser upgrade de projeto)
3. Princípios gerais de taste-skill / stitch
4. Demais skills

Skills como `industrial-brutalist-ui`, `gpt-taste` e variantes que privilegiam estéticas específicas (brutalismo, minimalismo Swiss, Awwwards-asymmetric máximo) devem ser lidas como inspiração adicional mas não como régua primária. Se uma delas disser "preto puro `#000000`", este DESIGN.md vence.

---

## 7. Referências mentais (não visuais — atmosfera)

Quando em dúvida sobre "como essa seção deve sentir", pense em:

- Uma página de dossiê datilografado dos anos 70, reimpressa com qualidade moderna
- Um estúdio de arquitetura em bairro antigo de Lisboa — caiado, caminhão de luz natural, madeira escura
- A diagramação de um livro acadêmico de Oxford de 1998 antes de virar PDF ruim
- O menu de um restaurante de chef que serve pouca coisa mas cobra caro
- A interface do Kindle lendo um livro de filosofia, não um thriller

Se a seção em produção está começando a parecer com:
- Capa de curso de coaching no Instagram
- Landing de Hotmart padrão
- Template SaaS B2B 2022
- Site de startup de criptomoeda

Pare e recalibre.

---

## 8. Garantias que NÃO mudam neste ciclo

Claude Code tem liberdade total sobre:
- Estrutura HTML de cada seção
- Arquitetura de CSS (inclui refatorar `style.css` inteiro se quiser)
- Abordagem de motion (GSAP, vanilla JS, Web Animations API — escolha livre)
- Componentes novos que não existem ainda
- Reorganização da ordem lógica das seções

Claude Code NÃO tem liberdade sobre:
- Copy principal (exceto ajustes de microcópia, tipo trocar "clique aqui" por "ativar agora")
- Paleta (trio Observatório é final)
- Sistema tipográfico (serif + mono + sans, nas famílias listadas)
- Remoção de seções-chave (demo gratuita dos 4 códigos, Protocolo CQA, oferta)
- Dados reais (áudios, códigos, textos de ativação, referências científicas)
- Preços (R$19,90 e R$49,90)