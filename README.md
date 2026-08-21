# Guia das ferramentas de consulta

Um guia sem jargão para quem vai *usar* — não para quem vai programar.

---

## O que é isso, em 30 segundos

O Claude (o assistente de conversa) foi ligado a **quatro consultores
especializados**. Cada um é uma biblioteca fechada: livros e bancos de dados que
já estão no computador, indexados e prontos para busca.

Na prática isso significa que:

- Você **conversa normalmente, em português**. Não precisa digitar comando nenhum.
- O Claude decide sozinho qual consultor usar e vai buscar a resposta lá.
- A resposta vem **com a fonte**: nome do livro e número da página impressa,
  para você poder conferir no livro de verdade.
- Nada disso depende de internet nem manda sua conversa para lugar nenhum. É
  tudo local, no computador.

A diferença entre perguntar com essas ferramentas e perguntar "de cabeça" é a
mesma que existe entre um bibliotecário que vai até a estante buscar o livro e
um amigo que responde de memória. O primeiro erra bem menos — e quando erra,
você consegue conferir.

---

## As quatro ferramentas, resumidas

| Ferramenta | Sobre o quê | Serve para |
|---|---|---|
| `gurps-rules` | RPG **GURPS 4ª edição** | Regras, testes, armas, combate |
| `v5-rules` | RPG **Vampiro: A Máscara 5ª edição** | Regras, clãs, poderes, cenário |
| `df-wiki` | Wiki do jogo **Dwarf Fortress** | Como fazer as coisas no jogo |
| `df-legends` | A **história de um mundo** de Dwarf Fortress | Quem foi quem, guerras, cronologia |

---

## 1. `gurps-rules` — as regras de GURPS

**O que tem dentro:** 25 livros de GURPS 4ª edição, 1.946 páginas impressas.

As linhas cobertas são:

- **Basic Set** — os dois volumes (*Characters* e *Campaigns*)
- **Martial Arts** e seus suplementos
- **Low-Tech** e seus suplementos
- **Thaumatology** e seus suplementos
- **Social Engineering** e seus suplementos

**O que NÃO tem dentro** (importante): *Magic*, *Powers*, *Ultra-Tech*,
*High-Tech*, *Bio-Tech*, *Fantasy*, *Horror*, *Space*, *Traveller* e todas as
outras linhas. Pergunta sobre magia só é respondida pelo capítulo 5 do
*Basic Set: Characters* e pelos livros de *Thaumatology*.

**Perguntas que funcionam bem:**

> Quais são os status de uma espada larga (broadsword)?

> Posso atacar duas vezes no mesmo turno?

> O que acontece quando meu personagem fica atordoado?

> O que tem na página B273?

As três coisas que ele faz de jeito especial:

- **Arma pelo nome** — pedir "os status do estoque" vai direto na tabela, sem
  chance de vir um texto que só *menciona* a arma. Ele mostra todas as edições
  do livro em que aquela arma aparece.
- **Página pelo número** — quando um livro manda "veja p. B273", dá para pedir
  a página inteira. O "B" é do *Basic Set*, que são dois volumes: até a 336 é
  *Characters*, da 337 em diante é *Campaigns*. Ele resolve isso sozinho.
- **Conferir a cobertura** — dá para perguntar "isso está no acervo?" antes de
  aceitar um "não achei".

---

## 2. `v5-rules` — as regras de Vampiro 5ª edição

**O que tem dentro:** 21 livros, mais de 10.000 trechos indexados. Entre eles o
livro básico, *Player's Guide*, *Companion*, *Anarch*, *Camarilla*,
*Chicago by Night* e seus três suplementos, *Cults of the Blood Gods* e os
três dele, *Blood Sigils*, *Gehenna War*, *Blood-Stained Love*,
*The Fall of London*, *In Memoriam*, os dois *Books of Nod* e o
*Storyteller's Toolkit*.

**O que NÃO tem:** *Boston by Night*. Ele foi deixado de fora de propósito — a
extração do texto só recuperava 60% do livro, e meio livro no acervo é pior que
nenhum, porque dá respostas com buracos sem avisar.

**Perguntas que funcionam bem:**

> Quais são as Disciplinas e o Bane do clã Hecata?

> Como eu resisto a um frenesi?

> Dá para fazer alguém esquecer que me viu?

**Dica que faz diferença de verdade aqui:** essa ferramenta é ótima quando você
usa **os termos do jogo** ("Dominate", "Rouse Check", "Hunger", "Blood Potency")
e fraca quando a pergunta é toda em palavras suas. Se souber o nome do
mecanismo, diga o nome. Se não souber, pergunte assim mesmo — mas desconfie
mais da resposta e peça a fonte.

Ele também tem uma consulta direta de **clã pelo nome**, que cobre os 16 clãs
jogáveis (os 7 do livro básico, mais Caitiff e Thin-Blooded, mais os 7 do
*Player's Guide*: Banu Haqim, Hecata, Lasombra, Ministry, Ravnos, Salubri e
Tzimisce).

---

## 3. `df-wiki` — a wiki do Dwarf Fortress

**O que tem dentro:** os artigos da wiki do Dwarf Fortress, o jogo de construir
fortalezas de anões. Dá para buscar por assunto e também ler um artigo inteiro,
do começo ao fim, quando você já sabe o título.

Os artigos vêm separados em seções: `Main` (a versão atual), `DF2012` (a versão
antiga), `Masterwork` (uma modificação do jogo) e `Guides` (tutoriais). Se a
resposta parecer estranha ou desatualizada, vale perguntar de qual seção ela
veio — as versões antigas às vezes descrevem coisas que mudaram.

**Perguntas que funcionam bem:**

> Como funciona uma bomba de magma?

> Para que serve uma screw pump?

> Me lê o artigo inteiro sobre Obsidian farming.

---

## 4. `df-legends` — a história de um mundo

Este é o mais curioso dos quatro. O Dwarf Fortress **gera mundos inteiros** com
séculos de história antes de você começar a jogar: reis, guerras, monstros,
cidades fundadas e destruídas. Essa ferramenta é a história completa de **um**
mundo desses, guardada num banco de dados.

**O que tem lá dentro:** 11.316 personagens históricos, 486 civilizações e
grupos, 295 lugares.

**O que dá para perguntar:**

> Quem é o dragão mais antigo desse mundo?

> Me conta a vida inteira dessa figura, ano por ano.

> Quais guerras essa civilização travou?

> Quem governava esse grupo no ano 150?

> Como essas duas pessoas se relacionam?

Ele responde com fichas organizadas — nascimento, morte (ou "sem morte
registrada", quando a criatura ainda está viva), cargos ocupados, alianças,
linha do tempo — em vez de despejar o arquivo bruto do jogo, que é ilegível.

---

## Como perguntar bem

Poucas regras, mas elas ajudam muito:

**1. Fale normal.** Frase inteira, em português, do jeito que você perguntaria a
uma pessoa. Não existe sintaxe secreta.

**2. Diga o termo técnico se você souber.** "Quanto de dano faz um machado?" é
uma pergunta boa. "Machado, dano de corte, tabela de armas" é uma pergunta
*melhor*, porque é assim que está escrito no livro. Vale para as duas
ferramentas de RPG.

**3. Peça a fonte quando a resposta importar.** "De qual livro e qual página
veio isso?" — e confira no livro físico se for uma regra que vai decidir alguma
coisa na mesa.

**4. Desconfie de uma resposta que veio do livro errado.** Esta é a parte mais
importante do guia inteiro:

> Uma busca **sempre** devolve alguma coisa. Ela devolve o resultado mais
> parecido que encontrar, mesmo quando a resposta certa simplesmente não está
> no acervo.

Ou seja: uma pergunta impossível de responder produz um texto seguro,
bem-escrito e errado. O sinal de alerta é o **nome do livro citado**. Se você
perguntou sobre magia em GURPS e a resposta cita *Martial Arts*, provavelmente
não achou nada e trouxe o vizinho mais próximo. Nesses casos, peça: "confere se
isso está mesmo no acervo".

**5. Números de página são os impressos no livro**, o número que está no rodapé
da página — não a contagem do arquivo PDF, que costuma ser diferente por causa
da capa e do índice.

---

## O que não esperar

- Elas **não jogam por você** e não substituem o mestre da mesa. Elas acham a
  regra; a decisão continua sendo de vocês.
- Elas **não sabem nada fora dos livros listados** acima. Nem sobre outras
  edições, nem sobre outros jogos, nem sobre a sua campanha.
- `df-legends` conhece **um** mundo específico, não todos os mundos possíveis
  do Dwarf Fortress.
- Elas erram. Menos do que uma resposta de memória, mas erram — por isso toda
  resposta vem com a fonte. A fonte existe para ser conferida.

---

## Se alguma coisa parar de funcionar

Não tente consertar. Isso é problema de instalação, não de uso. O sintoma
costuma ser o Claude dizer que não tem acesso à ferramenta, ou simplesmente
responder de cabeça sem citar livro nenhum. É só avisar quem instalou.
