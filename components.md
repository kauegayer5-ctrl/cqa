# Componentes Especiais — Instituto CQA

Implementações vanilla (HTML + CSS + JS puro, zero React/Tailwind) dos dois componentes especiais da landing: **Spotlight Card** e **Liquid Glass Button**. Ambos calibrados para a paleta Observatório e para a atmosfera "instituto de pesquisa", não para estética SaaS genérica.

Use como base. Adapte variáveis (cores, espaçamento, tamanhos) ao sistema de tokens que for estabelecer no `style.css`. Preserve a lógica e os filtros SVG — eles são o coração do efeito.

---

## 1. Spotlight Card

### Onde usar
Exclusivamente nos **4 cards de demo gratuita** (seção "Experimente agora, de graça" — os códigos ativáveis de Prosperidade, Amor, Cura e Clareza). Nenhum outro lugar da landing.

### O que o efeito faz
- Fundo do card com glow radial sutil em âmbar que acompanha a posição do mouse
- Borda do card "se ilumina" sob o cursor, simulando reflexo de luz em vidro frio
- Quando o mouse sai ou o dispositivo é touch, o efeito desliga e o card fica em estado estático elegante
- Em mobile (≤768px): o card vira estático com um glow discreto permanente no centro — sem tracking de mouse

### HTML

```html
<!-- Repete 4 vezes, uma por dimensão. Exemplo de um card. -->
<article class="spotlight-card" data-glow>
  <div class="spotlight-card__inner">
    <header class="spotlight-card__header">
      <span class="spotlight-card__eyebrow">Prosperidade &amp; Dinheiro</span>
      <span class="spotlight-card__freq">396 Hz</span>
    </header>

    <div class="spotlight-card__code">396 · 000 · 528</div>

    <h3 class="spotlight-card__title">Liberação da Raiz</h3>

    <p class="spotlight-card__body">
      Sinto algo pesado saindo pela planta dos pés — como se o chão estivesse
      recebendo o que eu carreguei por tempo demais...
    </p>

    <div class="spotlight-card__micro">
      <span class="spotlight-card__micro-label">Micro-ação</span>
      <p>Descalce os pés. Fique de pé no chão por 90 segundos...</p>
    </div>

    <!-- Player de áudio mantém a implementação atual -->
    <div class="spotlight-card__audio">
      <audio controls preload="none">
        <source src="AUDIOS/prosperidade-001.mp3" type="audio/mpeg">
      </audio>
      <span class="spotlight-card__audio-meta">Demonstração gratuita · 1 ativação disponível</span>
    </div>
  </div>
</article>
```

### CSS

```css
/*
  SPOTLIGHT CARD — base
  As variáveis --glow-x e --glow-y são atualizadas via JS com a posição do mouse.
  O gradient radial segue essas variáveis. Quando o mouse sai, elas ficam em 50%/50%
  e a opacidade do glow vai a zero via --glow-opacity.
*/

.spotlight-card {
  --glow-x: 50%;
  --glow-y: 50%;
  --glow-opacity: 0;
  --glow-color: 184, 130, 60; /* âmbar em RGB para uso em rgba() */
  --card-radius: 20px;
  --border-color: rgba(237, 234, 227, 0.08);
  --border-color-active: rgba(184, 130, 60, 0.35);

  position: relative;
  border-radius: var(--card-radius);
  background: linear-gradient(
    180deg,
    rgba(237, 234, 227, 0.02) 0%,
    rgba(237, 234, 227, 0.04) 100%
  );
  border: 1px solid var(--border-color);
  overflow: hidden;
  transition: border-color 600ms cubic-bezier(0.32, 0.72, 0, 1);
  isolation: isolate; /* garante que pseudo-elementos respeitem z-index local */
}

/*
  Glow radial que segue o mouse. É um pseudo-elemento absoluto com gradient radial
  posicionado pelas variáveis CSS. Opacidade controlada separadamente para fade suave.
*/
.spotlight-card::before {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  background: radial-gradient(
    circle 320px at var(--glow-x) var(--glow-y),
    rgba(var(--glow-color), 0.12),
    rgba(var(--glow-color), 0.04) 30%,
    transparent 60%
  );
  opacity: var(--glow-opacity);
  transition: opacity 500ms cubic-bezier(0.32, 0.72, 0, 1);
  pointer-events: none;
  z-index: 1;
}

/*
  Borda iluminada sob cursor. Técnica: máscara radial no mesmo pseudo-elemento
  revela apenas a borda onde o mouse está. Conforme o glow intensifica, a borda
  acende num ponto localizado, simulando reflexo de luz.
*/
.spotlight-card::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: inherit;
  padding: 1px;
  background: radial-gradient(
    circle 240px at var(--glow-x) var(--glow-y),
    rgba(var(--glow-color), 0.9),
    rgba(var(--glow-color), 0.2) 25%,
    transparent 55%
  );
  opacity: var(--glow-opacity);
  transition: opacity 500ms cubic-bezier(0.32, 0.72, 0, 1);

  /* Mask trick: mostra apenas a "moldura" do pseudo-elemento, cria uma borda gradiente */
  -webkit-mask:
    linear-gradient(#000 0 0) content-box,
    linear-gradient(#000 0 0);
  -webkit-mask-composite: xor;
          mask-composite: exclude;

  pointer-events: none;
  z-index: 2;
}

.spotlight-card[data-glow]:hover {
  --glow-opacity: 1;
  border-color: var(--border-color-active);
}

/* Conteúdo interno sempre acima dos pseudo-elementos */
.spotlight-card__inner {
  position: relative;
  z-index: 3;
  padding: 2rem 1.75rem;
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

/* Tipografia interna — ajustar para tokens globais quando o CSS system existir */
.spotlight-card__eyebrow {
  font-family: "JetBrains Mono", ui-monospace, monospace;
  font-size: 0.75rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: rgba(237, 234, 227, 0.55);
}

.spotlight-card__freq {
  font-family: "JetBrains Mono", ui-monospace, monospace;
  font-size: 0.75rem;
  letter-spacing: 0.05em;
  color: #B8823C;
  text-transform: uppercase;
}

.spotlight-card__header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid rgba(237, 234, 227, 0.06);
}

.spotlight-card__code {
  font-family: "JetBrains Mono", ui-monospace, monospace;
  font-size: 1.5rem;
  letter-spacing: 0.1em;
  color: rgba(237, 234, 227, 0.9);
  margin-top: 0.5rem;
}

.spotlight-card__title {
  font-family: "Instrument Serif", "Fraunces", Georgia, serif;
  font-size: clamp(1.75rem, 2.5vw, 2.25rem);
  font-weight: 400;
  letter-spacing: -0.02em;
  line-height: 1.1;
  color: #EDEAE3;
  margin: 0;
}

.spotlight-card__body {
  font-size: 1rem;
  line-height: 1.6;
  color: rgba(237, 234, 227, 0.75);
  margin: 0;
}

.spotlight-card__micro {
  padding: 1.25rem;
  background: rgba(237, 234, 227, 0.03);
  border-radius: 12px;
  border: 1px solid rgba(237, 234, 227, 0.06);
}

.spotlight-card__micro-label {
  display: block;
  font-family: "JetBrains Mono", ui-monospace, monospace;
  font-size: 0.7rem;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: #B8823C;
  margin-bottom: 0.5rem;
}

.spotlight-card__micro p {
  font-size: 0.9375rem;
  line-height: 1.55;
  color: rgba(237, 234, 227, 0.8);
  margin: 0;
}

.spotlight-card__audio {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

.spotlight-card__audio audio {
  width: 100%;
  height: 40px;
}

.spotlight-card__audio-meta {
  font-family: "JetBrains Mono", ui-monospace, monospace;
  font-size: 0.75rem;
  color: rgba(237, 234, 227, 0.45);
  letter-spacing: 0.03em;
}

/*
  MOBILE (≤768px): desliga o mouse tracking, deixa glow sutil permanente no centro.
  Funciona como sinal visual discreto em touch sem exigir interação.
*/
@media (max-width: 768px) {
  .spotlight-card {
    --glow-x: 50%;
    --glow-y: 40%;
    --glow-opacity: 0.35;
  }

  .spotlight-card[data-glow]:hover {
    --glow-opacity: 0.35; /* igual ao estado base, sem intensificar no touch */
  }

  .spotlight-card__inner {
    padding: 1.5rem 1.25rem;
  }
}

/*
  Respeita prefers-reduced-motion: remove transições, fixa glow em posição central
  sem animação. Acessibilidade e usuários com sensibilidade a movimento.
*/
@media (prefers-reduced-motion: reduce) {
  .spotlight-card,
  .spotlight-card::before,
  .spotlight-card::after {
    transition: none;
  }
}
```

### JavaScript

```javascript
/*
  SPOTLIGHT CARD — mouse tracking
  Atualiza variáveis CSS --glow-x e --glow-y em coordenadas relativas ao card.
  Usa requestAnimationFrame para throttle natural e pointerenter/pointerleave
  para fade in/out via --glow-opacity (controlado no CSS).

  Desativa em dispositivos touch (matchMedia pointer: coarse) para evitar
  comportamento estranho quando um dedo "hover" sem clique.
*/

(function initSpotlightCards() {
  // Detecta dispositivo touch primário. Se coarse, retorna sem bind — CSS já trata.
  const isTouchDevice = window.matchMedia("(pointer: coarse)").matches;
  if (isTouchDevice) return;

  const cards = document.querySelectorAll("[data-glow]");
  if (!cards.length) return;

  cards.forEach((card) => {
    let rafId = null;
    let pendingEvent = null;

    const updateGlow = () => {
      if (!pendingEvent) return;
      const rect = card.getBoundingClientRect();
      const x = ((pendingEvent.clientX - rect.left) / rect.width) * 100;
      const y = ((pendingEvent.clientY - rect.top) / rect.height) * 100;
      card.style.setProperty("--glow-x", `${x}%`);
      card.style.setProperty("--glow-y", `${y}%`);
      rafId = null;
    };

    const handlePointerMove = (e) => {
      pendingEvent = e;
      if (rafId === null) {
        rafId = requestAnimationFrame(updateGlow);
      }
    };

    card.addEventListener("pointermove", handlePointerMove);

    // pointerleave não precisa resetar posição — o fade de opacidade já resolve.
    // Deixar a posição última ativa evita "salto" do glow na próxima entrada.
  });
})();
```

---

## 2. Liquid Glass Button

### Onde usar
**Apenas em 2 lugares:**
1. CTA primário do hero ("Quero Ativar Meus Códigos Agora")
2. CTA final da landing (última seção de fechamento)

Todos os outros CTAs da página são botões sólidos em âmbar, padrão. O liquid glass é ferramenta de abertura e fechamento de arco visual — usar mais dilui.

### O que o efeito faz
- Superfície translúcida com distorção sutil de fundo via filtro SVG (`feTurbulence` + `feDisplacementMap`)
- Borda interna iluminada com shadow inset (simula refração de luz na "quina" do vidro)
- Backdrop-blur para o efeito de "através do vidro"
- Hover: intensifica levemente a distorção e adiciona glow em âmbar
- Active (click): scale 0.98 + shadow interno mais forte (sensação tátil)
- Mobile (≤768px): desativa distorção SVG (cara pra GPU mobile) e vira botão translúcido com backdrop-blur apenas

### HTML

```html
<!-- Botão usado no hero e no CTA final -->
<button type="button" class="liquid-glass-btn" data-glass>
  <span class="liquid-glass-btn__label">Quero Ativar Meus Códigos Agora</span>
  <span class="liquid-glass-btn__arrow" aria-hidden="true">
    <svg width="16" height="16" viewBox="0 0 16 16" fill="none" xmlns="http://www.w3.org/2000/svg">
      <path d="M3 8H13M13 8L9 4M13 8L9 12" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
  </span>
</button>

<!--
  Filtro SVG global — inserir UMA VEZ no final do <body>. O button referencia via CSS filter.
  Baseada em feTurbulence (ruído fractal) + feDisplacementMap (deslocamento por ruído).
  Parâmetros calibrados: distorção CONTIDA (scale 40, não 200 do original),
  ruído mais suave (baseFrequency reduzida), lighting removido (simplifica e evita
  shadows estranhos sobre fundo escuro).
-->
<svg class="liquid-glass-filter" aria-hidden="true">
  <defs>
    <filter
      id="liquid-glass-distortion"
      x="0%"
      y="0%"
      width="100%"
      height="100%"
      filterUnits="objectBoundingBox"
    >
      <feTurbulence
        type="fractalNoise"
        baseFrequency="0.008 0.012"
        numOctaves="2"
        seed="4"
        result="turbulence"
      />
      <feGaussianBlur in="turbulence" stdDeviation="2" result="softNoise" />
      <feDisplacementMap
        in="SourceGraphic"
        in2="softNoise"
        scale="40"
        xChannelSelector="R"
        yChannelSelector="G"
      />
    </filter>
  </defs>
</svg>
```

### CSS

```css
/* Esconde o SVG do filtro (ele só serve como definição, não precisa ser visível) */
.liquid-glass-filter {
  position: absolute;
  width: 0;
  height: 0;
  overflow: hidden;
}

/*
  LIQUID GLASS BUTTON
  Usa backdrop-filter para o blur "através do vidro" + SVG filter via backdrop-filter:url()
  para a distorção (disponível em Chromium, Safari 17+, Firefox com flag).
  Fallback gracioso: se backdrop-filter:url() não suportado, fica só com blur — ainda bonito.
*/

.liquid-glass-btn {
  --amber: #B8823C;
  --parchment: #EDEAE3;

  position: relative;
  display: inline-flex;
  align-items: center;
  gap: 0.875rem;
  padding: 1.125rem 2rem 1.125rem 2.25rem;
  border: none;
  border-radius: 999px;
  cursor: pointer;

  font-family: inherit;
  font-size: 1rem;
  font-weight: 500;
  letter-spacing: -0.01em;
  color: var(--parchment);

  background: linear-gradient(
    180deg,
    rgba(237, 234, 227, 0.08) 0%,
    rgba(237, 234, 227, 0.04) 100%
  );

  /*
    Camada 1: blur do fundo (efeito "através do vidro")
    Camada 2: filtro SVG de distorção (efeito líquido contido)
    Obs: url(#liquid-glass-distortion) funciona em backdrop-filter em navegadores modernos.
    Fallback: o blur sozinho já entrega um liquid-glass crível.
  */
  backdrop-filter: blur(14px) url(#liquid-glass-distortion);
  -webkit-backdrop-filter: blur(14px);

  /*
    Inset shadows simulam refração da luz nas bordas internas do vidro.
    Top-left shadow em pergaminho = highlight. Bottom-right em preto = sombra sutil.
  */
  box-shadow:
    inset 1px 1px 1px rgba(237, 234, 227, 0.25),
    inset -1px -1px 1px rgba(237, 234, 227, 0.08),
    inset 0 0 12px rgba(237, 234, 227, 0.06),
    0 4px 24px rgba(0, 0, 0, 0.4);

  transition:
    transform 400ms cubic-bezier(0.32, 0.72, 0, 1),
    box-shadow 400ms cubic-bezier(0.32, 0.72, 0, 1),
    background 400ms cubic-bezier(0.32, 0.72, 0, 1);

  isolation: isolate;
}

/* Rodela circular interna pra seta do botão — eco da identidade "nested" sem exagero */
.liquid-glass-btn__arrow {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: rgba(184, 130, 60, 0.18);
  color: var(--amber);
  transition: all 400ms cubic-bezier(0.32, 0.72, 0, 1);
}

.liquid-glass-btn__label {
  position: relative;
  z-index: 1;
}

/*
  Hover: intensifica vidro levemente, acende glow âmbar discreto ao redor,
  e a setinha translada pequena diagonal pra dar tensão cinética sutil.
*/
.liquid-glass-btn:hover {
  background: linear-gradient(
    180deg,
    rgba(237, 234, 227, 0.12) 0%,
    rgba(237, 234, 227, 0.06) 100%
  );
  box-shadow:
    inset 1px 1px 1px rgba(237, 234, 227, 0.32),
    inset -1px -1px 1px rgba(237, 234, 227, 0.1),
    inset 0 0 16px rgba(237, 234, 227, 0.08),
    0 8px 32px rgba(0, 0, 0, 0.5),
    0 0 24px rgba(184, 130, 60, 0.2);
}

.liquid-glass-btn:hover .liquid-glass-btn__arrow {
  background: rgba(184, 130, 60, 0.28);
  transform: translate(2px, -1px);
}

/* Active: tactile push */
.liquid-glass-btn:active {
  transform: scale(0.98);
  box-shadow:
    inset 1px 1px 2px rgba(0, 0, 0, 0.2),
    inset -1px -1px 1px rgba(237, 234, 227, 0.1),
    inset 0 0 8px rgba(237, 234, 227, 0.04),
    0 2px 12px rgba(0, 0, 0, 0.4);
}

/* Foco acessível — âmbar, respeita keyboard users */
.liquid-glass-btn:focus-visible {
  outline: 2px solid var(--amber);
  outline-offset: 3px;
}

/*
  MOBILE (≤768px): desativa filtro SVG pra aliviar GPU.
  Mantém backdrop-blur e shadows — ainda é liquid glass crível, só mais leve.
*/
@media (max-width: 768px) {
  .liquid-glass-btn {
    backdrop-filter: blur(10px);
    -webkit-backdrop-filter: blur(10px);
    padding: 1rem 1.5rem 1rem 1.75rem;
    font-size: 0.9375rem;
  }
}

/*
  Fallback para navegadores sem suporte a backdrop-filter:
  vira um botão sólido translúcido, ainda premium.
*/
@supports not (backdrop-filter: blur(10px)) {
  .liquid-glass-btn {
    background: rgba(237, 234, 227, 0.1);
    backdrop-filter: none;
  }
}

/* Respeita prefers-reduced-motion */
@media (prefers-reduced-motion: reduce) {
  .liquid-glass-btn,
  .liquid-glass-btn__arrow {
    transition: none;
  }
  .liquid-glass-btn:hover .liquid-glass-btn__arrow {
    transform: none;
  }
}
```

### JavaScript

Nenhum JavaScript necessário. O efeito é 100% CSS + SVG. Isso é bom — menos JS = melhor performance mobile e zero bug possível.

---

## 3. Notas de integração para o Claude Code

### Sobre os tokens
Os valores hex hardcoded neste arquivo (`#B8823C`, `#EDEAE3`, etc.) devem virar **variáveis CSS** quando o Claude Code refatorar o `style.css` na Fase 1. Algo como:

```css
:root {
  --color-carvao: #0B0B0E;
  --color-pergaminho: #EDEAE3;
  --color-ambar: #B8823C;
  /* ... */
}
```

Depois que as variáveis existirem, substituir os hardcodes nos componentes por `var(--color-*)`. A estrutura de classes (`.spotlight-card`, `.liquid-glass-btn`) permanece.

### Sobre as fontes
Os `font-family` referenciam `"Instrument Serif"`, `"JetBrains Mono"`. Estas precisam ser carregadas via `@import` no `style.css` (Google Fonts tem ambas). Se o Claude Code preferir fontes alternativas da lista do `DESIGN.md` (Fraunces no lugar de Instrument Serif, por exemplo), adapta — as classes dos componentes seguem funcionando.

### Sobre o filtro SVG
O `<svg class="liquid-glass-filter">` precisa existir **uma vez** no DOM (final do `<body>` é o lugar padrão). O mesmo filtro serve para quantos botões existirem na página. Não duplicar.

### Sobre performance
- Spotlight card: JS usa `requestAnimationFrame` pra throttle, então 60fps garantido. Eventos de `pointermove` não são pesados se o card não for enorme (os 4 cards da demo têm tamanho moderado). Seguro.
- Liquid glass: backdrop-filter e SVG filter são pesados em GPU. Por isso o componente roda só em 2 lugares da página. Se o Claude Code decidir adicionar em mais algum lugar, deve pausar e perguntar.

### Sobre o SVG filter em navegadores antigos
`backdrop-filter: url(...)` é suportado em Chromium 105+, Safari 17+. Firefox ainda tem implementação parcial (flag). O bloco `@supports not (backdrop-filter...)` já cuida do fallback. O botão sempre vai funcionar — o efeito é progressivo.

### Prioridade em caso de conflito
Se o Claude Code, ao ler as skills, achar uma implementação alternativa "melhor" destes componentes (tipo uma versão mais agressiva de liquid glass vinda da `high-end-visual-design` skill), a decisão é: **a implementação deste arquivo vence**, porque está calibrada para a paleta Observatório e para o nível de contenção do projeto. Se quiser sugerir variação, pausa e pergunta.