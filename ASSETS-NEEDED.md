# Assets Needed — Instituto CQA

Lista viva de assets visuais que precisam ser gerados externamente (Google Flow / Nano Banana) e substituídos nos placeholders `data-placeholder` da landing.

**Ordem recomendada de geração:** começar pelo Asset 01. Usar o resultado bem-sucedido dele como referência visual nos prompts seguintes (Flow aceita até 14 imagens de referência), pra garantir coerência estética entre todos os assets.

---

## Brand Visual DNA (referência para todos os prompts)

> _Pendente de redação — será escrito em tarefa dedicada antes do primeiro prompt ir pro Flow. Claude Code escreverá o parágrafo de 250–350 palavras a partir do DESIGN.md (paleta Observatório, materialidade, luz, mood, referências mentais, anti-padrões)._

---

## Asset 01 — Vídeo institucional do Hero

**Arquivo final:** `hero-video-institucional.mp4` (primeiro frame + loop curto) + poster `hero-video-poster.jpg`
**Dimensões:** 1920×1080px (poster) · vídeo mesma resolução
**Aspect ratio:** 16:9
**Onde é usado:** Seção Hero, coluna direita (desktop) / abaixo do CTA (mobile). Funciona como peça institucional — primeira imagem em movimento que a Camila vê. Deve ancorar autoridade, não vender.
**Tipo:** Vídeo curto em loop (Veo) OU still institucional se loop não couber em budget de arquivo
**Duração (se animação):** 6–10s, mudo, loop perfeito, <800kb após compressão

**Prompt (para o Flow):**

> ⚠️ Prompt Nano Banana ainda não gerado. Aguarda luz verde do operador antes da redação. Quando for escrever, aplicar regra do ASSETS-STRATEGY.md §3: usar Brand Visual DNA como base, descrever sujeito + ação + composição + luz específica da cena em 60–150 palavras narrativas. Zero tag soup.

**Referência em imagens anteriores:** Primeiro asset do projeto — nenhuma referência ainda. Este resultado vira âncora visual para Assets 02+.

**Notas de integração:**
- Placeholder atual: `div.asset-placeholder.hero__video-placeholder[data-placeholder="hero-video-institucional"]` em `index.html`
- Quando o asset existir, substituir a `<div>` por `<video autoplay loop muted playsinline poster="./IMAGES/hero-video-poster.jpg">` ou `<img>` estático — layout permanece, aspect-ratio 16:9 já preservado via CSS
- Arquivo vai em `IMAGES/` (poster) e `ANIMATIONS/` (vídeo)
- Sem filtro CSS adicional — o tratamento de grão vem do overlay global (`body::after` SVG noise)
