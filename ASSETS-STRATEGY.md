# Assets Strategy — Instituto CQA

Este documento define como assets visuais (imagens estáticas e animações em loop) serão tratados no projeto da landing. Ele é dirigido ao Claude Code — que toma decisões criativas sobre quais assets criar — e ao operador, que gera os arquivos externamente via Google Flow (Nano Banana 2 / Nano Banana Pro).

---

## 1. Filosofia central

Imagens e animações no CQA **não são decoração**. Cada asset existe porque narra algo que tipografia e CSS não conseguem narrar sozinhos. Se uma seção funciona sem imagem, ela não ganha imagem. A régua é: *"esse asset substitui uma palavra que eu não encontrei?"* Se sim, faz. Se não, corta.

O projeto descarta a pasta `IMAGES/` atual quase por completo. Dos 16 arquivos originais, apenas os 3 avatares reais (`avatar-feminino-1.jpg`, `avatar-feminino-2.jpg`, `avatar-masculino.jpg`) sobrevivem. Todo o resto (mockups roxos, ícones místicos, selos dourados de cassino, backgrounds de cosmos neon) são violações do `DESIGN.md` e serão substituídos por uma de três saídas:

1. **CSS/SVG puro** (divisores, selos tipográficos, marcadores de dimensão, grão, gradientes sutis)
2. **Imagens novas geradas via Nano Banana** (somente onde narrativamente necessário)
3. **Eliminação total** (se a seção funciona melhor sem)

Claude Code decide qual saída se aplica a cada seção durante o trabalho. Este documento dá as regras.

---

## 2. Ferramenta de geração — Google Flow (Nano Banana 2 / Pro)

O operador tem acesso ilimitado ao Google Flow com Nano Banana 2 e Nano Banana Pro. Custo zero por imagem. Também pode gerar animações curtas a partir de imagens via Veo no mesmo Flow.

**Particularidades do modelo** que Claude Code deve respeitar ao escrever prompts:

- Nano Banana é **reasoning-based**. Responde muito melhor a **briefs narrativos em linguagem natural** do que a "tag soups" (ex: "dark, amber, moody, serious, editorial" — isso é o que NÃO fazer). Escreve como quem está contratando um fotógrafo e descrevendo uma cena, com contexto, intenção, luz, material, mood.
- Suporta **até 14 imagens de referência** por geração. Depois que a primeira imagem boa do projeto existir, ela pode ser usada como referência em todas as seguintes pra manter coerência visual — e o operador deve fazer isso.
- **Edição conversacional** é superior à regeneração. Se uma imagem saiu 80% certa, o operador deve pedir ajuste específico ("mantenha tudo igual, troque o objeto central por X"), não gerar do zero.
- Aspect ratios suportados: 1:1, 3:2, 2:3, 3:4, 4:3, 4:5, 5:4, 9:16, 16:9, 21:9. Claude Code deve declarar o aspect ratio correto no prompt.

---

## 3. Estrutura dos prompts a serem entregues — Filosofia "Brand Visual DNA"

Quando Claude Code identificar que uma seção precisa de imagem, ele **não** implementa a imagem na hora. Ele:

1. Implementa a seção com **placeholder visual óbvio** (bloco em carvão com borda fina em pergaminho, dimensões corretas, texto em mono âmbar dentro tipo `[PLACEHOLDER · mockup-app-hero · 3:4 · 1200×1600]`)
2. Adiciona uma entrada ao arquivo `ASSETS-NEEDED.md` na raiz do projeto
3. Continua trabalhando nas outras seções

O `ASSETS-NEEDED.md` terá estrutura fixa em duas partes:

### Parte 1 — Brand Visual DNA (único, no topo do arquivo)

Um parágrafo-mãe de 250-350 palavras que descreve a identidade visual completa do Instituto CQA. Esse bloco é **reutilizado em todos os prompts**. Ele responde:

- Paleta (Observatório — carvão, pergaminho, âmbar)
- Textura e materialidade (grão fotográfico sutil, papel envelhecido, superfícies foscas, sem brilho plástico)
- Qualidade de luz (lateral baixa, chiaroscuro contido, warm tungsten em vez de daylight frio)
- Mood (quieto, autoritativo, pesquisa séria, não espiritualidade pop)
- Referências mentais (documento desclassificado, diagrama de manuscrito de arquivo, fotografia editorial tipo The Atavist, Aperture magazine, interior de biblioteca universitária antiga)
- Anti-padrões visuais (zero roxo neon, zero gradient cosmos, zero símbolo místico figurativo, zero stock spiritual, zero mulher meditando em pôr-do-sol, zero mãos recebendo luz do alto)

Claude Code é **quem escreve** esse DNA a partir do `DESIGN.md` e entrega pronto no arquivo.

### Parte 2 — Prompts individuais (um por asset)

Cada entrada tem este formato exato:

```markdown
## Asset {número} — {nome descritivo curto}

**Arquivo final:** `nome-de-arquivo.png`
**Dimensões:** `1200×1600px`
**Aspect ratio:** `3:4`
**Onde é usado:** {seção da landing, posição, função narrativa}
**Tipo:** Imagem estática | Animação em loop (Veo)
**Duração (se animação):** 3-6s, mudo, loop perfeito, <500kb após compressão

**Prompt (cola no Flow junto com o Brand Visual DNA):**

> Using the Brand Visual DNA defined above, generate: {descrição narrativa específica de 60-150 palavras da cena/composição desta imagem específica. Sem repetir paleta ou mood — isso já está no DNA. Foco em: sujeito, ação, composição, ângulo, materiais visíveis, iluminação específica da cena}

**Referência em imagens anteriores:** {se aplicável — "use Asset 01 como referência de paleta e grão" ou "primeiro asset, nenhuma referência ainda"}

**Notas de integração:** {onde o arquivo será colocado na pasta IMAGES/, nome de classe CSS que espera este asset, qualquer ajuste de tratamento via CSS filter}
```

### Por que esse formato

Nano Banana é reasoning-based — responde melhor a brief coeso do que a prompt-frankenstein. Separar DNA de prompt específico:

- Evita repetição massiva do mesmo parágrafo em cada entrada
- Garante coerência visual zero-effort entre assets
- Deixa os prompts individuais curtos e focados no que é realmente diferente
- Aproveita o suporte a 14 imagens de referência do modelo — operador gera Asset 01, usa ela como ref visual nos próximos

---

## 4. Protocolo de placeholder (o que Claude Code coloca enquanto imagens não existem)

Cada placeholder no HTML deve:

1. **Ter as dimensões corretas** do asset final (padding/aspect-ratio no CSS já preparados pra ele)
2. **Ter identificador visível** em mono âmbar pequeno no centro: `[PLACEHOLDER · {nome-sugerido} · {aspect-ratio} · {dimensões}]`
3. **Ter borda fina em pergaminho a 15% opacidade** com cantos levemente arredondados (4px)
4. **Ter fundo carvão +1** (`#14141A`) pra se destacar do fundo normal sem berrar
5. **Ter `data-placeholder="nome-sugerido"`** como atributo pra busca/substituição rápida depois

Classe CSS sugerida: `.asset-placeholder`. Exemplo de implementação:

```html
<div class="asset-placeholder" data-placeholder="mockup-app-hero" style="aspect-ratio: 3/4;">
  <span class="asset-placeholder__label">PLACEHOLDER · mockup-app-hero · 3:4 · 1200×1600</span>
</div>
```

Quando o operador entregar a imagem real, é substituir o `<div>` por `<img>` com as mesmas dimensões — layout permanece idêntico.

---

## 5. Diretrizes para Claude Code decidir o que vira imagem

### Candidatos fortes a virar imagem
- **Mockup do app** (se for mostrar — ver seção 7 abaixo sobre incerteza do app)
- **Still da VSL** (quando a VSL existir)
- **OG cover** (compartilhamento em redes sociais)
- **Imagem de hero** SE Claude Code avaliar que reforça narrativa (opcional — hero pode ser 100% tipografia)
- **Qualquer seção onde a copy faz referência a algo visual específico** (ex: documento desclassificado — poderia ter uma imagem real-ish de papel antigo com carimbo, se fizer sentido)

### Fortes candidatos a virar CSS/SVG puro (preferência)
- Divisores entre seções (linha fina SVG animada, não MP4)
- Selo de garantia (carimbo tipográfico em mono com borda âmbar)
- Marcadores das 4 dimensões (SVG mínimo em âmbar — traço, ponto, linha, nada figurativo)
- Backgrounds de seção (radial gradient sutil + noise overlay, não imagem)
- Elementos decorativos (zero)
- Ondas/visualizações de áudio (CSS puro animado ou `<canvas>` se justificar)

### Candidatos a animação em loop (Veo)
Só considerar se:
1. A seção narra movimento intrínseco (ex: ativação de frequência)
2. Animação CSS/SVG não alcança a qualidade necessária
3. O arquivo final cabe em <500kb

Se essas 3 condições não se cumprirem, fica em estático.

### Critério final de decisão
Antes de adicionar asset à lista, Claude Code se pergunta:

> *"Se eu removesse esse asset e deixasse só tipografia + espaço, a seção perderia informação narrativa ou só ficaria visualmente vazia?"*

Se a resposta é "perderia informação", mantém. Se é "só ficaria visualmente vazia", corta — vazio intencional é feature do design, não bug.

---

## 6. Tratamento dos 3 avatares reais existentes

Os arquivos `avatar-feminino-1.jpg`, `avatar-feminino-2.jpg`, `avatar-masculino.jpg` são as únicas imagens atuais que sobrevivem. Uso autorizado:

- **Não** na seção de prova social principal (essa seção será implementada com os prints reais de DM do Instagram que o operador tem salvos, a serem integrados em fase posterior — por enquanto, placeholders)
- **Podem** ser usados como elementos secundários no footer ou em seção "Comunidade CQA" se Claude Code julgar relevante
- **Devem** passar por tratamento CSS: desaturar levemente (`filter: saturate(0.85) contrast(1.05)`), aplicar grão sutil via overlay, talvez converter a border-radius pra squircle (não círculo) pra sair do óbvio

Se Claude Code julgar que nenhuma dessas aplicações enriquece o projeto, pode descartar também. Não são obrigatórios.

---

## 7. Decisão sobre mockup do app (importante)

**Estado atual:** O app está sendo refeito do zero em Antigravity + Claude Code. Os mockups atuais (`app-mockup-*.png`) mostram uma interface roxa neon que **não representa mais o produto**.

**Opções:**

A) **Implementar a landing sem mockup de app visível.** Descrever o produto via tipografia, seções explicativas e ícones/marcadores discretos. Vender o método, não a UI.

B) **Gerar um mockup ilustrativo novo via Nano Banana**, em estética Observatório, mostrando uma interface hipotética do app (tela do celular dentro de um frame com estética de documento, tipografia serif + mono, paleta carvão/pergaminho/âmbar). Fica claro que é mockup ilustrativo, não screenshot real.

C) **Deixar placeholder** e substituir por screenshot real quando o app novo existir.

**Recomendação default:** opção C (placeholder) na primeira passagem. Se o app ficar pronto antes do lançamento, substitui por screenshot real. Se não ficar, na semana seguinte ao lançamento Claude Code entrega prompt pra gerar mockup ilustrativo via Nano Banana (opção B).

Claude Code **não deve** implementar opção B na primeira passagem sem confirmação explícita do operador.

---

## 8. Formato do arquivo `ASSETS-NEEDED.md`

Template que Claude Code deve usar ao criar o arquivo:

```markdown
# Assets Needed — Instituto CQA

Este arquivo lista os assets visuais que precisam ser gerados externamente (via Google Flow / Nano Banana) e substituídos nos placeholders da landing.

**Ordem recomendada de geração:** começar pelo Asset 01. Usar o resultado bem-sucedido dele como **referência visual** nos prompts seguintes (Flow permite até 14 imagens de referência), pra garantir coerência estética.

---

## Brand Visual DNA (referência para todos os prompts)

> [parágrafo de 250-350 palavras escrito pelo Claude Code aqui]

---

## Asset 01 — {nome descritivo}

[estrutura completa definida na Seção 3 deste documento]

## Asset 02 — {nome descritivo}

...
```

---

## 9. Workflow operacional completo

**Durante o trabalho de design (Claude Code):**
1. Implementa seção
2. Decide se seção precisa de asset
3. Se precisa: implementa placeholder + adiciona entrada em `ASSETS-NEEDED.md`
4. Se não: implementa em CSS/SVG e segue
5. Passa pra próxima seção

**Ao final do trabalho de design (ou quando quiser rodar batch):**
6. Claude Code notifica operador: "`ASSETS-NEEDED.md` atualizado com X assets. Pronto para geração externa."

**Geração externa (operador):**
7. Abre Google Flow
8. Cola Brand Visual DNA como prompt-base
9. Para Asset 01, cola o prompt específico
10. Gera, avalia. Se 80% bom, usa edição conversacional pra refinar. Se <50% bom, ajusta prompt e regenera.
11. Baixa. Move pra `IMAGES/`
12. **Para Asset 02 em diante:** usa Asset 01 como imagem de referência no Flow pra manter coerência
13. Repete

**Integração na landing (Claude Code ou operador manualmente):**
14. Operador avisa Claude Code quais assets foram gerados
15. Claude Code substitui placeholders por `<img>` tags correspondentes
16. Testa layout em 375px, 768px, 1440px

---

## 10. Regras invioláveis

- Nenhum asset usa paleta fora de Observatório (carvão + pergaminho + âmbar, com warm grays permitidos)
- Nenhum asset tem roxo, violeta, magenta, lavanda, neon, cosmos, partículas flutuando, mulher meditando, mãos recebendo luz divina, chakras coloridos, flor da vida, estrela de davi, olho de hórus, mandala, qualquer símbolo místico figurativo
- Nenhum asset é fotorrealista "tech commercial" (estilo Apple keynote) — o tom é editorial/científico, não showroom
- Todo asset tem grão fotográfico sutil — pode ser aplicado via prompt (Nano Banana renderiza grão bem) ou via CSS filter depois
- Animações em loop são raras. Quando existem, são imperceptíveis à primeira vista — a pessoa percebe no segundo olhar
- Se Claude Code tiver dúvida se um asset se encaixa no espírito Observatório, pausa e pergunta ao operador antes de adicionar à lista

---

## 11. Resumo operacional

| Decisão | Responsável |
|---|---|
| Quais seções precisam de asset | Claude Code |
| Que tipo de asset (imagem/animação/CSS/SVG) | Claude Code |
| Escrever o Brand Visual DNA | Claude Code |
| Escrever prompts específicos | Claude Code |
| Gerar os assets no Flow | Operador |
| Substituir placeholders por assets reais | Claude Code (quando operador avisar) |

Tudo que está fora dessa tabela requer aprovação explícita no chat.