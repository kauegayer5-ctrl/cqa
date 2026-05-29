# Decisões de Design — Instituto CQA

Este documento lista as decisões já tomadas junto ao operador na fase de direção criativa. Claude Code tem liberdade total em tudo que NÃO está listado aqui. Nos pontos listados, a decisão é final e não deve ser reaberta sem pergunta explícita.

---

## Decisões de copy / produto (invioláveis)

1. **Nome**: "Instituto CQA — Códigos Quânticos de Ativação". Não "Escola CQA", não "Método CQA".
2. **Quantidade de códigos**: 635 (ímpar, quebrado, crível). Substituir toda ocorrência de "700" por "635" no site. Nas 4 dimensões: Prosperidade 150, Amor 180, Cura 163, Clareza 142.
3. **Mecanismo proprietário**: "Protocolo CQA". Fórmula central: frequência + áudio + micro-ação → ativação do córtex pré-frontal → estado emocional antes da crença.
4. **Hook central intocável**: "Afirmação pede que você acredite primeiro. Código ativa antes de você acreditar."
5. **Ancoragem científica**: Processo Gateway da CIA (1983), documento desclassificado em 2003, ID CIA-RDP96-00788R001700210016-5. Essa referência é elemento de autoridade central e deve estar em destaque na seção do Protocolo.
6. **Preços**: R$19,90 (Essencial) e R$49,90 (Completo). O Essencial é o CTA primário da página. O Completo é apresentado como upgrade, não como "escolha entre dois".
7. **Garantia**: 7 dias incondicional.

---

## Decisões de identidade (invioláveis)

8. **Paleta**: Observatório (Carvão #0B0B0E + Pergaminho #EDEAE3 + Âmbar #B8823C). Detalhada no `DESIGN.md`.
9. **Tipografia**: Serif editorial (headlines) + Mono técnica (números) + Sans neo-grotesque (corpo). Fontes específicas listadas no `DESIGN.md`.
10. **Sem rosto humano de pessoa individual**. O Instituto é a entidade. Não existe "criador fundador com foto e bio". Se for preciso dar peso humano, usa seção institucional ("O Instituto", "Nossa pesquisa") sem personificação.
11. **Zero símbolos místicos genéricos** como decoração (flor da vida, chakras, olho de hórus, mandalas). Detalhado no `DESIGN.md`.
12. **Zero stock photo de espiritualidade** (mulher meditando, mãos em oração, ondas energéticas). Qualquer imagem usada precisa parecer específica ao projeto, não intercambiável com qualquer outra oferta do nicho.

---

## Decisões estruturais da landing (configuráveis, mas com direção)

### Seção 1 — Hero
- Mantém a proposta central "Você não falhou na manifestação. Você estava usando a ferramenta errada."
- Mantém o subcopy sobre os 635 códigos (corrigir de 700)
- Mantém CTA primário ("Quero Ativar Meus Códigos Agora") e subtexto técnico (acesso imediato + garantia + preço)
- **Liberdade**: tratamento visual, layout (pode ser asymmetric, split, centered — operador prefere asymmetric mas aberto a sugestão), tipografia experimental inline se fizer sentido, motion de entrada
- **Proibição**: estrela/badge flutuante sobre o headline, pill-tag tipo "★ +2.400 ativações" em cima do hero (esse elemento vai pra uma seção dedicada de contagem social depois)

### Seção 2 — Dores ("Você já tentou de tudo")
- Mantém as 5 dores listadas
- Mantém o pivot final ("O problema nunca foi sua fé...")
- **Liberdade**: tratamento visual completo. Operador gostaria de ver algo que NÃO é o típico "checkmark list com X vermelho"
- **Proibição**: ícone de X vermelho, card padrão com fundo cinza

### Seção 3 — Protocolo CQA (o mecanismo)
- Mantém os 3 passos (Frequência → Ativação → Codificação)
- Mantém a referência desclassificada da CIA com ID documental como elemento de autoridade forte
- **Liberdade total** em como visualizar os 3 passos. Diagrama acadêmico? Tipografia massiva? Quebra em 3 blocos? Scroll-driven reveal? Decisão livre.
- **Sugestão do operador**: o ID do documento CIA merece tratamento destacado, tipo "fonte citável" — talvez em mono com borda fina em âmbar.

### Seção 4 — Demo gratuita (4 códigos ativáveis)
- Mantém os 4 códigos atuais com áudios funcionando (Prosperidade 396Hz, Amor 639Hz, Cura 396Hz, Clareza 741Hz)
- Mantém micro-ação física de cada um
- Mantém player de áudio (1 ativação grátis por código)
- Mantém o parágrafo de transição acima ("Durante ou após a ativação, algumas pessoas relatam...")
- **Liberdade**: layout dos 4 cards (atualmente em grid, pode virar outra coisa), tratamento visual dos cards
- **Sugestão do operador**: implementar o padrão "spotlight card" com glow sutil em âmbar ao hover. Essa é a seção emocional mais forte da landing — onde a pessoa ativa um código antes de comprar. Merece ser o ponto visual alto da página.
- **Proibição**: NÃO colocar cores diferentes por dimensão (um card roxo, um rosa, etc). Todos na paleta Observatório. Variação entre dimensões se dá por tipografia e pelo número/frequência exibidos, não por cor de card.

### Seção 5 — "O que é o CQA na prática" (grade das 4 dimensões)
- Mantém as 4 dimensões apresentadas
- Mantém 1 código exemplar mostrado
- **Liberdade total** em estrutura visual

### Seção 6 — Prova social
- Operador tem **8+ depoimentos reais em prints de DM do Instagram** + alguns vídeos
- Atualmente a seção tem depoimentos em texto com "Camila R.", "Márcia T." etc. — esses são ILUSTRATIVOS, serão substituídos por prints reais em fase posterior
- Por enquanto: deixar a estrutura preparada pra receber prints de WhatsApp/DM como imagem (aspect-ratio de screenshot mobile), com grid ou masonry. Placeholder visual pode ser usado.
- Contador "+2.400 ativações realizadas em 18 países": manter. Tratamento em mono, possivelmente animado (counter de 0 até o número ao entrar no viewport).

### Seção 7 — Oferta (tiers)
- Manter os dois tiers (Essencial R$19,90 e Completo R$49,90)
- **O Essencial é o CTA primário. O Completo é apresentado como upgrade visual secundário.**
- Adicionar **stack de valor ancorado** no Completo: "App 635 códigos — R$297 • Assistente IA — R$197 • Ritual 7 Dias — R$97 • Planner — R$47 • Comunidade — R$97 • Total R$735 → Hoje R$49,90". Valores exatos podem ser ajustados, mas a lógica de âncora precisa existir.
- Tag de "preço de lançamento" permitida mas sem drama ("⚡ pode aumentar a qualquer momento" é genérico demais — reformular pra algo mais calmo tipo "preço de lançamento — reajustado em breve")

### Seção 8 — Garantia
- Manter texto "se em 7 dias você não sentir nenhuma diferença..."
- **Liberdade** em selo visual (atualmente tem um selo padrão — pode virar algo mais sóbrio, tipo um carimbo de documento, tipografia mono com bordas)
- **Proibição**: selo redondo brilhante azul/verde tipo "100% garantido"

### Seção 9 — FAQ
- Manter as 8 perguntas atuais
- **Liberdade total** em implementação. Accordion tradicional é aceitável mas entediante. Uma abordagem editorial tipo Q&A de revista pode ser melhor.
- **Proibição**: accordion com ícone + e - genérico. Se for acordeão, trata o toggle em mono, minúsculo, em âmbar.

### Seção 10 — CTA final + Footer
- Mantém o bloco de fechamento ("Você já sabe que algo precisa mudar...")
- Mantém links legais (Política, Termos, Suporte)
- **Liberdade** em tratamento
- **Sugestão**: CTA final merece tratamento premium — talvez o único liquid-glass button da página (além do hero), pra fechar o arco visual

---

## Componentes especiais autorizados

### Spotlight Card (nos 4 códigos de demo)
- Implementação em vanilla CSS + JS (sem React, sem Tailwind)
- Glow rastreia mouse, cor âmbar, intensidade sutil
- Borda que ilumina sob o cursor
- Background color do card: pergaminho a 3% de opacidade sobre carvão
- Border: 1px pergaminho a 10%

### Liquid Glass Button (no CTA primário do hero e CTA final apenas)
- Implementação em vanilla CSS (backdrop-filter + camadas)
- Efeito sutil, não exagerado
- Texto em pergaminho forte, background levemente translúcido sobre fundo carvão

### Grão global
- SVG noise overlay, position fixed, pointer-events none
- Opacidade 0.03–0.05
- Cobre viewport inteiro

### Divisores entre seções
- Substituir MP4s atuais por SVG animado ou CSS puro (mais leve, escalável)
- Direção: linha fina (1px) em pergaminho a 15%, possivelmente com animação sutil de "traço sendo desenhado" ao entrar no viewport
- Alternativa: não ter divisor nenhum, deixar o espaço vertical generoso fazer o trabalho

---

## Elementos que NÃO devem ser inventados

Se uma skill sugerir adicionar algo que não está previsto aqui nem na copy atual, pausa e pergunta. Exemplos de coisas que NÃO devem ser adicionadas sem aprovação:

- Seção "Sobre o fundador"
- Chat/widget flutuante tipo "fale conosco"
- Pop-up de saída
- Timer de contagem regressiva
- Certificados fake ("certificado de conclusão")
- Ícones de bandeiras dos 18 países
- Seção de parcerias / "como visto em"
- Newsletter signup isolado
- Blog / últimos artigos
- Redes sociais embutidas (ex: feed do Instagram)

---

## Resumo operacional

Liberdade total em: **como implementar**
Liberdade limitada em: **o que existe na página**
Zero liberdade em: **paleta, tipografia principal, copy central, preços, ausência de rosto humano, anti-padrões listados**

Boa obra.