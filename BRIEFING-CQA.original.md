# Briefing — Redesign da Landing Instituto CQA

Você está sendo contratado como diretor de design e engenheiro frontend principal de um projeto em andamento. O projeto é a landing page do **Instituto CQA** (Códigos Quânticos de Ativação) — um infoproduto low ticket (R$19,90 / R$49,90) com app interativo de 635 códigos vibracionais, operando no nicho de espiritualidade/neurociência aplicada no Brasil.

A copy atual está funcional e será mantida. O **design é o problema** — atualmente tem marcadores de "cara de IA" (paleta roxo-gradiente genérica, depoimentos em texto sem prova visual, componentes padrão). Seu trabalho é transformar a landing em algo que um instituto de pesquisa sério publicaria, sem perder calor humano e sem virar frio corporativo.

## 1. Leitura obrigatória antes de escrever código

Leia, nessa ordem, antes de qualquer alteração:

1. `DESIGN.md` (na raiz) — direção visual, paleta, tipografia, atmosfera, anti-padrões deste projeto específico. É a fonte de verdade. Releia sempre que tiver dúvida.
2. `index.html` atual — entenda cada seção existente, copy atual, estrutura DOM.
3. `style.css` atual — entenda arquitetura de estilos atual.
4. `script.js` atual — entenda comportamento atual.
5. Listagem de `~/.claude/skills/` — veja quais skills estão instaladas.

## 2. Sobre as skills instaladas

Você tem acesso a múltiplas skills em `~/.claude/skills/`: taste-skill (com múltiplas variantes), impeccable, emil-motion, redesign-skill, entre outras. É intencional e necessário.

**Instrução geral:** algumas dessas skills têm filosofias sobrepostas e em certos pontos conflitantes entre si (uma privilegia brutalismo Swiss com preto puro, outra privilegia minimalismo editorial, outra privilegia Awwwards asymmetric agressivo). Você vai perceber isso ao ler. Espera-se que você **escolha quais skills usar em cada momento do trabalho**, consulte as que forem relevantes para a tarefa em questão, e ignore as que não servem.

Onde houver conflito entre skills:
1. `DESIGN.md` deste projeto vence sempre
2. `redesign-skill` é primária nas auditorias (pelo contexto ser upgrade)
3. `emil-motion` é autoridade em motion/transições
4. `impeccable` é autoridade na fase final de polish
5. `output-skill` (full-output-enforcement) está sempre ativa — nunca use `// resto similar`, `// TODO`, `/* ... */`, ou qualquer placeholder

Se uma skill contradiz o `DESIGN.md`, o `DESIGN.md` vence. Se duas skills se contradizem, escolha a que se encaixa melhor no momento e documente brevemente no código por quê.

## 3. Ordem de trabalho recomendada

### Fase 0 — Orientação (faça antes de tocar em código)
- Ler os arquivos listados na seção 1
- Rodar uma auditoria mental usando `redesign-skill` — liste os 8–12 problemas mais críticos do design atual
- Apresentar a lista para o operador (mim) e aguardar luz verde antes de começar Fase 1

### Fase 1 — Fundação (CSS system + tokens)
- Reescrever `style.css` com:
  - CSS custom properties para a paleta Observatório
  - Stack tipográfica configurada com @font-face ou @import de Google Fonts adequados
  - Reset moderno (prefira `modern-normalize` ou reset próprio mínimo)
  - Escala de espaçamento consistente (tokens tipo `--space-2xs` até `--space-3xl`)
  - Dark mode não é necessário (o site é dark por natureza)
- Criar um arquivo de teste `_debug.html` com todos os tokens visuais renderizados (paleta, tipografia em todas as escalas, espaçamento) para conferência rápida
- Commit mental: "fundação pronta"

### Fase 2 — Auditoria estrutural e remake seção por seção
Trabalhar na ordem:
1. Hero (headline + proposta central)
2. Seção de dores ("Você já tentou de tudo")
3. Protocolo CQA (o mecanismo + referência CIA)
4. Demo gratuita (4 códigos com áudio + micro-ação)
5. "O que é o CQA na prática" (grade das 4 dimensões)
6. Prova social / contador
7. Oferta (tiers de preço)
8. Garantia
9. FAQ
10. CTA final + footer

Regra para cada seção:
- Leia a seção original
- Identifique o que deve permanecer (copy, funcionalidade de áudio, checkout)
- Projete estrutura HTML nova se necessário (seção pode inclusive virar componente personalizado)
- Implemente CSS seguindo `DESIGN.md`
- Adicione motion da seção (consultar `emil-motion`)
- Teste em 375px, 768px, 1440px
- Passe pro próximo

### Fase 3 — Componentes especiais
Implementar após seções base:
- **Spotlight Cards** nos 4 cards de demo gratuita (inspiração: o componente Spotlight Card que foi discutido na direção criativa, mas adaptado em vanilla JS/CSS — sem React, sem Tailwind). Cada card tem glow sutil em âmbar ao hover, não em cores diferentes por dimensão.
- **Liquid Glass Button** no CTA principal (adaptado em vanilla CSS usando backdrop-filter e camadas sutis). Usar com extrema parcimônia — apenas no CTA primário do hero e no CTA final. Outros CTAs são botões sólidos em âmbar.
- **Grão global**: overlay SVG de noise fixo no body, `pointer-events: none`, opacidade 0.03–0.05.

### Fase 4 — Motion choreography
Consultar `emil-motion` para:
- Entrada staggered de elementos via IntersectionObserver
- Transições de hover em cards e botões
- Easings customizados (nunca `ease-in-out` default)
- Cursor customizado sutil se fizer sentido (opcional)
- Micro-loops nos elementos que pedem vida (pulso leve no status de áudio tocando, shimmer no contador de ativações)

### Fase 5 — Polish final
Aplicar `impeccable` para:
- Espaçamento obsessivo
- Hierarquia tipográfica refinada
- Estados ausentes (focus visível, active, disabled)
- Legibilidade em todos os viewports
- Performance (lazy-load de áudios, preload de fontes, otimização de assets)

## 4. Restrições técnicas do projeto

- **Stack:** HTML + CSS + JS vanilla. Não migrar para React/Vue/Svelte/Tailwind. Pode usar libs JS pequenas pontuais via CDN se justificado (GSAP é aceito se for ganho real em motion).
- **�udios:** os 4 arquivos de áudio da demo estão na pasta `AUDIOS/` do projeto. Não quebrar referências.
- **Códigos de demo:** os textos estão na pasta `CODIGOS/`. Preservar.
- **Imagens:** pasta `IMAGES/`. Animações de linha divisória em `ANIMATIONS/` (MP4 em loop). Se quiser substituir as MP4 por SVG animado ou CSS puro (mais leve e escalável), pode — mas avise antes de fazer.
- **Copy:** preservar integralmente. Microcópia de UI (tipo texto de botões, placeholders) pode ser ajustada.

## 5. Checkpoints onde você DEVE pausar e me perguntar

- Após a auditoria da Fase 0 (lista de problemas críticos)
- Antes de mudar estrutura de alguma seção significativamente (tipo transformar a grade de 4 cards em layout completamente diferente)
- Antes de substituir MP4s de animação
- Antes de adicionar library externa via CDN
- Antes de remover qualquer elemento da copy original
- Se encontrar conflito relevante entre skills e `DESIGN.md` que mereça decisão compartilhada

Tudo que for dentro de cada fase, executa. O que cruzar essas fronteiras, pergunta.

## 6. Princípio operacional central

A régua final é esta: **se a Camila de 42 anos, que já gastou R$800 em cursos de afirmação que não funcionaram, abrir essa página no celular dela, ela tem que sentir nos primeiros 4 segundos que está num lugar diferente de tudo que já viu no nicho.** Não "tech demais, não é pra mim". Não "mais uma enrolação colorida de guru". Algo sério, elegante, respeitoso com o histórico dela.

O avatar é cético por ter sido queimado. O design é a primeira prova de que não é mais uma queimada.

## 7. Liberdade criativa

Dentro das restrições acima, você tem liberdade total. Use sua leitura das skills pra propor coisas que o operador não pensou — componentes, tratamentos tipográficos, soluções de motion, reorganizações de seção. Quanto mais você usar as skills como caixa de ferramentas ao invés de lista de regras, melhor o resultado.

## 8. Começar agora

Sua primeira ação:
1. Ler `DESIGN.md`, `index.html`, `style.css`, `script.js`
2. Listar as skills disponíveis em `~/.claude/skills/` e dar uma olhada em cada uma
3. Rodar a auditoria da Fase 0 e me apresentar os 8–12 problemas mais críticos
4. Aguardar minha resposta antes de tocar em código

## 9. Componentes especiais — arquivo `components.md`

Existe um arquivo `components.md` na raiz do projeto com implementações vanilla (HTML + CSS + JS puro) do **Spotlight Card** e do **Liquid Glass Button**.

- Ler o arquivo antes de implementar qualquer componente especial
- Usar como base e adaptar aos tokens CSS do sistema quando eles existirem (Fase 1)
- Spotlight Card vai nos 4 cards da demo gratuita — só lá
- Liquid Glass Button vai no CTA primário do hero e no CTA final da página — só nesses 2 lugares
- A implementação do `components.md` tem prioridade sobre versões alternativas que possam surgir nas skills

## 10. Estratégia de assets visuais — arquivo `ASSETS-STRATEGY.md`

A pasta `IMAGES/` atual continha 16 arquivos. Onde deletei 13 e deixei apenas 3 (os avatares reais) como candidatos a sobreviver. Todo o resto violava o `DESIGN.md` foi descartado — não referenciar em código novo.

O arquivo `ASSETS-STRATEGY.md` na raiz define:
- Como você decide o que vira CSS/SVG, o que vira imagem gerada, o que vira animação, o que vira nada
- Como implementar placeholders para seções que precisarão de asset gerado externamente
- Como montar o arquivo `ASSETS-NEEDED.md` com Brand Visual DNA + prompts individuais, calibrados para Nano Banana 2 / Nano Banana Pro

Leitura obrigatória antes de começar qualquer seção que potencialmente envolva imagem. A regra de ouro é: *se a seção funciona sem imagem, não ganha imagem*. Vazio intencional é feature do design.

Sobre o mockup do app: a decisão default é **placeholder** na primeira passagem (o app ainda está sendo refeito). Não gerar prompt de mockup ilustrativo sem confirmação explícita do operador.

Quando estiver pronto, começa.