# Buffer Overflow Clássico — relato de aprendizado sem spoilers

Registro de estudo do desafio **Buffer Over Flow Clássico**, da Fase 3 — Tech Challenge do **Pós Tech Cyber Range | 12CRTT, FIAP**.

O laboratório foi concluído pelo autor em ambiente autorizado. Esta publicação reúne o contexto, os conceitos estudados e as lições aprendidas, preservando a experiência de quem ainda vai resolver o desafio.

## Escopo desta publicação

Este material apresenta um relato técnico e um utilitário de consulta ao banner POP3. O código disponibilizado realiza uma conexão e lê a saudação inicial do servidor.

A flag, seu conteúdo, sua codificação, sua localização e o caminho de resolução foram omitidos. Também foram omitidos os parâmetros operacionais de exploração, os payloads e os comandos de obtenção de sessão.

## Contexto do laboratório

| Item | Descrição |
| --- | --- |
| Programa | Pós Tech Cyber Range — FIAP |
| Turma / identificação informada | 12CRTT |
| Etapa | Fase 3 — Tech Challenge |
| Desafio | Buffer Over Flow Clássico |
| Serviço estudado | TABS MailCarrier 2.51 |
| Protocolo | POP3, TCP/110 |
| Processo e serviço informados | `pop3.exe` / `tabsmc20` |
| Sistema de teste | Windows 7 em máquina virtual |
| Resultado relatado | Desafio concluído; evidências de solução mantidas fora da publicação |

Os detalhes do ambiente e os resultados do laboratório vêm das anotações do autor. As referências públicas abaixo contextualizam a vulnerabilidade; não validam, por si só, uma instalação específica.

## Resumo técnico

Um buffer overflow ocorre quando uma operação ultrapassa os limites da memória destinada a armazenar dados. Dependendo do programa e das proteções presentes, isso pode causar encerramento inesperado, corrupção de estado ou comprometimento do fluxo de execução.

Há dois registros públicos relevantes ao produto estudado:

- [CVE-2019-11395 — registro reproduzido pelo CIRCL](https://cve.circl.lu/vuln/CVE-2019-11395): descreve buffer overflow no MailCarrier 2.51 envolvendo diferentes comandos de correio. Referência correspondente na [NVD](https://nvd.nist.gov/vuln/detail/CVE-2019-11395).
- [CVE-2019-25364 — registro reproduzido pelo CIRCL](https://cvepremium.circl.lu/vuln/cve-2019-25364): descreve buffer overflow no processamento de um comando POP3 do MailCarrier 2.51. Referência correspondente na [NVD](https://nvd.nist.gov/vuln/detail/CVE-2019-25364).

Os registros têm escopos relacionados. Esta documentação não afirma que sejam identificadores equivalentes ou que o banner seja suficiente para confirmar qualquer um deles.

## Ambiente de estudo

| Componente | Função no laboratório |
| --- | --- |
| VirtualBox | Execução das máquinas virtuais usadas no desafio |
| Windows 7 | Ambiente de teste informado pelo autor |
| VM fornecida pela plataforma | Ambiente do desafio, com identificação omitida |
| Immunity Debugger | Observação do processo e estudo do comportamento em memória |
| mona.py | Apoio à análise no depurador |
| Python 3 | Execução do diagnóstico de banner disponibilizado aqui |

O autor relata que utilizou VirtualBox e encontrou incompatibilidade com VMware no cenário do desafio. Isso descreve a experiência com essas imagens; não estabelece uma limitação universal do produto.

Para organizar um ambiente semelhante de estudo:

1. Use somente as imagens obtidas pelo canal autorizado da plataforma.
2. Mantenha as VMs em uma rede de laboratório isolada, sem exposição pública do serviço legado.
3. Registre a configuração da VM e crie um snapshot antes das atividades.
4. Separe anotações privadas de evidências destinadas à publicação.
5. Ao terminar, encerre os serviços de laboratório e restaure o estado de referência quando necessário.

## Percurso de aprendizado

### Identificação do serviço

O primeiro aprendizado foi confirmar o produto efetivamente presente. Serviços que utilizam o mesmo protocolo podem pertencer a implementações diferentes; reconhecer apenas a porta não resolve essa identificação.

O banner é uma evidência inicial. A confirmação de versão deve considerar também o inventário e os arquivos da instalação autorizada.

### Observação em ambiente controlado

O depurador ajudou a relacionar o comportamento do processo ao seu estado em memória. O foco foi compreender a diferença entre uma falha observada, sua causa e as condições particulares do ambiente.

Um encerramento de conexão, isoladamente, não comprova corrupção de memória. Essa conclusão depende de evidências adicionais do processo e do sistema.

### Conceitos estudados

| Conceito | Aprendizado |
| --- | --- |
| Offset | Posição relativa de um dado; resultados de outro ambiente não devem ser assumidos como universais |
| EIP e ESP | Papéis do ponteiro de instruções e do ponteiro de pilha na arquitetura x86 |
| JMP ESP | Relação conceitual entre fluxo de execução e pilha em exemplos clássicos de segurança de memória |
| Badchars | Transformações ou restrições de bytes podem alterar a entrada entre sua origem e seu processamento |
| Encoder | Uma representação transformada depende de compatibilidade com o contexto de execução |
| ASLR e DEP | Proteções que afetam o comportamento e as condições de exploração de falhas de memória |
| Reprodutibilidade | Sistema, bibliotecas e configuração fazem parte da evidência técnica |

### Organização das evidências

As anotações devem distinguir hipótese, observação e conclusão. Para uma publicação sem spoilers, é possível registrar o objetivo de cada análise, a ferramenta utilizada e a lição aprendida sem expor a sequência que resolve o desafio.

Não foram incluídas capturas de tela nesta versão. Antes de acrescentá-las, revise títulos de janela, histórico do terminal, caminhos, endereços e qualquer evidência da solução.

## Parâmetros preservados

| Informação | Tratamento nesta edição |
| --- | --- |
| Offset numérico | Omitido |
| Endereços e sequência de redirecionamento | Omitidos |
| Quantidade de preenchimento e layout do payload | Omitidos |
| Lista específica de badchars | Omitida |
| Configuração de encoder | Omitida |
| Shellcode, listener e parâmetros de conexão reversa | Omitidos |
| Flag, localização e método de recuperação | Omitidos |

## Diagnóstico POP3 incluído

Arquivo: [`diagnostico_pop3.py`](./diagnostico_pop3.py).

Requisitos: Python 3 e acesso de rede ao servidor autorizado. O utilitário usa apenas a biblioteca padrão.

```console
python diagnostico_pop3.py --help
python diagnostico_pop3.py --host SERVIDOR_DO_LAB --port 110 --timeout 5
```

Substitua `SERVIDOR_DO_LAB` pelo endereço da sua VM autorizada. O programa abre uma conexão TCP, lê até a primeira quebra de linha ou até o limite de 1.024 bytes e fecha a conexão. Não envia comandos POP3, credenciais ou dados de teste.

O banner é exibido com caracteres de controle escapados. A saída indica também se a linha começa com `+OK`, sem concluir que o produto ou a versão estejam confirmados.

| Código de saída | Significado |
| --- | --- |
| `0` | Algum dado foi recebido; não representa validação de vulnerabilidade |
| `1` | Erro de conexão/leitura, timeout ou encerramento sem dados |
| `2` | Argumentos inválidos |

Para um erro de conexão, confira o endereço informado, a conectividade entre as VMs e se o serviço está ativo. Um timeout não deve ser interpretado automaticamente como crash.

## Erros e lições aprendidas

| Situação | Lição |
| --- | --- |
| Confusão inicial entre produtos de correio | Confirmar o serviço por evidências antes de escolher referências |
| Referência produzida em outra versão de Windows | Documentar diferenças de ambiente e evitar assumir resultados idênticos |
| Comportamento diferente entre bibliotecas carregadas | Registrar versões e proteções dos módulos durante a análise |
| Entrada recebida de forma diferente da esperada | Investigar transformações de dados antes de atribuir a causa |
| Ferramenta que falha em uma configuração | Registrar a mensagem e as condições do erro, evitando tratar uma tentativa como regra geral |
| Conflitos entre ferramentas locais | Manter o ambiente organizado e verificar processos e recursos em uso |
| Evidências com informações da solução | Revisar o material antes de publicar |

## Aplicações defensivas

- Validar o comprimento de entradas antes de copiá-las para buffers de tamanho fixo.
- Usar operações com limites explícitos e revisar o tratamento de dados recebidos pela rede.
- Priorizar implementações e componentes mantidos, com proteções de compilação e execução adequadas.
- Restringir o acesso a serviços legados e acompanhar falhas inesperadas dos processos.
- Planejar a substituição de componentes vulneráveis; isolamento reduz exposição, mas não corrige o código.

## Uso educacional

Atividade realizada em ambiente autorizado de ensino. Utilize o diagnóstico somente em sistemas próprios ou com autorização explícita. O conteúdo registra aprendizados do autor e não representa uma publicação oficial ou um endosso da FIAP.
