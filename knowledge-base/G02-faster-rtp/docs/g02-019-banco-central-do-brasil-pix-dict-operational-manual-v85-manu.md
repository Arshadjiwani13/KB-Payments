---
document_id: g02-019
title: Banco Central do Brasil — Pix DICT Operational Manual v8.5 (Manual Operacional do DICT)
group: G02
group_title: Faster & Real-Time Payments
also_in:
- G10
source: Banco Central do Brasil
regulator: BCB
jurisdiction: BR
doc_type: specification
tier: 1B
status: in-force
effective_date: '2026'
licence: public
source_url: https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/X_ManualOperacionaldoDICT.pdf
format: pdf
page_count: 146
retrieved: '2026-12-10'
retrieval_status: OK
sha256: b97a2ae8ec2086ccf74c6b23d7caac84c46913c3e153df2509629955983eb713
converter: pymupdf4llm/2.0
tags:
- bcb
- br
- fraud
- g02
- pix
- specification
---

# Banco Central do Brasil — Pix DICT Operational Manual v8.5 (Manual Operacional do DICT)

> **Publisher:** Banco Central do Brasil · **Jurisdiction:** BR · **Type:** specification · **Tier:** 1B · **Status:** in-force · **Date:** 2026  
> **Source:** <https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/X_ManualOperacionaldoDICT.pdf>  
> **Retrieved:** 2026-12-10 · **Pages:** 146 · **Original:** [g02-019-banco-central-do-brasil-pix-dict-operational-manual-v85-manu.pdf](../originals/g02-019-banco-central-do-brasil-pix-dict-operational-manual-v85-manu.pdf)  
> Pix proxy/alias directory (keys: CPF/CNPJ, phone, email, EVP) — registration, portability, anti-fraud marking and lookup rate limits (Portuguese)

---

<!-- page 1 -->

# **Manual Operacional do Diretório de Identificadores de Contas Transacionais (DICT)**

Versão 8.5

<!-- page 2 -->

## **Sumário**

|**1**<br>**CHA**|**VES PIX  … 5**|
|---|---|
|1.1|CHAVES BLOQUEADAS POR ORDEM JUDICIAL … 5|
|**2**<br>**VAL**|**IDAÇÃO DAS CHAVES PIX  … 5**|
|2.1|VALIDAÇÃO DA POSSE DA CHAVE … 5|
|2.2|VALIDAÇÃO DA SITUAÇÃO CADASTRAL DO USUÁRIO NARECEITAFEDERAL … 6|
|2.3|VALIDAÇÃO DOS NOMES VINCULADOS ÀS CHAVESPIX … 6|
|**3**<br>**FLU**|**XO DE REGISTRO DE CHAVE  … 8**|
|3.1|FLUXO DE REGISTRO DE CHAVE POR SOLICITAÇÃO DO USUÁRIO FINAL(PARTICIPANTES DOPIX COM ACESSO DIRETO AODICT)|
|3.2|8<br>FLUXO DE REGISTRO DE CHAVE POR SOLICITAÇÃO DO USUÁRIO FINAL(PARTICIPANTES DOPIX COM ACESSO INDIRETO AO|
|DICT)|11|
|3.3|FLUXO DE REGISTRO DE CHAVE INICIADO PELO PARTICIPANTE(PARTICIPANTES DOPIX COM ACESSO DIRETO AODICT) ..... 14|
|3.4|FLUXO DE REGISTRO DE CHAVE INICIADO PELO PARTICIPANTE(PARTICIPANTES DOPIX COM ACESSO INDIRETO AODICT) .. 15|
|**4**<br>**FLU**|**XO DE EXCLUSÃO DE CHAVE  … 17**|
|4.1|EXCLUSÃO DE CHAVE POR INCOMPATIBILIDADE DE DADOS COM ARECEITAFEDERAL … 17|
|4.2|FLUXO DE EXCLUSÃO DE CHAVE POR SOLICITAÇÃO DO USUÁRIO FINAL(PARTICIPANTES DOPIX COM ACESSO DIRETO AO|
|DICT)|17|
|4.3|FLUXO DE EXCLUSÃO DE CHAVE POR SOLICITAÇÃO DO USUÁRIO FINAL(PARTICIPANTES DOPIX COM ACESSO INDIRETO AO|
|DICT)|18|
|4.4|FLUXO DE EXCLUSÃO DE CHAVE INICIADO PELO PARTICIPANTE(PARTICIPANTES DOPIX COM ACESSO DIRETO AODICT) .... 20|
|4.5|FLUXO DE EXCLUSÃO DE CHAVE INICIADO PELO PARTICIPANTE(PARTICIPANTES DOPIX COM ACESSO INDIRETO AODICT).. 22|
|**5**<br>**FLU**|**XO DE PORTABILIDADE DE CHAVE  … 23**|
|5.1|FLUXO DE PORTABILIDADE PARA OPSPREIVINDICADOR COM ACESSO DIRETO AODICT  … 24|
|5.2|FLUXO DE PORTABILIDADE PARA OPSPREIVINDICADOR COM ACESSO INDIRETO AODICT  … 26|
|5.3|FLUXO DE PORTABILIDADE PARA OPSPDOADOR COM ACESSO DIRETO AODICT  … 28|
|5.4|FLUXO DE PORTABILIDADE PARA OPSPDOADOR COM ACESSO INDIRETO AODICT  … 30|
|**6**<br>**FLU**|**XO DE REIVINDICAÇÃO DE POSSE DE CHAVE  … 33**|
|6.1|FLUXO DE REIVINDICAÇÃO DE POSSE PARA OPSPREIVINDICADOR COM ACESSO DIRETO AODICT  … 33|
|6.2|FLUXO DE REIVINDICAÇÃO DE POSSE PARA OPSPREIVINDICADOR COM ACESSO INDIRETO AODICT  … 36|
|6.3|FLUXO DE REIVINDICAÇÃO DE POSSE PARA OPSPDOADOR COM ACESSO DIRETO AODICT  … 40|
|6.4|FLUXO DE REIVINDICAÇÃO DE POSSE PARA OPSPDOADOR COM ACESSO INDIRETO AODICT  … 43|
|**7**<br>**FLU**|**XO DE ALTERAÇÃO DOS DADOS VINCULADOS À CHAVE  … 46**|
|7.1|FLUXO DE ALTERAÇÃO DOS DADOS VINCULADOS À CHAVE(PARTICIPANTES DOPIX COM ACESSO DIRETO AODICT)  … 46|
|7.2|FLUXO DE ALTERAÇÃO DOS DADOS VINCULADOS À CHAVE(PARTICIPANTES DOPIX COM ACESSO INDIRETO AODICT)  … 48|
|7.3|ALTERAÇÃO DOS DADOS VINCULADOS À CHAVE PARA CORREÇÃO DE INCONSISTÊNCIAS … 51|
|**8**<br>**FLU**|**XO DE CONSULTA DE CHAVE  … 51**|
|8.1|DADOS DE CHAVE PERMITIDOS NA EXIBIÇÃO AO USUÁRIO … 52|
|8.2|FLUXO DE CONSULTA PARA O PARTICIPANTE DOPIX COM ACESSO DIRETO AODICT … 52|
|8.3|FLUXO DE CONSULTA PARA O PARTICIPANTE DOPIX COM ACESSO INDIRETO AODICT  … 54|
|8.4|FLUXO DE CONSULTA PARA O PARTICIPANTE DOPIX QUE ATUA COMO PRESTADOR DE SERVIÇO DE INICIAÇÃO DE TRANSAÇÃO|
|DE PAG|AMENTO,COM ACESSO DIRETO AODICT  … 57|

<!-- page 3 -->

|8.5<br>FLUXO DE CONSULTA PARA O PARTICIPANTE DOPIX QUE ATUA COMO PRESTADOR DE SERVIÇO DE INICIAÇÃO DE TRANSAÇÃO<br>|
|---|
|DE PAGAMENTO,COM ACESSO INDIRETO AODICT  … 58|
|**9**<br>**FLUXO DE VERIFICAÇÃO DE SINCRONISMO  … 61**|
|9.1<br>VERIFICAÇÃO DE_VSYNC_ (PARTICIPANTE DOPIX COM ACESSO DIRETO AODICT)  … 62|
|9.2<br>VERIFICAÇÃO DE_VSYNC_ (PARTICIPANTE DOPIX COM ACESSO INDIRETO AODICT)  … 63|
|9.3<br>LISTA DECIDS … 65<br>|
|_9.3.1_<br>_Participante do Pix com acesso direto  … 65_|
|<br>_9.3.2_<br>_Participante do Pix com acesso indireto  … 66_|
|**10**<br>**FLUXO DE NOTIFICAÇÃO DE INFRAÇÃO  … 68**|
|10.1<br>NOTIFICAÇÃO DE INFRAÇÃO PARA SOLICITAÇÃO DE DEVOLUÇÃO … 68|
|_10.1.1_<br>_Fluxo de notificação de infração para abertura de solicitação de devolução … 72_|
|10.2<br>NOTIFICAÇÃO DE INFRAÇÃO PARA MARCAÇÃO DE FRAUDE TRANSACIONAL … 72|
|_10.2.1_<br>_Fluxo de notificação de infração para marcação de fraude transacional entre participantes do Pix_|
|_com acesso direto ao DICT  … 73_|
|_10.2.2_<br>_Fluxo de notificação de infração para marcação de fraude transacional entre participantes do Pix_|
|_com acesso indireto ao DICT  … 74_|
|**11**<br>**INTERFACE DE COMUNICAÇÃO  … 75**|
|**12**<br>**_CACHE_ DE CHAVES CONSULTADAS  … 76**|
|**13**<br>**MECANISMOS DE PREVENÇÃO A ATAQUES DE LEITURA  … 76**|
|13.1<br>MECANISMOS ADOTADOS PELODICT  … 76|
|13.2<br>MECANISMOS QUE DEVEM SER ADOTADOS PELOS PARTICIPANTES DOPIX … 78|
|_13.2.1_<br>_Verificação de autenticidade do usuário solicitante da consulta  … 78_|
|_13.2.2_<br>_Estabelecimento de política interna de limitação de consultas  … 78_|
|<br>_13.2.3_<br>_Monitoramento qualitativo e permanente das consultas  … 79_|
|_13.2.4_<br>_Plano de ação para tratamento de casos suspeitos  … 80_|
|_13.2.5_<br>_Restrição dos dados da chave exibidos ao usuário que faz a consulta  … 80_|
|**14**<br>**LIMITAÇÃO DE REQUISIÇÕES À API DO DICT  … 81**|
|**15**<br>**FLUXO DE VERIFICAÇÃO DE CHAVES PIX REGISTRADAS  … 82**|
|15.1<br>FLUXO DE VERIFICAÇÃO DE CHAVESPIX REGISTRADAS PARA O PARTICIPANTE DOPIX COM ACESSO DIRETO AODICT  … 82|
|15.2<br>FLUXO DE VERIFICAÇÃO DE CHAVESPIX REGISTRADAS PARA O PARTICIPANTE DOPIX COM ACESSO INDIRETO AODICT ..... 83|
|**16**<br>**_CACHE_ DE EXISTÊNCIA DE CHAVE PIX  … 85**|
|**17**<br>**FLUXO DE SOLICITAÇÃO DE DEVOLUÇÃO  … 85**|
|17.1<br>SOLICITAÇÃO DE DEVOLUÇÃO POR FALHA OPERACIONAL … 88|
|_17.1.1_<br>_Fluxo de solicitação de devolução por “falha operacional do PSP do pagador” (participantes do_|
|<br>_Pix com acesso direto ao DICT)  … 89_|
|_17.1.2_<br>_Fluxo de solicitação de devolução por “falha operacional do PSP do pagador” (participantes do_|
|_Pix com acesso indireto ao DICT) … 91_|
|172<br>FLUXO DE SOLICITAÇÃO DE DEVOLUÇÃO POR“FUNDADA SUSPEITA DE FRAUDE”  95|
|.<br>   … <br>17.3<br>FLUXO DE SOLICITAÇÃO DE DEVOLUÇÃO POR ERRO DOPSPDO PAGADOR NO ENVIO DE ORDEM DE PAGAMENTO REFERENTE|
|<br>AOPIXAUTOMÁTICO … 95|
|_17.3.1_<br>_Fluxo de solicitação de devolução por erro do PSP do pagador no envio de ordem de pagamento_|
|_referente ao Pix Automático (participantes do Pix com acesso direto ao DICT)  … 95_|
|_1732_<br>_Fl d liitã d dlã   d PSP d d  i d d d t_|
|_.._<br>_uxo e socaço e evouço por erro o  o pagaor no envo e orem e pagameno_|
|_referente ao Pix Automático (participantes do Pix com acesso indireto ao DICT)  … 98_|
|**18**<br>**FLUXO DE CONSULTA A INFORMAÇÕES DE SEGURANÇA  … 102**|
|18.1<br>FLUXO DE CONSULTA A INFORMAÇÕES DE SEGURANÇA PARA O PARTICIPANTE DOPIX COM ACESSO DIRETO AODICT ..... 103|

<!-- page 4 -->

|1|8.2<br>FLUX|O DE CONSULTA A INFORMAÇÕES DE SEGURANÇA PARA O PARTICIPANTE DOPIX COM ACESSO INDIRETO AODICT .. 104|
|---|---|---|
|**19**|**CONSULT**|**A DE BALDES  … 106**|
|**20**|**FLUXO D**|**E RECUPERAÇÃO DE VALORES  … 107**|
|2|0.1<br>REG|RAS GERAIS … 108|
||_20.1.1_|_Instauração  … 109_|
||_20.1.2_|_Rastreamento  … 109_|
||_20.1.3_|_Priorização  … 110_|
||_20.1.4_|_Solicitação de bloqueio  … 110_|
||_20.1.5_|_Análise  … 110_|
||_20.1.6_|_Devolução  … 111_|
||_20.1.7_|_Desbloqueio dos recursos  … 113_|
||_20.1.8_|_Recuperação de valores para transações liquidadas nos sistemas dos participantes  … 113_|
||_20.1.9_|_Contestação de transação de devolução por fraude  … 113_|
||_20.1.10_|_Cancelamento da Recuperação de Valores  … 114_|
||_20.1.11_|_Alteração da Recuperação de Valores  … 114_|
|2|0.2<br>FLUX|O DE INSTAURAÇÃO E SOLICITAÇÃO DE BLOQUEIO … 115|
|2|0.3<br>FLUX|O DE ANÁLISE … 118|
|2|0.4<br>FLUX|O DE DEVOLUÇÃO … 120|
|**21**|**NOTIFICA**|**ÇÕES DE EVENTOS  … 127**|
|2|1.1<br>EVE|NTOS EXISTENTES … 128|
||_21.1.1_|_Relacionados a Recuperação de Valores  … 128_|
|**22**|**HISTÓRIC**|**O DE REVISÃO  … 129**|

<!-- page 5 -->

## **1 Chaves Pix**

As chaves Pix serão armazenadas no DICT no formato indicado no quadro abaixo:

|**Tipo **|**Formato**|**Descrição**|
|---|---|---|
|Número de telefone<br>celular|+XXXXXXXXXXXXX|O telefone celular usará o padrão E.164<sup>1</sup>.|
|Endereço de e-mail|xxxxxxxx@xxxxxxx.xxx(.xx)|O e-mail terá tamanho máximo de 77<br>caracteres e será validado de acordo com<br>expressão regular definida na especificação da<br>API do DICT.|
|CPF|XXXXXXXXXXX|O CPF será utilizado com 11 números,<br>incluindo os dígitos verificadores. Deverá ser<br>informado sempontos ou traços.|
|CNPJ|XXXXXXXXXXXXXX|O CNPJ será utilizado em formato<br>alfanumérico, com 14 caracteres, incluindo os<br>dígitos verificadores. Deverá ser informado<br>sempontos ou traços.|
|Chave aleatória<sup>2</sup>|XXXXXXXX-XXXX-XXXX-<br>XXXX-XXXXXXXXXXXX|UUID gerado pelo DICT, conforme formato<br>especificado na RFC4122<sup>3</sup>.|

O usuário final com número de inscrição no CPF pode vincular até cinco chaves Pix para cada conta transacional da qual for titular. O usuário final com número de inscrição no CNPJ pode vincular até vinte chaves Pix para cada conta transacional da qual for titular. O limite de chaves é aplicado para cada conta transacional, independentemente da quantidade de titulares da conta.

### **1.1 Chaves bloqueadas por ordem judicial**

Quando há um pedido de bloqueio para uma chave, por ordem judicial, o DICT retorna a mensagem de erro de chave bloqueada ( _EntryBlocked_ ), com o código HTTP 400, nas operações de consulta, alteração de dados, exclusão, portabilidade e reivindicação de posse. Como parte do processo, o participante do Pix, ao receber o pedido via ofício do Banco Central, deve realizar o mesmo bloqueio em suas bases internas, para que as consultas a essa chave, em uma transação interna, retornem a informação de bloqueio, sem a exibição das informações permitidas da chave.

## **2 Validação das chaves Pix**

### **2.1 Validação da posse da chave**

> 1 https://www.itu.int/rec/T-REC-E.164-201011-I/en.

> 2 A chave aleatória é uma sequência alfanumérica que não possui qualquer significado, a não ser o de servir como uma chave Pix. A chave aleatória não é uma chave de determinação livre. Trata-se de uma chave constituída por uma sequência de _bits_ gerados aleatoriamente pelo DICT.

> 3 https://tools.ietf.org/html/rfc4122#section-3.

<!-- page 6 -->

Para validar o número no CPF ou no CNPJ, o participante do Pix deve, pelo menos, verificar se o número informado corresponde ao número utilizado para a abertura da conta.

Para validar o número de telefone celular ou o endereço de e-mail, o participante do Pix deve, pelo menos, enviar um código para o número de telefone celular ou para o endereço de e-mail informado e solicitar a inclusão desse código em algum canal de atendimento disponibilizado por ele, o qual deve ser confirmado por meio de algum mecanismo de autenticação digital, de livre escolha do participante do Pix.

### **2.2 Validação da situação cadastral do usuário na Receita Federal**

O participante do Pix deve observar as situações cadastrais de seus usuários finais que constam do Cadastro de Pessoas Físicas, CPF, e do Cadastro Nacional da Pessoa Jurídica, CNPJ, conforme o caso, para atendimento dos critérios de registro, alteração, portabilidade, reivindicação de posse e exclusão de chaves, conforme disposto no Regulamento do Pix.

No caso de pessoas naturais, são consideradas **irregulares** no DICT as situações cadastrais:

- suspensa;

- cancelada;

- titular falecido;

- nula.

No caso de pessoas jurídicas, são consideradas **irregulares** as situações:

- suspensa;

- inapta, exceto na hipótese prevista no inciso I do art. 38 da Instrução Normativa RFB nº 2.119, de 6 de dezembro de 2022;

- baixada;

- nula.

Nos casos de CNPJ atribuído a Microempreendedor Individual (MEI), a situação “suspensa” não configurará irregularidade quando for decorrente da inobservância do disposto no art. 1º da Resolução nº 36, de 2 de maio de 2016, do Comitê para Gestão da Rede Nacional para Simplificação do Registro e da Legalização de Empresas e Negócios - CGSIM.

### **2.3 Validação dos nomes vinculados às chaves Pix**

As informações vinculadas às chaves Pix armazenadas no DICT devem estar conforme o Cadastro de Pessoas Físicas (CPF) ou o Cadastro Nacional de Pessoas Jurídicas (CNPJ) da Receita Federal, dependendo do tipo de pessoa proprietária da chave. Para essa conformidade, devem ser observadas as regras dessa seção.

Para pessoas físicas, deverá ser usado o nome civil no campo _Name_ , podendo o nome social ser utilizado somente se registrado no CPF. Para pessoa jurídica, deverá ser usada a razão social no campo _Name_ , e o nome fantasia poderá ser preenchido no campo _TradeName,_ mas somente quando este constar na inscrição da empresa no CNPJ. No caso de Microempreendedores Individuais, MEI, não é permitido o preenchimento do campo _TradeName_ , que deve ficar vazio.

<!-- page 7 -->

Tanto para pessoas físicas quanto jurídicas, todas as palavras que compõem o nome do usuário no CPF, ou no CNPJ, devem ser escritas no campo adequado da chave. Além disso, os nomes vinculados à chave não podem conter palavras que não existam no nome original. Cada palavra deve ser grafada de forma <u>idêntica à constante no registro da Receita Federal, ressalvadas as seguintes diferenças:</u>

- Permite-se o uso de diacríticos nas palavras dos nomes vinculados à chave Pix, ainda que as bases da Receita Federal não os utilizem, porém, restritos à lista: Ã, Õ, Á, É, Í, Ó, Ú, À, È, Ì, Ò, Ù, Â, Ê, Î, Ô, Û, Ä, Ë, Ï, Ö, Ü, Ç, Ñ, Å;

- A troca dos seguintes caracteres por espaço, ou vice-versa: ponto (.), vírgula (,), hífen (-), apóstrofo (');

- A troca do símbolo &, “e comercial” ou ampersand, pela letra E, ou vice-versa;

- Caso haja caracteres no registro da Receita Federal que não sejam aceitos pela API do DICT, estes devem ser substituídos por espaço simples (U+0020). Caso essa transformação leve a ficarem dois ou mais espaços consecutivos no nome, a sequência deve ser substituída por um único espaço simples.

- Não é necessário diferenciar as letras maiúsculas das minúsculas.

No caso de pessoas físicas, é permitido abreviar palavras do nome, seja nome civil ou nome social, desde que seguidas as regras abaixo:

- Uma abreviação é a troca de uma palavra por sua primeira letra. Não é permitido trocar uma palavra por duas ou mais letras, como ocorreria em FCO para FRANCISCO, ou JR para JUNIOR;

- O primeiro nome, tomado como a primeira palavra do nome registrado no CPF, deve aparecer por extenso, ainda que seja parte de um nome composto e que os outros nomes permaneçam por extenso;

- O último sobrenome, tomado como a última palavra do nome registrado no CPF, deve aparecer por extenso, ainda que seja um agnome como “Filho”, “Junior”, “Sobrinho”, “Primeiro”, “Segundo” etc.;

- Ao abreviar o nome do usuário, não é permitida a omissão de nenhuma palavra, nem mesmo preposições como “da”, “de”, ou “do”, por exemplo.

No caso de pessoas jurídicas, a razão social deve ser escrita por extenso, assim como o nome fantasia, quando este constar da inscrição no CNPJ. Isso inclui os termos indicativos de sua natureza jurídica, como LTDA, S/A, ME, EIRELI, etc. Todas as palavras devem ser grafadas por extenso, sem nenhuma abreviação, e exatamente como constam no CNPJ, ressalvadas as diferenças admitidas já listadas e a troca da barra (/) por espaço, ou vice-versa.

Tanto para pessoas físicas quanto jurídicas, as palavras, abreviadas ou não, devem ser separadas por um único espaço, mesmo nas situações em que tenham sido usadas as regras sobre troca de caracteres por espaço desta seção. Por exemplo, ao se omitir um ponto que é seguido de espaço, não é necessário escrever dois espaços. Para uma empresa hipotética com razão social “M. Almeida Reparos M. E.”, ela poderia ser escrita como “M Almeida Reparos M E”, com apenas um espaço entre cada palavra. Também não é necessário escrever espaços após o final da última palavra.

#### **<u>Exemplos para auxílio na interpretação das regras:</u>**

Diferenças permitidas de grafia:

- Maria, MARIA, maria

<!-- page 8 -->

- João, Joao

- Conceição, CONCEICAO

- D’Alembert, D Alembert

- Sant’Anna, Sant Anna

- Ben-Hur, Ben Hur

- LAVA-RÁPIDO, LAVA RAPIDO

- Comes & Bebes, Comes e Bebes

- Empresa ABCD S/A, Empresa ABCD S A, Empresa ABCD S.A.

Os pares abaixo são considerados diferentes, ou não conformes, segundo as regras dessa seção:

- Sousa, Souza

- Luis, Luiz

- Sant’Anna, Santanna

- Empresa S/A, Empresa SA

- Empresa S.A., Empresa as

Seguem alguns exemplos de abreviação de nomes de pessoa física. Partindo do nome Fulano Beltrano Sicrano de Tal, são aceitáveis Fulano B. S. d. Tal, Fulano Beltrano S. de Tal, Fulano B. Sicrano de Tal, e <u>não são aceitáveis F. Beltrano S. de Tal, Fulano Beltrano de Tal, Fulano Beltrano Sicrano Tal. Para nomes</u> compostos, caso a pessoa se chame, por exemplo, Maria Cecília, o nome “Maria” não poderá ser abreviado, ainda que se pretenda escrever “M. Cecília”. O uso de ponto (.) para denotar as abreviações é facultativo, pela forma como são tratados.

## **3 Fluxo de registro de chave**

- **3.1 Fluxo de registro de chave por solicitação do usuário final (participantes do Pix com acesso direto ao DICT)**

<!-- page 9 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuário final|Ação|Usuário final acessa seu canal de atendimento.|
|2|Usuário final|Ação|Usuário final informa qual chave deseja cadastrar entre os<br>cinco tipos possíveis: CPF, CNPJ, e-mail, número de<br>telefone celular e chave aleatória. Usuário final solicita<br>registro da chave.|
|3|Usuário final|Comunicação|Usuário final encaminha sua solicitação e os dados<br>necessários a seu prestador de serviços de pagamento<br>(PSP).|
|4|<sup>PSP do usuário</sup><br>final|Comunicação|<sup>PSP do usuário final recebe a solicitação de registro de</sup><br>chave no DICT.|
|5|<sup>PSP do usuário</sup><br>final|Ação|PSP faz a validação da posse da chave pelo usuário final e<br>confirma seus dados e situação cadastral na Receita<br>Federal Antes de encaminhar a solicitação de registro ao<br>DICT, o PSP deve verificar se a chave já está registrada em<br>sua base interna. Caso esteja, não é necessário o envio de<br>solicitação ao DICT. PSP segue diretamentepara a etapa 15.|
|6|<sup>PSP do usuário</sup><br>final|Mensagem|Solicitação de registro de chave é encaminhada ao DICT<br>através da mensagem “Diretório/Criar Vínculo”.|
|7|DICT|Mensagem|DICT recebe mensagem com a solicitação de registro de<br>chave.|

<!-- page 10 -->

||||DICT<br>realiza<br>verificações<br>de<br>conformidade:|
|---|---|---|---|
|8|DICT|Ação|i) instituição que solicitou o registro, ou seja, o PSP com<br>acesso direto, deve possuir autorização para realizar o<br>registro de chaves Pix; e<br>ii) PSP vinculado à chave deve ser o mesmo PSP do usuário<br>final que solicitou o registro da chave.|
|9|DICT|Ação|DICT verifica se a chave Pix solicitada já está registrada.<br>No caso da chave aleatória, DICT gera o número<br>hexadecimalque servirá como endereço.|
|10|DICT|Ação|Caso a chave solicitada não esteja registrada no DICT,<br>efetua-se seu cadastro, vinculando a chave aos dados da<br>conta transacional.|
|11|DICT|Ação|Caso a chave solicitada já esteja registrada no DICT, é criada<br>mensagem indicando a existência de registro para aquela<br>chave,com os dados da chave existente.|
|12|DICT|Mensagem|DICT envia mensagem de resposta ao PSP do usuário final,<br>informando o sucesso do registro ou a existência de chave<br>já registrada.|
|13|<sup>PSP do usuário</sup><br>final|Mensagem|PSP do usuário final recebe mensagem de resposta do DICT.|
|14|<sup>PSP do usuário</sup><br>final|Ação|No caso de sucesso no registro, o PSP do usuário final<br>atualiza sua base de dados interna com a chave e os dados<br>da conta vinculados a ela.|
|15|<sup>PSP do usuário</sup><br>final|Comunicação|PSP do usuário final pode encaminhar três comunicações<br>para o usuário final:<br>i)<br>caso a chave tenha sido registrada com sucesso, é<br>enviada comunicação confirmando o registro da<br>chave;<br>ii) caso a chave não tenha sido registrada e a chave<br>esteja de posse do mesmo CPF/CNPJ que solicitou<br>seu registro, é enviada comunicação indicando o<br>PSP da chave já registrada e perguntando se o<br>usuário deseja efetuar portabilidade da chave; ou<br>iii) caso a chave não tenha sido registrada e a chave<br>esteja de posse de CPF/CNPJ diferente daquele que<br>solicitou seu registro, é enviada comunicação<br>indicando o PSP da chave já registrada e<br>perguntando<br>se<br>o<br>usuário<br>deseja<br>efetuar<br>reivindicação deposse da chave.|
|16|Usuário final|Comunicação|<sup>Usuário final recebe comunicação do seu PSP. Caso a chave</sup><br>tenha sido registrada com sucesso,o fluxo é encerrado.|
|17|Usuário final|Comunicação|<sup>Usuário final envia comunicação ao seu PSP, caso o usuário</sup><br>decida solicitarportabilidade ou reivindicação deposse.|
|18|<sup>PSP do usuário</sup><br>final|Comunicação|PSP do usuário final recebe comunicação do usuário.<br>Caso o usuário escolha solicitar a portabilidade da chave, o<br>fluxo deportabilidade é iniciado.|

<!-- page 11 -->

Caso o usuário escolha solicitar a reivindicação da chave, o fluxo de reivindicação de posse é iniciado.

- **3.2 Fluxo de registro de chave por solicitação do usuário final (participantes do Pix com acesso indireto ao DICT)**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuário final|Ação|Usuário final acessa seu canal de atendimento.|
|2|Usuário final|Ação|Usuário final informa qual chave deseja cadastrar entre os<br>cinco tipos possíveis: CPF, CNPJ, e-mail, número de<br>telefone celular e chave aleatória. Usuário final solicita<br>registro da chave.|
|3|Usuário final|Comunicação|Usuário final encaminha sua solicitação e os dados<br>necessários a seu prestador de serviços de pagamento<br>(PSP).|
|4|PSP do usuário<br>final|Comunicação|<sup>PSP do usuário final recebe a solicitação de registro de</sup><br>chave no DICT.|

<!-- page 12 -->

|5|PSP do usuário<br>final|Ação|PSP faz a validação da posse da chave pelo usuário final e<br>confirma seus dados e situação cadastral na Receita<br>Federal. Antes de encaminhar a solicitação de registro ao<br>DICT, o PSP deve verificar se a chave já está registrada em<br>sua base interna. Caso esteja, não é necessário o envio de<br>solicitação ao DICT. PSP segue diretamentepara a etapa 19.|
|---|---|---|---|
|6|PSP do usuário<br>final|Comunicação|<sup>Solicitação de registro de chave é encaminhada a PSP com</sup><br>acesso direto ao DICT.|
|7|PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe comunicação com a</sup><br>solicitação de registro de chave.|
|8|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto encaminha a solicitação de registro<br>de chave ao DICT através da mensagem “Diretório / Criar<br>Vínculo”.|
|9|DICT|Mensagem|DICT recebe mensagem com a solicitação de registro de<br>chave.|
|10|DICT|Ação|DICT<br>realiza<br>verificações<br>de<br>conformidade:<br>i) instituição que solicitou o registro, ou seja, o PSP com<br>acesso direto, deve possuir autorização para realizar o<br>registro de chaves Pix. O DICT deve, inclusive, verificar se o<br>PSP com acesso direto ao DICT tem autorização para<br>registrar chaves para o PSP sem acesso direto;<br>ii) PSP vinculado à chave deve ser o mesmo PSP do usuário<br>final que solicitou o registro da chave; e<br>iii) PSP com acesso direto ao DICT tem permissão para<br>efetuar registros em nome do PSP do usuário.|
|11|DICT|Ação|DICT verifica se a chave Pix solicitada já está registrada.<br>No caso da chave aleatória, DICT gera o número<br>hexadecimalque servirá como endereço.|
|12|DICT|Ação|Caso a chave solicitada já esteja registrada no DICT, é criada<br>mensagem indicando a existência de registro para aquela<br>chave,com os dados da chave existente.|
|13|DICT|Ação|Caso a chave solicitada já esteja registrada no DICT, é criada<br>mensagem indicando registro para aquela chave, com os<br>dados da chave existente.|
|14|DICT|Mensagem|DICT envia mensagem de resposta ao PSP com acesso<br>direto, informando o sucesso do registro ou a existência de<br>chavejá registrada.|
|15|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT recebe mensagem de<br>resposta.|
|16|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|PSP com acesso direto ao DICT envia comunicação ao PSP<br>do usuário final, informando o registro ou a existência de<br>chavejá registrada.|
|17|<sup>PSP do usuário</sup><br>final|Comunicação|PSP do usuário final recebe comunicação.|
|18|<sup>PSP do usuário</sup><br>final|Ação|No caso de sucesso no registro, o PSP do usuário final<br>atualiza sua base de dados interna com a chave e os dados<br>da conta vinculados a ela.|

<!-- page 13 -->

|19|<sup>PSP do usuário</sup><br>final|Comunicação|PSP do usuário final pode encaminhar três comunicações<br>para o usuário final:<br>i)<br>caso a chave tenha sido registrada com sucesso, é<br>enviada comunicação confirmando o registro da<br>chave;<br>ii) caso a chave não tenha sido registrada e a chave<br>esteja de posse do mesmo CPF/CNPJ que solicitou<br>seu registro, é enviada comunicação indicando o<br>PSP da chave já registrada e perguntando se o<br>usuário deseja efetuar portabilidade da chave; ou<br>iii) caso a chave não tenha sido registrada e a chave<br>esteja de posse de CPF/CNPJ diferente daquele que<br>solicitou seu registro, é enviada comunicação<br>indicando o PSP da chave já registrada e<br>perguntando<br>se<br>o<br>usuário<br>deseja<br>efetuar<br>reivindicação deposse da chave.|
|---|---|---|---|
|20|Usuário final|Comunicação|<sup>Usuário final recebe comunicação do seu PSP. Caso a chave</sup><br>tenha sido registrada com sucesso, o fluxo é encerrado.|
|21|Usuário final|Comunicação|<sup>Usuário final envia comunicação ao seu PSP, caso o usuário</sup><br>decida solicitar portabilidade ou reivindicação de posse.|
|22|<sup>PSP do usuário</sup><br>final|Comunicação|PSP do usuário final recebe comunicação do usuário.<br>Caso o usuário escolha solicitar a portabilidade da chave, o<br>fluxo de portabilidade é iniciado.<br>Caso o usuário escolha solicitar a reivindicação da chave, o<br>fluxo de reivindicação deposse é iniciado.|

<!-- page 14 -->

- **3.3 Fluxo de registro de chave iniciado pelo participante (participantes do Pix com acesso direto ao DICT)**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP do usuário<br>final|Ação|Após processo de verificação de sincronismo, PSP identifica<br>chave registrada corretamente em sua base, mas que, por<br>falha operacional,não está registrada no DICT.|
|2|PSP do usuário<br>final|Mensagem|Solicitação de registro de chave é encaminhada ao DICT<br>através da mensagem “Diretório/Criar Vínculo”.|
|3|DICT|Mensagem|DICT recebe mensagem com a solicitação de registro de<br>chave.|
|4|DICT|Ação|DICT<br>realiza<br>verificações<br>de<br>conformidade:<br>i) instituição que solicitou o registro, ou seja, o PSP com<br>acesso direto, deve possuir autorização para realizar o<br>registro de chaves Pix; e<br>ii) PSP vinculado à chave deve ser o mesmo PSP do usuário<br>finalque solicitou o registro da chave.|
|5|DICT|Ação|DICT verifica se a chave de endereçamento solicitada já<br>está registrada.|
|6|DICT|Ação|Caso a chave solicitada não esteja registrada no DICT,<br>efetua-se seu cadastro, vinculando a chave aos dados da<br>conta transacional.|

<!-- page 15 -->

|7|DICT|Ação|Caso a chave solicitada já esteja registrada no DICT, é criada<br>mensagem indicando a existência de registro para aquela<br>chave,com os dados da chave existente.|
|---|---|---|---|
|8|DICT|Mensagem|DICT envia mensagem de resposta ao PSP do usuário final,<br>informando o sucesso do registro ou a existência de chave<br>já registrada.|
|9|PSP do usuário<br>final|Mensagem|PSP do usuário final recebe mensagem de resposta do DICT.|

- **3.4 Fluxo de registro de chave iniciado pelo participante (participantes do Pix com acesso indireto ao DICT)**

|**#**<br>**Camada**|**Tipo **|**Descrição**|
|---|---|---|
|1<br>PSP do usuário<br>final|Ação|Após processo de verificação de sincronismo, PSP identifica<br>chave registrada corretamente em sua base, mas que, por<br>falha operacional,não está registrada no DICT.|
|2<br>PSP do usuário<br>final|Comunicação|<sup>Solicitação de registro de chave no DICT é encaminhada ao</sup><br>PSP com acesso direto ao DICT.|

<!-- page 16 -->

|3|PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe comunicação com a</sup><br>solicitação de registro de chave.|
|---|---|---|---|
|4|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto encaminha solicitação de registro de<br>chave ao DICT através da mensagem “Diretório / Criar<br>Vínculo”.|
|5|DICT|Mensagem|DICT recebe mensagem com a solicitação de registro de<br>chave.|
|6|DICT|Ação|DICT<br>realiza<br>verificações<br>de<br>conformidade:<br>i) instituição que solicitou o registro, ou seja, o PSP com<br>acesso direto, deve possuir autorização para realizar o<br>registro de chaves Pix;<br>ii) PSP vinculado à chave deve ser o mesmo PSP do usuário<br>final que solicitou o registro da chave; e<br>iii) PSP com acesso direto ao DICT tem permissão para<br>efetuar registros em nome do PSP do usuário.|
|7|DICT|Ação|DICT verifica se a chave de endereçamento solicitada já<br>está registrada.|
|8|DICT|Ação|Caso a chave solicitada não esteja registrada no DICT,<br>efetua-se seu cadastro, vinculando a chave aos dados da<br>conta transacional.|
|9|DICT|Ação|Caso a chave solicitada já esteja registrada no DICT, é criada<br>mensagem indicando a existência de registro para aquela<br>chave,com os dados da chave existente.|
|10|DICT|Mensagem|DICT envia mensagem de resposta ao PSP com acesso<br>direto, informando o sucesso do registro ou a existência de<br>chavejá registrada.|
|11|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT recebe mensagem de<br>resposta.|
|12|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|PSP com acesso direto ao DICT envia comunicação ao PSP<br>do usuário final, informando o registro ou a existência de<br>chavejá registrada.|
|13|<sup>PSP do usuário</sup><br>final|Comunicação|PSP do usuário final recebe comunicação.|

<!-- page 17 -->

## **4 Fluxo de exclusão de chave**

### **4.1 Exclusão de chave por incompatibilidade de dados com a Receita Federal**

No caso de exclusão de chave por incompatibilidade de dados com o cadastro da Receita Federal, como desconformidade de nome ou situação irregular de CPF ou CNPJ, o PSP deverá utilizar os seguintes códigos no campo “ _Reason”_ do _endpoint_ “Remover Vínculo”:

- “FRAUD”: caso o PSP identifique que a divergência de nome ou a irregularidade do CPF/CNPJ está relacionada com a prática de fraude;

- “RFB_VALIDATION”: nos demais casos.

O usuário deverá ser comunicado sobre a exclusão da chave imediatamente após sua efetivação, conforme fluxos das seções 4.4 e 4.5 deste manual, informando o motivo da exclusão. Por exemplo, em caso de incompatibilidade de nome, o participante deverá dar detalhes que permitam ao usuário identificar o problema, ou em caso de situação irregular, especificar a situação que causou a exclusão.

- **4.2 Fluxo de exclusão de chave por solicitação do usuário final (participantes do Pix com acesso direto ao DICT)**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuário final|Ação|Usuário final acessa seu canal de atendimento.|
|2|Usuário final|Ação|Usuário final solicita a exclusão de chave Pix.|
|3|Usuário final|Comunicação|Usuário final encaminha sua solicitação a seu PSP.|

<!-- page 18 -->

|4|PSP do usuário<br>final|Comunicação|<sup>PSP do usuário final recebe a solicitação de exclusão de</sup><br>chave no DICT.|
|---|---|---|---|
|5|PSP do usuário<br>final|Ação|PSP verifica se a chave está registrada em sua base interna e<br>se o usuário que está requisitando a exclusão é o mesmo<br>usuário que está vinculado à chave.|
|6|PSP do usuário<br>final|Mensagem|Solicitação de exclusão de chave é encaminhada ao DICT<br>através da mensagem “Diretório/Remover Vínculo”.|
|7|DICT|Mensagem|DICT recebe mensagem com a solicitação de exclusão de<br>chave.|
|8|DICT|Ação|DICT realiza verificações de conformidade:<br>i) chave está registrada no DICT;<br>ii) instituição que solicitou a exclusão deve ser a mesma que<br>efetuou o registro; e<br>iii)chave devepertencer ao usuárioque solicitou a exclusão.|
|9|DICT|Ação|DICT exclui a chave Pix de seu banco de dados.|
|10|DICT|Mensagem|DICT envia mensagem de confirmação da exclusão ao PSP do<br>usuário final.|
|11|<sup>PSP do usuário</sup><br>final|Mensagem|PSP do usuário final recebe comunicação informando a<br>exclusão da chave.|
|12|<sup>PSP do usuário</sup><br>final|Ação|PSP do usuário final atualiza sua base de dados interna,<br>excluindo a chave.|
|13|<sup>PSP do usuário</sup><br>final|Comunicação|PSP do usuário final envia confirmação de exclusão da chave.|
|14|Usuário final|Comunicação|<sup>Usuário final recebe confirmação de exclusão da chave</sup><br>solicitada.|

- **4.3 Fluxo de exclusão de chave por solicitação do usuário final (participantes do Pix com acesso indireto ao DICT)**

<!-- page 19 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuário final|Ação|Usuário final acessa seu canal de atendimento.|
|2|Usuário final|Ação|Usuário final solicita a exclusão de chave Pix.|
|3|Usuário final|Comunicação|Usuário final encaminha sua solicitação a seu PSP.|
|4|PSP do usuário final|Comunicação|<sup>PSP do usuário final recebe a solicitação de exclusão de</sup><br>chave no DICT.|
|5|PSP do usuário final|Ação|PSP verifica se a chave está registrada em sua base interna<br>e se o usuário que está requisitando a exclusão é o mesmo<br>usuárioque está vinculado à chave.|
|6|PSP do usuário final|Comunicação|<sup>Solicitação de exclusão de chave é encaminhada ao PSP</sup><br>com acesso direto ao DICT.|
|7|PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe comunicação com a</sup><br>solicitação de exclusão de chave.|
|8|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto encaminha solicitação de exclusão<br>de chave através da mensagem “Diretório / Remover<br>Vínculo”.|
|9|DICT|Mensagem|DICT recebe mensagem com a solicitação de exclusão de<br>chave.|

<!-- page 20 -->

|10|DICT|Ação|DICT realiza verificações de conformidade:<br>i) chave está registrada no DICT;<br>ii) instituição que solicitou a exclusão deve ser a mesma que<br>efetuou o registro; e<br>iii) chave deve pertencer ao usuário que solicitou a<br>exclusão.|
|---|---|---|---|
|11|DICT|Ação|DICT exclui a chave Pix de seu banco de dados.|
|12|DICT|Mensagem|DICT envia mensagem de confirmação da exclusão ao PSP<br>com acesso direto.|
|13|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT recebe resposta da exclusão<br>da chave.|
|14|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT encaminha comunicação ao</sup><br>PSP do usuário final,informando a exclusão da chave.|
|15|PSP do usuário final|Comunicação|<sup>PSP do usuário final recebe comunicação informando a</sup><br>exclusão da chave.|
|16|PSP do usuário final|Ação|PSP do usuário final atualiza sua base de dados interna,<br>excluindo a chave.|
|17|PSP do usuário final|Comunicação|<sup>PSP do usuário final envia confirmação de exclusão da</sup><br>chave.|
|18|Usuário final|Comunicação|<sup>Usuário final recebe confirmação de exclusão da chave</sup><br>solicitada.|

- **4.4 Fluxo de exclusão de chave iniciado pelo participante (participantes do Pix com acesso direto ao DICT)**

<!-- page 21 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP do usuário<br>final|Ação|Inicia processo de exclusão.|
|2|PSP do usuário<br>final|Mensagem|Solicitação de exclusão de chave é enviada ao DICT através<br>da mensagem “Diretório / Remover Vínculo”.|
|3|DICT|Mensagem|DICT recebe mensagem com a solicitação de exclusão de<br>chave.|
|4|DICT|Ação|DICT realiza verificações de conformidade:<br>i) chave está registrada no DICT; e<br>ii) instituição que solicitou a exclusão deve ser a mesma que<br>efetuou o registro.|
|5|DICT|Ação|DICT exclui a chave Pix de seu banco de dados.|
|6|DICT|Mensagem|DICT envia mensagem de confirmação da exclusão ao PSP do<br>usuário final.|
|7|PSP do usuário<br>final|Mensagem|PSP do usuário final recebe comunicação informando a<br>exclusão da chave.|
|8|PSP do usuário<br>final|Ação|PSP do usuário final atualiza sua base de dados interna,<br>excluindo a chave.|
|9|PSP do usuário<br>final|Comunicação|PSP do usuário final envia confirmação de exclusão da chave.|
|10|Usuário final|Comunicação|Usuário final recebe confirmação de exclusão da chave.|

<!-- page 22 -->

- **4.5 Fluxo de exclusão de chave iniciado pelo participante (participantes do Pix com acesso indireto ao DICT)**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP do usuário final|Ação|Iniciaprocesso de exclusão.|
|2|PSP do usuário final|Comunicação|<sup>Solicitação de exclusão de chave é encaminhada ao PSP</sup><br>com acesso direto ao DICT.|
|3|PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe comunicação com a</sup><br>solicitação de exclusão de chave.|
|4|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto encaminha solicitação de exclusão<br>de chave através da mensagem “Diretório / Remover<br>Vínculo”.|
|5|DICT|Mensagem|DICT recebe mensagem com a solicitação de exclusão de<br>chave.|

<!-- page 23 -->

|6|DICT|Ação|DICT realiza verificações de conformidade:<br>i) chave está registrada no DICT; e<br>ii) instituição que solicitou a exclusão deve ser a mesma que<br>efetuou o registro.|
|---|---|---|---|
|7|DICT|Ação|DICT exclui a chave Pix de seu banco de dados.|
|8|DICT|Mensagem|DICT envia mensagem de confirmação da exclusão ao PSP<br>com acesso direto.|
|9|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT recebe resposta da exclusão<br>da chave.|
|10|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT encaminha comunicação ao</sup><br>PSP do usuário final,informando a exclusão da chave.|
|11|PSP do usuário final|Comunicação|<sup>PSP do usuário final recebe comunicação informando a</sup><br>exclusão da chave.|
|12|PSP do usuário final|Ação|PSP do usuário final atualiza sua base de dados interna,<br>excluindo a chave.|
|13|PSP do usuário final|Comunicação|<sup>PSP do usuário final envia confirmação de exclusão da</sup><br>chave.|
|14|Usuário final|Comunicação|Usuário final recebe confirmação de exclusão da chave.|

## **5 Fluxo de portabilidade de chave**

No âmbito do processo de portabilidade, PSP doador é o participante do Pix ao qual a chave está originalmente vinculada.

Durante o processo de portabilidade, a partir do momento em que o DICT coloca o status do pedido em “Aberto” até o momento em que o DICT altera o status para “Completo”, a chave Pix não está passível de pedidos de registro e de exclusão<sup>4</sup> . Enquanto o status do pedido estiver como “Aguardando Resolução”, as consultas continuarão retornando normalmente a identificação da conta transacional originalmente vinculada à chave. Também durante esse período, tanto o PSP reivindicador quanto o PSP doador poderão cancelar o pedido, em caso de suspeita de fraude ou em caso de solicitação de cancelamento pelo usuário do PSP reivindicador. O pedido poderá ainda ser cancelado pelo PSP reivindicador caso seu status esteja como “Aberto”.

O período de resolução de um processo de portabilidade é de sete dias. Caso o usuário doador não cancele ou confirme a portabilidade até o final desse período, o PSP doador deve necessariamente cancelar o pedido. O cancelamento do processo deve ser feito imediatamente após o fim do período de resolução. O processo continuará com o status de “Aguardando Resolução” até o recebimento dessa informação pelo DICT.

O PSP reivindicador também pode cancelar uma portabilidade que esteja com status “Confirmado”. Essa possibilidade é necessária em caso de algum erro no processo de portabilidade.

O DICT disponibiliza um serviço que permite consultar e filtrar os processos de portabilidade. PSPs com acesso direto ao DICT deverão consultar pelo menos uma vez por minuto esse serviço a fim de identificar

> 4 É permitido ao PSP doador atualizar dados da conta vinculados à chave enquanto o status da requisição estiver “Aberto” ou “Aguardando Resolução”.

<!-- page 24 -->

mudanças de status das portabilidades de interesse do PSP (além daquelas de interesse dos PSPs com acesso indireto para os quais ele presta serviço), tanto como reivindicador quanto como doador.

### **5.1 Fluxo de portabilidade para o PSP reivindicador com acesso direto ao DICT**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP reivindicador|Ação|O processo é iniciado:<br>(i) após a detecção de que já existe registro para a chave<br>solicitada e depois do pedido do usuário; ou<br>(ii) diretamente pelo usuário final, a partir de<br>funcionalidade específica ofertada por seu PSP (nesse caso,<br>o usuário deve passar por processo de validação ativa da<br>chave).<br>Antes de enviar o pedido ao DICT, o PSP deve confirmar os<br>dados e situação cadastral do usuário final na Receita<br>Federal. Caso a situação seja irregular ou haja divergência,<br>o PSP não deve iniciar o processo e ir direto para a etapa<br>13.|
|2|PSP reivindicador|Mensagem|O PSP reivindicador envia pedido de portabilidade ao DICT<br>através<br>da<br>mensagem<br>“Reinvindicação<br>/<br>Criar<br>Reivindicação” indicando o tipo “Portabilidade”.|
|3|DICT|Mensagem|DICT recebe mensagem com a solicitação de portabilidade<br>de chave.|

<!-- page 25 -->

|4|DICT|Ação|DICT cria um pedido de portabilidade com status “Aberto”,<br>com os dados da chave e do PSP reivindicador, e inicia a<br>contagem do período de resolução, aguardando resposta<br>do PSP doador.|
|---|---|---|---|
|5|DICT|Ação|Uma vez recebida, do PSP doador, a confirmação ou o<br>cancelamento da portabilidade, DICT atualiza o status do<br>pedido para "Confirmado" ou "Cancelado", conforme o<br>caso.<br>Caso o status seja "Cancelado", o DICT altera o status do<br>pedido para “Completo”, finalizando o processo.<br>Caso o status seja “Confirmado”, o DICT bloqueia a chave<br>até o recebimento da confirmação pelo PSP reivindicador.<br>O bloqueio significa que as consultas à essa chave no DICT<br>retornarão mensagem de erro.|
|6|PSP reivindicador|Ação|PSP reivindicador consulta periodicamente o DICT até<br>identificar mudança no status da solicitação de<br>portabilidade, através da mensagem “Reivindicação / Listar<br>Reivindicações”<br>ou<br>“Reivindicação<br>/<br>Consultar<br>Reivindicação”.<br>Ao identificar mudança do status para "Cancelado", PSP<br>reivindicador prossegue diretamente para a etapa 12.<br>Ao identificar mudança do status para "Confirmado", PSP<br>reivindicadorprosseguepara a etapa 6.|
|7|PSP reivindicador|Mensagem|PSP reivindicador solicita conclusão da portabilidade da<br>chave no DICT, através da mensagem “Reivindicação /<br>Concluir Reivindicação”.|
|8|DICT|Mensagem|DICT recebe a solicitação de conclusão da portabilidade da<br>chave.|
|9|DICT|Ação|DICT atualiza os dados vinculados à chave e altera o status<br>da solicitação de portabilidade para “Completo”.|
|10|DICT|Mensagem|DICT envia mensagem de confirmação de atualização dos<br>dados vinculados à chave ao PSP reivindicador.|
|11|PSP reivindicador|Mensagem|PSP reivindicador recebe confirmação de atualização dos<br>dados vinculados à chave.|
|12|PSP reivindicador|Ação|PSP reivindicador atualiza sua base de dados interna.|
|13|PSP reivindicador|Comunicação|PSP reivindicador informa o usuário final sobre o<br>cancelamento<br>ou<br>a<br>confirmação<br>do<br>pedido<br>de<br>portabilidade da chave.|
|14|Usuário final|Comunicação|<sup>Usuário final recebe a informação sobre o cancelamento ou</sup><br>a confirmação do pedido de portabilidade da chave.|

<!-- page 26 -->

**5.2 Fluxo de portabilidade para o PSP reivindicador com acesso indireto ao DICT**

|**#**<br>**Camada**|**Tipo**|**Descrição**|
|---|---|---|
|1<br>PSP reivindicador|Ação|O processo é iniciado:<br>(i) após a detecção de que já existe registro para a chave<br>solicitada e depois do pedido do usuário; ou<br>(ii) diretamente pelo usuário final, a partir de<br>funcionalidade específica ofertada por seu PSP (nesse caso,<br>o usuário deve passar por processo de validação ativa da<br>chave).<br>Antes de enviar o pedido ao DICT, o PSP deve confirmar os<br>dados e situação cadastral do usuário final na Receita<br>Federal. Caso a situação seja irregular ou haja divergência,<br>o PSP não deve iniciar o processo e ir direto para a etapa<br>21.|

<!-- page 27 -->

|2|PSP reivindicador|Comunicação|<sup>O PSP reivindicador envia pedido de portabilidade ao PSP</sup><br>com acesso direto ao DICT.|
|---|---|---|---|
|3|PSP<br>com<br>acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe pedido de</sup><br>portabilidade.|
|4|PSP<br>com<br>acesso<br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT encaminha pedido de<br>portabilidade através da mensagem “Reivindicação / Criar<br>Reivindicação” do tipo “Portabilidade”.|
|5|DICT|Mensagem|DICT recebe mensagem com a solicitação de portabilidade<br>de chave.|
|6|DICT|Ação|DICT cria um pedido de portabilidade com status “Aberto”,<br>com os dados da chave e do PSP reivindicador, e inicia a<br>contagem do período de resolução, aguardando resposta<br>do PSP doador.|
|7|DICT|Ação|Uma vez recebida, do PSP doador, a confirmação ou o<br>cancelamento da portabilidade, DICT atualiza o status do<br>pedido para "Confirmado" ou "Cancelado", conforme o<br>caso.<br>Caso o status seja "Cancelado", o DICT altera o status do<br>pedido para “Completo”, finalizando o processo.<br>Caso o status seja “Confirmado”, o DICT bloqueia a chave<br>até o recebimento da confirmaçãopelo PSP reivindicador.|
|8|PSP<br>com<br>acesso<br>direto ao DICT|Ação|PSP com acesso direto consulta periodicamente o DICT até<br>identificar mudança no status da solicitação de<br>portabilidade, através da mensagem “Reivindicação / Listar<br>Reivindicações”<br>ou<br>“Reivindicação<br>/<br>Consultar<br>Reivindicação”.|
|9|PSP<br>com<br>acesso<br>direto ao DICT|Comunicação|PSP com acesso direto envia comunicação ao PSP<br>reivindicador, identificando se o status do pedido foi<br>alteradopara “Cancelado” oupara “Confirmado”.|
|10|PSP reivindicador|Comunicação|PSP reivindicador recebe comunicação do PSP com acesso<br>direto informando mudança no status do pedido.<br>Caso o status seja "Cancelado", prossegue-se diretamente<br>para a etapa 21.|
|11|PSP reivindicador|Comunicação|Caso o status do pedido seja "Confirmado", o PSP<br>reivindicador solicita conclusão da portabilidade da chave<br>no DICT.|
|12|<sup>PSP</sup><br>com<br>acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto recebe a solicitação de conclusão da</sup><br>portabilidade da chave.|
|13|<sup>PSP</sup><br>com<br>acesso<br>direto ao DICT|Mensagem|PSP com acesso direto encaminha solicitação de conclusão<br>da portabilidade da chave ao DICT através da mensagem<br>“Reivindicação/Concluir Reivindicação”.|
|14|DICT|Mensagem|DICT recebe a solicitação de conclusão da portabilidade da<br>chave.|
|15|DICT|Ação|DICT atualiza os dados vinculados à chave e altera o status<br>da solicitação de portabilidade para “Completo”.|

<!-- page 28 -->

|16|DICT|Mensagem|DICT envia mensagem de confirmação de atualização dos<br>dados vinculados à chave ao PSP com acesso direto.|
|---|---|---|---|
|17|<sup>PSP</sup><br>com<br>acesso<br>direto ao DICT|Mensagem|PSP com acesso direto recebe confirmação de atualização<br>da chave.|
|18|<sup>PSP</sup><br>com<br>acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto encaminha confirmação de</sup><br>atualização da chave.|
|19|PSP reivindicador|Comunicação|<sup>PSP reivindicador recebe confirmação de atualização dos</sup><br>dados vinculados à chave.|
|20|PSP reivindicador|Ação|PSP reivindicador atualiza sua base de dados interna.|
|21|PSP reivindicador|Comunicação|PSP reivindicador informa o usuário final sobre o<br>cancelamento<br>ou<br>a<br>confirmação<br>do<br>pedido<br>de<br>portabilidade da chave.|
|22|Usuário final|Comunicação|<sup>Usuário final recebe a informação sobre o cancelamento ou</sup><br>a confirmação do pedido de portabilidade da chave.|

**5.3 Fluxo de portabilidade para o PSP doador com acesso direto ao DICT**

<!-- page 29 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP doador|Ação|PSP doador consulta periodicamente no DICT a lista de<br>portabilidades com status “Aberto” que se referem a<br>chaves registradas por ele, através da mensagem<br>“Reivindicação/Listar Reivindicações”.|
|2|PSP doador|Mensagem/<br>Comunicação|Ao identificar portabilidade com status “Aberto”, PSP<br>doador envia mensagem “Reivindicação / Receber<br>Reivindicação” ao DICT e notifica o usuário final, solicitando<br>confirmação ou cancelamento daportabilidade.|
|3|DICT|Mensagem|DICT recebe mensagem do PSP doador.|
|4|DICT|Ação|DICT muda status do pedido para “Aguardando Resolução”<br>e fica aguardando o recebimento de informação sobre o<br>processo deportabilidade.|
|5|Usuário final|Comunicação|Usuário final recebe notificação do PSP doador.|

<!-- page 30 -->

|6|Usuário final|Ação|Usuário final pode cancelar ou confirmar a portabilidade.<br>O usuário tem até sete dias para isso. Para cancelar a<br>portabilidade dentro desse período, o usuário deve fazer<br>validação ativa da chave. Caso o usuário não cancele nem<br>confirme a portabilidade nesse período, o PSP doador deve<br>necessariamente cancelar o pedido, sem a necessidade de<br>envio de resposta do usuário, prosseguindo diretamente<br>para a etapa 12. Nesse caso, enquanto o PSP doador não<br>cancelar o pedido, a chave permanecerá com o status<br>“Aguardando Resolução”, em que ela está bloqueada para<br>alteração,mas continua ativapara consultas.|
|---|---|---|---|
|7|Usuário final|Comunicação|Usuário final envia comunicação ao PSP doador.|
|8|PSP doador|Comunicação|PSP doador recebe comunicação do usuário.|
|9|PSP doador|Ação|Caso o usuário responda solicitando o cancelamento da<br>portabilidade, o PSP avança para a etapa 12.<br>Caso o usuário responda solicitando a confirmação da<br>portabilidade, o PSP doador remove a chave de sua base<br>interna.|
|10|PSP doador|Comunicação|<sup>Caso a chave tenha sido excluída da base interna, o PSP</sup><br>doador comunica o usuário final sobre a exclusão da chave.|
|11|Usuário final|Comunicação|Usuário final recebe a informação de exclusão da chave.|
|12|PSP doador|Mensagem|PSP doador informa o DICT sobre a conclusão do processo,<br>informando o cancelamento, através da mensagem<br>“Reivindicação / Cancelar Reivindicação”, ou a confirmação<br>da portabilidade, através da mensagem “Reivindicação /<br>Confirmar Reivindicação”,conforme o caso.|
|13|DICT|Mensagem|DICT recebe a informação de cancelamento ou de<br>confirmação da portabilidade e continua o processo (etapa<br>4 do fluxo de portabilidade do PSP reivindicador com<br>acesso direto ao DICT).|

**5.4 Fluxo de portabilidade para o PSP doador com acesso indireto ao DICT**

<!-- page 31 -->

|**#**<br>**Camada**|**Tipo **|**Descrição**|
|---|---|---|
|1<br>PSP com acesso<br>direto ao DICT|Ação|PSP com acesso direto consulta periodicamente no DICT a<br>lista de portabilidades com status “Aberto” que se referem<br>a chaves registradas pelo PSP doador ao qual ele presta<br>serviços, através da mensagem “Reivindicação / Listar<br>Reivindicações”.|
|2<br>PSP com acesso<br>direto ao DICT|Mensagem/<br>Comunicação|Ao identificar portabilidade com status “Aberto”, PSP com<br>acesso direto envia mensagem “Reivindicação / Receber<br>Reivindicação” ao DICT e comunicação ao PSP doador.|
|3<br>DICT|Mensagem|DICT recebe mensagem do PSP com acesso direto.|

<!-- page 32 -->

|4|DICT|Ação|DICT muda status do pedido para “Aguardando Resolução”<br>e fica aguardando o recebimento de informação sobre o<br>processo deportabilidade.|
|---|---|---|---|
|5|PSP doador|Comunicação|PSP doador recebe comunicação do PSP com acesso direto.|
|6|PSP doador|Comunicação|<sup>PSP doador notifica o usuário final, solicitando confirmação</sup><br>ou cancelamento da portabilidade.|
|7|Usuário final|Comunicação|Usuário final recebe notificação do PSP doador.|
|8|Usuário final|Ação|Usuário final pode cancelar ou confirmar a portabilidade.<br>O usuário tem até sete dias para isso. Para cancelar a<br>portabilidade dentro desse período, o usuário deve fazer<br>validação ativa da chave. Caso o usuário não cancele nem<br>confirme a portabilidade nesse período, o PSP doador deve<br>necessariamente cancelar o pedido, sem a necessidade de<br>envio de resposta do usuário, prosseguindo diretamente<br>para a etapa 14. Nesse caso, enquanto o PSP doador não<br>cancelar o pedido, a chave permanecerá com o status<br>“Aguardando Resolução”, em que ela está bloqueada para<br>alteração,mas continua ativapara consultas.|
|9|Usuário final|Comunicação|Usuário final envia comunicação ao PSP doador.|
|10|PSP doador|Comunicação|PSP doador recebe comunicação do usuário.|
|11|PSP doador|Ação|Caso o usuário responda solicitando o cancelamento da<br>portabilidade, o PSP avança para a etapa 14.<br>Caso o usuário responda solicitando a confirmação da<br>portabilidade, o PSP doador remove a chave de sua base<br>interna.|
|12|PSP doador|Comunicação|<sup>Caso a chave tenha sido excluída da base interna, o PSP</sup><br>doador comunica o usuário final sobre a exclusão da chave.|
|13|Usuário final|Comunicação|Usuário final recebe a informação de exclusão da chave.|
|14|PSP doador|Comunicação|PSP doador informa o PSP com acesso direto sobre a<br>conclusão do processo, informando o cancelamento ou a<br>confirmação daportabilidade,conforme o caso.|
|15|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|PSP com acesso direto recebe informação.|
|16|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto encaminha informação ao DICT<br>sobre cancelamento ou confirmação, através das<br>mensagens “Reivindicação / Cancelar Reivindicação” ou<br>“Reivindicação<br>/<br>Confirmar<br>Reivindicação”,<br>respectivamente,conforme o caso.|

<!-- page 33 -->

DICT recebe a informação de cancelamento ou de confirmação da portabilidade e continua o processo (etapa 17 DICT Mensagem 6 do fluxo de portabilidade do PSP reivindicador com acesso indireto ao DICT).

## **6 Fluxo de reivindicação de posse de chave**

Assim como no processo de portabilidade, no âmbito do processo de reivindicação de posse, PSP doador é o participante do Pix ao qual a chave está originalmente vinculada.

Durante o processo de reivindicação de posse, a partir do momento em que o DICT coloca o status do pedido em “Aberto” até o momento em que o DICT altera o status para “Completo”, a chave Pix não está passível de pedidos de registro e de exclusão<sup>5</sup> . Durante os primeiros sete dias, enquanto o status do pedido estiver como “Aguardando Resolução”, as consultas continuarão retornando normalmente a identificação da conta transacional originalmente vinculada à chave. Após o sétimo dia, se não houver indício de fraude ou anuência do usuário, o PSP doador deve confirmar a reivindicação. A chave será desassociada do PSP doador e as consultas à chave retornarão a mensagem de “chave inexistente”. Durante o período de resolução, tanto o PSP reivindicador quanto o PSP doador poderão cancelar o pedido, em caso de suspeita de fraude ou em caso de solicitação de cancelamento pelo usuário do PSP reivindicador. O pedido poderá ainda ser cancelado pelo PSP reivindicador caso seu status esteja como “Aberto”.

O período de resolução de um processo de reivindicação de posse é de sete dias. Caso o usuário doador não se manifeste dentro desse período de resolução, o PSP doador deve necessariamente confirmar a reivindicação no DICT. Além do período de resolução, existe um período de encerramento, também de sete dias, que se inicia imediatamente após o fim do período de resolução. Ao longo do período de encerramento, o usuário doador ainda pode validar a posse da chave objeto da reivindicação, cancelando a reivindicação. Nesse caso, o PSP do doador deve cancelar o processo, por indício de fraude. Se, ao final do período de encerramento, o PSP doador não tiver cancelado a reinvindicação, o PSP reivindicador deve solicitar a validação de posse ao seu usuário e, após essa validação, completar o pedido no DICT.  Caso o usuário reivindicador não faça a validação de posse até o trigésimo dia após o início do processo de reivindicação, o PSP reivindicador deve necessariamente cancelar a solicitação no DICT, para que a chave em disputa possa ser liberada.

O DICT disponibiliza um serviço que permite consultar e filtrar os processos de reivindicação de posse. PSPs com acesso direto ao DICT deverão consultar pelo menos uma vez por minuto esse serviço a fim de identificar mudanças de status das reivindicações de posse de interesse do PSP (além daquelas de interesse dos PSPs com acesso indireto para os quais ele presta serviço), tanto como reivindicador quanto como doador.

### **6.1 Fluxo de reivindicação de posse para o PSP reivindicador com acesso direto ao DICT**

> 5 É permitido ao PSP doador atualizar dados da conta vinculados à chave enquanto o status da requisição estiver “Aberto” ou “Aguardando Resolução”.

<!-- page 34 -->

|**#**<br>**Camada**|**Tipo**|**Descrição**|
|---|---|---|
|1<br>PSP reivindicador|Ação|O processo é iniciado após a detecção de que já existe<br>registro para a chave solicitada e depois do pedido do<br>usuário.<br>Antes de enviar o pedido ao DICT, o PSP deve confirmar os<br>dados e situação cadastral do usuário final na Receita<br>Federal. Caso a situação seja irregular ou haja divergência,<br>o PSP não deve iniciar o processo e ir direto para a etapa<br>14.|
|2<br>PSP reivindicador|Mensagem|O PSP reivindicador envia pedido de reivindicação de posse<br>ao DICT através da mensagem “Reivindicação / Criar<br>Reivindicação” do tipo “Posse”.|
|3<br>DICT|Mensagem|DICT recebe mensagem com a solicitação de reivindicação<br>de posse de chave.|
|4<br>DICT|Ação|DICT cria um pedido de reivindicação de posse com status<br>“Aberto”, com os dados da chave e do PSP reivindicador, e<br>inicia a contagem do período de resolução, aguardando<br>resposta do PSP doador.|
|5<br>DICT|Ação|Uma vez recebida, do PSP doador, a confirmação ou o<br>cancelamento da reivindicação de posse, DICT atualiza o<br>status do pedido para "Confirmado" ou "Cancelado",<br>conforme o caso.|

<!-- page 35 -->

|||Caso o status seja "Cancelado", o DICT altera o status do|
|---|---|---|
|||pedido para “Completo”, finalizando o processo.<br>Caso o status seja “Confirmado”, o DICT bloqueia a chave<br>até o recebimento da confirmação pelo PSP reivindicador.<br>O bloqueio significa que as consultas à essa chave no DICT<br>retornarão mensagem de erro.|
|6<br>PSP reivindicador|Ação|PSP reivindicador consulta periodicamente o DICT até<br>identificar mudança no status da solicitação de<br>reivindicação<br>de<br>posse,<br>através<br>das<br>mensagens<br>“Reivindicação / Listar Reivindicações” ou “Reivindicação /<br>Consultar Reivindicação”.<br>A solicitação pode ter três status: (i) “Cancelado”, com<br>motivo “Fraude”, caso o usuário que registrou a chave<br>originalmente tenha feito a validação ativa da posse da<br>chave até o 7º dia; (ii) “Confirmado”, com motivo “A pedido<br>do usuário”, caso o usuário que registrou a chave<br>originalmente tenha confirmado a reivindicação até o 7º<br>dia; ou (iii) “Confirmado”, com motivo “Padrão”, caso o<br>usuário que registrou a chave originalmente não tenha se<br>manifestado até o 7º dia.<br>No caso (i), PSP reivindicador prossegue diretamente para<br>a etapa 14.<br>No caso (ii), PSP reivindicador prossegue para a etapa 7. No<br>caso (iii), PSP reivindicador aguarda o fim do período de<br>encerramento. Caso o usuário que registrou a chave<br>originalmente tenha feito a validação ativa da posse da<br>chave entre o 8º e o 14º dia, a solicitação passará para o<br>status “Cancelado”, com motivo “Fraude”. Nesse caso, o<br>fluxo segue diretamente para a etapa 14. Caso o status da<br>solicitação continue como “Confirmado”, com motivo<br>“Padrão”, ao final do 14º dia, o PSP reivindicador segue o<br>fluxo apartir da etapa 7.|
|7<br>PSP reivindicador|Ação|Caso o status do pedido seja “Confirmado”, o PSP<br>reivindicador faz a validação da posse da chave com o<br>usuário final.|
|8<br>PSP reivindicador|Mensagem|Caso a validação de posse tenha sido efetuada com<br>sucesso, o PSP reivindicador solicita a conclusão do<br>processo no DICT, através da mensagem “Reivindicação /<br>Concluir Reivindicação”.<br>Caso a validação de posse não tenha sido efetuada até o<br>trigésimo dia após a abertura da reivindicação, o PSP<br>reivindicador solicita o cancelamento do processo no DICT,<br>através<br>da<br>mensagem<br>“Reivindicação<br>/<br>Cancelar<br>Reivindicação”, com motivo “Padrão”. Nesse caso, DICT<br>altera o status da solicitação de reivindicação de posse para<br>“Cancelada” e o fluxo é encerrado, com a chave objeto da<br>reivindicação excluída do DICT e disponível para um novo<br>registro.|

<!-- page 36 -->

|9|DICT|Mensagem|DICT recebe a solicitação de conclusão da reivindicação.|
|---|---|---|---|
|10|DICT|Ação|DICT atualiza os dados vinculados à chave e altera o status<br>da solicitação de reivindicação de posse para “Completo”.|
|11|DICT|Mensagem|DICT envia mensagem de confirmação de atualização dos<br>dados vinculados à chave ao PSP reivindicador.|
|12|PSP reivindicador|Mensagem|PSP reivindicador recebe confirmação de atualização dos<br>dados vinculados à chave.|
|13|PSP reivindicador|Ação|PSP reivindicador atualiza sua base de dados interna.|
|14|PSP reivindicador|Comunicação|PSP reivindicador informa o usuário final sobre o<br>cancelamento ou a confirmação do pedido de reivindicação<br>deposse da chave.|
|15|Usuário final|Comunicação|Usuário final recebe a informação sobre o cancelamento ou<br>a confirmação do pedido de reivindicação de posse da<br>chave.|

- **6.2 Fluxo de reivindicação de posse para o PSP reivindicador com acesso indireto ao DICT**

<!-- page 37 -->

|**#**<br>**Camada**|**Tipo**|**Descrição**|
|---|---|---|
|1<br>PSP reivindicador|Ação|O processo é iniciado após a detecção de que já existe<br>registro para a chave solicitada e depois do pedido do<br>usuário.<br>Antes de enviar o pedido ao DICT, o PSP deve confirmar os<br>dados e situação cadastral do usuário final na Receita<br>Federal. Caso a situação seja irregular ou haja divergência,<br>o PSP não deve iniciar o processo e ir direto para a etapa<br>22.|
|2<br>PSP reivindicador|Comunicação|<sup>O PSP reivindicador envia pedido de reivindicação de posse</sup><br>ao PSP com acesso direto ao DICT.|
|3<br>PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe pedido de</sup><br>reivindicação de posse.|

<!-- page 38 -->

|4|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT encaminha pedido de<br>reivindicação<br>de<br>posse<br>através<br>da<br>mensagem<br>“Reivindicação/Criar Reivindicação”.|
|---|---|---|---|
|5|DICT|Mensagem|DICT recebe mensagem com a solicitação de reivindicação<br>de posse.|
|6|DICT|Ação|DICT cria um pedido de reivindicação de posse com status<br>“Aberto”, com os dados da chave e do PSP reivindicador, e<br>inicia a contagem do período de resolução, aguardando<br>resposta do PSP doador.|
|7|DICT|Ação|Uma vez recebida, do PSP doador, a confirmação ou o<br>cancelamento da reivindicação de posse, DICT atualiza o<br>status do pedido para "Confirmado" ou "Cancelado",<br>conforme o caso.<br>Caso o status seja "Cancelado", o DICT altera o status do<br>pedido para “Completo”, finalizando o processo.<br>Caso o status seja “Confirmado”, o DICT bloqueia a chave<br>até o recebimento da confirmação pelo PSP reivindicador.<br>O bloqueio significa que as consultas à essa chave no DICT<br>retornarão mensagem de erro.|
|8|PSP com acesso<br>direto ao DICT|Ação|PSP com acesso direto consulta periodicamente o DICT até<br>identificar mudança no status da solicitação de<br>reivindicação<br>de<br>posse,<br>através<br>das<br>mensagens<br>“Reivindicação / Listar Reivindicações” ou “Reivindicação /<br>Consultar Reivindicação”.<br>A solicitação pode ter três status: (i) “Cancelado”, com<br>motivo “Fraude”, caso o usuário que registrou a chave<br>originalmente tenha feito a validação ativa da posse da<br>chave até o 7º dia; (ii) “Confirmado”, com motivo “A pedido<br>do usuário”, caso o usuário que registrou a chave<br>originalmente tenha confirmado a reivindicação até o 7º<br>dia; ou (iii) “Confirmado”, com motivo “Padrão”, caso o<br>usuário que registrou a chave originalmente não tenha se<br>manifestado até o 7º dia.<br>Em qualquer um dos casos, PSP com acesso direto<br>prossegue para a etapa 8. No caso (iii), o PSP com aceso<br>direto deve esperar até o fim do período de encerramento<br>(catorze dias após o início do processo), caso a solicitação<br>não seja cancelada pelo PSP doador nesse período, para<br>poder seguirpara a etapa 9.|
|9|PSP com acesso<br>direto ao DICT|Comunicação|PSP com acesso direto envia comunicação ao PSP<br>reivindicador, identificando se o status do pedido foi<br>alteradopara “Cancelado” oupara “Confirmado”.|
||||PSP reivindicador recebe comunicação do PSP com acesso|
|10|PSP reivindicador|Comunicação|direto informando mudança no status do pedido.<br>Caso o status seja "Cancelado", prossegue-se diretamente<br>à etapa 22.|

<!-- page 39 -->

|11|PSP reivindicador|Ação|Caso o status do pedido seja “Confirmado”, o PSP<br>reivindicador faz a validação da posse da chave com o<br>usuário final.|
|---|---|---|---|
|12|PSP reivindicador|Comunicação|Caso a validação de posse tenha sido efetuada com<br>sucesso, o PSP reivindicador solicita conclusão da<br>reivindicação no DICT.<br>Caso a validação de posse não tenha sido efetuada até o<br>trigésimo dia após a abertura da reivindicação, o PSP<br>reivindicador solicita o cancelamento doprocesso no DICT.|
|13|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|PSP com acesso direto recebe a solicitação.|
|14|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|Caso a validação de posse tenha sido efetuada com<br>sucesso, PSP com acesso direto encaminha solicitação de<br>conclusão da reivindicação no DICT através da mensagem<br>“Reivindicação / Concluir Reivindicação”.<br>Caso a validação de posse não tenha sido efetuada até o<br>trigésimo dia após a abertura da reivindicação, o PSP com<br>acesso direto encaminha solicitação de cancelamento da<br>reivindicação no DICT através da mensagem “Reivindicação<br>/ Cancelar Reivindicação”, com motivo “Padrão”. Nesse<br>caso, DICT altera o status da solicitação de reivindicação de<br>posse para “Cancelada” e o fluxo é encerrado, com a chave<br>objeto da reivindicação excluída do DICT e disponível para<br>um novo registro.|
|15|DICT|Mensagem|DICT recebe a solicitação de conclusão da reivindicação.|
|16|DICT|Ação|DICT atualiza os dados vinculados à chave e altera o status<br>da solicitação de reivindicação de posse para “Completo”.|
|17|DICT|Mensagem|DICT envia mensagem de confirmação de atualização dos<br>dados vinculados à chave ao PSP com acesso direto.|
|18|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto recebe confirmação de atualização<br>da chave.|
|19|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto encaminha confirmação de</sup><br>atualização da chave.|
|20|PSP reivindicador|Comunicação|<sup>PSP reivindicador recebe confirmação de atualização dos</sup><br>dados vinculados à chave.|
|21|PSP reivindicador|Ação|PSP reivindicador atualiza sua base de dados interna.|
|22|PSP reivindicador|Comunicação|PSP reivindicador informa o usuário final sobre o<br>cancelamento ou a confirmação do pedido de reivindicação<br>deposse da chave.|
|23|Usuário final|Comunicação|Usuário final recebe a informação sobre o cancelamento ou<br>a confirmação do pedido de reivindicação de posse da<br>chave.|

<!-- page 40 -->

- **6.3 Fluxo de reivindicação de posse para o PSP doador com acesso direto ao DICT**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP doador|Ação|PSP doador consulta periodicamente no DICT a lista de<br>reivindicações de posse com status “Aberto” que se<br>referem a chaves registradas por ele, através da<br>mensagem “Reivindicação/Listar Reivindicação”.|
|2|PSP doador|Mensagem/<br>Comunicação|Ao identificar reivindicação de posse com status<br>“Aberto”, PSP doador envia mensagem “Reivindicação /<br>Receber Reivindicação” ao DICT e notifica o usuário final,<br>solicitando confirmação da reivindicação ou validação da<br>posse da chave.<br>Caso o PSP doador receba comunicação do usuário até o<br>7º dia, ele avança para a etapa 8.<br>Caso o PSP do doador não receba comunicação do<br>usuário até o 7º dia, o PSP doador prossegue diretamente<br>para a etapa 11.|

<!-- page 41 -->

|3|DICT|Mensagem|DICT recebe mensagem do PSP doador.|
|---|---|---|---|
|4|DICT|Ação|DICT muda status do pedido para “Aguardando<br>Resolução” e fica aguardando o recebimento de<br>informação sobre o processo de reivindicação de posse.|
|5|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|Usuário recebe notificação do PSP doador.|
|6|Usuário final que<br>registrou a chave<br>originalmente|Ação|Usuário pode validar a posse da chave ou confirmar a<br>reivindicação de posse.<br>O usuário tem até sete dias para isso.<br>Caso o usuário se manifeste até o 7º dia, ele avança para<br>a etapa 7.<br>Caso o usuário não se manifeste até o 7º dia, ele avança<br>diretamentepara a etapa 15.|
|7|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|Usuário envia comunicação ao PSP doador.<br>Caso a chave tenha sido validada, o processo é finalizado<br>para ele. O usuário permanece com a posse da chave.<br>Caso o processo de reivindicação tenha sido confirmado,<br>o processo é finalizado para ele. O usuário perde a posse<br>da chave.|
|8|PSP doador|Comunicação|PSP doador recebe comunicação do usuário.<br>Caso o usuário tenha confirmado a reivindicação de<br>posse, PSP doador avança para etapa 9.<br>Caso o usuário faça a validação ativa da posse da chave,<br>o PSP avança diretamentepara a etapa 10.|
|9|PSP doador|Ação|PSP doador exclui a chave de sua base interna.|
|10|PSP doador|Mensagem|PSP doador envia mensagem ao DICT.<br>Caso o usuário tenha confirmado a reivindicação, PSP<br>envia<br>mensagem<br>“Reivindicação<br>/<br>Confirmar<br>Reivindicação”, com motivo “A pedido do usuário”.<br>Caso o usuário tenha validado a posse da chave, PSP<br>envia<br>mensagem<br>“Reivindicação<br>/<br>Cancelar<br>Reivindicação”, por motivo de “Fraude”.<br>Em qualquer dos casos, o fluxo vai diretamente para a<br>etapa 13.|
|11|PSP doador|Ação|PSP doador exclui a chave de sua base interna.|
|12|PSP doador|Comunicação/<br>Mensagem|PSP doador comunica o usuário sobre a exclusão da<br>chave e sobre a abertura de período adicional de sete<br>dias para que o usuário ainda possa validar a posse da<br>chave,cancelando oprocesso de reivindicação.|

<!-- page 42 -->

||||PSP doador também envia mensagem ao DICT|
|---|---|---|---|
||||informando a exclusão da chave de sua base interna<br>através da mensagem “Reivindicação / Confirmar<br>Reivindicação”,com motivo “Padrão”.|
|13|DICT|Mensagem|DICT recebe mensagem do PSP doador.|
|14|DICT|Ação|Caso o usuário que registrou a chave originalmente tenha<br>se manifestado até o 7º dia, DICT continua o processo<br>(etapa 4 do fluxo de reivindicação de posse do PSP<br>reivindicador com acesso direto ao DICT).<br>Caso DICT receba a mensagem de confirmação da<br>reivindicação com motivo “Padrão”, DICT bloqueia a<br>chave e aguarda o fim do período de encerramento<br>(entre o 8º e o 14º dia). Durante esse período, DICT pode<br>receber mensagem do PSP doador, com o cancelamento<br>da reivindicação.<br>Caso receba a mensagem, DICT vai para etapa 20.<br>Caso não receba, DICT continua o processo (etapa 4 do<br>fluxo de reivindicação de posse do PSP reivindicador com<br>acesso direto ao DICT).<br>O bloqueio significa que o DICT retornará a mensagem<br>“não registrado”, caso a chave em questão seja objeto de<br>alguma consulta.|
|15|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|Usuário recebe notificação do PSP doador.<br>Caso o usuário cancele a reivindicação entre o 8º e o 14º<br>dia, ele vai para a etapa 16.<br>Caso o usuário não cancele a reivindicação entre o 8º e o<br>14º dia,o fluxo é encerradopara ele.|
|16|Usuário final que<br>registrou a chave<br>originalmente|Ação|Usuário pode validar a posse da chave em até sete dias.<br>Caso a chave tenha sido validada, o processo é finalizado<br>para ele. Como a chave já terá sido excluída da base<br>interna e do DICT, o usuário que registrou a chave<br>originalmente deve registrar novamente sua chave, se<br>assim desejar.|
|17|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|<sup>Usuário envia comunicação ao PSP doador, cancelando o</sup><br>processo de reivindicação de posse.|
|18|PSP doador|Comunicação|PSP doador recebe comunicação do usuário.|
|19|PSP doador|Mensagem|PSP doador envia mensagem ao DICT.<br>Caso o usuário tenha validado a posse da chave, PSP<br>envia<br>mensagem<br>“Reivindicação<br>/<br>Cancelar<br>Reivindicação”, por motivo de “Fraude”.|

<!-- page 43 -->

||||DICT recebe a informação de cancelamento da|
|---|---|---|---|
|20|DICT|Mensagem|reivindicação de posse e continua o processo (etapa 4 do<br>fluxo de reivindicação de posse do PSP reivindicador com<br>acesso direto ao DICT).|

- **6.4 Fluxo de reivindicação de posse para o PSP doador com acesso indireto ao DICT**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1<br>PSP<br>diret|com<br>acesso<br>o ao DICT|Ação|PSP com acesso direto consulta periodicamente no DICT<br>a lista de reivindicações de posse com status “Aberto”<br>que se referem a chaves registradas pelo PSP doador ao|

<!-- page 44 -->

||||qual ele presta serviços, através da mensagem<br>“Reivindicação / Listar Reivindicação”.|
|---|---|---|---|
|2|PSP<br>com<br>acesso<br>direto ao DICT|Mensagem/<br>Comunicação|Ao identificar reivindicação de posse com status<br>“Aberto”, PSP com acesso direto envia mensagem<br>“Reivindicação / Receber Reivindicação” ao DICT e envia<br>comunicação ao PSP doador.|
|3|PSP doador|Comunicação|PSP doador recebe comunicação.|
|4|PSP doador|Comunicação|PSP doador notifica o usuário final, solicitando<br>confirmação da reivindicação ou validação da posse da<br>chave.<br>Caso o PSP doador receba comunicação do usuário até o<br>7º dia, ele avança para a etapa 10.<br>Caso o PSP do doador não receba comunicação do<br>usuário até o 7º dia, o PSP doador prossegue diretamente<br>para a etapa 15.|
|5|DICT|Mensagem|DICT recebe mensagem do PSP com acesso direto.|
|6|DICT|Ação|DICT muda status do pedido para “Aguardando<br>Resolução” e fica aguardando o recebimento de<br>informação sobre o processo de reivindicação de posse.|
|7|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|Usuário recebe notificação do PSP doador.|
|8|Usuário final que<br>registrou a chave<br>originalmente|Ação|Usuário pode validar a posse da chave ou confirmar a<br>reivindicação de posse.<br>O usuário tem até sete dias para isso.<br>Caso o usuário se manifeste até o 7º dia, ele avança para<br>a etapa 9.<br>Caso o usuário não se manifeste até o 7º dia, ele avança<br>diretamentepara a etapa 21.|
|9|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|Usuário envia comunicação ao PSP doador.<br>Caso a chave tenha sido validada, o processo é finalizado<br>para ele. O usuário permanece com a posse da chave.<br>Caso o processo de reivindicação tenha sido confirmado,<br>o processo é finalizado para ele. O usuário perde a posse<br>da chave.|
|10|PSP doador|Comunicação|PSP doador recebe comunicação do usuário.<br>Caso o usuário tenha confirmado a reivindicação de<br>posse, PSP doador avança para etapa 11.<br>Caso o usuário faça a validação ativa da posse da chave,<br>o PSP avança diretamentepara a etapa 12.|
|11|PSP doador|Ação|PSP doador exclui a chave de sua base interna.|

<!-- page 45 -->

|12|PSP doador|Comunicação|<sup>PSP doador envia comunicação para PSP com acesso</sup><br>direto.|
|---|---|---|---|
|13|PSP<br>com<br>acesso<br>direto ao DICT|Comunicação|PSP com acesso direto recebe comunicação.|
|14|PSP<br>com<br>acesso<br>direto ao DICT|Mensagem|PSP com acesso direto envia mensagem ao DICT.<br>Caso o usuário tenha confirmado a reivindicação, PSP<br>envia<br>mensagem<br>“Reivindicação<br>/<br>Confirmar<br>Reivindicação”, com motivo “A pedido do usuário”.<br>Caso o usuário tenha validado a posse da chave, PSP<br>envia<br>mensagem<br>“Reivindicação<br>/<br>Cancelar<br>Reivindicação”, por motivo de “Fraude”.<br>Em qualquer dos casos, o fluxo vai diretamente para a<br>etapa 19.|
|15|PSP doador|Ação|PSP doador exclui a chave de sua base interna.|
|16|PSP doador|Comunicação|PSP doador comunica o usuário sobre a exclusão da<br>chave e sobre a abertura de período adicional de sete<br>dias para que o usuário ainda possa validar a posse da<br>chave, cancelando o processo de reivindicação.<br>PSP doador também envia comunicação ao PSP com<br>acesso direto, informando a exclusão da chave de sua<br>base interna.|
|17|PSP<br>com<br>acesso<br>direto ao DICT|Comunicação|PSP com acesso direto recebe comunicação.|
|18|PSP<br>com<br>acesso<br>direto ao DICT||PSP com acesso direto envia mensagem ao DICT<br>informando a exclusão da chave da base interna do PSP<br>doador, através da mensagem “Reivindicação /<br>Confirmar Reivindicação”,com motivo “Padrão”.|
|19|DICT|Mensagem|DICT recebe mensagem do PSP com acesso direto.|
|20|DICT|Ação|Caso o usuário que registrou a chave originalmente tenha<br>se manifestado até o 7º dia, DICT continua o processo<br>(etapa 4 do fluxo de reivindicação de posse do PSP<br>reivindicador com acesso direto ao DICT).<br>Caso DICT receba a mensagem de confirmação da<br>reivindicação com motivo “Padrão”, DICT bloqueia a<br>chave e aguarda o fim do período de encerramento<br>(entre o 8º e o 14º dia). Durante esse período, DICT pode<br>receber<br>mensagem<br>com<br>o<br>cancelamento<br>da<br>reivindicação.<br>Caso receba a mensagem,DICT vaipara etapa 28.|

<!-- page 46 -->

||||Caso não receba, DICT continua o processo (etapa 4 do<br>fluxo de reivindicação de posse do PSP reivindicador com<br>acesso direto ao DICT).<br>O bloqueio significa que o DICT retornará a mensagem<br>“não registrado”, caso a chave em questão seja objeto de<br>alguma consulta.|
|---|---|---|---|
|21|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|Usuário recebe notificação do PSP doador.<br>Caso o usuário cancele a reivindicação entre o 8º e o 14º<br>dia, ele vai para a etapa 22.<br>Caso o usuário não cancele a reivindicação entre o 8º e o<br>14º dia,o fluxo é encerradopara ele.|
|22|Usuário final que<br>registrou a chave<br>originalmente|Ação|Usuário pode validar a posse da chave em até sete dias.<br>Caso a chave tenha sido validada, o processo é finalizado<br>para ele. Como a chave já terá sido excluída da base<br>interna e do DICT, o usuário que registrou a chave<br>originalmente deve registrar novamente sua chave, se<br>assim desejar.|
|23|Usuário final que<br>registrou a chave<br>originalmente|Comunicação|<sup>Usuário envia comunicação ao PSP doador, cancelando o</sup><br>processo de reivindicação de posse.|
|24|PSP doador|Comunicação|PSP doador recebe comunicação do usuário.|
|25|PSP doador|Comunicação|PSP doador envia comunicação ao PSP com acesso direto.|
|26|PSP<br>com<br>acesso<br>direto ao DICT|Comunicação|PSP com acesso direto recebe comunicação.|
|27|PSP<br>com<br>acesso<br>direto ao DICT|Mensagem|PSP com acesso direto envia mensagem ao DICT.<br>Caso o usuário tenha validado a posse da chave, PSP<br>envia<br>mensagem<br>“Reivindicação<br>/<br>Cancelar<br>Reivindicação”, por motivo de “Fraude”.|
||||DICT recebe a informação de cancelamento da|
|28|DICT|Mensagem|reivindicação de posse e continua o processo (etapa 6 do<br>fluxo de reivindicação de posse do PSP reivindicador com<br>acesso direto ao DICT).|

- **7 Fluxo de alteração dos dados vinculados à chave**

- **7.1 Fluxo de alteração dos dados vinculados à chave (participantes do Pix com acesso direto ao DICT)**

<!-- page 47 -->



<!-- page 48 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP reivindicador|Ação|Processo pode ser iniciado pelo usuário ou pelo próprio<br>PSP.|
|2|PSP reivindicador|Ação|Caso a alteração seja de nome completo, nome empresarial<br>ou nome de fantasia, PSP faz a validação dos dados<br>alterados com o cadastro do usuário na Receita Federal.|
|3|PSP reivindicador|Mensagem|PSP reivindicador envia pedido de alteração dos dados<br>(nome completo, nome empresarial, nome de fantasia,<br>agência ou agência e conta) vinculados à chave, através da<br>mensagem “Diretório/Atualizar Vínculo”.|
|4|DICT|Mensagem|DICT recebe o pedido de alteração dos dados encaminhado<br>pelo PSP reivindicador.|
|5|DICT|Ação|DICT verifica se a chave está cadastrada para o PSP e para<br>o usuário envolvidos. Caso o resultado seja negativo, o<br>pedido é rejeitado e segue-se à etapa 6.|
|6|DICT|Ação|Caso o DICT verifique que a chave é do PSP e do usuário<br>envolvidos, os dados vinculados à chave são alterados.|
|7|DICT|Mensagem|DICT informa a confirmação ou a rejeição do pedido de<br>alteração dos dados.|
|8|PSP reivindicador|Mensagem|PSP reivindicador recebe informação de confirmação ou de<br>rejeição do DICT.|
|9|PSP reivindicador|Ação|Após receber a informação de alteração dos dados<br>vinculados à chave, o PSP reivindicador atualiza sua base<br>interna com os novos dados da chave.|
|10|PSP reivindicador|Comunicação|PSP reivindicador informa o usuário final sobre o<br>cancelamento ou a confirmação do pedido de alteração dos<br>dados.|
|11|Usuário final|Comunicação|<sup>Usuário final recebe a informação de confirmação ou de</sup><br>cancelamento da alteração dos dados.|

- **7.2 Fluxo de alteração dos dados vinculados à chave (participantes do Pix com acesso indireto ao DICT)**

<!-- page 49 -->



<!-- page 50 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP reivindicador|Ação|Processo pode ser iniciado pelo usuário ou pelo próprio<br>PSP.|
|2|PSP reivindicador|Ação|Caso a alteração seja de nome completo, nome empresarial<br>ou nome de fantasia, PSP faz a validação cadastral do<br>usuário na Receita Federal.|
|3|PSP reivindicador|Comunicação|PSP reivindicador envia pedido de alteração dos dados<br>(nome completo, nome empresarial, nome de fantasia,<br>agência ou agência e conta)vinculados à chave.|
|4|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe pedido de alteração</sup><br>dos dados.|
|5|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto encaminha pedido de alteração dos<br>dados ao DICT através da mensagem “Diretório / Atualizar<br>Vínculo”.|

<!-- page 51 -->

|6|DICT|Mensagem|DICT recebe o pedido de alteração dos dados.|
|---|---|---|---|
|7|DICT|Ação|DICT verifica se o PSP com acesso direto pode enviar<br>solicitaçõespara o PSP reivindicador.|
|8|DICT|Ação|DICT verifica se a chave está cadastrada para o PSP<br>reivindicador e para o usuário envolvidos. Caso o resultado<br>seja negativo,opedido é rejeitado e segue-se à etapa 9.|
|9|DICT|Ação|Caso o DICT verifique que a chave é do PSP reivindicador e<br>do usuário envolvidos, os dados vinculados à chave são<br>alterados.|
|10|DICT|Mensagem|DICT informa a confirmação ou a rejeição do pedido de<br>alteração dos dados.|
|11|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT recebe informação de<br>confirmação ou de rejeição do pedido de alteração dos<br>dados.|
|12|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|PSP com acesso direto ao DICT encaminha informação de<br>confirmação ou de rejeição do pedido de alteração dos<br>dados.|
|13|PSP reivindicador|Comunicação|<sup>PSP reivindicador recebe informação de confirmação ou de</sup><br>rejeição.|
|14|PSP reivindicador|Ação|Após receber a informação de alteração dos dados<br>vinculados à chave, o PSP reivindicador atualiza sua base<br>interna com os novos dados da chave.|
|15|PSP reivindicador|Comunicação|PSP reivindicador informa o usuário final sobre o<br>cancelamento ou a confirmação do pedido de alteração dos<br>dados.|
|16|Usuário final|Comunicação|<sup>Usuário final recebe a informação de confirmação ou de</sup><br>cancelamento da alteração dos dados.|

### **7.3 Alteração dos dados vinculados à chave para correção de inconsistências**

Na hipótese de alteração dos dados vinculados à chave Pix independentemente de solicitação do usuário, o participante deve incluir na comunicação feita ao usuário os motivos da alteração.

## **8 Fluxo de consulta de chave**

O DICT retornará as seguintes informações após a consulta de uma chave (sempre que a chave estiver registrada):

- chave consultada;

- tipo da chave consultada;

- identificação (ISPB) do participante que registrou a chave consultada;

- número da agência vinculada à chave consultada (se houver);

- número da conta vinculada à chave consultada;

- tipo da conta vinculada à chave consultada;

- data de abertura da conta vinculada à chave consultada;

<!-- page 52 -->

- natureza jurídica do usuário que registrou a chave consultada;

- identificação (CPF ou CNPJ) do usuário que registrou a chave consultada;

- nome completo do usuário que registrou a chave consultada, podendo, a critério do usuário final, ser o nome civil ou o nome social, conforme registrados no CPF, caso a chave consultada esteja vinculada a um usuário pessoa física;

- nome empresarial do usuário que registrou a chave consultada, conforme registrado no CNPJ, caso a chave consultada esteja vinculada a um usuário pessoa jurídica;

- título do estabelecimento (nome de fantasia) do usuário que registrou a chave consultada, se registrado no CNPJ, caso a chave consultada esteja vinculada a um usuário pessoa jurídica;

- data de registro da chave consultada no DICT;

- data de registro da chave consultada no participante atual vinculado à chave;

- data de abertura da portabilidade ou da reivindicação de posse da data consultada, caso alguma dessas operações esteja aberta no momento da consulta da chave.

Além dos dados acima, o participante poderá informar, através do parâmetro opcional _includeStatistics,_ se as informações de segurança da chave deverão ser inseridas na resposta do DICT. Caso o parâmetro seja omitido, apenas os dados cadastrais vinculados à chave serão retornados.

O detalhamento das informações de segurança está disponível na seção 18.

### **8.1 Dados de chave permitidos na exibição ao usuário**

Das informações retornadas pelo DICT na consulta de chave, apenas algumas podem ser disponibilizadas ao usuário que faz a consulta, seja por meio do aplicativo, do _internet banking_ , dos sistemas internos ou da API do PSP:

   - nome completo ou nome empresarial<sup>6</sup> do usuário que registrou a chave consultada;

   - título do estabelecimento (nome fantasia) do usuário que registrou a chave consultada, caso esteja vinculada a um usuário pessoa jurídica;

   - CPF mascarado (exemplo: ***.777.888-**) ou CNPJ do usuário que registrou a chave consultada;

   - chave consultada;

   - nome do PSP do recebedor (opcional).

- **8.2 Fluxo de consulta para o participante do Pix com acesso direto ao DICT**

> 6 No caso de aplicativo de usuário pessoa natural, conforme determina o manual de Requisitos Mínimos para a Experiência do Usuário, o nome empresarial somente pode ser disponibilizado caso o nome de fantasia não esteja registrado na chave Pix

<!-- page 53 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuáriopagador|Ação|Usuáriopagador acessa seu canal de atendimento.|
|2|Usuário pagador|Ação|Usuário pagador insere, manualmente ou através da leitura<br>de um QR Code, os dados da chave, que podem<br>corresponder a qualquer um dos cinco tipos existentes, do<br>usuário recebedor.|
|3|Usuáriopagador|Comunicação|Usuáriopagador encaminha solicitação a seu PSP.|
|4|PSP do usuário<br>pagador|Comunicação|PSP do usuário pagador recebe solicitação.|
|5|PSP do usuário<br>pagador|Ação|PSP verifica se a chave está cadastrada em sua base interna.|
|6|PSP do usuário<br>pagador|Ação|Caso a chave esteja cadastrada em sua base interna, o PSP<br>cria mensagem de resposta. Após, segue-se direto para a<br>etapa 15.|
|7|PSP do usuário<br>pagador|Mensagem|Caso a chave não esteja cadastrada em sua base interna, o<br>PSP do usuário pagador envia mensagem de consulta ao<br>DICT, na qual deve informar, além da chave Pix, o<br>identificador único da transação que será utilizado na<br>mensagem de liquidação. Esse identificador único<br>corresponde ao campo_EndToEndId_, que é um campo<br>obrigatório da mensagem de liquidação PACS.008. Ele|

<!-- page 54 -->

||||deverá ser gerado pelo PSP e transmitido durante a<br>operação de consulta e novamente na PACS.008. Outra<br>informação que deverá ser enviada é o identificador do<br>usuário pagador (seu CPF ou CNPJ). A mensagem de<br>consulta é “Diretório/Consultar Vínculo”.|
|---|---|---|---|
|8|DICT|Mensagem|DICT recebe mensagem com solicitação de consulta.|
|9|DICT|Ação|DICT verifica se a instituição é autorizada a realizar<br>consultas.|
|10|DICT|Ação|DICT verifica se a chave está registrada.<br>Caso o PSP do pagador seja o mesmo PSP vinculado à<br>chave, o DICT irá rejeitar a consulta e retornar mensagem<br>de erro.|
|11|DICT|Ação|Caso a chave esteja registrada, DICT cria mensagem de<br>resposta, que deve conter todos os dados vinculados à<br>chave.|
|12|DICT|Ação|Caso a chave não esteja registrada, DICT cria mensagem<br>informando a inexistência da chave consultada.|
|13|DICT|Mensagem|DICT envia mensagem de resposta à consulta.|
|14|<sup>PSP do usuário</sup><br>pagador|Mensagem|PSP do usuário pagador recebe mensagem com a resposta<br>à consulta.|
|15|<sup>PSP do usuário</sup><br>pagador|Comunicação|PSP do usuário pagador encaminha resposta à consulta<br>para o usuário final.<br>O número de inscrição no CPF, caso presente na resposta,<br>deve ser disponibilizado no formato ***.111.111-**<br>(substitui os números do início e do fimpor asteriscos).|
|16|Usuário pagador|Comunicação|<sup>Usuário pagador recebe mensagem de resposta à sua</sup><br>consulta.|

**8.3 Fluxo de consulta para o participante do Pix com acesso indireto ao DICT**

<!-- page 55 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuáriopagador|Ação|Usuáriopagador acessa seu canal de atendimento.|
|2|Usuário pagador|Ação|Usuário pagador insere, manualmente ou através da leitura<br>de um QR Code, os dados da chave, que podem<br>corresponder a qualquer um dos cinco tipos existentes, do<br>usuário recebedor.|
|3|Usuáriopagador|Comunicação|Usuáriopagador encaminha solicitação a seu PSP.|
|4|PSP do usuário<br>pagador|Comunicação|PSP do usuário pagador recebe solicitação.|
|5|PSP do usuário<br>pagador|Ação|PSP verifica se a chave está cadastrada em sua base interna.|
|6|PSP do usuário<br>pagador|Ação|Caso a chave esteja cadastrada em sua base interna, o PSP<br>cria mensagem de resposta. Após, segue-se direto para a<br>etapa 21.|

<!-- page 56 -->

|7|PSP do usuário<br>pagador|Comunicação|Caso a chave não esteja cadastrada em sua base interna, o<br>PSP do usuário pagador envia comunicação ao PSP com<br>acesso direto, solicitando consulta ao DICT.|
|---|---|---|---|
|8|PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto recebe comunicação com a</sup><br>solicitação de consulta.|
|9|PSP com acesso<br>direto ao DICT|Ação|PSP com acesso direto ao DICT verifica se a chave está<br>cadastrada em sua base interna.|
|10|<sup>PSP com acesso</sup><br>direto ao DICT|Ação|Caso a chave esteja cadastrada em sua base interna, segue-<br>se diretopara a etapa 19.|
|11|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|Caso a chave não esteja cadastrada em sua base interna,<br>PSP com acesso direto ao DICT encaminha mensagem com<br>solicitação de consulta ao DICT. A mensagem deve conter,<br>além da chave Pix, o identificador único da transação que<br>será utilizado na mensagem de liquidação. Esse<br>identificador único corresponde ao campo_EndToEndId_,<br>que é um campo obrigatório da mensagem de liquidação<br>PACS.008. Ele deverá ser gerado pelo PSP e transmitido<br>durante a operação de consulta e novamente na PACS.008.<br>Outra informação que deverá ser enviada é o identificador<br>do usuário pagador (seu CPF ou CNPJ). A mensagem de<br>consulta é “Diretório/Consultar Vínculo”.|
|12|DICT|Mensagem|DICT recebe mensagem com solicitação de consulta.|
|13|DICT|Ação|DICT verifica se a instituição é autorizada a realizar<br>consultas. O DICT deve também verificar se o PSP com<br>acesso direto tem autorização para consultar chaves para o<br>PSP com acesso indireto.|
|14|DICT|Ação|DICT verifica se a chave está registrada.<br>Caso o PSP do pagador seja o mesmo PSP vinculado à<br>chave, o DICT irá rejeitar a consulta e retornar mensagem<br>de erro.|
|15|DICT|Ação|Caso a chave esteja registrada, DICT cria mensagem de<br>resposta, que deve conter todos os dados vinculados à<br>chave.|
|16|DICT|Ação|Caso a chave não esteja registrada, DICT cria mensagem<br>informando a inexistência da chave consultada.|
|17|DICT|Mensagem|DICT envia mensagem de resposta à consulta.|
|18|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto ao DICT recebe resposta da consulta.|
|19|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT comunica ao PSP do usuário</sup><br>pagador a resposta da consulta.|
|20|<sup>PSP do usuário</sup><br>pagador|Comunicação|<sup>PSP do usuário pagador recebe comunicação sobre a</sup><br>resposta à consulta.|
|21|<sup>PSP do usuário</sup><br>pagador|Comunicação|<sup>PSP do usuário pagador encaminha resposta à consulta</sup><br>para o usuário final.|

<!-- page 57 -->

O número de inscrição no CPF, caso presente na resposta, deve ser disponibilizado no formato ***.111.111-** <u>(substitui os números do início e do fim por asteriscos).</u> 22 Usuário pagador Comunicação<sup>Usuário pagador recebe mensagem de resposta à sua</sup> consulta.

- **8.4 Fluxo de consulta para o participante do Pix que atua como prestador de serviço de iniciação de transação de pagamento, com acesso direto ao DICT**

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuário pagador|Ação|Usuário pagador acessa interface do participante que<br>presta serviço de iniciação de transação depagamento.|
|2|Usuário pagador|Ação|Usuário pagador insere, manualmente ou através da leitura<br>de um QR Code, os dados da chave, que podem<br>corresponder a qualquer um dos cinco tipos existentes, do<br>usuário recebedor.|
|3|Usuáriopagador|Comunicação|Usuáriopagador encaminha solicitação.|
|4|Prestador de serviço<br>de iniciação|Comunicação|Prestador de serviço de iniciação recebe solicitação.|
|5|Prestador de serviço<br>de iniciação|Mensagem|Prestador de serviço de iniciação envia mensagem de<br>consulta ao DICT, na qual deve informar a chave Pix do<br>usuário recebedor. Além da chave Pix, o prestador de<br>serviço de iniciação deve informar o identificador único da<br>transação que será utilizado na mensagem de liquidação.<br>Esse<br>identificador<br>único<br>corresponde<br>ao<br>campo|

<!-- page 58 -->

||||_EndToEndId_, que é um campo obrigatório da mensagem de<br>liquidação PACS.008. Ele deverá ser gerado pelo prestador<br>de serviço de iniciação, enviado ao DICT na operação de<br>consulta e transmitido pelo PSP do pagador na PACS.008<br>enviada ao SPI. Outra informação que deverá ser enviada é<br>o identificador do usuário pagador (seu CPF ou CNPJ). A<br>mensagem de consulta é “Diretório / Consultar Vínculo”.<br>Participantes iniciadores deverão se identificar, na<br>mensagem de consulta, por meio dos oito primeiros dígitos<br>de seu CNPJ(campo_PI-RequestingParticipant_).|
|---|---|---|---|
|6|DICT|Mensagem|DICT recebe mensagem com solicitação de consulta.|
|7|DICT|Ação|DICT verifica se a instituição é autorizada a realizar<br>consultas.|
|8|DICT|Ação|DICT verifica se a chave está registrada.|
|9|DICT|Ação|Caso a chave esteja registrada, DICT cria mensagem de<br>resposta, que deve conter todos os dados vinculados à<br>chave.|
|10|DICT|Ação|Caso a chave não esteja registrada, DICT cria mensagem<br>informando a inexistência da chave consultada.|
|11|DICT|Mensagem|DICT envia mensagem de resposta à consulta.|
|12|<sup>Prestador de serviço</sup><br>de iniciação|Mensagem|Prestador de serviço de iniciação recebe mensagem com a<br>resposta à consulta.|
|13|<sup>Prestador de serviço</sup><br>de iniciação|Comunicação|Prestador de serviço de iniciação encaminha resposta à<br>consulta para o usuário final.<br>O número de inscrição no CPF, caso presente na resposta,<br>deve ser disponibilizado no formato ***.111.111-**<br>(substitui os números do início e do fimpor asteriscos).|
|14|Usuário pagador|Comunicação|<sup>Usuário pagador recebe mensagem de resposta à sua</sup><br>consulta.|

- **8.5 Fluxo de consulta para o participante do Pix que atua como prestador de serviço de iniciação de transação de pagamento, com acesso indireto ao DICT**

<!-- page 59 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuário pagador|Ação|Usuário pagador acessa interface do participante que<br>presta serviço de iniciação de transação depagamento.|
|2|Usuário pagador|Ação|Usuário pagador insere, manualmente ou através da leitura<br>de um QR Code, os dados da chave, que podem<br>corresponder a qualquer um dos cinco tipos existentes, do<br>usuário recebedor.|
|3|Usuáriopagador|Comunicação|Usuáriopagador encaminha solicitação.|
|4|Prestador de serviço<br>de iniciação|Comunicação|Prestador de serviço de iniciação recebe solicitação.|
|5|Prestador de serviço<br>de iniciação|Comunicação|Prestador de serviço de iniciação envia comunicação ao PSP<br>com acesso direto, solicitando consulta ao DICT. Além da<br>chave Pix, o prestador de serviço de iniciação deve informar<br>o identificador único da transação que será utilizado na<br>mensagem de liquidação. Esse identificador único<br>corresponde ao campo_EndToEndId_, que é um campo<br>obrigatório da mensagem de liquidação PACS.008. Ele<br>deverá sergeradopeloprestador de serviço de iniciação,|

<!-- page 60 -->

||||enviado ao DICT pelo PSP com acesso direto na operação|
|---|---|---|---|
||||de consulta e transmitido pelo PSP do pagador na PACS.008<br>enviada ao SPI. Outra informação que deverá ser enviada é<br>o identificador do usuáriopagador(seu CPF ou CNPJ).|
|6|PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto recebe comunicação com a</sup><br>solicitação de consulta.|
|7|PSP com acesso<br>direto ao DICT|Ação|PSP com acesso direto ao DICT verifica se a chave está<br>cadastrada em sua base interna.|
|8|PSP com acesso<br>direto ao DICT|Ação|Caso a chave esteja cadastrada em sua base interna, segue-<br>se direto para a etapa 17.|
|9|PSP com acesso<br>direto ao DICT|Mensagem|Caso a chave não esteja cadastrada em sua base interna,<br>PSP com acesso direto ao DICT encaminha mensagem com<br>solicitação de consulta. A mensagem de consulta é<br>“Diretório / Consultar Vínculo”.<br>Participantes iniciadores deverão ser identificados, na<br>mensagem de consulta, por meio dos oito primeiros dígitos<br>de seu CNPJ(campo_PI-RequestingParticipant_).|
|10<br>11|DICT<br>DICT|Mensagem<br>Ação|DICT recebe mensagem com solicitação de consulta.<br>DICT verifica se a instituição é autorizada a realizar<br>consultas. O DICT deve também verificar se o PSP com<br>acesso direto tem autorização para consultar chaves para o<br>prestador de serviço de iniciação.|
|12|DICT|Ação|DICT verifica se a chave está registrada.|
|13|DICT|Ação|Caso a chave esteja registrada, DICT cria mensagem de<br>resposta, que deve conter todos os dados vinculados à<br>chave.|
|14|DICT|Ação|Caso a chave não esteja registrada, DICT cria mensagem<br>informando a inexistência da chave consultada.|
|15|DICT|Mensagem|DICT envia mensagem de resposta à consulta.|
|16|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto recebe mensagem com a resposta à<br>consulta.|
|17|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto comunica ao prestador de serviço de</sup><br>iniciação a resposta da consulta.|
|18|<sup>Prestador de serviço</sup><br>de iniciação|Comunicação|<sup>Prestador de serviço de iniciação recebe comunicação</sup><br>sobre a resposta à consulta.|
|19|<sup>Prestador de serviço</sup><br>de iniciação|Comunicação|Prestador de serviço de iniciação encaminha resposta à<br>consulta para o usuário final.<br>O número de inscrição no CPF, caso presente na resposta,<br>deve ser disponibilizado no formato ***.111.111-**<br>(substitui os números do início e do fimpor asteriscos).|
|20|Usuário pagador|Comunicação|<sup>Usuário pagador recebe mensagem de resposta à sua</sup><br>consulta.|

<!-- page 61 -->

## **9 Fluxo de verificação de sincronismo**

O processo de verificação de sincronismo apoia-se em dois conceitos: identificador de conteúdo ( _content identifier_ ou CID) e verificador de sincronismo ( _VSync_ ).

CID é um número único de 256 bits gerado a partir de um _hash_ do estado da chave (chave junto com as informações vinculadas a ela). Sua regra de criação está especificada na API do DICT.

Usando a regra de formação, o CID é calculado de forma independente do lado do participante do Pix e do DICT. O participante do Pix deverá armazenar esse número na sua base de dados interna, preferencialmente de forma indexada, pois o processo de verificação de sincronismo será baseado nele. A utilização do CID permite: (i) a comparação simplificada entre dois registros, uma vez que é mais simples comparar dois números do que duas chaves com diversos atributos; (ii) a possibilidade de verificação interna da integridade de cada registro de chave, permitindo identificar uma mudança feita diretamente sobre um atributo sem a atualização do CID; e (iii) a possibilidade de gerar o _VSync_ de forma otimizada.

O _VSync_ é o resultado da aplicação de uma função _XOR_ (‘ou’ exclusivo) num conjunto de CIDs. Como os CIDs são únicos, aleatórios e suficientemente grandes, a operação de _XOR_ entre CIDs mantém a chance de colisão dos próprios CIDs (infinitesimalmente pequena). Assim, é possível garantir que, se o _VSync_ gerado pelo DICT e pelo participante do Pix forem o mesmo, o conjunto de CIDs é o mesmo e ambos possuem as mesmas chaves com os mesmos atributos. Cada participante deverá manter cinco _VSyncs_ , um para cada conjunto de CIDs por tipo de chave (CPF, CNPJ, número de telefone celular, e-mail e chave aleatória).

O PSP pode verificar o sincronismo entre a sua base e o DICT utilizando as seguintes funcionalidades: (i) a verificação de sincronismo do _VSync_ ; (ii) o log de alterações de chaves do participante; e (iii) o arquivo de CIDs registrados no DICT.

Para a verificação de sincronismo do _VSync_ , o PSP deverá informar os _VSyncs_ de cada tipo de chave. O DICT responderá se o conjunto está síncrono ou não. Caso a verificação de sincronismo falhe, o PSP deverá tomar ações para correção das divergências. Após as correções, o PSP deve enviar novamente o _VSync_ .

O processo de verificação de sincronismo pode ser mais simples se for realizado fora da janela obrigatória de disponibilização de registro, de exclusão, de alteração, de portabilidade e de reivindicação de posse. Assim, o participante pode suspender temporariamente essas funcionalidades, realizar o cálculo do _VSync_ e atuar para corrigir eventuais divergências, sem se preocupar com alterações concorrentes no conjunto de CIDs.

O participante do Pix também pode acompanhar o log de alteração de chaves. O log mostra os CIDs que estão sendo registrados e excluídos do DICT, a partir das operações realizadas pelo participante. Assim, é recomendado ao participante construir um mecanismo de acompanhamento do log, garantindo que sua base esteja continuamente síncrona com o DICT.

Por fim, caso seja necessária uma reconciliação completa, é possível fazer a verificação individual de chaves do participante, solicitando um arquivo com os CIDs registrados no DICT. Esse arquivo contém

<!-- page 62 -->

os CIDs de todas as chaves ativas, sem nenhuma informação adicional, visando simplificar o armazenamento e a distribuição desse arquivo, do ponto de vista de segurança. Assim, o participante deve buscar os CIDs armazenados em sua base interna e verificar se existe a mesma entrada listada no arquivo.

A partir do batimento do arquivo com a base interna do participante, poderá haver divergências de dois tipos: (i) CIDs que existem somente no arquivo (e não na base do participante); e (ii) CIDs que existem somente no participante (e não no arquivo).

É recomendado aos participantes manter, do seu lado, o registro de todos os CIDs já gerados, associados à chave envolvida na operação. Isso permitirá identificar, nos casos de divergências, qual chave a originou. Caso não localize o CID em sua base, o participante ainda poderá realizar uma consulta a partir do CID e receber os dados vinculados à chave como resposta.

Qualquer modificação necessária em decorrência do processo de verificação de sincronismo deve ser realizada:

- para chaves registradas somente no DICT, e não no participante, a chave deve ser incluída na base do participante com os mesmos atributos registrado no DICT;

- para chaves registradas somente no participante, e não no DICT, a chave deve ser removida da base do participante; e

- para chaves registradas em ambas as bases, mas com valores divergentes, deve haver correção dos valores na base do participante, exatamente como consta na base do DICT.

O DICT disponibiliza o motivo “reconciliação” para quando for necessária a atualização de informações por erros nos processos do participante, por exemplo ao inserir os dados da conta incorretamente. As outras alterações devem, sempre que possível, usar os motivos relacionados ao fato que gerou a perda de sincronia.

É importante ressaltar que, ao término das correções, o participante deve gerar novamente o _VSync_ e enviá-lo ao DICT para confirmar o sincronismo. Caso as bases ainda estejam divergentes, o participante deve reiniciar o processo de reconciliação.

### **9.1 Verificação de** **_VSync_ (participante do Pix com acesso direto ao DICT)**

<!-- page 63 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP com acesso<br>direto ao DICT|Ação|PSP acessa canal de comunicação com o DICT.|
|2|PSP com acesso<br>direto ao DICT|Mensagem|PSP envia ao DICT os verificadores de sincronismo de cada<br>tipo de chave registrada em sua base interna através de<br>mensagens “Reconciliação/Verificar Sincronismo”.|
|3|DICT|Mensagem|DICT recebe mensagem com os verificadores de<br>sincronismo do PSP com acesso direto.|
|4|DICT|Ação|DICT identifica os verificadores de sincronismo gerados<br>para cada tipo de chave do PSP. Os verificadores do DICT<br>são então comparados com os verificadores do PSP.|
|5|DICT|Mensagem|DICT envia resposta de confere (OK) ou não confere (NOK)<br>por tipo de chave ao PSP com acesso direto.|
|6|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto recebe resposta de conferência por<br>tipo de chave.|

**9.2 Verificação de** **_VSync_ (participante do Pix com acesso indireto ao DICT)**

<!-- page 64 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP com acesso<br>indireto ao DICT|Ação|PSP sem acesso direto acessa canal de comunicação com o<br>PSP com acesso direto ao DICT.|
|2|PSP com acesso<br>indireto ao DICT|Comunicação|PSP sem acesso direto envia ao PSP com acesso direto os<br>verificadores de sincronismo de cada tipo de chave<br>registrada em sua base interna.|
|3|PSP com acesso<br>direto ao DICT|Comunicação|<sup>PSP com acesso direto ao DICT recebe os verificadores de</sup><br>sincronismo do PSP sem acesso direto.|
|4|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto encaminha mensagem ao DICT com<br>os verificadores de sincronismo do PSP com acesso indireto|

<!-- page 65 -->

||||através<br>de<br>mensagens<br>“Reconciliação<br>/<br>Verificar<br>Sincronismo”.|
|---|---|---|---|
|5|DICT|Mensagem|DICT recebe mensagem com os verificadores de<br>sincronismo do PSP com acesso indireto.|
|6|DICT|Ação|DICT verifica se o PSP com acesso direto tem autorização<br>para encaminhar solicitações para o PSP com acesso<br>indireto.|
|7|DICT|Ação|DICT identifica os verificadores de sincronismo gerados<br>para cada tipo de chave do PSP com acesso indireto. Os<br>verificadores do DICT são então comparados com os<br>verificadores desse PSP.|
|8|DICT|Mensagem|DICT envia resposta de confere (OK) ou não confere (NOK)<br>por tipo de chave ao PSP com acesso direto.|
|9|PSP com acesso<br>direto ao DICT|Mensagem|PSP com acesso direto recebe resposta de conferência do<br>DICT.|
|10|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto encaminha resposta de conferência</sup><br>ao PSP com acesso indireto.|
|11|<sup>PSP com acesso</sup><br>indireto ao DICT|Comunicação|<sup>PSP com acesso indireto recebe resposta de conferência</sup><br>por tipo de chave.|

### **9.3 Lista de CIDs**

Para obtenção da lista de CIDs, é necessário que o participante faça o pedido para um tipo específico de chave. Assim, sob demanda, o DICT gera a lista de CIDs de determinado tipo que estejam registrados pelo participante solicitante.

A lista de CIDS é gerada de forma assíncrona. O participante com acesso direto faz a solicitação e o DICT inicia o processo de geração, retornando um ID ao participante. O participante deve consultar o DICT periodicamente para verificar o status da geração da lista. Assim que o processo é concluído, o DICT altera o status da solicitação e disponibiliza o nome do arquivo e a url para realização do _download_ . O _download_ deverá ser feito via conexão HTTPS em um serviço provido no ambiente da Rede do Sistema Financeiro Nacional (RSFN).

#### _9.3.1 Participante do Pix com acesso direto_

<!-- page 66 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|<sup>PSP com acesso</sup><br>direto ao DICT|Ação|PSP acessa canal de comunicação com o DICT.|
|2|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP solicita lista de suas chaves, por tipo específico, através<br>da mensagem “Reconciliação / Criar Arquivo de CIDs”.|
|3|DICT|Mensagem|DICT recebe mensagem com a solicitação.|
|4|DICT|Ação|DICT gera lista com as chaves de tipo específico do PSP com<br>acesso direto.|
|5|DICT|Ação|DICT altera o status da solicitação e disponibiliza o nome do<br>arquivogerado e a_url_ para realização do_download_.|
|6|<sup>PSP com acesso</sup><br>direto ao DICT|Ação|PSP com acesso direto identifica mudança no status e nome<br>do arquivo com lista de CIDs através da mensagem<br>“Reconciliação / Consultar Arquivo de CIDs”. PSP faz o<br>downloadpor meio da_url_informada.|

_9.3.2 Participante do Pix com acesso indireto_

<!-- page 67 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|<sup>PSP com acesso</sup><br>indireto ao DICT|Ação|PSP com acesso indireto acessa canal de comunicação com<br>o PSP com acesso direto ao DICT.|
|2|<sup>PSP com acesso</sup><br>indireto ao DICT|Comunicação|<sup>PSP com acesso indireto solicita lista de suas chaves, por</sup><br>tipo específico.|
|3|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto recebe solicitação do PSP com</sup><br>acesso indireto.|
|4|<sup>PSP com acesso</sup><br>direto ao DICT|Mensagem|PSP com acesso direto encaminha solicitação para o DICT<br>através da mensagem “Reconciliação / Criar Arquivo de<br>CIDs”.|
|5|DICT|Mensagem|DICT recebe mensagem com a solicitação.|

<!-- page 68 -->

|6|DICT|Ação|DICT verifica se o PSP com acesso direto tem autorização<br>para encaminhar solicitações para o PSP com acesso<br>indireto.|
|---|---|---|---|
|7|DICT|Ação|DICT gera lista com as chaves de tipo específico do PSP com<br>acesso indireto.|
|8|DICT|Ação|DICT altera o status da solicitação e disponibiliza o nome do<br>arquivogerado e a_url_ para realização do_download_.|
|9|<sup>PSP com acesso</sup><br>direto ao DICT|Ação|PSP com acesso direto identifica mudança no status e nome<br>do arquivo com lista de CIDs através da mensagem<br>“Reconciliação / Consultar Arquivo de CIDs”. PSP faz o<br>downloadpor meio da_url_informada.|
|10|<sup>PSP com acesso</sup><br>direto ao DICT|Comunicação|<sup>PSP com acesso direto encaminha lista de chaves de tipo</sup><br>específico ao PSP com acesso indireto.|
|11|<sup>PSP com acesso</sup><br>indireto ao DICT|Comunicação|<sup>PSP com acesso indireto recebe lista de chaves de tipo</sup><br>específico.|

## **10 Fluxo de notificação de infração**

A notificação de infração deve ser feita exclusivamente para transações Pix com fundada suspeita de fraude<sup>7</sup> . Ela não pode ser feita para transações realizadas no âmbito de outros arranjos de pagamento.

Na API do DICT, a notificação de infração pode ser criada por meio de dois _endpoints_ distintos: “Criar Recuperação de Valores” ( _createFundsRecovery_ ) e “Criar Marcação de Fraude” ( _createFraudMarker_ ).

No _endpoint_ “marcação de fraude transacional” devem ser notificadas as infrações que têm como objetivo único e exclusivo marcar CPFs, CNPJs e chaves de usuários envolvidos em fraudes relacionadas a transações Pix e que sejam clientes do próprio participante que criar a marcação.

No _endpoint_ “Recuperação de Valores”, a notificação de infração para solicitação de devolução é aberta automaticamente pelo DICT. Este fluxo é parte do macroprocesso descrito na seção 20 - Fluxo de Recuperação de Valores.

### **10.1 Notificação de infração para solicitação de devolução**

Todas as notificações de infração criadas no escopo da Recuperação de Valores são do tipo “solicitação de devolução”. Isso se aplica inclusive no caso de Recuperação de Valores aberta para uma transação

> 7 Para fins de notificação de infração, considera-se fraude qualquer transação Pix que (i) tenha sido iniciada ou autorizada, inclusive no âmbito do Pix Automático, pelo usuário pagador em decorrência de golpe/estelionato (incluindo-se golpes de engenharia social); (ii) tenha sido iniciada sem que o usuário pagador tenha autorizado a transação por meio de autenticação digital; (iii) tenha sido iniciada por terceiro que teve acesso ao instrumento de iniciação da transação e conseguiu autenticar e autorizar a transação, mas que não é reconhecida pelo usuário pagador; ou (iv) tenha sido iniciada pelo usuário pagador mediante coerção ou extorsão.

<!-- page 69 -->

de devolução, quando há uma suspeita de fraude sobre o usuário pagador que havia solicitado originalmente a devolução.

Uma notificação de infração para solicitação de devolução pode ter os seguintes estados no DICT:

- aberta: a notificação de infração foi aberta pelo PSP;

- recebida: a notificação de infração foi recebida pelo PSP;

- analisada/concluída/fechada: a notificação de infração foi analisada pelo PSP que a recebeu e o resultado dessa análise está disponível; ou

- cancelada: o PSP que abriu a notificação pode cancelar a notificação a qualquer tempo, inclusive após ela já ter sido analisada. As notificações de infração associadas a uma Recuperação de Valores não podem ser canceladas individualmente, apenas por meio do cancelamento da Recuperação de Valores, conforme a seção 20, Recuperação de Valores. A notificação de infração será cancelada automaticamente pelo DICT caso a NI de uma camada anterior seja rejeitada, de modo que deixe de existir conexão entre a o recebedor da transação em análise e o pagador da transação raiz.

Uma notificação de infração para solicitação de devolução é aberta automaticamente pelo DICT a partir da instauração de uma Recuperação de Valores pelo PSP do pagador e deve ser fechada pelo PSP do recebedor da transação. Esse tipo de notificação é usado nos casos em que o PSP do pagador deseja recuperar os valores de uma transação Pix com fundada suspeita de fraude. No momento da criação de uma notificação desse tipo, o DICT associa a transação a que se refere a notificação através do campo _TransactionId_ . Isso vale tanto no caso da transação raiz quanto no das transações subsequentes identificadas na etapa de rastreamento. Adicionalmente, quando aplicável, uma transação de devolução (pacs.004) pode ser informada na abertura da Recuperação de Valores, identificada pelo seu _RtrId_ .

A notificação de infração para solicitação de devolução contém os seguintes campos, cujas informações são automaticamente atribuídas pelo DICT a partir das informações inseridas pelo PSP do pagador na abertura da Recuperação de Valores:

|**Campo**|**Obrigatório ou**<br>**Facultativo**|**Descrição**|
|---|---|---|
|Motivo para abertura da<br>notificação (_Reason_)|Obrigatório|Domínio:<br>• solicitação de devolução<br>(_refund_request_)|
|_EndToEndID_ou_RtrId_<br>(_TransactionId_)|Obrigatório|Identificador da transação de<br>pagamento (_EndToEndID_) ou<br>identificador da transação de<br>devolução(_RtrId_)|
|Causa da fraude<br>(_SituationType_)|Obrigatório|Domínios:<br>• golpe/estelionato (_scam_)<br>• transação não autorizada<br>(_account_takeover_)<br>• crime de coerção (_coercion_)<br>• acesso e autorização fraudulenta<br>(_fraudulent_access_)|

<!-- page 70 -->

|||• outros (_other_)|
|---|---|---|
|E-mail de contato<br>(_Email_)|Facultativo|Na notificação de infração da transação<br>raiz, o e-mail será o mesmo informado<br>na Recuperação de Valores. Nas<br>notificações de infração das transações<br>subsequentes este campo ficará vazio.<br>(*)|
|Telefone de contato<br>(_Phone_)|Facultativo|Na notificação de infração da transação<br>raiz, o telefone de contato será o<br>mesmo informado da Recuperação de<br>Valores. Nas notificações de infração<br>das transações subsequentes este<br>campo ficará vazio.<sup>(*)</sup>|
|Comentários (_ReportDetails_)|Obrigatório, caso<br>_SituationType_= “_other_”|A notificação de infração da transação<br>raiz terá o mesmo conteúdo informado<br>na Recuperação de Valores. Para as<br>notificações de infração de transações<br>subsequentes este campo será<br>preenchido com uma mensagem<br>padrão orientando o PSP a consultar a<br>informação na Recuperação de Valores.|
|Profundidade no grafo<br>(_TransactionDepth_)|Obrigatório|Nível da camada do grafo de<br>rastreamento no qual se encontra a<br>transação vinculada à notificação de<br>infração.<br>A notificação de infração da transação<br>raiz tem profundidade 1.<br>As notificações de infração das<br>transações identificadas na segunda<br>camada têm profundidade 2, e assim<br>sucessivamente.<sup>(**)</sup>|

(*) Para notificações de infração de transações subsequentes deve-se consultar as informações de contato constantes da Recuperação de Valores.

(**) As notificações de infração geradas antes dessa alteração serão atualizadas seguindo a mesma regra, e as que não estiverem vinculadas a uma Recuperação de Valores receberão o valor 1.

Os domínios do campo “ _SituationType_ ” devem ser usados conforme explicado a seguir:

- _scam_ : transação que tenha sido iniciada pelo usuário pagador em decorrência de golpe/estelionato (golpes de engenharia social, de falso intermediário, de falso vendedor, etc.);

- _account_takeover_ : transação que tenha sido iniciada sem que o usuário pagador tenha autorizado a transação por meio de autenticação digital (transação iniciada por terceiro sem o uso de autenticação digital);

- _coercion_ : transação que tenha sido iniciada pelo usuário pagador mediante coerção ou extorsão (sequestro relâmpago, sequestro falso de conhecido etc.);

- _fraudulent_access_ : transação que tenha sido iniciada por terceiro que teve acesso à interface de iniciação da transação e conseguiu autenticar e autorizar a transação, mas que não é reconhecida pelo usuário pagador (golpes de engenharia social, como o do falso funcionário,

<!-- page 71 -->

que obtêm a senha do usuário pagador e iniciam transações autenticadas com senha obtida dessa forma); e

- _other_ : qualquer caso que não se encaixe de forma apropriada nos quatro casos anteriores.

Uma notificação de infração pode ser aberta e ser aceita inclusive nos casos em que o usuário recebedor atua como intermediário de pagamentos<sup>8</sup> e o destinatário final da transação não é necessariamente esse intermediário.

Ao enviar mensagem para o DICT para fechar uma notificação de infração para solicitação de devolução, o PSP do recebedor (ou o PSP com acesso direto ao DICT, ou o PSP do pagador, conforme o caso) deve informar os seguintes campos:

|**Campo**|**Obrigatório ou**<br>**Facultativo**|**Descrição**|
|---|---|---|
|Resultado da análise<br>(_AnalysisResult_)|Obrigatório|Possíveis resultados:<br>• aceita (_agreed_); ou<br>• rejeitada (_disagreed_)|
|Tipo da fraude<br>(_FraudType_)|Obrigatório, caso<br>_AnalysisResult_= “_agreed_”|Domínios:<br>• falsidade ideológica, ou seja, o fraudador<br>abriu a conta usada para aplicar a fraude<br>usando documentos de outra pessoa<br>(_application_fraud_)<br>• conta-laranja, ou seja, a conta usada para<br>receber recursos de fraude foi aberta de<br>forma legítima (_mule_account_)<br>• a conta usada para receber recursos de<br>fraude estava no nome do próprio fraudador<br>(_scammer_account_)<br>• outro (_other_)|
|Comentários<br>(_AnalysisDetails_)|Obrigatório, caso<br>_FraudType_= “_other_”|Campo de texto livre, com informações sobre a<br>análise da notificação de infração, incluindo<br>motivospara eventual rejeição da notificação.|

Uma notificação de infração para solicitação de devolução que tenha sido aceita gera automaticamente uma marcação de fraude para o usuário recebedor da transação indicada no campo _TransactionId_ .

> 8 Define-se como intermediário de pagamentos o agente pessoa jurídica que estabelece uma relação jurídica com um usuário final para a prestação ou uso de serviços que envolvam cobranças, pagamentos, recebimentos e outras atividades similares por meio do Pix; e que possui conta em seu próprio nome, em um participante do Pix, para receber recursos de um pagador em favor do destinatário final. Inclui-se, no conceito de intermediário de pagamentos, _marketplaces_ nacionais e internacionais, agentes de coleta (ou agentes de cobrança ou agentes de arrecadação), intermediadores de pagamentos, dentre outros. Os intermediários, em geral, detêm contas gráficas (ou contas bolsão) dos seus clientes, que são os destinatários finais das transações Pix, e fazem a gestão desses recursos e o posterior repasse para eles.

<!-- page 72 -->

Uma notificação de infração só pode ser cancelada pelo participante que a abriu. Notificações de infração vinculadas a uma Recuperação de Valores não podem ser canceladas individualmente. Elas serão canceladas automaticamente se a Recuperação de Valores for cancelada. Se uma notificação de infração fechada for cancelada, a marcação de fraude gerada por ela também é cancelada automaticamente. O participante que aceitou a notificação de infração, caso volte atrás em sua decisão, poderá cancelar somente a marcação de fraude, através do _endpoint CancelFraudMarker_ . Caso a rejeição de uma notificação de infração faça com que transações subsequentes não estejam mais conectadas ao pagador da transação raiz, o DICT cancelará automaticamente as notificações de infração vinculadas às transações assim desconectadas.

O PSP recuperador deve cancelar a Recuperação de Valores caso verifique que não se trata de um caso passível de MED. Se o PSP recuperador<sup>9</sup> cancelar uma Recuperação de Valores, assume-se que não houve fraude e, portanto, o DICT cancelará também todas as notificações de infração que foram criadas. Caso tenha havido devolução, o participante recuperador precisa realizar o ressarcimento dos recursos devolvidos. Neste caso, deve-se observar o disposto na seção 20.1.10 “Cancelamento da Recuperação de Valores”.

Após o PSP do recebedor ter analisado e concluído a notificação de infração, caso ele tenha aceitado a notificação, deverá aguardar o início da etapa de devolução ou a conclusão da Recuperação de Valores, conforme descrito na seção 20 “Fluxo de Recuperação de Valores”.

#### _10.1.1 Fluxo de notificação de infração para abertura de solicitação de devolução_

A análise das notificações de infração pelos participantes faz parte da etapa de análise da Recuperação de Valores. Assim, deve-se observar o disposto na seção 20.3 “Fluxo de análise”.

### **10.2 Notificação de infração para marcação de fraude transacional**

A notificação de infração para marcação de fraude transacional deve ser usada nos casos em que o PSP deseja apenas marcar o CPF ou o CNPJ de um usuário que seja seu cliente e que esteja envolvido em algum episódio de fraude relacionado a uma transação Pix específica. Ela precisa apenas ser criada pelo participante do Pix através do _endpoint CreateFraudMarker_ . Além disso, ela pode, a qualquer momento, ser cancelada<sup>10</sup> pelo participante que a criou.

A marcação de fraude transacional pode ser criada por qualquer PSP envolvido em uma determinada transação Pix. O PSP que cria a marcação deve ter certeza de que seu cliente se trata de um fraudador. Sempre que a chave Pix do fraudador for conhecida, ela deve ser informada, para que a chave também receba a marcação de fraude. Exemplos, não-exaustivos, de casos em que a marcação de fraude transacional pode ser usada:

> 9 PSP recuperador é o PSP que instaurou a Recuperação de Valores.

> 10 Uma marcação de fraude que tenha sido gerada automaticamente através de uma notificação de infração pode ser cancelada pelo PSP que fechou a notificação, o qual possui relacionamento com o usuário que recebeu a marcação.

<!-- page 73 -->

- fundada suspeita de fraude de uma transação Pix liquidada fora do SPI (entre clientes de um mesmo participante ou entre clientes de diferentes participantes que possuem um mesmo participante liquidante);

- fundada suspeita de fraude de uma transação Pix que foi rejeitada, tanto pelo PSP do pagador quanto pelo PSP do recebedor;

- após um bloqueio cautelar, nos casos em que os recursos da transação original foram devolvidos pelo PSP do recebedor – nesse caso, quem abre a notificação é o PSP do recebedor;

- após a identificação de recursos oriundos de uma fraude pelo PSP do recebedor, havendo devolução dos recursos ou não, sem ter recebido uma notificação de infração para solicitação de devolução ou sem ter feito o bloqueio cautelar – nesse caso, quem abre a notificação é o PSP do recebedor;

- fundada suspeita de fraude de uma transação Pix liquidada no SPI, quando o PSP do pagador deseja apenas marcar o seu próprio usuário, não havendo a intenção de reaver os recursos.

Ao criar uma marcação de fraude transacional no DICT, o PSP deve informar os seguintes campos:

|**Campo **|**Obrigatório ou Facultativo**|**Descrição**|
|---|---|---|
|Usuário (_TaxIdNumber_)|Obrigatório|CPF ou CNPJ do usuário com fundada<br>suspeita de fraude|
|Chave (_Key_)|Facultativo|Chave Pix do usuário com fundada<br>suspeita de fraude (deve ser informada<br>sempreque for conhecida)|
|Tipo da fraude<br>(_FraudType_)|Obrigatório|Domínios:<br>• falsidade ideológica, ou seja, o<br>fraudador abriu a conta usada para<br>aplicar a fraude usando documentos<br>de outra pessoa (_application_fraud_)<br>• conta-laranja, ou seja, a conta usada<br>para receber recursos de fraude foi<br>aberta de forma legítima<br>(_mule_account_)<br>• a conta usada para receber recursos<br>de fraude estava no nome do próprio<br>fraudador (_scammer_account_)<br>• outro (_other_)|

- _10.2.1 Fluxo de notificação de infração para marcação de fraude transacional entre participantes do Pix com acesso direto ao DICT_

<!-- page 74 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP|Ação|PSP identificaproblema.|
||||PSP cria marcação de fraude transacional no DICT através|
|2|PSP|Mensagem|da mensagem “Marcação de Fraude / Criar Marcação de<br>Fraude Transacional”.|
|3|DICT|Mensagem|DICT recebe mensagem com marcação de fraude<br>transacional.|

_10.2.2 Fluxo de notificação de infração para marcação de fraude transacional entre participantes do Pix com acesso indireto ao DICT_

<!-- page 75 -->

|**#**<br>**Camada**|**Tipo **|**Descrição**|
|---|---|---|
|1<br>PSP|Ação|PSP identificaproblema.|
|2<br>PSP|Comunicação|<sup>PSP envia marcação de fraude transacional para seu</sup><br>liquidante no SPI.|
|3<br>PSP com acesso<br>direto ao DICT<br>(liquidante no SPI<br>do PSP)|Comunicação|<sup>PSP com acesso direto recebe marcação de fraude</sup><br>transacional.|
|4<br>PSP com acesso<br>direto ao DICT<br>(liquidante no SPI<br>do PSP)|Mensagem|PSP com acesso direto cria marcação de fraude<br>transacional no DICT através da mensagem “Marcação de<br>Fraude / Criar Marcação de Fraude Transacional”.|
|5<br>DICT|Mensagem|DICT recebe mensagem com marcação de fraude<br>transacional.|

## **11 Interface de comunicação**

A interface do DICT proverá todas as funcionalidades para manutenção e obtenção de dados da conta transacional vinculada a uma chave. Detalhes da implementação estão disponíveis na seção sobre o DICT no Manual das Interfaces de Comunicação.

<!-- page 76 -->

## **12** **_Cache_ de chaves consultadas**

Para diminuir a carga de requisições ao DICT, as consultas a chaves vinculadas a usuários pessoa jurídica podem ter suas respostas cacheadas no próprio participante, devendo-se seguir o prazo máximo de 180 segundos definido no header _Cache-Control_ . Recomenda-se que o PSP não realize novas consultas no DICT para vínculos salvos no cache, que estejam dentro do prazo de validade, sob o risco de ativar os mecanismos de prevenção de _denial of service_ e ataque de leitura.

## **13 Mecanismos de prevenção a ataques de leitura**

Ataques de leitura são situações em que um usuário (ou um invasor utilizando a estrutura do participante) realiza capturas de vínculos existentes no DICT para propósitos distintos de realização de pagamentos. Os ataques de leitura podem ocorrer de forma rápida e intensa, em período de poucas horas, ou de forma lenta, ao longo de dias ou meses.

A proteção eficaz dos dados constantes da base do DICT contra ataques de leitura exige uma atuação conjunta entre o Banco Central do Brasil, como mantenedor da base de dados, e os participantes, com acesso direto e indireto, como requisitantes de consultas e responsáveis por suas bases de dados internas.

Nesta seção são abordados os mecanismos adotados pelo DICT, bem como os mecanismos mínimos que devem ser adotados pelos participantes, conforme previsto no capítulo XIII, Seção V, do Regulamento Pix.

### **13.1 Mecanismos adotados pelo DICT**

O DICT possui limitação de consultas de chave Pix baseada em dois indicadores, aplicáveis aos participantes provedores de conta transacional:

- a. consultas sem ordem de pagamento: quantidade de consultas que não resultaram em ordem de pagamento; e

- b. consultas inválidas: quantidade de consultas realizadas para chaves não registradas no DICT.

Para contabilização desses indicadores, o participante sempre deverá informar, no header _PI-PayerId_ , o identificador do usuário pagador que está originando a consulta, o qual deverá ser o mesmo utilizado na ordem de pagamento<sup>11</sup> . Todas as consultas de um usuário final a partir de um determinado participante devem possuir o mesmo identificador. Assim, o DICT irá controlar as consultas tanto para o usuário final, quanto para o participante.

O mecanismo de limitação utiliza o algoritmo de _Token Bucket_<sup>12</sup> (balde de fichas ou balde de símbolos), com as seguintes definições, aplicáveis à operação _getEntry_ :

> 11 O campo _PayerId_ deve ser preenchido com o CPF ou o CNPJ do usuário que está originando a consulta e que será o responsável pelo pagamento da transação Pix, utilizando o formato numérico, sem pontos, traços ou barras, com 11 dígitos para CPF e 14 dígitos para CNPJ.

> 12 Tanenbaum, Andrew S. REDES DE COMPUTADORES. Rio de Janeiro: Editora Elsevier, 2003, p.428.

<!-- page 77 -->

|Usuário final<br>pessoa natural|Tamanho m<br>fichas<br>Tamanho m<br>100 fichas<br>Decréscimo<br>consulta inv<br>Acréscimo:<br>ordem de p<br>Incremento|áximo do balde para consultas de telefone celular ou e-mail: 100<br>áximo do balde para consultas de CPF, CNPJ ou chave aleatória:<br>: 1 ficha por consulta válida de qualquer chave e 20 fichas por<br>álida de qualquer chave, por balde<br>1 ficha por consulta de qualquer chave após o recebimento da<br>agamento pelo SPI, por balde<br>temporal: 2 fichas a cada minuto em cada balde|
|---|---|---|
|Usuário final<br>pessoa jurídica|Tamanho m<br>1.000 fichas<br>Tamanho m<br>1.000 fichas<br>Decréscimo:<br>consulta inv<br>Acréscimo:<br>ordem de p<br>Incremento<br>Obs.: Excep<br>de um usuá|áximo do balde para consultas de telefone celular ou e-mail:<br> <br>áximo do balde para consultas de CPF, CNPJ ou chave aleatória:<br> <br>1 ficha por consulta válida de qualquer chave e 20 fichas por<br>álida de qualquer chave, por balde<br>2 fichas por consulta de qualquer chave após o recebimento da<br>agamento pelo SPI, por balde<br>temporal: 20 fichas a cada minuto em cada balde<br>cionalmente, a critério do Banco Central do Brasil, os parâmetros<br>riopodem ser alterados.|
|Participante|Tamanho m<br>que o partic|áximo do balde e incremento temporal: conforme categoria em<br>ipante se enquadrar, conforme tabela abaixo<sup>13</sup>:|
||**Categoria**|**Tamanho**<br>**Incremento/ min**|
||**A**|50.000<br>25.000|
||**B**|40.000<br>20.000|
||**C**|30.000<br>15.000|
||**D**|16.000<br>8.000|
||**E**|5.000<br>2.500|
||**F**|500<br>250|
||**G**|250<br>25|
||**H**|50<br>2|
||Decréscimo:<br>consulta inv|1 ficha por consulta válida de qualquer chave e 3 fichas por<br>álida de qualquer chave|
||Acréscimo:<br>ordem dep|1 ficha por consulta de qualquer chave após o recebimento da<br>agamentopelo SPI|

13 O Banco Central do Brasil enquadrará cada participante em uma das categorias. O participante poderá solicitar, de forma devidamente fundamentada em dados históricos (e não em projeções), com a aprovação do diretor de segurança cibernética do participante responsável (a que se refere a seção III do Capítulo VII do Regulamento do Pix), quando houver, a alteração para uma categoria superior. Em casos de suspeita de ataque de leitura ou de problema operacional, o participante poderá ter sua categoria alterada pelo Banco Central do Brasil, que comunicará a mudança ao PSP.

<!-- page 78 -->

Ao enviar uma requisição de consulta ao DICT, quando o balde já estiver vazio, o usuário ou participante receberá um retorno de erro _RATE LIMITING_ (código HTTP 429), ficando impossibilitado de realizar novas consultas, até que haja reposição de fichas. Por exemplo, caso um usuário pessoa natural, cujo balde tenha apenas 5 fichas, após realizar uma requisição de consulta, receba um retorno de chave não registrada no DICT ( _NOT FOUND_ – código HTTP 404), a qual possui penalidade de 20 fichas, seu balde ficará com um saldo devedor de 15 fichas.  Portanto, somente será possível a esse usuário realizar novas consultas com sucesso após decorridos 8 minutos (reposição temporal de 2 fichas/minuto).

Nas transações iniciadas por meio do serviço de iniciação de transação de pagamento, o crédito de ficha será realizado no balde do participante que está prestando serviço de iniciação e no balde do participante pagador (detentor de conta transacional), caso este tenha feito uma consulta de chave utilizando o mesmo código _EndToEndID_ gerado pelo iniciador.

O mecanismo de limitação da operação _getEntryStatistics_ possui os mesmos parâmetros de tamanho máximo do balde e de incremento temporal aplicados à operação _getEntry_ para participantes, os quais variam de acordo com a categoria em que o participante seja classificado.

### **13.2 Mecanismos que devem ser adotados pelos participantes do Pix**

Os participantes têm papel fundamental na proteção dos dados do DICT contra ataques de leitura e devem atuar de forma preventiva, colaborativa e complementar em relação aos mecanismos adotados pelo Banco Central do Brasil, mencionados na subseção 13.1.

Para atingir esse objetivo e complementar a proteção realizada pelo Banco Central do Brasil, os participantes, com acesso direto ou indireto ao DICT, devem manter em seus sistemas ao menos os mecanismos de proteção discriminados nesta subseção.

#### _13.2.1 Verificação de autenticidade do usuário solicitante da consulta_

Os participantes devem adotar mecanismos eficazes de validação dos seus clientes aptos a enviar ordens de requisição ao DICT, de modo a não permitir o envio de consultas e o recebimento de informações da base por pessoas não autorizadas. Os participantes devem garantir que os usuários que estão originando a consulta, identificados por meio de seu CPF ou de seu CNPJ no header _PI-PayerId_ , são, de fato, clientes que estão usando o serviço de consulta para o envio de um Pix.

Para isso, os participantes devem implementar práticas robustas de validação de seus clientes e de seus dispositivos (por exemplo, positivação cadastral do cliente no momento da criação da conta, validação do dispositivo, embarque de token no dispositivo, reconhecimento facial ou biométrico, MFA na efetivação da transação, etc.). O participante pode, a seu critério, implementar as práticas dadas como exemplo ou quaisquer outros controles que tornem a validação da autenticidade do usuário mais robusta. A consulta às chaves Pix deve estar restrita a ambiente logado, cujo acesso deve se dar por meio de autenticação, no mínimo, por login e por senha, além de o ambiente estar devidamente autorizado para disponibilizar tal ação.

#### _13.2.2 Estabelecimento de política interna de limitação de consultas_

Cada participante do Pix deve estabelecer uma política interna própria de limitação de consultas igual ou mais restritiva do que a aplicada pelo mecanismo de _Token Bucket_ do DICT, de modo a prover uma

<!-- page 79 -->

camada de proteção anterior, a qual deve limitar o envio excessivo de requisições e evitar o estouro do balde dos seus usuários e do próprio participante, com consequente retorno de erro _RATE LIMITING_ (código HTTP 429).

O participante deve implementar um controle de requisições a nível de aplicação e/ou de infraestrutura para não repassar ao DICT consultas de chaves quando o número de requisições do _bucket_ do usuário ou do paticipante for atingido, prevenindo, assim, o retorno do erro _RATE LIMITING_ . Por exemplo, se o limite de consultas de um usuário é 20, o participante não deve enviar ao DICT a vigésima primeira consulta. Caso essa limitação seja mais restritiva que a do DICT, o participante deve monitorar essas consultas, para garantir que as requisições que possam exceder os limites internos não sejam enviadas ao DICT.

#### _13.2.3 Monitoramento qualitativo e permanente das consultas_

Os participantes devem implementar e manter mecanismos de acompanhamento das requisições feitas ao DICT por solicitação de seus usuários/clientes. O monitoramento deve considerar períodos curtos (horas) e longos (dias/meses), e ter como objetivo a identificação e o bloqueio de casos suspeitos de ataque de leitura aos dados do DICT, utilizando como principais critérios as consultas excessivas que não resultem em ordens de pagamento e as consultas excessivas de chaves que não estejam registradas no DICT (erro _NOT FOUND_ – código HTTP 404).

Os participantes devem realizar o acompanhamento da relação entre o volume de consultas ao DICT (VCD) e o envio de ordens ao SPI (EOS) numa escala de minutos ou, no máximo, poucas horas, assim como em períodos mais longos de dias ou meses. Dado que alguns fatores afetam naturalmente o não envio de ordens após uma consulta, é esperado que a relação VDC/EOS do participante seja ligeiramente superior a 1. Contudo, valores muito superiores podem indicar comportamentos de ataque de leitura<sup>14</sup> . Cabe aos participantes analisar a sua jornada do usuário e os seus dados históricos de forma a determinar a sua razão usual e os valores a partir dos quais uma situação anômala (ataque de leitura, finalidade não permitida ou falha nos sistemas internos) pode ser caracterizada. Em caso de obtenção de valores superiores, o participante deverá verificar eventuais falhas em seus sistemas, ou, se necessário, adotar políticas mais restritivas em seus controles de limitação de requisições.

Os participantes devem, adicionalmente, monitorar a relação entre consultas de chaves não registradas no DICT ( _NOT FOUND_ – código HTTP 404) e chaves encontradas ( _FOUND_ – código HTTP 200). Da mesma forma como ocorre na razão VDC/EOS, os participantes devem estabelecer parâmetros de normalidade para a relação _NOT FOUND/(NOT FOUND+FOUND)_<sup>_15_</sup> , tanto para o PSP como um todo como para cada um dos seus usuários. Caso esses valores sejam superados, o participante deve verificar se o comportamento anormal é justificado. Se verificada fundada suspeita e elevado indício de uso indevido do DICT, o participante deve bloquear imediatamente o(s) usuário(s) em questão. Caso seja necessário para determinado(s) usuário(s) realizar pagamentos em grande volume ou em lote, sugere-se ao

> 14 Tipicamente, valores próximos de 2 ou maiores que 2 são indicativos de anomalias, mas esse limiar pode variar entre participantes, dependendo das características da jornada do usuário, de aspectos comportamentais do seu público-alvo, do volume de agendamentos e da atuação do participante como detentor de conta em transações iniciadas por meio de serviço de iniciação.

> 15 A relação _NOT FOUND/(NOT FOUND+FOUND)_ também é afetada pela jornada e por aspectos comportamentais. Usualmente, percentuais superiores a 7% para o participante e superiores a 20% para usuários que tenham realizado no mínimo 100 consultas nas últimas 24 horas são bons indicativos de comportamentos suspeitos.

<!-- page 80 -->

participante o uso da funcionalidade _checkKeys_ do DICT (de uso exclusivo do PSP, não podendo ser disponibilizada, mesmo que de forma indireta, a seus usuários) para confirmar a existência de chaves, previamente ao efetivo envio de requisições, de modo a evitar altas quantidades de consultas inválidas ( _NOT FOUND_ – código HTTP 404). Essa prática visa evitar a ocorrência de situações que possam indicar suspeitas de ataque de leitura, bem como prevenir o esvaziamento dos baldes do usuário e do participante.

O participante pode definir, a seu critério, o intervalo de tempo em que executará o monitoramento dos dois indicadores e os parâmetros que serão utilizados para desencadear as ações de controle do possível ataque.

Além dos controles relativos às relações VDC/EOS e _NOT FOUND_ /( _NOT FOUND_ + _FOUND_ ), citados nos parágrafos anteriores, os participantes devem criar todos os controles adicionais que se façam necessários para garantia da segurança, considerando os aspectos específicos do seu domínio de negócio, da sua arquitetura tecnológica e do comportamento do seu público-alvo.

#### _13.2.4 Plano de ação para tratamento de casos suspeitos_

Os participantes devem adotar plano de ação para tratamento de casos identificados como suspeitos de ataque de leitura. As medidas previstas no plano de ação devem visar a imediata cessação do comportamento anômalo, a preservação dos dados pessoais vinculados às chaves Pix e a implementação de ações que evitem a sua reincidência.

Em caso de confirmação de ataque de leitura, o participante deve informar imediatamente o Banco Central do Brasil sobre o caso, por meio do endereço eletrônico pix-operacional@bcb.gov.br, descrevendo as medidas emergenciais adotadas para a contenção do problema e para a prevenção de reincidência. O relato de incidente ao Banco Central do Brasil não dispensa o participante de tomar outras ações previstas em lei, em especial relativas à Lei Geral de Proteção de Dados Pessoais (LGPD).

#### _13.2.5 Restrição dos dados da chave exibidos ao usuário que faz a consulta_

Conforme descrito na seção 8.1 desse Manual, apenas algumas informações podem ser retornadas ao usuário que esteja realizando a consulta (seja por meio do aplicativo, do _internet banking_ , dos sistemas internos ou da API do PSP): nome completo ou nome empresarial do usuário que registrou a chave consultada; título do estabelecimento (nome fantasia) do usuário que registrou a chave consultada, caso esteja vinculada a um usuário pessoa jurídica; CPF mascarado (exemplo: ***.777.888-**) ou CNPJ do usuário que registrou a chave consultada; chave consultada e nome do PSP do recebedor (opcional).

A disponibilização dessas informações deve ser feita com base nos requisitos de segurança descritos na seção 6 do Manual de Segurança do Pix<sup>16</sup> . As demais informações retornadas pelo DICT devem ser de uso exclusivo do PSP do pagador, não podendo, em hipótese alguma, ser exibidas ao usuário que faz a consulta.

> 16 O Manual de Segurança do Pix está disponível em https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual_de_Seguranca_PIX.pdf

<!-- page 81 -->

## **14 Limitação de requisições à API do DICT**

Cada operação da API está associada a uma política de limitação, conforme tabela abaixo<sup>17</sup> . Na tabela, o balde significa a margem que cada participante tem para eventualmente, durante um curto espaço de tempo, exceder o limite estabelecido.

|**Política de****_rate limit_**|**Operações da API**|**Incremento do**<br>**balde**|**Tamanho máximo**<br>**do balde**|
|---|---|---|---|
|entries.read|getEntry|Ver seção 13.1|Ver seção 13.1|
|entries.write|createEntry, deleteEntry|800 requisições<br>/min|1.200 requisições|
|entries.update|updateEntry|600 requisições<br>/min|600 requisições|
|claims.read|getClaim|600 requisições<br>/min|18.000 requisições|
|claims.write|createClaim,<br>acknowledgeClaim,<br>cancelClaim, confirmClaim,<br>completeClaim|1.200 requisições<br>/min|36.000 requisições|
|claims.list-with-role-<br>filter|listClaims|40 requisições /min|200 requisições|
|claims.list-without-<br>role-filter|listClaims|10 requisições /min|50 requisições|
|sync-<br>verifications.write|createSyncVerification|10 requisições /min|50 requisições|
|cids-files.write|createCidSetFile|40 requisições/dia|200 requisições|
|cids-files.read|getCidSetFile|10 requisições/min|50 requisições|
|cids-events.list|listCidSetEvents|40 requisições/min|200 requisições|
|cids-entries.read|getEntryByCid|1.200 requisições<br>/min|36.000 requisições|
|infraction-<br>reports.read|getInfractionReport|600 requisições<br>/min|18.000 requisições|
|infraction-<br>reports.write|createInfractionReport,<br>acknowledgeInfractionReport,<br>cancelInfractionReport,<br>closeInfractionReport|1.200 requisições<br>/min|36.000 requisições|
|infraction-reports.list-<br>with-role-filter|listInfractionReports|40 requisições /min|200 requisições|
|infraction-reports.list-<br>without-role-filter|listInfractionReports|10 requisições /min|50 requisições|
|fraud-markers.write|createFraudMarker|1.200 requisições<br>/min|36.000 requisições|

17 A política de limitação da consulta de chaves (entries.read), cuja operação da API é getEntry, está detalhada na seção 13.

81   •   Manual Operacional do Diretório de Identificadores de Contas Transacionais (DICT) – Versão 8.5

<!-- page 82 -->

|keys.check<sup>18</sup>|checkKeys|70 requisições/min|70 requisições<sup>19</sup>|
|---|---|---|---|
|keys.check para<br>usuários finais<sup>20</sup>|-|300 chaves/dia (ou<br>mais restritivo, a<br>critério do PSP)|1.000 chaves (ou<br>mais restritivo, a<br>critério do PSP)|
|refunds.read|getRefund|1.200 requisições<br>/min|36.000 requisições|
|refunds.write|createRefund, cancelRefund,<br>closeRefund|2.400 requisições<br>/min|72.000 requisições|
|refund_list_with_role|listRefunds|40 requisições/min|200 requisições|
|refund_list_without<br>role|listRefunds|10 requisições/min|50 requisições|
|statistics_person_read|getPersonStatistics|12.000<br>requisições/min|36.000 requisições|
|statistics_entry_read|getEntryStatistics|Mesmo incremento<br>do getEntry, por<br>categoria do<br>participante (ver<br>seção 13.1)|Mesmo tamanho do<br>getEntry, por<br>categoria do<br>participante (ver<br>seção 13.1)|
|policies_read|getBucketState|60 requisições/min|200 requisições|
|policies_list|listBucketStates|6 requisições/min|20 requisições|

## **15 Fluxo de verificação de chaves Pix registradas**

- **15.1 Fluxo de verificação de chaves Pix registradas para o participante do Pix com acesso direto ao DICT**

> 18 Os mesmos limites são aplicados para o participante iniciador. Para a verificação de chaves Pix registradas, o participante iniciador consulta o mesmo _endpoint_ que o participante provedor de conta transacional.

> 19 Podem ser consultadas no máximo 200 chaves em cada requisição.

> 20 O DICT não realiza o controle de verificação de chaves Pix registradas por usuário final. Os valores da tabela são recomendações para que cada participante aplique internamente em relação a seus usuários.

<!-- page 83 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP|Mensagem|PSP envia lista de chaves Pixpara o DICT.|
|2|DICT|Mensagem|DICT recebe lista do PSP.|
|3|DICT|Ação|DICT verifica se as chaves estão registradas.|
|4|DICT|Mensagem|DICT envia mensagem, identificando se cada uma das<br>chaves da lista está registrada ou não.|
|5|PSP|Mensagem|PSP recebe mensagem.|
|6|PSP|Ação|PSP atualiza cache de existência de chave Pix, com base na<br>lista enviada pelo DICT.|

- **15.2 Fluxo de verificação de chaves Pix registradas para o participante do Pix com acesso indireto ao DICT**

<!-- page 84 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP com acesso<br>indireto|Comunicação|PSP envia lista de chaves Pix para o PSP com acesso direto.|
|2|PSP com acesso<br>direto|Comunicação|PSP com acesso direto recebe lista.|
|3|PSP com acesso<br>direto|Mensagem|PSP com acesso direto envia lista de chaves Pix para o DICT.|
|4|DICT|Mensagem|DICT recebe lista do PSP.|
|5|DICT|Ação|DICT verifica se as chaves estão registradas.|
|6|DICT|Mensagem|DICT envia mensagem, identificando se cada uma das<br>chaves da lista está registrada ou não.|
|7|PSP com acesso<br>direto|Mensagem|PSP com acesso direto recebe mensagem.|
|8|PSP com acesso<br>direto|Comunicação|<sup>PSP com acesso direto envia lista para PSP com acesso</sup><br>indireto.|

<!-- page 85 -->

|9|PSP com acesso<br>indireto|Comunicação|PSP com acesso indireto recebe lista.|
|---|---|---|---|
|10|<sup>PSP com acesso</sup><br>indireto|Ação|PSP com acesso indireto atualiza cache de existência de<br>chave Pix, com base na lista enviada pelo DICT.|

## **16** **_Cache_ de existência de chave Pix**

Para permitir filtrar, em um conjunto de elementos passíveis de serem chaves Pix, quais estão registrados no DICT, o PSP pode construir um _cache_ de existência de chave Pix. Nesse _cache_ , o PSP pode registrar a situação da chave (existente ou inexistente), inclusive a situação de chaves registradas por outros PSPs. Todos os tipos de chave podem ser consultados.

O _cache_ não deve servir de base para um serviço disponibilizado aos usuários, ele deve ser consumido apenas pelo participante, para auxiliá-lo, por exemplo, no controle de balde de consultas ou para realizar pagamentos em grande volume ou em lotes.

O _cache_ de existência de chave Pix pode ser alimentado a partir das seguintes fontes:

- a. consultas de chave realizadas para fins de iniciação de um Pix, nos casos em que o PSP é o próprio participante requerente ou nos casos em que ele está atuando como liquidante de outro participante;

- b. processos de portabilidade e de reivindicação de posse, nos casos em que o PSP é uma das partes do processo ou nos casos em que ele está atuando como liquidante de outro participante em uma das partes do processo;

- c. a própria base de dados interna do PSP; e

- d. verificação de chaves registradas no DICT ( _checkKeys_ - de uso exclusivo do PSP).

Registros no _cache_ feitos por meio das fontes “a” e “b” podem ser mantidos no _cache_ por até trinta dias.

Caso o registro no _cache_ seja feito por meio da fonte “d”, o registro deve seguir as diretivas contidas no header _Cache-Control_ , para que ele seja válido.

O _cache_ pode armazenar apenas as seguintes informações:

- o _hash_ da chave (SHA-256, ou algoritmo mais robusto);

- a data de atualização da chave no _cache_ ; e

- a data de atualização da chave no DICT.

Portanto, não é permitido que o _cache_ armazene a própria chave em claro, os dados do portador da chave e os dados da conta vinculada à chave.

## **17 Fluxo de solicitação de devolução**

Uma solicitação de devolução pode ter os seguintes estados no DICT:

- aberta: a devolução foi solicitada pelo PSP do usuário pagador;

- fechada: a solicitação de devolução foi analisada pelo PSP do usuário recebedor e o resultado dessa análise está disponível; ou

- cancelada: enquanto a solicitação não estiver no estado “analisada”, o PSP do pagador pode cancelar a solicitação.

<!-- page 86 -->

Note-se que, ao contrário dos fluxos de portabilidade, de reivindicação de posse e de notificação de infração, não é necessário o recebimento de uma solicitação de devolução.

A solicitação de devolução aplica-se aos casos de:

- falha operacional do PSP do pagador<sup>21</sup> ;

- fundada suspeita de fraude; ou

- erro do PSP do pagador no envio de uma ordem de pagamento referente ao Pix Automático<sup>22</sup> ;

A solicitação de devolução pode ocorrer por iniciativa do usuário pagador ou por iniciativa do próprio PSP do pagador. No contexto da Recuperação de Valores, que inclui todos os casos de contestação de transação por fraude (inclusive a contestação de uma transação de devolução), o fluxo de solicitação de devolução por fundada suspeita de fraude é parte do macroprocesso descrito na seção 20 “Fluxo de Recuperação de Valores”. Nesse caso, a solicitação de devolução será gerada pelo DICT, mediante solicitação do PSP que abriu a Recuperação de Valores, chamado PSP recuperador.

Ao abrir uma solicitação de devolução no DICT, o PSP do pagador (ou o PSP com acesso direto ao DICT, conforme o caso) deve informar os campos abaixo. Para o motivo fundada suspeita de fraude, o próprio DICT realiza o preenchimento dos campos.

|**Campo **|**Obrigatório ou Facultativo**|**Descrição**|
|---|---|---|
|Identificador da<br>transação<br>contestada<br>(_TransactionId_)|Obrigatório|Identificador da transação de pagamento<br>(_EndToEndId_) ou da transação de devolução<br>(_RtrId_)|
|Motivo<br>(_RefundReason_)|Obrigatório|Motivo pelo qual a transação deve ser<br>devolvida:<br>• falha operacional do PSP do pagador<br>(_operational_flaw_)<br>• fundada suspeita de fraude (_fraud_)<br>• erro do PSP do pagador no envio de uma<br>ordem de pagamento referente ao Pix<br>Automático (_pix_automatico_)|
|Valor para devolução<br>(_RefundAmount_)|Obrigatório|Valor a ser devolvido|
|Comentários<br>(_RefundDetails_)|Facultativo / Obrigatório|Campo de texto livre, com informações que<br>possam auxiliar o PSP do recebedor na<br>análise da solicitação, incluindo,<br>eventualmente, canais de comunicação<br>entre as partes e formas de acesso a<br>documentos adicionais.|

> 21 Não inclui erro operacional em transação de Pix Automático.

> 22 Possíveis erros são: ausência de autorização válida, inconsistência entre a instrução de pagamento e a autorização ou erro operacional do PSP do pagador (por exemplo, envio de ordem de pagamento após o agendamento ter sido cancelado).

<!-- page 87 -->

Obrigatório quando o _RefundReason=operational_flaw_ .

Ao enviar mensagem para o DICT para fechar uma solicitação de devolução, o PSP do recebedor (ou o PSP com acesso direto ao DICT, conforme o caso) deve informar os seguintes campos:

|**Campo**|**Obrigatório ou**<br>**Facultativo**|**Descrição**|
|---|---|---|
|Resultado da análise<br>(_RefundAnalysisResult_)|Obrigatório|Possíveis resultados:<br>• aceita total (_totally_accepted_)<br>• aceita parcial (_partially_accepted_)<br>• rejeitada (_rejected_)|
|Motivo para rejeição<br>(_RefundRejectionReason_)|Obrigatório, caso<br>resultado da análise for<br>igual a “rejeitada”|Domínios:<br>• falta de saldo na conta do cliente<br>(_no_balance_)<br>• relacionamento com cliente encerrado<br>(_account_closure_)<br>• solicitação inválida (_invalid_request_)<br>(somente quando<br>_RefundReason=operational_flaw_)<br>• motivo genérico, que não se encaixe na<br>descrição dos outros dois domínios<br>(_other_)|
|Identificador da transação<br>de devolução<br>(_RefundTransactionId_)|Obrigatório, caso<br>resultado da análise for<br>igual a “aceita total” ou<br>“aceitaparcial”|Identificador da transação de devolução. Se<br>a transação original for PACS.008, a<br>devolução deverá ser PACS.004, e vice-<br>versa.|
|Comentários<br>(_RefundAnalysisDetails_)|Facultativo /<br>Obrigatório|Campo de texto livre, com informações<br>sobre a análise da solicitação de devolução.<br>Obrigatório quando<br>_RefundAnalysisResult_=_reject_,<br>_RefundRejectionReason=invalid_request_e<br>_RefundReason=operational_flaw_.|
|Valor efetivamente<br>devolvido<br>(_EffectiveRefundedAmount_)|Facultativo /<br>Obrigatório|Valor efetivamente devolvido.<br>Obrigatório quando a solicitação de<br>devolução tiver sido gerada no contexto de<br>uma Recuperação de Valores|

O resultado da análise deve ser identificado como “aceita total” nos casos em que a devolução dos recursos corresponder exatamente ao valor solicitado na devolução. Caso a devolução dos recursos for em montante inferior ao valor solicitado, o resultado da análise deve ser identificado como “aceita parcial”. Esse caso pode ocorrer caso não haja recursos suficientes na conta do usuário recebedor no momento da efetivação da devolução.

Participantes que possuem limite de valor para a realização de transações e que necessitem realizar múltiplas transações para fazer a devolução em função deste limite devem informar o valor total

<!-- page 88 -->

efetivamente devolvido no campo _EffectiveRefundedAmount_ , para que a etapa de devolução da recuperação de valores prossiga adequadamente. Neste caso, pode-se informar no campo _RefundTransactionId_ uma das transações efetivadas.

Nas solicitações de devolução com _RefundReason = FRAUD_ , **não há mais necessidade de o PSP do recebedor monitorar a conta após a conclusão da solicitação de devolução, em caso de devolução parcial ou rejeição da solicitação por ausência de saldo** . Até que o atributo _MonitorAccount_ seja definitivamente excluído da API, o DICT enviará sempre o valor “ _false”_ neste campo. Nos casos de falha operacional ou de Pix Automático com erro do PSP do pagador, segue não havendo necessidade de monitoramento da conta pelo PSP do recebedor, ainda que haja devolução parcial ou rejeição da solicitação.

O resultado da análise deve ser identificado como “rejeitada” nos casos em que não há devolução de recursos financeiros ou quando a solicitação de devolução foi aberta indevidamente. O PSP pode rejeitar uma solicitação de devolução, mesmo após ter aceitado a notificação de infração que a antecede<sup>23</sup> , caso (i) não haja recursos na conta do cliente, (ii) o relacionamento com o cliente tenha sido encerrado, ou (iii) motivo genérico (que não se encaixe na descrição dos outros dois domínios). Nos casos de rejeição da solicitação, apesar de não haver devolução de recursos financeiros, a chave e o usuário permanecem marcados com fraude, uma vez que a notificação de infração foi aceita.

No caso de uma solicitação de devolução aberta para uma transação subsequente no contexto de uma Recuperação de Valores, o campo _RefundAccount_ conterá os dados da conta para a qual os recursos deverão ser devolvidos. O campo _RefundAccount_ virá vazio no caso das solicitações abertas sobre a transação raiz de uma Recuperação de Valores.

### **17.1 Solicitação de devolução por falha operacional**

No caso específico de solicitação de devolução por falha operacional, o PSP do recebedor deverá analisar a solicitação de devolução e deverá rejeitá-la utilizando o motivo de rejeição “ _invalid_request”_ caso não se trate de falha operacional.

Conforme disposto no Regulamento do Pix, não são considerados como falha operacional, para fins de devolução, os casos em que a transação Pix foi devidamente iniciada pelo usuário pagador e o valor indicado na iniciação da transação foi corretamente creditado na conta transacional do usuário recebedor. Em geral, considera-se falha operacional do PSP do pagador erros que causem dano financeiro ao usuário pagador, como por exemplo: duplicidade da transação, transação realizada em valor diferente do instruído pelo usuário ou envio de recursos sem que a transação tenha sido confirmada pelo pagador.

Alguns exemplos de situações nas quais a solicitação de devolução por falha operacional não é aplicável:

- PSP não debitou a conta do usuário pagador para a efetivação do Pix;

- PSP debitou a conta do usuário pagador e não realizou o acerto contábil;

- PSP não exibiu no extrato do usuário pagador o débito realizado;

- O usuário pagador indicou conta destino/chave Pix incorreta;

23 As solicitações de devolução relacionadas aos casos de falha operacional do PSP do pagador e de erro do PSP do pagador envolvendo transações de Pix Automático não requerem a criação prévia de notificações de infração.

<!-- page 89 -->

- O usuário pagador realizou duas ordens, quando gostaria de ter executado apenas uma;

- Qualquer caso de fraude ou golpe (estes casos devem seguir o fluxo completo do MED, com a abertura da Recuperação de Valores).

Para que o PSP do recebedor possa analisar corretamente o caso, é recomendável que o PSP do pagador forneça todas as informações possíveis na abertura da solicitação. Assim, sugere-se a inclusão das seguintes informações no campo Comentários ( _details_ ):

- Telefone de contato da área responsável;

- E-mail de contato da área responsável;

- Falha ocorrida:

   - Duplicidade

   - Desacordo de valor

   - Transação não iniciada

   - Outros

- Breve relato do ocorrido.

Da mesma forma, em caso de rejeição da solicitação de devolução com o motivo “ _invalid_request”_ , o PSP Recebedor deve incluir no campo “Comentários” _(RefundAnalysisDetails_ ) as hipóteses de não cabimento da solicitação, conforme exemplificado acima. Caso o PSP do pagador não tenha enviado informações suficientes para a verificação da falha, o PSP do recebedor deve indicar isso no campo “Comentários”.

- _17.1.1 Fluxo de solicitação de devolução por “falha operacional do PSP do pagador” (participantes do Pix com acesso direto ao DICT)_

<!-- page 90 -->

|**#**<br>**Camada**|**Tipo **|**Descrição**|
|---|---|---|
|1 PSP do pagador|Ação|PSP do pagador identifica problema e recupera os dados da<br>transação original.|
|2 PSP do pagador|Mensagem|Caso a transação tenha sido realizada nos últimos noventa<br>dias, PSP do pagador envia solicitação de devolução para o<br>DICT através da mensagem “Devolução / Criar uma<br>solicitação de devolução”, com o valor a ser devolvido, o<br>motivo para a solicitação (“falha operacional”) e as<br>informações complementares (no campo “Comentários”)<br>para permitir a confirmação da falha operacional pelo PSP<br>do recebedor. O valor solicitado para devolução pode ser<br>igual ou menorque o valor da transação original.|
|3 DICT|Mensagem|DICT recebe mensagem com solicitação de devolução.|
|4 DICT|Ação|DICT disponibiliza solicitação, com status “Aberta”.|
|5 PSP do recebedor|Ação|PSP do recebedor consulta periodicamente no DICT a lista<br>de solicitações de devolução com estado “Aberta” que se<br>referem a transações recebidas por seus clientes.<br>Assim que identificar uma solicitação de devolução com<br>estado “Aberta”, o PSP do recebedor avalia se é uma<br>situação de falha operacional. Se sim,ele verifica se|

<!-- page 91 -->

||||existem recursos disponíveis na conta do usuário<br>recebedor.<br>Caso existam recursos, PSP do recebedor segue para etapa<br>6.<br>Caso não se trate de falha operacional ou não existam<br>recursos,o fluxo segue diretamentepara a etapa 9.|
|---|---|---|---|
|6|PSP do recebedor|Ação|PSP do recebedor imediatamente inicia ordem de<br>devolução (envio da pacs.004). Após essa ação, o fluxo<br>segue concomitantemente para as etapas 7 e 9.|
|7|PSP do recebedor|Comunicação|<sup>PSP do recebedor envia comunicação para seu usuário,</sup><br>informando sobre a devolução.|
|8|Usuário recebedor|Comunicação|Usuário recebedor recebe comunicação do seu PSP.|
|9|PSP do recebedor|Mensagem|PSP do recebedor envia mensagem para o DICT, alterando<br>o estado da solicitação para “Concluída”, com resultado<br>“Aceita total”, “Aceita parcial” ou “Rejeitada”, conforme o<br>caso.<br>Caso o resultado seja “Rejeitada”, o motivo para rejeição<br>deve ser identificado.|
|10|DICT|Mensagem|DICT recebe mensagem.|
|11|DICT|Ação|DICT disponibiliza solicitação, com status “Concluída”.|
|12|PSP do pagador|Ação|PSP do pagador consulta periodicamente no DICT a lista de<br>solicitações de devolução com estado “Concluída” que se<br>referem a transações iniciadaspor seus clientes.|

- _17.1.2 Fluxo de solicitação de devolução por “falha operacional do PSP do pagador” (participantes do Pix com acesso indireto ao DICT)_

<!-- page 92 -->

<!-- Start of picture text -->
#  Camada  Tipo  Descrição<br>PSP do pagador identifica problema e recupera os dados da<br>1  PSP do pagador  Ação<br>transação original.<br><!-- End of picture text -->

<!-- page 93 -->

||||Caso a transação tenha sido realizada nos últimos noventa|
|---|---|---|---|
|2|PSP do pagador|Comunicação|dias, PSP do pagador envia solicitação de devolução para<br>PSP com acesso direto (responsável ou liquidante do PSP<br>do pagador), com o valor a ser devolvido, o motivo para a<br>solicitação (“falha operacional”) e as informações<br>complementares (no campo “Comentários”) para permitir<br>a confirmação da falha operacional pelo PSP do recebedor.<br>O valor solicitado para devolução pode ser igual ou menor<br>que o valor da transação original.|
|3|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>dopagador)|Comunicação|<sup>PSP com acesso direto recebe comunicação com solicitação</sup><br>de devolução.|
|4|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>dopagador)|Mensagem|PSP com acesso direto envia solicitação de devolução ao<br>DICT através da mensagem “Devolução / Criar uma<br>solicitação de devolução”, com o valor a ser devolvido e o<br>motivo para a solicitação (“falha operacional”).|
|5|DICT|Mensagem|DICT recebe mensagem com solicitação de devolução.|
|6|DICT|Ação|DICT disponibiliza solicitação, com status “Aberta”.|
|7|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>do recebedor)|Ação|PSP com acesso direto (responsável ou liquidante do PSP<br>do recebedor) consulta periodicamente no DICT a lista de<br>solicitações de devolução com estado “Aberta” que se<br>referem a transações recebidas pelos clientes do PSP do<br>recebedor.|
|8|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>do recebedor)|Comunicação|Assim que identificar uma solicitação de devolução com<br>estado “Aberta”, o PSP com acesso direto comunica o PSP<br>do recebedor sobre a solicitação.|
|9|PSP do recebedor|Comunicação|PSP do recebedor recebe a solicitação de devolução.|
|10|PSP do recebedor|Ação|PSP do recebedor avalia se é uma situação de falha<br>operacional. Se sim, ele consulta o saldo disponível.<br>Caso existam recursos na conta de seu cliente, PSP do<br>recebedor aceita a solicitação e segue para a etapa 11.<br>Caso não se trate de falha operacional ou não existam<br>recursos na conta de seu cliente, PSP do recebedor rejeita<br>a solicitação e segue diretamentepara a etapa 13.|
|11|PSP do recebedor|Comunicação|<sup>PSP do recebedor envia comunicação para seu usuário,</sup><br>informando sobre a devolução.|
|12|Usuário recebedor|Comunicação|Usuário recebedor recebe comunicação do seu PSP.|

<!-- page 94 -->

|13|PSP do recebedor|Comunicação|<sup>PSP do recebedor envia comunicação ao PSP com acesso</sup><br>direto ao DICT.|
|---|---|---|---|
|14|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>do recebedor)|Comunicação|<sup>PSP com acesso direto recebe comunicação sobre a</sup><br>devolução e verifica se a devolução foi aceita.|
|15|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>do recebedor)|Mensagem|Caso a solicitação seja aceita, inicia a ordem de devolução<br>(envio da pacs.004) e envia mensagem para o DICT,<br>alterando o estado da solicitação para “Concluída”, com<br>resultado “Aceita total” ou “Aceita parcial”, a depender do<br>caso, após o processamento da pacs.004 ser finalizado com<br>sucesso.<br>Caso a solicitação seja rejeitada, envia mensagem para o<br>DICT, alterando o estado da solicitação para “Concluída”,<br>com resultado “Rejeitada” e identificando o motivo para<br>rejeição.|
|16|DICT|Mensagem|DICT recebe mensagem.|
|17|DICT|Ação|DICT disponibiliza solicitação, com status “Concluída”.|
|18|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>dopagador)|Ação|PSP com acesso direto consulta periodicamente no DICT a<br>lista de solicitações de devolução com estado “Concluída”<br>que se referem a transações iniciadas pelo PSP do pagador.|
|19|PSP com acesso<br>direto ao DICT<br>(responsável ou<br>liquidante do PSP<br>dopagador)|Comunicação|<sup>PSP com acesso direto envia comunicação com o resultado</sup><br>da solicitação de devolução.|
|20|PSP do pagador|Comunicação|<sup>PSP do pagador recebe comunicação com o resultado da</sup><br>solicitação de devolução.|

<!-- page 95 -->

### **17.2 Fluxo de solicitação de devolução por “fundada suspeita de fraude”**

O fluxo de solicitação de devolução por fundada suspeita de fraude está inserido na etapa de devolução da Recuperação de Valores. Assim, os participantes devem observar o disposto na seção “Fluxo de devolução”, do capítulo 20.

Este fluxo inclui também os casos de contestação de uma transação de devolução (pacs.004) quando a suspeita de fraude recai sobre o usuário pagador da transação original.

### **17.3 Fluxo de solicitação de devolução por erro do PSP do pagador no envio de ordem de pagamento referente ao Pix Automático**

Em caso de erro do PSP do pagador no envio de ordem de pagamento referente ao Pix Automático, o PSP do pagador deverá, inicialmente, devolver ao seu cliente o valor da transação que ainda não foi recuperado, utilizando recursos próprios. Caso parte do valor já tenha sido devolvida espontaneamente pelo usuário recebedor, o PSP do pagador deverá deduzir esse montante da devolução ao cliente. Posteriormente, o PSP do pagador inicia o fluxo de solicitação de devolução no DICT com o motivo “ _pix_  automatico_ ” para tentar ser ressarcido junto ao PSP do recebedor.

Como o usuário pagador já recebeu os recursos em sua conta, a devolução pelo PSP do recebedor, em caso de saldo disponível na conta do usuário recebedor, deve ser realizada através de uma PACS.008, com o campo “ _finalidadeDaTransacao_ ” preenchido com “REFU”, e identificando como usuário recebedor dessa transação o PSP do pagador da transação original. Para isso, o PSP do recebedor deverá preencher na PACS.008 o número do CNPJ do PSP do pagador no campo de identificação do usuário recebedor. O PSP do recebedor pode obter o CNPJ de cada participante do Pix na lista de participantes do Pix publicada no sítio do BC<sup>24</sup> .

- _17.3.1 Fluxo de solicitação de devolução por erro do PSP do pagador no envio de ordem de pagamento referente ao Pix Automático (participantes do Pix com acesso direto ao DICT)_

<!-- page 96 -->

<!-- Start of picture text -->
#  Camada  Tipo  Descrição<br>Fluxo inicia após reclamação do usuário pagador ou<br>1 PSP do pagador  Ação  identificação pelo próprio PSP do pagador do envio<br>indevido de uma transação de Pix Automático.<br><!-- End of picture text -->

<!-- page 97 -->

||||PSP do pagador verifica se houve um erro seu no envio|
|---|---|---|---|
|2|PSP do pagador|Ação|da ordem de pagamento, seja por inconsistência entre a<br>instrução de pagamento enviada pelo PSP do recebedor<br>e os parâmetros da autorização concedida pelo usuário<br>pagador, por não haver uma autorização vigente<br>concedida pelo usuário pagador ou por um erro<br>operacional. Caso tenha havido erro, o fluxo segue<br>concomitantementepara as etapas 3 e 6.|
|3|PSP do pagador|Ação|PSP do pagador devolve os recursos totais para seu<br>cliente,usando recursospróprios.|
|4|PSP do pagador|Comunicação|PSP do pagador envia comunicação ao seu usuário,<br>informando sobre a devolução.|
|5|Usuário pagador|Comunicação|Usuário pagador recebe comunicação do seu PSP.|
|6|PSP do pagador|Mensagem|PSP do pagador envia solicitação de devolução para o<br>DICT através da mensagem “Devolução / Criar uma<br>solicitação de devolução”, com o valor a ser devolvido e<br>o motivo “pix_automatico”.|
|7|DICT|Mensagem|DICT recebe mensagem com solicitação de devolução.|
|8|DICT|Ação|DICT disponibiliza solicitação, com status “Aberta”.|
|9|PSP do recebedor|Ação|PSP do recebedor consulta periodicamente no DICT a<br>lista de solicitações de devolução com estado “Aberta”<br>que se referem a transações recebidas por seus clientes.<br>Assim que identificar uma solicitação de devolução com<br>estado “Aberta”, o PSP do recebedor verifica se existem<br>recursos disponíveis na conta do usuário recebedor.<br>Caso existam recursos, PSP do recebedor segue para<br>etapa 10.<br>Caso não existam recursos, o fluxo segue diretamente<br>para a etapa 13.|
|10|PSP do recebedor|Mensagem|PSP do recebedor inicia a devolução através de uma<br>pacs.008.<br>Após<br>essa<br>ação,<br>o<br>fluxo<br>segue<br>concomitantemente para as etapas 11 e 13.|
|11|PSP do recebedor|Comunicação|PSP do recebedor envia comunicação para seu usuário,<br>informando sobre a devolução.|
|12|Usuário recebedor|Comunicação|Usuário recebedor recebe comunicação do seu PSP.|
|13|PSP do recebedor|Mensagem|PSP do recebedor envia mensagem para o DICT,<br>alterando o estado da solicitação para “Concluída”, com<br>resultado “Aceita total”, “Aceita parcial” ou “Rejeitada”,<br>conforme o caso.<br>Caso o resultado seja “Rejeitada”, o motivo para rejeição<br>deve ser identificado.|
|14|DICT|Mensagem|DICT recebe mensagem.|

<!-- page 98 -->

|15|DICT|Ação|DICT disponibiliza solicitação, com status “Concluída”.|
|---|---|---|---|
||||PSP do pagador consulta periodicamente no DICT a lista|
|16|PSP do pagador|Ação|de solicitações de devolução com estado “Concluída”|
||||que se referem a transações iniciadaspor seus clientes.|

- _17.3.2 Fluxo de solicitação de devolução por erro do PSP do pagador no envio de ordem de pagamento referente ao Pix Automático (participantes do Pix com acesso indireto ao DICT)_

<!-- page 99 -->

Fluxo inicia após reclamação do usuário pagador ou 1 PSP do pagador Ação identificação pelo próprio PSP do pagador do envio indevido de uma transação de Pix Automático.

<!-- page 100 -->

||||PSP do pagador verifica se houve um erro seu no envio|
|---|---|---|---|
|2|PSP do pagador|Ação|da ordem de pagamento, seja por inconsistência entre a<br>instrução de pagamento enviada pelo PSP do recebedor<br>e os parâmetros da autorização concedida pelo usuário<br>pagador, por não haver uma autorização vigente<br>concedida pelo usuário pagador ou por um erro<br>operacional. Caso tenha havido erro, o fluxo segue<br>concomitantementepara as etapas 3 e 6.|
|3|PSP do pagador|Ação|PSP do pagador devolve os recursos totais para seu<br>cliente,usando recursospróprios.|
|4|PSP do pagador|Comunicação|PSP do pagador envia comunicação ao seu usuário,<br>informando sobre a devolução.|
|5|Usuário pagador|Comunicação|Usuário pagador recebe comunicação do seu PSP.|
|6|PSP do pagador|Comunicação|PSP do pagador envia solicitação de devolução para o<br>PSP com acesso direto|
|7|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>|Comunicação|PSP com acesso direto recebe comunicação.|
||dopagador)|||
|8|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>dopagador)|Mensagem|PSP com acesso direto envia solicitação de devolução<br>para o DICT através da mensagem “Devolução / Criar<br>uma solicitação de devolução”, com o valor a ser<br>devolvido e o motivo “pix_automatico”.|
|9|DICT|Mensagem|DICT recebe mensagem com solicitação de devolução.|
|10|DICT|Ação|DICT disponibiliza solicitação, com status “Aberta”.|
|11|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>do recebedor)|Ação|PSP com acesso direto consulta periodicamente no DICT<br>a lista de solicitações de devolução com estado “Aberta”<br>que se referem a transações recebidas por clientes do<br>PSP do recebedor.|
|12|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>do recebedor)|Comunicação|Assim que identificar uma solicitação de devolução com<br>estado “Aberta”, o PSP com acesso direto comunica o<br>PSP do recebedor sobre a solicitação.|
|13|PSP do recebedor|Comunicação|PSP do recebedor recebe a solicitação de devolução.|
|14|PSP do recebedor|Ação|PSP do recebedor verifica se existem recursos<br>disponíveis na conta do usuário recebedor.|
|15|PSP do recebedor|Comunicação|PSP do recebedor comunica o PSP com acesso direto<br>sobre o resultado da solicitação de devolução.|
||PSP com acesso|||
|16|direto<br>ao<br>DICT<br>(responsável<br>ou|Comunicação|PSP com acesso direto recebe comunicação.|

<!-- page 101 -->

||liquidante do PSP<br>do recebedor)|||
|---|---|---|---|
|17|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>do recebedor)|Ação|PSP com acesso direto verifica o resultado da solicitação<br>de devolução informado pelo PSP do recebedor.<br>Caso a solicitação tenha sido aceita, segue para a etapa<br>18.<br>Caso a solicitação tenha sido rejeitada, segue<br>diretamentepara a etapa 23.|
|18|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>do recebedor)|Mensagem|PSP com acesso direto inicia a devolução através de uma<br>pacs.008.<br>Após<br>essa<br>ação,<br>o<br>fluxo<br>segue<br>concomitantemente para as etapas 19 e 23.|
|19|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>do recebedor)|Comunicação|PSP com acesso direto comunica PSP do recebedor sobre<br>a efetivação da devolução.|
|20|PSP do recebedor|Comunicação|PSP do recebedor recebe comunicação.|
|21|PSP do recebedor|Comunicação|PSP do recebedor envia comunicação para seu usuário,<br>informando sobre a devolução.|
|22|Usuário recebedor|Comunicação|Usuário recebedor recebe comunicação do seu PSP.|
|23|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>do recebedor)|Mensagem|PSP do recebedor envia mensagem para o DICT,<br>alterando o estado da solicitação para “Concluída”, com<br>resultado “Aceita total”, “Aceita parcial” ou “Rejeitada”,<br>conforme o caso.<br>Caso o resultado seja “Rejeitada”, o motivo para rejeição<br>deve ser identificado.|
|24|DICT|Mensagem|DICT recebe mensagem.|
|25|DICT|Ação|DICT disponibiliza solicitação, com status “Concluída”.|
|26|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>dopagador)|Ação|PSP com acesso direto consulta periodicamente no DICT<br>a lista de solicitações de devolução com estado<br>“Concluída” que se referem a transações iniciadas por<br>clientes do PSP do pagador.|
|27|PSP com acesso<br>direto<br>ao<br>DICT<br>(responsável<br>ou<br>liquidante do PSP<br>dopagador)|Comunicação|PSP com acesso direto envia comunicação com o<br>resultado da solicitação de devolução.|
|28|PSP do pagador|Comunicação|PSP do pagador recebe comunicação com o resultado da<br>solicitação de devolução.|

<!-- page 102 -->

## **18 Fluxo de consulta a informações de segurança**

A consulta a informações de segurança deve ser feita com o propósito de alimentar os mecanismos de análise de fraude dos participantes. Ela pode ser utilizada inclusive em processos que não estejam diretamente relacionados ao Pix.

O acesso ao _endpoint_ deve ser feito exclusivamente por iniciativa do próprio participante, sendo vedada a disponibilização da funcionalidade para os usuários finais. Na API do DICT, o _endpoint_ é chamado de “Estatísticas” ( _statistics_ ). A consulta de estatísticas pode estar vinculada a uma chave Pix ( _getEntryStatistics_ ) ou a um usuário ( _getPersonStatistics_ ).

As informações de segurança são atualizadas com um atraso máximo de 12 horas, contadas a partir da ocorrência do último evento, cuja data é indicada pelo campo _watermark_ .

A consulta a informações de segurança vinculadas a CPF ou CNPJ ( _getPersonStatistics_ ) pode ser realizada a critério de cada participante.

A resposta do DICT conterá as seguintes informações:

- a. quantidade de liquidações como recebedor no SPI (S _ettlements_ );

- b. notificações de infração confirmadas e marcações de fraude transacional criadas, com fraude do tipo “falsidade ideológica” ( _ApplicationFrauds_ );

- c. notificações de infração confirmadas e marcações de fraude transacional criadas, com fraude do tipo “conta laranja” ( _MuleAccounts_ );

- d. notificações de infração confirmadas e marcações de fraude transacional criadas, com fraude do tipo “conta fraudador” ( _ScammerAccounts_ );

- e. notificações de infração confirmadas e marcações de fraude transacional criadas, com fraude do tipo “outros” ( _OtherFrauds_ );

- f. notificações de infração confirmadas sem identificação de tipo de fraude ( _UnknownFrauds_ )<sup>25</sup> ;

- g. valor total das notificações confirmadas ( _TotalFraudTransactionAmount_ )<sup>26</sup> ;

- h. quantidade de participantes distintos que confirmaram pelo menos uma notificação contra a chave ou o CPF/CNPJ consultado ( _DistinctFraudReporters_ );

- i. quantidade de notificações ainda não fechadas no momento da consulta ( _OpenReports_ );

- j. quantidade de participantes distintos que possuem notificações ainda não fechadas no momento da consulta ( _OpenReportsDistinctReporters_ );

- k. notificações de infração rejeitadas totais, incluindo as notificações sem identificação do tipo de fraude ( _RejectedReports_ ); e

- l. quantidade de contas do CPF ou do CNPJ vinculadas a chaves Pix (quando um usuário for consultado); ou quantidade de contas distintas às quais a chave esteve associada (quando uma chave for consultada) ( _RegisteredAccounts_ ).

As informações dispostas nas letras “a” a “h” e “k” serão retornadas para os seguintes prazos:

- a. últimos 90 dias;

25 Notificações abertas nas versões anteriores à versão 2.0 da API do DICT.

26 Não entram no cálculo, a nível de usuário, as notificações de infração com fraude do tipo “falsidade ideológica”.

102   •   Manual Operacional do Diretório de Identificadores de Contas Transacionais (DICT) – Versão 8.5

<!-- page 103 -->

- b. últimos 12 meses (sem considerar o mês no qual a consulta é realizada); e

- c. últimos 60 meses (sem considerar o mês no qual a consulta é realizada).

Quando uma chave for consultada ( _getEntryStatistics_ ), as informações dispostas nas letras “a” a “l” serão retornadas tanto para a chave consultada como para o CPF/CNPJ vinculado à chave consultada.

Quando um CPF ou um CNPJ for consultado ( _getPersonStatistics_ ), as informações dispostas nas letras “a” a “l” serão retornadas apenas para o CPF/CNPJ consultado.

Para fins de contagem de prazos das notificações confirmadas, considera-se como data inicial a data em que a notificação foi aceita.

Qualquer ação que possa resultar em modificações nas chaves (exclusão, alteração, portabilidade ou reivindicação de posse) não remove nem invalida as informações de notificação de infração.

As informações de notificações de infração por chave e por usuário são independentes entre si. Assim, caso uma chave seja excluída e, posteriormente, registrada, as informações das notificações de infração serão herdadas pelo novo registro, desde que o conjunto de informações relativas à chave e ao usuário sejam exatamente iguais ao conjunto de informações vinculadas à chave excluída.

As informações de segurança disponibilizadas pelo DICT devem ser utilizadas por cada participante do Pix, a seu critério, em seus processos internos de gerenciamento de risco.

- **18.1 Fluxo de consulta a informações de segurança para o participante do Pix com acesso direto ao DICT**

**<mark># Camada Tipo Descrição</mark>**

<!-- page 104 -->

|1|PSP|Ação|PSP identifica necessidade de consultar informações de<br>segurança|
|---|---|---|---|
|2|PSP|Mensagem|PSP envia mensagem de consulta às informações de<br>segurança ao DICT, identificando a chave Pix ou o CPF/CNPJ<br>que se quer consultar.|
|3|DICT|Mensagem|DICT recebe mensagem com solicitação de consulta.|
|4|DICT|Ação|DICT verifica se a instituição é autorizada a realizar<br>consultas.|
|5|DICT|Ação|DICT verifica se existem informações para a chave Pix ou<br>para o CPF/CNPJ consultado.|
|6|DICT|Ação|Caso existam informações, DICT cria mensagem de<br>resposta, que deve conter as informações de segurança<br>vinculadas à chave Pix ou ao CPF/CNPJ consultado.|
|7|DICT|Ação|Caso não existam informações, DICT cria mensagem de erro<br>informando a inexistência de informações para a chave Pix<br>oupara o CPF/CNPJ consultado.|
|8|DICT|Mensagem|DICT envia mensagem de resposta à consulta.|
|9|PSP|Mensagem|PSP recebe mensagem com a resposta à consulta. Fim do<br>processo.|

- **18.2 Fluxo de consulta a informações de segurança para o participante do Pix com acesso indireto ao DICT**

<!-- page 105 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP com acesso<br>indireto|Ação|PSP com acesso indireto identifica necessidade de<br>consultar informações de segurança|
|2|PSP com acesso<br>indireto|Comunicação|PSP com acesso indireto envia comunicação ao PSP com<br>acesso direto solicitando consulta às informações de<br>segurança, identificando a chave Pix ou o CPF/CNPJ que se<br>quer consultar.|
|3|PSP com acesso<br>direto|Comunicação|PSP com acesso direto recebe comunicação.|
|4|PSP com acesso<br>direto|Mensagem|PSP com acesso direto envia mensagem de consulta às<br>informações de segurança ao DICT, identificando a chave<br>Pix ou o CPF/CNPJ que se quer consultar.|
|5|DICT|Mensagem|DICT recebe mensagem com solicitação de consulta.|
|6|DICT|Ação|DICT verifica se a instituição é autorizada a realizar<br>consultas.|
|7|DICT|Ação|DICT verifica se existem informações para a chave Pix ou<br>para o CPF/CNPJ consultado.|
|8|DICT|Ação|Caso existam informações, DICT cria mensagem de<br>resposta, que deve conter as informações de segurança<br>vinculadas à chave Pix ou ao CPF/CNPJ consultado.|

<!-- page 106 -->

|9|DICT|Ação|Caso não existam informações, DICT cria mensagem de erro<br>informando a inexistência de informações para a chave Pix<br>oupara o CPF/CNPJ consultado.|
|---|---|---|---|
|10|DICT|Mensagem|DICT envia mensagem de resposta à consulta.|
|11|<sup>PSP com acesso</sup><br>direto|Mensagem|PSP com acesso direto recebe mensagem com a resposta à<br>consulta.|
|12|<sup>PSP com acesso</sup><br>direto|Comunicação|<sup>PSP com acesso direto envia comunicação ao PSP com</sup><br>acesso indireto com a resposta à consulta.|
|13|<sup>PSP com acesso</sup><br>indireto|Comunicação|<sup>PSP com acesso indireto recebe comunicação com a</sup><br>resposta à consulta. Fim doprocesso.|

## **19 Consulta de baldes**

O DICT possui um _endpoint_ que permite aos participantes consultarem os seus limites de requisição à API do DICT e o tamanho dos seus baldes no momento da consulta. Esse _endpoint_ tem como objetivo permitir que os participantes façam uma melhor gestão sobre seus baldes, no intuito de evitar seu esvaziamento. Os participantes podem realizar dois tipos de requisição:

- a. listagem de políticas de limitação ( _policies_list_ ): possibilita a obtenção de uma lista contendo, para cada política de requisições, a quantidade de fichas disponíveis no balde no momento da consulta, a capacidade máxima do balde, a quantidade de reposição periódica de fichas, o período de reposição de fichas e a categoria em que o participante está enquadrado (para o balde de consulta de chaves); e

- b. consulta de política de limitação ( _policies_read_ ): permite ao participante consultar, para uma política de requisições individual, a quantidade de fichas disponíveis no balde no momento da consulta, a capacidade máxima do balde, a quantidade de reposição periódica de fichas, o período de reposição de fichas e a categoria em que o participante está enquadrado (para o balde de consulta de chaves).

Na consulta de política de limitação, o participante deve informar como _input_ o nome da política de requisições.

<!-- page 107 -->

## **20 Fluxo de Recuperação de Valores**

A Recuperação de Valores é um aprimoramento do Mecanismo Especial de Devolução **para casos relacionados a fraudes e golpes** . Esse processo permite rastrear e bloquear recursos com suspeita de fraude não apenas na conta de destino da transação original realizada pela vítima, mas também em transações subsequentes, aumentando as chances de recuperação. Isso é viabilizado por meio do bloqueio de saldo em contas sob suspeita, análise pelos participantes envolvidos e posterior devolução dos valores bloqueados diretamente para a conta da vítima, caso se conclua que a transação foi de fato fraudulenta. A Recuperação de Valores pode ser utilizada para contestar uma transação de pagamento (pacs.008) ou uma transação de devolução (pacs.004).

A instauração da Recuperação de Valores deve ser feita pelo prestador de serviço de pagamento do usuário pagador sempre que houver identificação de conduta supostamente fraudulenta ou recebimento de uma reclamação por parte do cliente. O participante que inicia o processo é denominado **participante recuperador** , e a transação que dá origem à solicitação é chamada de **transação raiz** , sempre tendo um cliente seu como pagador. No caso de contestação de uma transação de devolução por suposta fraude atribuída ao usuário pagador da transação original, o participante recuperador passa a ser o PSP do usuário recebedor que está solicitando a Recuperação de Valores, tendo como transação raiz a própria transação de devolução.

**A abertura da Recuperação de Valores deve ocorrer de forma imediata, logo após a identificação da suspeita de fraude ou o recebimento da reclamação por parte do usuário.** A análise do mérito da solicitação deve ser realizada após a instauração do processo, com o objetivo de agilizar o bloqueio dos recursos nas contas sob suspeita. **Nos casos de contestação de uma transação de devolução, no entanto, o participante pode realizar a análise de mérito da reclamação do usuário antes de abrir a Recuperação de Valores** .

Uma Recuperação de Valores pode ter os seguintes estados no DICT:

- Aberta ( _CREATED_ ): a Recuperação de Valores foi aberta pelo PSP;

- Rastreada ( _TRACKED_ ): o grafo de rastreamento de transações da Recuperação de Valores foi criado;

- Aguardando análises ( _AWAITING_ANALYSIS_ ): as notificações de infração geradas estão sendo analisadas pelos participantes recebedores;

- Analisada ( _ANALYSED_ ): todas as notificações de infração geradas foram fechadas;

- Em fase de devolução ( _REFUNDING_ ): etapa de devolução em andamento;

- Completada ( _COMPLETED_ ): recuperação de valores concluída; ou

- Cancelada ( _CANCELLED_ ): a Recuperação de Valores foi cancelada pelo PSP que a abriu.

Os campos de uma Recuperação de Valores são os seguintes:

|**Campo **|**Obrigatoriedade**|**Descrição**|
|---|---|---|
|ID da transação raiz|Obrigatório|Identificador da transação original|
|(_RootTransactionId_)||(_EndToEndID_)<br>ou<br>identificador<br>da<br>transação de devolução (_RtrId_), em caso<br>de<br>contestação<br>de<br>transação<br>de<br>devolução.|
|Causa da fraude|Obrigatório|Domínios:|
|(_SituationType_)||• Scam:golpe/estelionato|

<!-- page 108 -->

|||• _Account_takeover_: transação não<br>autorizada<br>• _Coercion_: crime de coerção<br>• _Fraudulent_access_: acesso e<br>autorização fraudulenta<br>• _Other_: outros|
|---|---|---|
|Informação<br>de<br>contato<br>(_ContactInformation_)|Obrigatório|Campos E-mail (_Email_) e telefone<br>(_Phone_) de contato da área responsável<br>do participante que abriu a Recuperação<br>de<br>Valores,<br>para<br>obtenção<br>de<br>esclarecimentos sobre o caso.|
|Comentários (_ReportDetails_)|Obrigatório,<br>caso<br>_SituationType = “OTHER”_|Campo de texto livre, com informações<br>que possam auxiliar a análise da<br>notificação pelo outro PSP envolvido na<br>transação.|
|Parâmetros<br>do<br>Grafo<br>de<br>Rastreamento<br>(_TrackingGraphParameters_)|Opcional|Subcampos:<br>• _MinTransactionAmount_: Valor<br>mínimo da transação para ser<br>incluída no grafo.<br>• _MaxTransactions_: Número máximo<br>de transações.<br>• _HopWindow_: Janela máxima de<br>tempo entre transação que entra em<br>uma conta e transação que sai.<br>• _MaxHops_: Profundidade máxima do<br>grafo.|

Os campos _“Email”_ e _“Phone”_ (integrantes de _ContactInformatipon_ ) devem ser preenchidos com informações válidas e atualizadas. O objetivo é facilitar o contato entre os PSPs para troca de informações e esclarecimentos sobre a suspeita de fraude em questão.

A profundidade do grafo de rastreamento é dada pela sua quantidade de camadas. A transação raiz é considerada a primeira camada. Todas as transações realizadas pelo recebedor da transação raiz compõem a segunda camada; as transações feitas pelos recebedores da segunda camada formam a terceira camada, e assim sucessivamente.

### **20.1 Regras gerais**

Uma Recuperação de Valores possui as seguintes etapas:

- I - **instauração** : abertura do procedimento de Recuperação de Valores, solicitada pelo participante recuperador;

- II - **rastreamento** : seleção de um conjunto ordenado de transações a partir da transação raiz contestada, denominado grafo de rastreamento;

- III - **priorização** : seleção de um conjunto ordenado de transações do grafo de rastreamento que representam o caminho mais provável de dispersão dos recursos oriundo da fraude ou golpe;

<!-- page 109 -->

- IV - **bloqueio** : abertura das notificações de infração pelo DICT e recebimento pelos prestadores de serviço de pagamento das transações selecionadas na etapa de priorização, com imediato bloqueio dos recursos solicitados;

- V - **análise** : avaliação, pelos participantes notificados, quanto à procedência da suspeita de fraude;

- VI - **devolução** : envio de pedidos de devolução aos participantes que identificaram contas de seus clientes envolvidos na pulverização de recursos, além da efetiva devolução, em caso de disponibilidade de saldo.

Após a instauração da Recuperação de Valores, as etapas de rastreamento, priorização e bloqueio ocorrem em sequência e sem intervenção do participante recuperador. As etapas de análise e devolução requerem a interação dos participantes com o DICT. O processo completo é descrito nas seções a seguir.

#### _20.1.1 Instauração_

O participante recuperador inicia o processo através do _endpoint CreateFundsRecovery_ , informando a transação contestada e os parâmetros _TrackingGraphParameters_ . O DICT utilizará esses parâmetros para construir um grafo de rastreamento, sobre o qual será realizada a priorização dos caminhos de bloqueio, e disponibilizar as notificações de infração, o que culminará na etapa de análise.

Quando o participante informar, na abertura da Recuperação de Valores, uma transação do tipo pacs.008, o DICT considerará que se trata de uma Recuperação de Valores para solicitação de devolução, na qual a suspeita de fraude recai sobre o usuário recebedor. Por outro lado, se o participante instaurar uma Recuperação de Valores informando uma transação do tipo pacs.004, o DICT assumirá que se trata de Recuperação de Valores para contestação de transação de devolução, em que a suspeita de fraude recai sobre o usuário pagador da transação original. Apesar da diferença de enquadramento, o processo da Recuperação de Valores para os dois casos é exatamente o mesmo. A única restrição para a contestação de uma pacs.004 é que ela não seja uma devolução proveniente de falha operacional. Ressalta-se, por fim, que não é possível abrir Recuperação de Valores para uma transação pacs.008 com finalidade “IPRT”<sup>27</sup> .

O DICT validará se a transação está dentro do prazo permitido para contestação, que é de 80 dias tanto para transação original (pacs.008) quanto para transação de devolução (pacs.004).

Quando a transação contestada for uma devolução, o campo “ _SituationType”_ da Recuperação de Valores deverá ser preenchido com “ _other_ ”. Sempre que isso ocorrer, o campo “ _ReportDetails_ ” deverá conter a explicação detalhada do caso.

Só é possível abrir uma Recuperação de Valores por transação, mesmo em caso de cancelamento. Caso uma Recuperação de Valores seja cancelada, entende-se que a transação não se enquadrava no escopo do MED, não sendo possível nova abertura. Da mesma forma, não é possível abrir uma Recuperação de Valores para uma transação já contestada diretamente por meio de notificação de infração, ainda que essa notificação tenha sido cancelada.

#### _20.1.2 Rastreamento_

> 27 A Recuperação de Valores pressupõe que há suspeita de fraude sobre o usuário recebedor da transação contestada. Como a transação pacs.008 com finalidade IPRT é a devolução de uma transação identificada na etapa de rastreamento, não é possível atribuir ao usuário recebedor desta devolução a suspeita de fraude, uma vez que ele não contestou diretamente a transação que foi objeto da devolução.

<!-- page 110 -->

O Banco Central estabelecerá os critérios mínimos para que uma transação seja rastreável. Os participantes serão comunicados sobre os critérios vigentes e eventuais mudanças.

Considerando os critérios mínimos mencionados acima, a partir dos parâmetros do grafo de rastreamento ( _TrackingGraphParameters_ ) o DICT pesquisará se há transações que atendam aos parâmetros informados. Quando houver um grafo que atenda aos parâmetros informados, o DICT responderá com um **grafo de rastreamento** . Caso contrário, a resposta será vazia. O grafo de rastreamento conterá somente uma transação caso apenas a transação raiz seja identificada.

#### _20.1.3 Priorização_

Utilizando a resposta da etapa de rastreamento, o DICT definirá uma **priorização de caminhos de bloqueio** usando um algoritmo próprio, na **etapa de priorização** .

A priorização de caminhos de bloqueio é uma lista de transações, que deve atender pelo menos aos seguintes critérios:

- 1) A transação raiz está incluída;

- 2) Todas as transações fazem parte do grafo de rastreamento;

- 3) Aciclicidade, ou não existência de ciclos<sup>28</sup> ;

- 4) Conectividade: todas as transações incluídas partem de contas que são recebedoras de pelo menos uma transação incluída.

#### _20.1.4 Solicitação de bloqueio_

Concluída a etapa de priorização, prossegue-se à etapa de bloqueio, em que o DICT disponibilizará notificações de infração aos PSPs recebedores das transações priorizadas, chamados neste processo de **participantes recebedores.** O DICT enviará simultaneamente as notificações de infração para o participante recebedor da transação raiz e para os demais participantes recebedores das transações subsequentes. Ao receberem as notificações, eles deverão bloquear imediatamente os recursos solicitados nas contas de seus usuários, até o limite do saldo disponível. O valor solicitado para bloqueio corresponde ao valor do campo _InfractionAmount_ da Notificação de Infração, quando ele estiver preenchido, ou ao valor da transação, caso o campo _InfractionAmount_ esteja vazio. Os participantes recebedores também deverão efetuar novos bloqueios caso entrem novos recursos e o valor bloqueado ainda seja inferior ao solicitado.

**É possível que a mesma transação seja incluída no grafo de rastreio de diferentes Recuperações de Valores. Caso isso aconteça, o PSP poderá receber mais de uma Notificação de Infração para a mesma transação. Neste caso, o valor total a ser bloqueado será a soma dos valores de bloqueio solicitados nas notificações de infração recebidas, limitado ao valor da transação.** _20.1.5 Análise_

Durante a **etapa de análise** , cada participante recebedor analisa as notificações de infração e avalia se a suspeita de participação de seu cliente na dispersão dos recursos oriundos de fraude se confirma.

28 Um grafo é acíclico quando não tem voltas ou caminhos que formam um círculo. Ou seja, ao seguir o caminho do dinheiro — de quem enviou para quem recebeu —, nunca se retorna a um ponto anterior passando por outros intermediários.

<!-- page 111 -->

Mesmo não havendo saldo na conta, se o participante recebedor concluir que a transação fez parte do esquema de dispersão do dinheiro da fraude, ele deve aceitar a notificação para permitir que as transações posteriores sejam objeto da etapa de devolução subsequente.

O PSP pode identificar a camada do grafo de rastreamento correspondente à transação sob análise pelo atributo _TransactionDepth_ da Notificação de Infração. No caso da transação raiz, o valor será 1. Para as transações subsequentes, o valor corresponderá ao nível em que a transação se encontra no grafo de rastreamento. As notificações de infração não vinculadas à uma Recuperação de Valores (ou seja, criadas na versão original do MED) terão o atributo _TransactionDepth = 1_ .

**É importante ressaltar que a mesma transação pode ser priorizada e incluída no grafo de rastreamento de várias Recuperações de Valores. Nessa situação, o PSP recebe diversas notificações de infração, sendo que cada uma se refere a uma Recuperação de Valor distinta.** Neste caso, o PSP deve analisar cada notificação de infração no contexto da respectiva Recuperação de Valor e de posse de todas as informações disponíveis no momento da análise.

Cabe destacar também que o campo _ReporterParticipant_ da Notificação de Infração corresponde sempre ao PSP pagador da transação vinculada à notificação (campo _TransactionId_ ). Sendo assim, no caso de notificação de infração de transação subsequente, o _ReporterParticipant_ é o PSP que efetivamente realizou o pagamento da transação, e não o PSP recuperador da Recuperação de Valores.

A aceitação de uma notificação gera uma marcação de fraude ao usuário recebedor da transação subjacente, independentemente de a devolução ser efetuada ou não. A rejeição de uma notificação de infração gera o cancelamento imediato, pelo DICT, das notificações de infração subsequentes que não estejam mais conectadas ao pagador da transação raiz. A etapa de análise se encerra quando não houver mais nenhuma notificação de infração pendente de análise.

O participante recuperador também deve realizar a análise de mérito da reclamação do usuário pagador e cancelar a Recuperação de Valores caso entenda que não se trata de um caso de fraude ou golpe. O cancelamento deve ser feito mesmo que as notificações já tenham sido analisadas e fechadas pelos PSPs recebedores. Para cancelar a Recuperação de Valores, o PSP recuperador deve seguir o disposto na seção 20.1.10 “Cancelamento da Recuperação de Valores”.

Durante a etapa de análise, o participante recuperador deve consultar periodicamente o _endpoint ListEventNotifications_ para verificar o encerramento dessa etapa, indicado pelo evento _FUNDS_RECOVERY_ANALYSED_ da entidade _FUNDS_RECOVERY_ . **Todos os participantes que tiverem aceitado as notificações de infração deverão aguardar o recebimento da solicitação de devolução, o encerramento ou o cancelamento da Recuperação de Valores para desbloquear os recursos nas contas de seus usuários** .

Se todas as notificações de infração forem rejeitadas ou canceladas, a Recuperação de Valores é automaticamente concluída e passa para a situação _COMPLETED_ .

Maiores detalhes envolvendo os procedimentos relativos à notificação de infração encontram-se na seção 10.1 “Notificação de infração para solicitação de devolução”.

#### _20.1.6 Devolução_

<!-- page 112 -->

Assim que a etapa de análise tiver sido cumprida, caso a Recuperação de Valores não tenha sido concluída pelo DICT devido à impossibilidade de haver devolução, o participante recuperador tem até 72 horas para iniciar a **etapa de devolução,** por meio do _endpoint RefundFundsRecovery_ . Durante esse período, o PSP recuperador pode continuar fazendo a análise do mérito da Recuperação de Valores. **Caso o PSP recuperador identifique que o pedido não deveria ter sido aberto, por qualquer motivo, ele deve cancelar a Recuperação de Valores e não iniciar a etapa de devolução** , mesmo que os PSPs recebedores tenham aceitado as notificações. Em caso de cancelamento, deve-se seguir o disposto na seção 20.1.10 “Cancelamento da Recuperação de Valores”. **O DICT concluirá automaticamente, passando para a situação** **_COMPLETED_ , a Recuperação de Valor cuja etapa de devolução não tenha sido iniciada dentro do prazo de 72 horas.**

Uma vez iniciada a etapa de devolução, o DICT constrói o **grafo de devolução** com base nas transações cujas notificações de infração foram aceitas e que estejam conectadas à transação raiz por meio de um caminho contínuo de notificações também aceitas.

As solicitações de devolução são realizadas de forma sequencial, sendo cada uma enviada após a conclusão da anterior, na ordem estabelecida pelo DICT. O valor de cada solicitação será, cumulativamente, menor ou igual, a:

- 1) o valor a ser bloqueado ( _InfractionAmount_ ) da notificação de infração associada à transação objeto da devolução;

- 2) o valor em aberto, dado pelo valor da transação raiz subtraído do valor total das devoluções efetivamente realizadas até aquele momento no processo de Recuperação de Valores.

Todas as devoluções devem ser efetivadas por meio de transações Pix em favor do usuário pagador da transação raiz, até o limite do valor bloqueado.

O campo _RefundAccount_ será informado vazio quando a solicitação de devolução se referir à própria transação raiz. Nessa hipótese, a devolução deve ser feita por meio de uma mensagem pacs.004, exceto quando a transação raiz já for uma pacs.004, situação em que a devolução deverá ser realizada por meio de uma mensagem pacs.008 preenchida com os dados dos usuários pagador e recebedor da transação raiz, em posições invertidas.

Para as demais transações identificadas na etapa de rastreio (transações subsequentes à transação raiz), o campo _RefundAccount_ virá preenchido. Nesses casos, os participantes recebedores devem debitar a conta de seus usuários e enviar uma transação Pix por meio de uma mensagem pacs.008, na qual deve figurar como pagador o próprio PSP que efetua a devolução. Além disso, o campo _finalidadeDaTransacao_ deve ser preenchido com o valor “IPRT”. **O correto preenchimento desta mensagem pacs.008 é fundamental, pois o DICT validará as características da transação no momento do fechamento da solicitação de devolução** .

Ao fechar a solicitação de devolução, **o participante recebedor deve informar ao DICT o valor efetivamente devolvido através do campo** **_EffectiveRefundedAmount_** . **Não há mais necessidade de o participante monitorar a conta após a conclusão da solicitação de devolução, em caso de devolução parcial ou rejeição da solicitação por ausência de saldo** . Até que o atributo _MonitorAccount_ seja definitivamente excluído da API, o DICT enviará sempre o valor “ _false”_ neste campo.

Maiores detalhes envolvendo os procedimentos relativos à solicitação de devolução encontram-se na seção 17 “Fluxo de solicitação de devolução”.

<!-- page 113 -->

#### _20.1.7 Desbloqueio dos recursos_

O desbloqueio dos recursos pelo participante recebedor deve ocorrer apenas nos seguintes momentos:

- após rejeitar a notificação de infração;

- após concluir a solicitação de devolução; ou

- caso a Recuperação de Valores seja cancelada ou encerrada.

O PSP recebedor deve comunicar imediatamente o seu usuário sobre o desbloqueio dos recursos, conforme disposições do manual de Requisitos Mínimos para a Experiência do Usuário.

#### _20.1.8 Recuperação de valores para transações liquidadas nos sistemas dos participantes_

É possível instaurar uma Recuperação de Valores para uma transação Pix liquidada fora do SPI, desde que ela atenda aos critérios mínimos para ser rastreável e aos parâmetros que permitem a geração do grafo de rastreamento. Caso a transação seja identificada, o processo ocorre normalmente.

As operações liquidadas fora do SPI que estejam fora desses limites não são reconhecidas pelo processo de Recuperação de Valores. Nesses casos, o participante deve conduzir a solicitação de devolução por meio de um procedimento que não envolva o DICT, mas que ainda esteja em conformidade com as regras do MED. No caso de uma transação dentro de um mesmo participante, ele deverá se encarregar de bloquear o saldo, analisar a ocorrência de golpe ou fraude e processar a devolução conforme a sua conclusão. No caso de transações entre participantes distintos, mas sob um mesmo liquidante, a intermediação da devolução, seguindo as diretrizes estabelecidas pelo MED, deverá ficar a cargo do participante liquidante.

Nessas situações, caso haja confirmação de que um usuário recebedor esteve envolvido em alguma transação fraudulenta, o participante deve registrar a marcação de fraude no DICT, por meio da notificação de infração para marcação de fraude transacional, conforme descrito na seção 10.2 Notificação de infração para marcação de fraude transacional.

#### _20.1.9 Contestação de transação de devolução por fraude_

O usuário recebedor pode contestar qualquer transação de devolução, desde que ela não tenha sido realizada para a devolução de uma falha operacional. De forma não exaustiva, alguns exemplos legítimos de contestação de uma devolução são:

- devolução da transação raiz em uma Recuperação de Valores que foi aberta pelo usuário pagador com o propósito de fraudar o usuário recebedor;

- devolução proativa sob coação.

A contestação pode ser feita em até 80 dias após a transação de devolução.

Neste caso, o PSP do usuário recebedor deve abrir uma Recuperação de Valores e informar a transação de devolução (pacs.004) que está sendo contestada. **O PSP pode analisar o mérito da solicitação do usuário antes de abrir a Recuperação de Valores.** O fluxo é exatamente o mesmo da Recuperação de Valores para solicitação de devolução e a transação de devolução contestada será a transação raiz da nova Recuperação de Valores.

<!-- page 114 -->

**Se o PSP recebedor da transação de devolução aceitar a notificação de infração, ele deverá cancelar a Recuperação de Valores aberta anteriormente** , caso exista, para que as marcações de fraude geradas indevidamente possam ser canceladas pelo DICT (ver seção 20.1.10 Cancelamento da Recuperação de Valores), e devolver os recursos recebidos, incluindo recursos de transações subsequentes.

#### _20.1.10 Cancelamento da Recuperação de Valores_

Uma Recuperação de Valores pode ser cancelada a qualquer momento, inclusive após ter sido concluída. Apenas o PSP recuperador que abriu a Recuperação de Valores pode cancelá-la. Ele deve fazer isso nas seguintes situações:

1. caso identifique que a Recuperação de Valores foi aberta indevidamente, por não se enquadrar nas situações de ressarcimento por fraude do MED; ou

2. após aceitar uma notificação de infração para contestação de transação de devolução, cuja transação original corresponde à transação raiz da Recuperação de Valores aberta por ele.

**Após cancelar a Recuperação de Valores, o PSP recuperador deve devolver os recursos recebidos a cada um dos PSPs recebedores, desde que haja saldo suficiente na conta do usuário para viabilizar as devoluções.** Se o PSP recuperador receber uma solicitação de devolução para uma transação já devolvida, ele deve aceitá-la, informando o identificador da transação realizada e o valor efetivamente devolvido. Dessa forma, o DICT utiliza a informação do valor já devolvido ( _EffectiveRefundedAmount_ ) para deduzir do montante a ser solicitado na nova Recuperação de Valores.

**Caso o PSP recuperador devolva a transação para um PSP recebedor de transação subsequente, este deve creditar os recursos na conta do seu cliente, uma vez que a devolução da pacs.008 deve resultar na devolução dos recursos para a conta do próprio PSP** , que foi quem figurou como pagador da pacs.008 original.

Todos os PSPs que receberam notificações de infração e que não as tenham rejeitado serão comunicados sobre o cancelamento da Recuperação de Valores por meio do evento _FUNDS_RECOVERY_CANCELLED_ (ver seção de eventos Relacionados a Recuperação de Valores) _._ Além disso, ao receber um pedido de cancelamento da Recuperação de Valores, o DICT cancelará todas as notificações de infração vinculadas a ela. Se a recuperação de valores estiver na etapa de devolução, o DICT cancelará as solicitações de devolução que estiverem em aberto e interromperá a etapa de devolução, alterando o estado da Recuperação de Valores para _CANCELLED_ .

**O cancelamento de uma Recuperação de Valores é definitivo, pois não é permitida a abertura de uma nova Recuperação de Valores para a mesma transação, ainda que a anterior tenha sido cancelada** .

#### _20.1.11 Alteração da Recuperação de Valores_

Caso o PSP recuperador deseje alterar ou complementar as informações da Recuperação de Valores, poderá fazer isso através do _endpoint updateFundsRecovery._ É possível alterar uma Recuperação de Valores que esteja nos estados “ _CREATED_ ”, “ _TRACKED_ “ ou “ _AWAITING_ANALYSIS_ ”. A API do DICT indicará quais campos podem ser alterados.

Os participantes tomarão conhecimento da alteração por meio do evento “ _FUNDS_RECOVERY_INFORMATION_UPDATED_ ” (ver seção 21 Notificações de eventos). As alterações feitas na Recuperação de Valores não são replicadas nas Notificações de Infração. Em caso de

<!-- page 115 -->

recebimento do evento acima, o PSP deve consultar a Recuperação de Valores para ver as informações atualizadas.

### **20.2 Fluxo de instauração e solicitação de bloqueio**

Para fins de clareza, esse fluxo ilustra somente o caso para participantes diretos. No caso de participantes que acessam o DICT de forma indireta, a comunicação com o DICT é intermediada por um participante direto, conforme acordado entre as partes.

<!-- page 116 -->



<!-- page 117 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|Usuário pagador|Ação|Início do processo. Usuário pagador acessa<br>canal de atendimento e solicita abertura do<br>MED referente a uma determinada transação<br>por motivo de fraude ougolpe.|
|2|Usuário pagador|Comunicação|Usuário pagador envia solicitação de abertura<br>do MED.|
|3|PSP recuperador|Comunicação|PSP<br>recuperador<br>recebe<br>solicitação<br>de<br>abertura do MED.|
|4|PSP recuperador|Ação|PSP recuperador recupera os dados da<br>transação raiz.|
|5|PSP recuperador|Decisão|PSP recuperador verifica se a transação raiz foi<br>realizada nos últimos 80 dias corridos (tanto<br>para PACS.008 quanto para PACS.004).<br>Se a transação tiver ocorrido há mais tempo do<br>que o permitido, o PSP recuperador deve<br>seguir para a etapa 6.<br>Caso contrário, deve seguirpara a etapa 9.|
|6|PSP recuperador|Ação|PSP<br>recuperador<br>rejeita<br>solicitação<br>de<br>devolução.|
|7|PSP recuperador|Comunicação|PSP recuperador envia notificação, informando<br>ao usuário pagador sobre a rejeição da<br>solicitação de devolução.|
|8|Usuário pagador|Comunicação|Usuário pagador recebe a notificação acerca da<br>rejeição da solicitação de devolução. Fim do<br>processo.|
|9|PSP recuperador|Comunicação|Caso a transação tenha sido liquidada fora do<br>SPI, como no caso entre usuários com conta no<br>mesmo participante ou em participantes de<br>um mesmo liquidante e não se enquadrar nos<br>limites operacionais para ser rastreada, o PSP<br>recuperador deverá resolver a devolução<br>internamente, conforme explicado na seção<br>20.1.8 Recuperação de valores para transações<br>liquidadas nos sistemas dos participantes.<br>Nos outros casos, o PSP recuperador envia<br>comunicação<br>solicitando<br>a<br>criação<br>de<br>Recuperação de Valores no DICT através da<br>mensagem “Recuperação de Valores / Criar<br>Recuperação de Valores”, informando os<br>Parâmetros do Grafo de Rastreamento.|
|10|DICT|Comunicação|DICT recebe mensagem solicitando a criação<br>de Recuperação de Valores.|

<!-- page 118 -->

|11|DICT|Ação|DICT cria Recuperação de Valores com Status<br>“CREATED” e constrói grafo de rastreamento e<br>calcula a Priorização de Caminhos de Bloqueio.|
|---|---|---|---|
|12|DICT|Ação|DICT disponibiliza notificações de Infração aos<br>PSPs<br>recebedores<br>das<br>transações<br>na<br>Priorização<br>de<br>Caminhos<br>de<br>Bloqueio<br>calculada, com status "Aberta" e atualiza o<br>Status da Recuperação de Valores para<br>“WAITING_ANALYSIS”.|
|13|DICT|Mensagem|DICT envia mensagem ao PSP recuperador,<br>indicando o sucesso da transação.|
||||PSP recuperador recebe a mensagem de|
|14|PSP recuperador|Comunicação|sucesso da transação e todos prosseguem para<br>a etapa de análise. Fim doprocesso.|

### **20.3 Fluxo de análise**

Para fins de clareza, esse fluxo ilustra somente o caso para participantes diretos. No caso de participantes que acessam o DICT de forma indireta, a comunicação com o DICT é intermediada por um participante direto, conforme acordado entre as partes.

Este fluxo se refere à etapa de análise da Recuperação de Valores, que se inicia com a disponibilização das notificações de infração aos PSPs recebedores pelo DICT e termina quando todas as notificações são concluídas. **O fluxo descrito na raia “PSP recebedor” representa o fluxo de análise da notificação de infração que cada PSP recebedor deve seguir ao receber uma notificação. Isso inclui tanto o PSP recebedor da transação raiz quanto os PSPs recebedores de transações subsequentes.**

<!-- page 119 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|DICT|Ação|Início do processo. DICT disponibiliza notificações de<br>infração aos PSPs recebedores das transações na<br>priorização de caminhos de bloqueio calculada, com<br>status "Aberta".|
|2|PSP do recebedor|Ação|PSP do recebedor consulta periodicamente no DICT<br>a lista de notificações de infração com estado<br>“Aberta” e com motivo “Solicitação de devolução”,<br>através da mensagem “Notificação de Infração /<br>Listar Notificações de Infração”.|
|3|PSP do recebedor|Ação|PSP do recebedor identifica notificação de infração<br>com estado “Aberta” e altera seu estado para<br>“Recebida” através da mensagem “Notificação de<br>Infração / Receber Notificação de Infração”.|
|4|PSP do recebedor|Ação|PSP do recebedor bloqueia imediatamente o<br>montante total da transação na conta do usuário<br>recebedor.<br>Caso o montante disponível na conta do usuário<br>recebedor seja menor doque o valor da transação|

<!-- page 120 -->

||||raiz, o PSP do recebedor bloqueia o montante total<br>disponível.|
|---|---|---|---|
|5|PSP do recebedor|Decisão|PSP do recebedor analisa a notificação de infração.<br>Conforme determina o Manual de Tempos do Pix,<br>ele tem sete dias para informar ao DICT o resultado<br>da análise. Caso a notificação não seja aceita, o fluxo<br>segue para a etapa 6.<br>Caso a notificação seja aceita, o fluxo segue para a<br>etapa 7.|
|6|PSP do recebedor|Ação|PSP do recebedor desbloqueia recursos que haviam<br>sido bloqueados na conta do usuário recebedor.|
|7|PSP recebedor|Mensagem|PSP do recebedor envia mensagem ao DICT,<br>alterando o estado da notificação de infração para<br>“Concluída” através da mensagem “Notificação de<br>Infração / Fechar Notificação de Infração”.|
|8|DICT|Mensagem|DICT recebe mensagem, solicitando alteração do<br>statuspara “Concluída”.|
|9|DICT|Ação|DICT disponibiliza notificação de infração, com<br>status “Concluída”. Caso a notificação tenha sido<br>rejeitada, DICT cancela as notificações de infração<br>vinculadas às transações subsequentes que não<br>formem um caminho conexo desde o pagador da<br>transação raiz.|
|10|DICT|Decisão|DICT verifica se todas as notificações de infração já<br>foram concluídas.<br>Caso haja notificação(ões) que não esteja(m)<br>concluída(s), o fluxo segue para a etapa 11.<br>Caso todas as notificações estejam concluídas, o<br>fluxo seguepara a etapa 12.|
|11|DICT|Ação|DICT aguarda a conclusão das notificações restantes.<br>O fluxo voltapara a etapa 10.|
|12|DICT|Ação|DICT conclui a etapa de Análise. Fim doprocesso.|

### **20.4 Fluxo de devolução**

Para fins de clareza, esse fluxo ilustra somente o caso para participantes diretos. No caso de participantes que acessam o DICT de forma indireta, a comunicação com o DICT é intermediada por um participante direto, conforme acordado entre as partes.

Da mesma forma, para fins de clareza na visualização do fluxo, o processo de devolução foi dividido em duas etapas: etapa de devolução da transação raiz e etapa de devolução das transações seguintes. Assim, os dois fluxos são complementares e o segundo se inicia imediatamente após a conclusão do primeiro.

<!-- page 121 -->

**_Etapa de devolução da transação raiz:_**

<!-- page 122 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|PSP recuperador|Ação|Início do processo. PSP recuperador identifica a<br>ocorrência do evento FUNDS_RECOVERY_ANALYSED<br>em consulta periódica ao_endpoint_de eventos do<br>DICT,<br>referente<br>à<br>Recuperação<br>de<br>Valores<br>instaurada.|
|2|PSP recuperador|Mensagem|PSP recuperador envia mensagem “Recuperação de<br>Valores/ Solicitar Devolução” ao DICT.|
|3|DICT|Mensagem|DICT recebe mensagem para iniciar devolução na<br>Recuperação de Valores.|
|4|DICT|Ação|DICT identifica, dentre os PSPs que aceitaram as<br>notificações de infração, quais formam o maior grafo<br>conexo a partir da transação raiz, i.e., qual a maior<br>cadeia de transações com notificações de infração<br>aceitas que formam um caminho contínuo desde a<br>transação raiz.|
|5|DICT|Decisão|DICT verifica se o grafo contém alguma transação.<br>Se não contiver nenhuma transação, segue para a<br>etapa 6.<br>Se esse grafo contiver pelo menos uma transação,<br>seguepara a etapa 10.|
|6|DICT|Ação|DICT disponibiliza no_endpoint_de eventos a<br>conclusão da Recuperação de Valores.|
|7|PSP recuperador|Ação|PSP recuperador identifica a ocorrência do evento<br>FUNDS_RECOVERY_COMPLETED<br>em<br>consulta<br>periódica ao_endpoint_de eventos do DICT, referente<br>à Recuperação de Valores instaurada.|
|8|PSP recuperador|Mensagem|PSP recuperador notifica o usuário pagador sobre a<br>finalização doprocesso de Recuperação de Valores.|
|9|Usuário pagador|Comunicação|Usuário pagador recebe notificação sobre a<br>finalização do processo de Recuperação de Valores.<br>Fim doprocesso.|
|10|DICT|Ação|DICT disponibiliza Solicitação de Devolução ao PSP<br>recebedor da transação raiz.|
|11|PSP do recebedor<br>da transação raiz|Ação|PSP do recebedor da transação raiz identifica<br>solicitação de devolução com estado “Aberta” em<br>consulta periódica ao DICT, referente a transação<br>recebidapelo usuário recebedor da transação raiz.|
|12|PSP do recebedor<br>da transação raiz|Decisão|PSP do recebedor da transação raiz verifica se<br>existem recursos disponíveis na conta do usuário<br>recebedor.<br>Caso existam recursos, PSP do recebedor segue para<br>etapa 13.|

<!-- page 123 -->

||||Se não existirem recursos disponíveis na conta, o<br>fluxo segue diretamentepara a etapa 16.|
|---|---|---|---|
|13|PSP do recebedor<br>da transação raiz|Ação|PSP do recebedor da transação raiz envia ordem de<br>devolução (envio da pacs.004) imediatamente.<br>No caso de a transação raiz já ser uma PACS.004,<br>deve ser usada uma PACS.008.|
|14|PSP do recebedor<br>da transação raiz|Comunicação|PSP do recebedor da transação raiz envia<br>comunicação para o usuário recebedor da transação<br>raiz, informando sobre a devolução.|
|15|Usuário recebedor<br>da transação raiz|Comunicação|<sup>Usuário recebedor da transação raiz recebe</sup><br>comunicação do seu PSP. Fim doprocesso.|
|16|PSP do recebedor<br>da transação raiz|Mensagem|PSP do recebedor da transação raiz envia mensagem<br>para o DICT, alterando o estado da solicitação para<br>“Concluída”, com resultado “Aceita total”, “Aceita<br>parcial” ou “Rejeitada”, conforme o caso.<br>Caso o resultado seja “Rejeitada”, o motivo para<br>rejeição deve ser identificado.|
|17|DICT|Mensagem|DICT recebe mensagem de conclusão da devolução.|
|18|DICT|Ação|DICT atualiza o saldo devolvido na Recuperação de<br>Valores. Fim doprocesso.|

<!-- page 124 -->

**_Etapa de devolução das transações seguintes:_**

<!-- page 125 -->

|**#**|**Camada**|**Tipo **|**Descrição**|
|---|---|---|---|
|1|DICT|Ação|DICT verifica se há saldo remanescente da<br>Recuperação<br>de<br>Valores<br>e<br>recebedores<br>na<br>sequência, seguindo a priorização definida pelo<br>DICT. Em caso afirmativo, o fluxo segue para o passo<br>2. Se não houver saldo remanescente ou<br>recebedores na sequência, seguepara opasso 11.|
|2|DICT|Mensagem|DICT disponibiliza Solicitação de Devolução ao PSP<br>recebedor da transação seguinte.|
|3|PSP do recebedor<br>da transação<br>seguinte|Ação|PSP do recebedor da transação seguinte identifica<br>solicitação de devolução com estado “Aberta” em<br>consulta periódica ao DICT, referente a transação<br>recebida pelo usuário recebedor da transação<br>seguinte.|
|4|PSP do recebedor<br>da transação<br>seguinte|Decisão|PSP do recebedor da transação seguinte verifica se<br>existem recursos disponíveis na conta do usuário<br>recebedor.<br>Caso existam recursos, PSP do recebedor segue<br>para etapa 5.<br>Se não existirem recursos disponíveis na conta, o<br>fluxo segue diretamentepara a etapa 8.|
|5|PSP do recebedor<br>da transação<br>seguinte|Ação|PSP<br>do<br>recebedor<br>da<br>transação<br>seguinte<br>imediatamente debita os recursos bloqueados da<br>conta de seu usuário e realiza devolução em favor do<br>usuário pagador da transação raiz, por meio de<br>mensagem pacs.008 em que o próprio PSP figura<br>comopagador (e não seu usuário).|
|6|PSP do recebedor<br>da transação<br>seguinte|Comunicação|PSP do recebedor da transação seguinte envia<br>comunicação para seu usuário, informando sobre a<br>devolução.|
|7|Usuário recebedor<br>da transação<br>seguinte|Comunicação|Usuário recebedor da transação seguinte recebe<br>comunicação do PSP do recebedor da transação<br>seguinte. Fim doprocesso.|
|8|PSP do recebedor<br>da transação<br>seguinte|Mensagem|PSP do recebedor da transação seguinte envia<br>mensagem para o DICT, alterando o estado da<br>solicitação para “Concluída”, com resultado “Aceita<br>total”, “Aceita parcial” ou “Rejeitada”, conforme o<br>caso.<br>Caso o resultado seja “Rejeitada”, o motivo para<br>rejeição deve ser identificado.|
|9|DICT|Mensagem|DICT recebe mensagem de conclusão da devolução.|
|10|DICT|Ação|DICT atualiza o saldo devolvido na Recuperação de<br>Valores e retornapara opasso 1.|

<!-- page 126 -->

|11|DICT|Ação|DICT disponibiliza no_endpoint_de eventos a<br>conclusão da Recuperação de Valores.|
|---|---|---|---|
|12|PSP recuperador|Ação|PSP recuperador identifica a ocorrência do evento<br>FUNDS_RECOVERY_COMPLETED<br>em<br>consulta<br>periódica ao_endpoint_de eventos do DICT, referente<br>à Recuperação de Valores instaurada.|
|13|PSP recuperador|Mensagem|PSP recuperador notifica o usuário pagador sobre a<br>finalização doprocesso de Recuperação de Valores.|
|14|Usuário pagador|Comunicação|Usuário pagador recebe notificação sobre a<br>finalização do processo de Recuperação de Valores.<br>Fim doprocesso.|

<!-- page 127 -->

## **21 Notificações de eventos**

O _endpoint_ de eventos é uma forma centralizada de consultar a ocorrência de eventos no DICT que necessitem da ação de um PSP. Inicialmente, somente os eventos da Recuperação de Valores serão consultados por esse canal.

Os parâmetros de entrada são os seguintes:

|**Campo **|**Obrigatoriedade**|**Descrição**|
|---|---|---|
|ISPB<br>do<br>participante<br>(_Participant_)|Obrigatório|ISPB do participante direto ou indireto<br>interessado|
|Cursor (_Cursor_)|Opcional|Usado para acessar uma paginação<br>específica do histórico de notificações<br>doparticipante.|

O participante enviará uma requisição ao _endpoint ListEventNotifications_ , informando seu ISPB no campo _Participant_ . A resposta, descrita na API do DICT, listará as notificações dos últimos 7 dias em ordem crescente pela data. Um valor “ _true_ ” no campo _HasMoreElements_ indica que há outras notificações, e o campo _NextCursor_ fornece o identificador da próxima. Para obtê-la, o PSP deve enviar a requisição preenchendo também o campo _Cursor_ , com o identificador recebido. Esse cursor apontará sempre para a mesma notificação enquanto esta estiver dentro da janela de 7 dias, retornando vazio a partir do momento em que ela sair.

Cada notificação tem os seguintes campos, que vêm sempre todos preenchidos:

|**Campo **|**Descrição**|
|---|---|
|Id da notificação(_Id_)|Identificador daquele evento específico no DICT|
|Evento sendo notificado (_Event_)|Domínios:<br>• _FUNDS_RECOVERY_ANALYSED_: indica que a etapa de<br>análise da Recuperação de Valores, referente ao_EntityId_<br>informado, foi concluída.<br>• _FUNDS_RECOVERY_INFORMATION_UPDATED_: indica que<br>a Recuperação de Valores, referente ao_EntityId_<br>informado, foi alterada.:<br>• _FUNDS_RECOVERY_COMPLETED_: indica que o processo de<br>Recuperação de Valores, referente ao_EntityId_informado,<br>foi finalizado.<br>• _FUNDS_RECOVERY_CANCELLED_: indica que a Recuperação<br>de Valores foi cancelada.|
|Tipo de evento que foi notificado<br>(_EntityType_)|Domínio:<br>• FUNDS_RECOVERY, quando se tratar de eventos<br>relacionados aoprocesso de Recuperação de Valores|
|Id do tipo do evento (_EntityId_)|Identificador da entidade descrita em_EntityType_, por<br>exemplo o_FundRecoveryId_no caso de uma Recuperação de<br>Valores.|
|Momento da criação do evento pelo<br>DICT(_Timestamp_)|Apresentada no formato ISO8601.|

<!-- page 128 -->

### **21.1 Eventos existentes**

- _21.1.1 Relacionados a Recuperação de Valores_

#### **FUNDS_RECOVERY_ANALYSED**

- **Significado** : a Recuperação de Valores identificada pelo _EntityId_ da notificação teve seu status atualizado para _ANALYSED_ .

- **Quem recebe** : participante recuperador da Recuperação de Valores.

#### **FUNDS_RECOVERY_INFORMATION_UPDATED**

- **Significado** : a Recuperação de Valores identificada pelo _EntityId_ da notificação teve seu detalhamento ( _ReportDetails_ ) ou dados para contato ( _ContactInformation_ ) atualizados pelo participante recuperador.

- **Quem recebe** : participante recuperador da Recuperação de Valores, participantes recebedores que tenham recebido notificação(ões) e que não tenham recusado todas elas.

#### **FUNDS_RECOVERY_COMPLETED**

- **Significado** : a Recuperação de Valores identificada pelo _EntityId_ da notificação teve seu status atualizado para _COMPLETED_ .

- **Quem recebe** : participante recuperador da Recuperação de Valores, participantes recebedores que tenham recebido notificação(ões) e que não tenham recusado todas elas.

#### **FUNDS_RECOVERY_CANCELLED**

- **Significado** : a Recuperação de Valores identificada pelo _EntityId_ da notificação teve seu status atualizado para _CANCELLED_ .

- **Quem recebe** : participante recuperador da Recuperação de Valores, participantes recebedores que tenham recebido notificação(ões) e que não tenham recusado todas elas.

<!-- page 129 -->

## **22 Histórico de revisão**

|**Data**|**Versão**|**Descrição das alterações**|
|---|---|---|
|11/8/2020|1.0||
|10/9/2020|1.1|Seção 6: Ajustes na redação do fluxo de reivindicação, para deixar mais<br>claro seu funcionamento:<br>• caso o usuário doador não se manifeste dentro do período de<br>resolução, o PSP doador deve necessariamente confirmar a<br>reivindicação no DICT;<br>• no período de encerramento, o usuário doador pode somente validar<br>a posse da chave, cancelando o processo. A confirmação não é<br>possível durante esse período; e<br>• previsão de que o PSP reivindicador deve cancelar o processo de<br>reivindicação no DICT caso seu usuário não faça a validação ativa da<br>chave até o trigésimo dia após o início do processo de reivindicação.<br>Seção 6.1: ajustes nas etapas 5 e 7, para deixar a redação mais clara e<br>para incorporar os ajustes feitos ne seção 6.<br>Seção 6.2: ajustes nas etapas 7, 11, 12 e 13, para deixar a redação mais<br>clara e para incorporar os ajustes feitos ne seção 6.<br>Seção 6.3:<br>• ajuste no fluxo; e<br>• ajustes nas etapas 4, 12, 14, 15, 16, 17, 19 e 20, para deixar a redação<br>mais clara e para incorporar os ajustes feitos ne seção 6.<br>Seção 6.4:<br>• ajuste no fluxo; e<br>• ajustes nas etapas 6, 16, 18, 20, 21, 22, 23, 27 e 28, para deixar a<br>redação mais clara e para incorporar os ajustes feitos ne seção 6.<br>Seção 9: ajuste para deixar claro que a verificação de sincronismo não<br>precisa ser realizada diariamente. Ela precisa ser realizada em<br>intervalos máximos de 36 horas, conforme Manual de Tempos do Pix.<br>Seção 10: ajuste para prever que a notificação de infração pode ser<br>cancelada a qualquer tempo.<br>Seção 10.1: ajuste na nomenclatura das mensagens enviadas para o<br>DICT.<br>Seção 10.2: ajuste na nomenclatura das mensagens enviadas para o<br>DICT.|
|13/11/2020|2.0|Estrutura: inserção da seção 15 “Limitação de requisições à API do<br>DICT”.|

<!-- page 130 -->

|||Seção 5: inserção de nota de rodapé para explicitar que é possível<br>atualizar dados da conta vinculados à chave enquanto o status da<br>requisição de portabilidade estiver “Aberto” ou “Aguardando<br>Resolução”.<br>Seção 6: inserção de nota de rodapé para explicitar que é possível<br>atualizar dados da conta vinculados à chave enquanto o status da<br>requisição de reivindicação de posse estiver “Aberto” ou “Aguardando<br>Resolução”.<br>Seção 9: inserção de texto para detalhar como deve ser o processo de<br>correção de chave divergente após uma verificação de sincronismo.<br>Seção 10: retirada do campo “Motivo” no processo de abertura de uma<br>notificação de infração.<br>Seção 14: retirada das informações, que o DICT armazena, relativas a<br>transações com suspeita de infração à regulação de prevenção à<br>lavagem de dinheiro e ao financiamento do terrorismo.|
|---|---|---|
|17/11/2020|2.1|Seção 9: orientação para que eventuais divergências encontradas entre<br>a base interna e o DICT, após processo de verificação de sincronismo,<br>sejam corrigidas na base interna.|
|18/3/2021|3.0|Estrutura: inserção das seções 16 “Fluxo de verificação de chaves Pix<br>registradas” e 17 “Cache de existência de chave Pix”.<br>Seção 7.1: ajuste no fluxo e na tabela de passo a passo, para prever<br>possibilidade de alteração do nome do usuário vinculado à chave Pix.<br>Seção 7.2: ajuste no fluxo e na tabela de passo a passo, para prever<br>possibilidade de alteração do nome do usuário vinculado à chave Pix.<br>Seção 15: ajuste de forma e de texto na tabela que detalha a política de<br>_rate limit_, com a inclusão dos limites para o_keys.read_.|
|8/6/2021|4.0|Estrutura: inserção da seção 18 “Fluxo de solicitação de devolução”.<br>Estrutura: inserção das subseções 10.3 “Fluxo de notificação de infração<br>para abertura de solicitação de devolução (participantes do Pix com<br>acesso direto ao DICT)” e 10.4 “Fluxo de notificação de infração para<br>abertura de solicitação de devolução (participantes do Pix com acesso<br>indireto ao DICT)”.<br>Seção 5: previsão de possibilidade de cancelamento de uma<br>portabilidade com status “Confirmado” pelo PSP reivindicador.|

<!-- page 131 -->

|||Seção 10: inserção do campo “Motivo” e detalhamento dos campos na<br>abertura de uma notificação de infração; detalhamento dos campos no<br>fechamento de uma notificação de infração; e detalhamento do<br>funcionamento do fluxo de notificação de infração para abertura de<br>solicitação de devolução.<br>Seção 10.1: alteração do nome da seção para “Fluxo de notificação de<br>infração entre participantes do Pix com acesso direto ao DICT, por<br>motivo ‘fraude’”.<br>Seção 10.1: prazo máximo para abertura de notificação de infração<br>passa a ser oitenta dias corridos (etapa 2).<br>Seção 10.1: prazo máximo para análise de uma notificação de infração<br>passa a ser sete dias (etapa 7).<br>Seção 10.2: alteração do nome da seção para “Fluxo de notificação de<br>infração entre participantes do Pix com acesso indireto ao DICT, por<br>motivo ‘fraude’”.<br>Seção 10.2: prazo máximo para abertura de notificação de infração<br>passa a ser oitenta dias corridos (etapa 2).<br>Seção 10.2: prazo máximo para análise de uma notificação de infração<br>passa a ser sete dias (etapa 14).<br>Seção 13: tamanho máximo do balde do usuário final passa a ser 1.000<br>fichas, com incremento temporal de 2 fichas a cada minuto; tamanho<br>máximo do balde do participante passa a ser 20.000 fichas, com<br>incremento temporal de 6.000 fichas a cada minuto; e inserção de texto<br>para dar flexibilidade ao Banco Central do Brasil na gestão dos baldes.<br>Seção 15: ajustes na tabela com os limites de requisições à API do DICT.|
|---|---|---|
|29/6/2021|4.1|Seção 15: incorporação de novos limites de requisição à API do DICT.|
|22/7/2021|4.2|Estrutura: inserção das subseções 8.3 “Fluxo de consulta para o<br>participante do Pix que atua como prestador de serviço de iniciação de<br>transação de pagamento, com acesso direto ao DICT” e 8.4 “Fluxo de<br>consulta para o participante do Pix que atua como prestador de serviço<br>de iniciação de transação de pagamento, com acesso indireto ao DICT”.<br>Seção 10: inclusão das notas de rodapé 6 e 7, para deixar clara a data a<br>partir da qual os prazos relacionados à notificação de infração<br>começarão a valer.|

<!-- page 132 -->

|||Seção 13: inserção dos mecanismos de prevenção a ataques de leitura<br>para os participantes que prestem serviço de iniciação de transação de<br>pagamento.<br>Seção 15: inclusão da nota de rodapé 10, para deixar claro que os<br>mesmos limites para a verificação de chaves Pix registradas são<br>aplicáveis aosparticipantes iniciadores.|
|---|---|---|
|24/8/2021|4.3|Seção 10: inserção de nota de rodapé para deixar claro que a<br>notificação de infração para abertura de solicitação de devolução estará<br>disponível somente a partir de 16 de novembro de 2021, nos termos da<br>Resolução BCB nº 103.<br>Seção 13: ajustes nos mecanismos de prevenção a ataques de leitura do<br>DICT. As consultas sem liquidação para todos os tipos de chave passam<br>a consumir fichas nos baldes, tanto para os usuários finais quanto para<br>os participantes. Para isso, foi criado um novo balde, com 1.000 fichas,<br>para as chaves CPF, CNPJ e aleatória para os usuários finais; e foi<br>aumentado o incremento temporal de fichas para os participantes.<br>Seção 13: inserção de nota de rodapé para explicar as novas regras de<br>formação do campo_PayerId_.<br>Seção 15: criação de um balde específico para o_endpoint_ _updateEntry_.<br>Com isso, o balde do_createEntry_e do_deleteEntry_foi diminuído.<br>Seção 18: ajuste em nota de rodapé, para deixar claro que a solicitação<br>de devolução estará disponível somente a partir de 16 de novembro de<br>2021, nos termos da Resolução BCB nº 103.|
|21/9/2021|4.4|Seção 10: inserção de texto para deixar mais claro o funcionamento da<br>funcionalidade.<br>Seção 10.3: inserção de notas de rodapé para deixar claro os casos em<br>que o Mecanismo Especial de Devolução não pode ser acionado.<br>Seção 10.4: inserção de notas de rodapé para deixar claro os casos em<br>que o Mecanismo Especial de Devolução não pode ser acionado.<br>Seção 13: ajustes nos mecanismos de prevenção a ataques de leitura do<br>DICT. Separação de baldes de consultas de usuários PF e PJ, com<br>definição de parâmetros diferenciados, através da identificação do tipo<br>de pessoa pelo campo PayerID. Além disso, os baldes de consultas de<br>participantes passam a ter categorias com parâmetros diferenciados de<br>tamanho e incremento, de forma a se adequar às necessidades de cada<br>participante.<br>Seção 13: ajuste na nota de rodapé 13, para deixar claro o formato a ser<br>usado no campo_PayerId_.|

<!-- page 133 -->

||Seção 15: remoção da política geral entries.read e inclusão de nota de|
|---|---|
||rodapé, para explicar que essa política está sendo tratada com mais<br>detalhes na seção 13. Além disso, os parâmetros da política<br>update.entries foram reduzidos.<br>Seção 18: inserção de texto para deixar mais claro o funcionamento da<br>funcionalidade.<br>Seção 18.2: ajuste na etapa 15, para deixar o texto mais claro.<br>Seção 18.3: ajuste no fluxo, para consertar a etapa 4, que estava<br>identificando um estado de forma equivocada.<br>Seção 18.4: ajuste no fluxo, para consertar a etapa 6, que estava<br>identificando um estado de forma equivocada.<br>Seção 18.5: inserção de notas de rodapé, para deixar mais claro o<br>funcionamento da funcionalidade.|
|3/11/2021|5.0<br>Estrutura: inserção da seção 19 “Consulta a informações vinculadas às<br>chaves Pix para fins de segurança do Pix”.<br>Seção 8.1: alteração na etapa 7 do fluxo, para alterar a forma de<br>identificação do usuário pagador na consulta (usuário pagador deve ser<br>identificado por meio de seu CPF/CNPJ, e não mais por meio de um<br>identificador pseudonimizado.<br>Seção 8.1: alteração na etapa 9 do fluxo, para alterar a forma de<br>identificação do usuário pagador na consulta (usuário pagador deve ser<br>identificado por meio de seu CPF/CNPJ, e não mais por meio de um<br>identificador pseudonimizado).<br>Seção 10: ajustes no texto para prever os novos campos que permitirão<br>a notificação de infração para transações liquidadas fora do SPI e para<br>transações rejeitadas.<br>Seção 10.1: ajustes para explicar como deve ser a interpretação do<br>fluxo nos casos de transações liquidadas fora do SPI e de transações<br>rejeitadas.<br>Seção 10.2: ajustes para explicar como deve ser a interpretação do<br>fluxo nos casos de transações liquidadas fora do SPI e de transações<br>rejeitadas.<br>Seção 13: alteração na forma de identificação do usuário pagador na<br>consulta (usuário pagador deve ser identificado por meio de seu<br>CPF/CNPJ,e não maispor meio de um identificadorpseudonimizado).|

<!-- page 134 -->

|||Seção 14: alteração nas informações para fins de segurança que são<br>retornadas pelo DICT sempre que uma chave é consultada.|
|---|---|---|
|19/11/2021|5.1|Seção 14: as informações para fins de segurança referentes a 3 dias<br>continuarão, provisoriamente, sendo apresentadas sempre que uma<br>chave é consultada.<br>Seção 15: inserção da limitação de requisições ao_endpoint_<br>“_statistics_read_”.<br>Seção 18: inserção de novo domínio no campo<br>“_RefundRejectionReason_”.<br>Seção 19: previsão de que informações sobre transações rejeitadas que<br>sofreram notificação de infração também serão retornadas na consulta<br>a informações vinculadas às chaves Pix.|
|12/1/2022|5.2|Seção 10: ajuste no texto para prever que, em transações “INTERNAL”<br>em que o PSP do pagador e o PSP do recebedor possuem um mesmo<br>liquidante, quem fecha a notificação, concordando ou discordando, é a<br>contraparte que não abriu a notificação.<br>Seção 16.1: ajuste no fluxo e na tabela de passo a passo em decorrência<br>da possibilidade de verificação de registro de todos os tipos de chaves<br>Pix.<br>Seção 16.2: ajuste no fluxo e na tabela de passo a passo em decorrência<br>da possibilidade de verificação de registro de todos os tipos de chaves<br>Pix.<br>Seção 17: ajustes no texto em decorrência da possibilidade de<br>verificação de registro de todos os tipos de chaves Pix.|
|11/2/2022|5.3|Seção 13: alteração no modo de recomposição de fichas dos baldes de<br>consulta do DICT, que passam a ser repostas após o recebimento da<br>ordem de pagamento pelo SPI na PACS.008, e não mais após uma<br>liquidação.<br>Seção 15: inclusão da informação em nota de rodapé da quantidade<br>máxima de 200 (duzentas) chaves passíveis de serem verificadas por<br>cada requisição da operação checkKeys.|
|1/9/2022|5.4|Seção 8.3: ajuste na etapa 5, para prever que o_EndToEndId_de uma<br>transação deve ser gerado pelo prestador de serviço de iniciação.<br>Seção 8.4: ajuste na etapa 5, para prever que o_EndToEndId_de uma<br>transação deve ser gerado pelo prestador de serviço de iniciação.|

<!-- page 135 -->

|||Seção 13: participantes que prestam serviço de iniciação devem passar<br>a usar o mesmo_endpoint_para consulta de chaves que os participantes<br>provedores de conta transacional. Como consequência, as regras de<br>limites e de decréscimo e de acréscimo de fichas passam a ser as<br>mesmas para todos os participantes.<br>Seção 15: aumento do incremento do balde e do tamanho máximo do<br>balde para a transação_statistics_read_.|
|---|---|---|
|3/10/2022|6.0|Estrutura: inserção da seção 20 “Consulta de baldes”.<br>Seção 10.3: ajuste na tabela de passo a passo (passo 12), para deixar<br>claro que não há especificação de valor a ser devolvido em uma<br>notificação de infração.<br>Seção 10.4: ajuste na tabela de passo a passo (passo 16), para deixar<br>claro que não há especificação de valor a ser devolvido em uma<br>notificação de infração.<br>Seção 13: (i) aumento de 10 para 20 no decréscimo de fichas por<br>consulta inválida de qualquer chave, para usuários pessoa natural e<br>pessoa jurídica; (ii) aumento de 8.000 para 12.000 e de 5.000 para<br>8.000 no incremento de fichas por minuto dos baldes das categorias A e<br>B, respectivamente; e (iii) ajuste no tamanho máximo do balde para<br>usuários finais pessoa natural e pessoa jurídica.<br>Seção 15: (i) alteração no nome da política de rate limit de keys.read<br>para keys.check; e (ii) inclusão de novas políticas de rate limit.|
|2/1/2023|6.1|Seção 10: ajustes no texto para enfatizar que o PSP do pagador deve<br>abrir a notificação de infração no DICT imediatamente após a<br>reclamação do usuário pagador.<br>Seção 10.3: ajuste no fluxo e na tabela de passo a passo para remover a<br>condição em que o PSP não pode acionar o MED.<br>Seção 10.4: ajuste no fluxo e na tabela de passo a passo para remover a<br>condição em que o PSP não pode acionar o MED.<br>Seção 18: (i) ajuste no texto para esclarecer que a solicitação do<br>cancelamento de devolução deve ser criada pelo PSP do recebedor; (ii)<br>inclusão do detalhamento sobre o monitoramento a ser realizado pelo<br>PSP em caso de devoluções parciais; e (iii) remoção da condição em que<br>o PSP não pode acionar o MED.<br>Seção 18.1: ajuste no fluxo e na tabela de passo a passo para remover a<br>condição em que o PSP não pode acionar o MED.|

<!-- page 136 -->

|||Seção 18.2: ajuste no fluxo e na tabela de passo a passo para remover a<br>condição em que o PSP não pode acionar o MED.<br>Seção 18.3: ajuste no fluxo e na tabela de passo a passo para remover a<br>condição em que o PSP não pode acionar o MED.<br>Seção 18.4: ajuste no fluxo e na tabela de passo a passo para remover a<br>condição em que o PSP não pode acionar o MED.|
|---|---|---|
|5/11/2023|7.0|Estrutura: exclusão da seção 14 “Informações vinculadas às chaves para<br>fins de segurança” e renumeração das seções posteriores<br>Seção 8: inclusão das informações retornadas pelo DICT quando uma<br>chave é consultada.<br>Seção 10: reestruturação da seção, com criação de duas subseções:<br>uma para detalhar a notificação de infração para solicitação de<br>devolução ou para cancelamento de devolução; e outra para detalhar a<br>notificação de infração para marcação de fraude transacional. O<br>detalhamento da funcionalidade foi atualizado para incluir novas<br>informações de segurança a serem compartilhadas com os<br>participantes. As subseções 10.1 e 10.2 da versão anterior foram<br>transformadas em subseções 10.2.1 e 10.2.2, respectivamente, com<br>ajustes no fluxo. As subseções 10.3 e 10.4 da versão anterior foram<br>transformadas em subseções 10.1.1 e 10.1.2, respectivamente. Foram<br>criadas, ainda, duas subseções, 10.1.3 e 10.1.4, para detalhar,<br>respectivamente, o fluxo de notificação de infração do tipo<br>“cancelamento de devolução” entre participantes com acesso direto ao<br>DICT e o fluxo de notificação de infração do tipo “cancelamento de<br>devolução” entre participantes com acesso indireto ao DICT<br>Seção 13: criação de duas subseções: 13.1 Mecanismos adotados pelo<br>DICT (que manteve o texto da versão anterior, com a atualização da<br>política de crédito de ficha em transações envolvendo prestadores de<br>serviço de iniciação e o detalhamento da política de limitação para a<br>nova operação_getEntryStatistics_) e 13.2 Mecanismos que devem ser<br>adotados pelos participantes do Pix.<br>Seção 14 (corresponde à seção 15 da versão anterior): ajuste na política<br>de limite de requisições da operação_getPersonStatistics_e criação da<br>política de limite de requisição para as novas operações<br>_getEntryStatistics_e_createFraudMarker_.<br>Seção 17 (corresponde à seção 18 da versão anterior): ajuste no texto<br>para deixar claro que a conta deve ser monitorada em caso de<br>devolução parcial ou de rejeição da solicitação de devolução, desde que<br>a conta transacional não tenha sido encerrada, pelo usuário ou pelo<br>próprio PSP.|

<!-- page 137 -->

|||Seção 18 (corresponde à seção 19 da versão anterior): reestruturação<br>completa da seção, inclusive de seu título, para refletir as novas<br>informações de segurança que serão retornadas pelo DICT quando um<br>CPF, um CNPJ ou uma chave é consultada no_endpoint_ _statistics_.<br>Seção 18.1 (corresponde à seção 19.1 da versão anterior): ajuste no<br>título e no fluxo.<br>Seção 18.2 (corresponde à seção 19.2 da versão anterior): ajuste no<br>título e no fluxo.|
|---|---|---|
|1/12/2023|7.1|Seção 13.1: Inclusão de duas novas categorias de baldes para<br>participantes no mecanismo de prevenção a ataque de leitura do DICT e<br>ajustes nos parâmetros de tamanho máximo e incremento temporal<br>dos baldes.<br>Seção 17.5: Inserção de determinação para que o PSP do pagador, caso<br>aceite a notificação de infração para cancelamento de devolução,<br>cancele imediatamente a notificação de infração para solicitação de<br>devolução que ele criou para solicitar a devolução da transação original.|
|2/5/2024|7.2|Seção 5: Ajuste no texto para informar que uma portabilidade pode ser<br>cancelada pelo PSP reivindicador enquanto o status do pedido for<br>“Aberto”.<br>Seção 6: Ajuste no texto para informar que uma reivindicação de posse<br>pode ser cancelada pelo PSP reivindicador enquanto o status do pedido<br>for “Aberto”.<br>Seção 10.1: Inserção de explicação sobre notificação de infração contra<br>usuário recebedor que atua como intermediário de pagamentos.<br>Seção 10.1: Inserção de determinação para que o PSP do pagador<br>cancele a solicitação de devolução aberta caso ele tenha cancelado a<br>notificação de infração que deu origem a ela.  Se tiver havido<br>devolução, o PSP do pagador deverá devolver os recursos para o PSP do<br>recebedor através de uma nova transação Pix e abrir uma notificação<br>de infração para marcação de fraude contra seu usuário se concluir que<br>ele agiu de má fé.<br>Seção 13.1: Aumento da taxa de reposição por consulta de qualquer<br>chave após o recebimento da ordem de pagamento pelo SPI para 2<br>fichas para o balde de usuário PJ e aumento do incremento temporal<br>para 20 fichas a cada minuto em cada balde de usuário PJ.<br>Seção 13.1: Inserção da informação de que, excepcionalmente, a<br>critério do Banco Central do Brasil, os parâmetros de balde de um<br>usuário PJpodem ser alterados.|

<!-- page 138 -->

|||Seção 13.1: Inclusão de trecho na nota de rodapé para deixar claro que<br>solicitações de aumento de categoria de balde devem estar<br>devidamente fundamentadas em dados históricos, e não em projeções<br>futuras.<br>Seção 17: Inclusão de trecho para permitir que o PSP do recebedor<br>encerre o monitoramento da conta do usuário recebedor caso a<br>notificação de infração para solicitação de devolução seja cancelada<br>pelo PSP do pagador.|
|---|---|---|
|02/09/2024|7.3|Seção 1: criação da subseção 1.1 para orientações sobre chaves<br>bloqueadas por ordem judicial<br>Seção 8: reestruturação da seção, com criação de uma subseção 8.1<br>para detalhar quais informações devem ser exibidas ao usuário na<br>consulta de chave. As subseções 8.1, 8.2, 8.3 e 8.4 da versão antiga<br>foram transformadas 8.2, 8.3, 8.4 e 8.5 respectivamente<br>Seção 8.2 (antiga 8.1): inserção de texto, na tabela do fluxo, para deixar<br>claro que os dados da chave podem ser informados de forma manual<br>ou via leitura de QR Code.<br>Seção 8.3 (antiga 8.2): inserção de texto, na tabela do fluxo, para deixar<br>claro que os dados da chave podem ser informados de forma manual<br>ou via leitura de QR Code. Inserção de mais uma etapa para o PSP com<br>acesso direto ao DICT, para que verifique se a chave está cadastrada em<br>sua base interna.<br>Seção 8.4 (antiga 8.3): inserção de texto, na tabela do fluxo, para deixar<br>claro que os dados da chave podem ser informados de forma manual<br>ou via leitura de QR Code.<br>Seção 8.5 (antiga 8.4): inserção de texto, na tabela do fluxo, para deixar<br>claro que os dados da chave podem ser informados de forma manual<br>ou via leitura de QR Code. Inserção de mais uma etapa para o PSP com<br>acesso direto ao DICT, para que verifique se a chave está cadastrada em<br>sua base interna.<br>Seção 10: Inclusão de golpes de engenharia social e exclusão de texto<br>que restringia as possibilidades de enquadramento como fraude.<br>Seção 10.1: Exclusão de texto que restringia as possibilidades de<br>enquadramento como fraude no domínio “_scam_”.<br>Seção 13: criação da subseção 13.2.5 com as restrições dos dados da<br>chave exibidos ao usuário que faz a consulta.|

<!-- page 139 -->

||Seção 13.1: Inclusão de texto explicativo do funcionamento do balde|
|---|---|
||quando estiver com poucas fichas (menos fichas que a penalização de<br>uma consulta com retorno de chave inválida).<br>Seção 13.2.3: Correção da relação entre chaves existentes e não<br>existentes para fins de monitoramento (NOT FOUND/(NOT<br>FOUND+FOUND)). Na nota de rodapé, a correção da mesma relação e<br>alteração do parâmetro de 30% para 20% no monitoramento de<br>usuários. Inclusão de texto para deixar claro que o_endpoint_ _checkKeys_<br>do DICT é de uso exclusivo do PSP, não devendo ser disponibilizado,<br>mesmo que indiretamente, aos usuários.<br>Seção 16: Inclusão de texto para reforçar que o cache de existência de<br>chave Pix não deve servir de base para um serviço disponibilizado ao<br>usuário. Inclusão de texto para deixar claro que o_endpoint_ _checkKeys_<br>do DICT é de uso exclusivo do PSP.<br>Seção 18: correções dos textos das respostas do DICT para alinhamento<br>com a terminologia da API do DICT.|
|16/06/2025|Seção 10: Inclusão, na nota de rodapé, de texto para incluir a<br>autorização do Pix automático nas possibilidades de fraude.<br>Seção 17: Inclusão do erro do PSP do pagador no envio de uma ordem<br>de pagamento referente ao Pix Automático como um dos casos de<br>possibilidade de abertura de solicitação de devolução criada pelo PSP<br>do pagador. Inclusão no quadro no campo de Motivo a descrição: erro<br>do PSP do pagador no envio de uma ordem de pagamento referente ao<br>Pix Automático (pix_automatico). Inclusão de nota de rodapé para<br>explicação de que erro operacional em transação de Pix Automático<br>não está incluído no motivo falha operacional do PSP do pagador.<br>Inclusão de nota de rodapé para explicação do que pode ser<br>considerado como erro do PSP do pagador no envio de uma ordem de<br>pagamento referente ao Pix Automático. Inclusão de texto, no quadro<br>dos campos para fechamento de uma solicitação de devolução, de que<br>se o motivo da solicitação de devolução for pix_automatico o<br>Identificador da transação de devolução (_RefundTransactionId_) deve ser<br>informado em uma pacs.008. Inclusão do texto “Nos casos relacionados<br>a transações de Pix Automático em que houver erro do PSP do pagador<br>no envio da ordem de pagamento, não há necessidade de<br>monitoramento pelo PSP do recebedor em caso de devolução parcial<br>ou de rejeição da solicitação”. Inclusão de nota de rodapé explicando<br>que as solicitações de devolução relacionadas aos casos de falha<br>operacional do PSP do pagador e aos casos envolvendo transações de<br>Pix Automático não requerem a criação prévia de notificações de<br>infração. Criação da subseção 17.6 para detalhamento do fluxo de<br>solicitação de devolução por erro do PSP do pagador no envio de ordem<br>depagamento referente ao Pix Automático. Criação das subseções|

<!-- page 140 -->

|||17.6.1 com o fluxo de solicitação de devolução por erro do PSP do<br>pagador no envio de ordem de pagamento referente ao Pix Automático<br>para participantes do Pix com acesso direto ao DICT e 17.6.2 para os<br>participantes do Pix com acesso indireto ao DICT.|
|---|---|---|
|09/12/2024|7.4|Seção 1.1: inserção de texto para deixar claro que, caso uma chave<br>bloqueada judicialmente seja consultada em uma transação interna, o<br>PSP deve retornar a informação de bloqueio ao usuário, sem a exibição<br>das informações permitidas da chave.<br>Seção 2: validação de posse vira subseção 2.1, e adição de subseções<br>detalhando como a situação cadastral do usuário da Receita impacta a<br>criação e exclusão de chaves Pix.<br>Seção 4: criação da subseção “4.1. Exclusão de chave por<br>incompatibilidade de dados com a Receita Federal”, com a orientação<br>do código a ser usado na exclusão de chaves nessas situações. Os fluxos<br>anteriores 4.1, 4.2, 4.3 e 4.4 foram renumerados para 4.2, 4.3, 4.4 e 4.5,<br>respectivamente.<br>Seção 10.1: Inclusão de informações de contato (e-mail e telefone) do<br>PSP que abre a notificação de infração.<br>Seção 12: Aumento do prazo máximo do cache de chaves consultadas<br>para 180 segundos.<br>Seção 17: criação da subseção “17.1 – Solicitação de devolução por<br>falha operacional”, com orientações para a abertura e análise deste<br>tipo de solicitação de devolução. Os fluxos anteriores 17.1 e 17.2 foram<br>renumerados para 17.1.1 e 17.1.2. As subseções 17.3, 17.4, 17.5 e 17.6<br>da versão anterior foram transformadas em 17.2, 17.3, 17.4 e 17.5,<br>respectivamente.|
|01/04/2025||Seções 3.1, 3.2, 5.1, 5.2, 6.1, 6.2, 7.1 e 7.2: inclusão de etapa de validação<br>dos dados e situação cadastral do usuário na Receita Federal.<br>Seção 17: obrigatoriedade de preenchimento do campo_RefundDetails_<br>para pedido de devolução por falha operacional, e do campo<br>_RefundAnalysisDetails_nos casos de rejeição de pedido de devolução por<br>falha operacional.|
|19/03/2025|7.5|Seção 2.2: detalhamentos feitos no texto da seção para incluir os<br>processos de alteração, portabilidade e reivindicação das chaves Pix e<br>para detalhar as situações cadastrais consideradas irregulares.<br>Seção 2.3: previamente "2.3. Prazo para regularização do cadastro na<br>Receita Federal", foi transformada em "2.3. Validação dos nomes<br>vinculados às chaves Pix".|

<!-- page 141 -->

|||Seção 4.1: esclarecimentos sobre a prestação de informações ao usuário.<br>Seções 7.1 e 7.2: alteração do texto do passo 1 do diagrama para<br>englobar qualquer mudança nas informações vinculadas a chave por<br>iniciativa do PSP.<br>Inclusão de seção 7.3 com esclarecimentos sobre a prestação de<br>informações ao usuário.<br>Seção 12: alteração de obrigação para recomendação em relação à<br>utilização do cache interno para consultas de uma mesma chave pelo<br>mesmo participante dentro do prazo de validade.<br>Seção 13.2.2: alteração do termo “equivalente” por “igual” no que se<br>refere à política de limitação de consultas dos participantes em relação<br>à política de_token bucket_do DICT.|
|---|---|---|
|01/07/2025||Seções 3.1, 3.2, 7.1 e 7.2: alteração da data de entrada em vigor da etapa<br>de validação dos dados e situação cadastral do usuário na Receita<br>Federal durante o registro e alteração de chaves.|
|01/10/2025||Seções 5.1, 5.2, 6.1 e 6.2: alteração da data de entrada em vigor da etapa<br>de validação dos dados e situação cadastral do usuário na Receita<br>Federal durante a portabilidade e a reivindicação de posse de chave.|
|28/08/2025|8.0|Seção 6: melhoria de redação.<br>Seção 8: esclarecimento de que o nome social deve constar do CPF para<br>poder ser cadastrado em uma chave Pix de pessoa física.<br>Seção 9: esclarecimento sobre o motivo “reconciliação” para atualização<br>de informações.<br>Seção 13.1: esclarecimento de que o payer-ID informado na consulta ao<br>DICT deve ser o mesmo identificador do usuário pagador da transação<br>Pix relacionada e inclusão da necessidade de aprovação do diretor de<br>segurança cibernética do participante responsável (quando houver) para<br>pedidos de aumento de categoria de balde de consultas do DICT.<br>Seção 13.2.3: inclusão da necessidade de monitoramento em períodos<br>mais longos e da finalidade não permitida como uma situação anômala.<br>Seção 17: correção do parágrafo sobre o resultado da análise de uma<br>solicitação de devolução para considerar a liquidação, e não a emissão,<br>de uma pacs.004 ou de uma pacs.008, nos casos de Pix Automático ou<br>cancelamento de devolução.|

<!-- page 142 -->

|||Seção 17.1: esclarecimento sobre o envio de informações pelo PSP que<br>abre a solicitação de devoluçãopor falha operacional.|
|---|---|---|
|01/10/2025||Seção 10.1: esclarecimento de que é permitido ao PSP do pagador editar<br>a notificação de infração enquanto ela está nos estados “aberta” ou<br>“recebida”.|
|23/11/2025||Aprimoramentos das regras e funcionalidades relacionadas ao MED:<br>•<br>Alterações nas seções 10 “Notificação de Infração”; 10.1<br>“Notificação de infração para solicitação de devolução ou para<br>cancelamento de devolução”; e 17 “Fluxo de solicitação de<br>devolução”.<br>•<br>Criação da Seção 20: “Fluxo de Recuperação de Valores”<br>•<br>Criação da Seção 21: “Notificações de Eventos”|
|02/02/2026|8.1|Aprimoramentos das regras e funcionalidades relacionadas ao MED:<br>•<br>Seção 10: Fluxo de Notificação de Infração<br>Ajustes no texto das seções 10 “Fluxo de Notificação de<br>Infração” e 10.1 “Notificação de infração para solicitação de<br>devolução ou para cancelamento de devolução” para incluir<br>aspectos da notificação de infração criada por meio da<br>Recuperação de Valores;<br>Criação da seção 10.1.5 “Fluxo de análise de notificação de<br>infração em Recuperação de Valores.”<br>•<br>Seção 17: Fluxo de Solicitação de Devolução<br>Ajustes no texto das seções 17 e 17.1 para incluir aspectos da<br>solicitação de devolução por fraude criada por meio da<br>Recuperação de Valores;<br>Inclusão do campo_EffectiveRefundedAmount_;<br>Correção da numeração das seções 17.1.1 e 17.1.2;<br>Ajustes no texto das seções 17.2, 17.3, 17.4 para incluir<br>aspectos da solicitação de devolução por fraude criada por<br>meio da Recuperação de Valores;<br>Seção “17.5 Fluxo de solicitação de devolução por erro do PSP<br>do pagador no envio de ordem de pagamento referente ao Pix<br>Automático”: Esclarecimento de que, no fluxo de solicitação de<br>devolução por erro do PSP do pagador no Pix Automático, o PSP<br>deve devolver ao seu cliente, utilizando recursos próprios, o<br>valor da transação ainda não recuperado;<br>Correção da numeração das seções 17.5.1 e 17.5.2;<br>•<br>Seção 20: Fluxo de Recuperação de Valores<br>Ajustes gerais no texto de todo o capítulo;<br>Inclusão do detalhamento dos estados de uma Recuperação de<br>Valores;|

<!-- page 143 -->

||Remoção do campo_FlowType_e dos textos relacionados ao|
|---|---|
||fluxo interativo;|
||Seção 20.1.1 foi renomeada para “Instauração”;|
||Seção 20.1.2 foi renomeada para “Rastreamento”;|
||Seção 20.1.3 foi renomeada para “Priorização”;|
||Seção 20.1.4 foi renomeada para “Solicitação de bloqueio”;|
||Remoção da Seção 20.1.5 “Instauração no fluxo automatizado”;|
||Seção 20.1.6 foi renumerada para 20.1.5 e renomeada para<br>“Análise”;|
||Seção 20.1.7 foi renumerada para 20.1.6 e renomeada para<br>“Devolução”;|
||Seção 20.1.8 “Desbloqueio de recursos” foi renumerada para<br>20.1.7;|
||Seção 20.1.9 “Recuperação de valores para transações|
||liquidadas nos sistemas dos participantes” foi renumerada para|
||20.1.8;|
||Criação da seção “20.1.9 Cancelamento de devolução”;|
||Criação da seção “20.1.10 Cancelamento da Recuperação de|
||Valores”;|
||Criação da seção “20.1.11 Alteração da Recuperação de<br>Valores”;|
||Remoção da seção “20.2 Fluxo de instauração e solicitação de<br>bloqueio no fluxo interativo”;|
||Seção 20.3 foi renumerada para 20.2 e renomeada para “Fluxo<br>de instauração e solicitação de bloqueio”|
||Renumeração das seções 20.4 e 20.5 para 20.3 e 20.4,|
||respectivamente;|
||Revisão do fluxo 20.3 “Fluxo de análise”;|
|•|Seção 21: Notificações de eventos|
||Inclusão dos eventos|
||_FUNDS_RECOVERY_INFORMATION_UPDATED_e|
||_FUNDS_RECOVERY_CANCELLED_;|
||Alterações no texto;|
||Criação da Seção 21.1 “Eventos existentes”;|
||Criação da Seção 21.1.1 “Relacionados a Recuperação de|
||Valores”;|
|Outras|alterações:|
|•|Seção “2.3 Validação dos nomes vinculados às chaves Pix”:|
||Inclusão de regra para utilização de espaço simples no lugar de<br>caracteres não aceitos pela API do DICT;|
|•|Seção “6.1 Fluxo de reivindicação de posse para o PSP|
||reivindicador com acesso direto ao DICT”: Correção no|
||direcionamento do caso II do passo 6.|

<!-- page 144 -->

|11/05/2026|8.2|Aprimoramentos das regras e de funcionalidades relacionadas ao MED:<br>•<br>Seção 10: Fluxo de Notificação de Infração<br>Seções 10 e 10.1:<br>1 - Exclusão da abertura de notificação de infração por meio do<br>_endpoint_“Criar Notificação de Infração”;<br>2 - Exclusão de menções a cancelamento de devolução, que<br>passará a ser executado via abertura de Recuperação de Valores;<br>3 - Atualização das regras da notificação de infração vinculada à<br>Recuperação de Valores.<br>Seção 10.1.1: alteração no nome da seção para “Fluxo de<br>notificação de infração para abertura de solicitação de<br>devolução”, ajuste no texto e remoção do fluxo.<br>Exclusão das seções 10.1.2, 10.1.3, 10.1.4 e 10.1.5.<br>•<br>Seção 17: Fluxo de Solicitação de Devolução<br>1 - Exclusão do domínio_refundCancelled_do campo<br>_RefundReason_da Solicitação de Devolução.<br>2 - Ajustes no texto da seção para atualização das regras da<br>solicitação de devolução vinculada à recuperação de valores.<br>Seção 17.1: ajuste no texto sobre a conduta em caso de fraude<br>ou golpe.<br>Seção 17.2: alteração no nome da seção para “Fluxo de<br>solicitação de devolução por “fundada suspeita de fraude””,<br>ajuste no texto e remoção do fluxo.<br>Exclusão das seções 17.3 e 17.4.<br>Seção 17.5 anterior foi renumerada para 17.3, incluindo as<br>subseções.<br>•<br>Seção 20: Fluxo de Recuperação de Valores<br>Seções 20, 20.1.1, 20.1.5, 20.1.6, 20.1.9 e 20.1.10: ajustes no<br>texto para atualização das regras sobre a Recuperação de<br>Valores.<br>Seção 20.1.9 “Cancelamento de devolução” renomeada para<br>“Contestação de transação de devolução por fraude”.|
|---|---|---|
|09/06/2026|8.3|Alterações em caso de rejeição de uma notificação de infração: durante<br>a Recuperação de Valores, após a rejeição de uma notificação de infração<br>o DICT cancelará automaticamente todas as notificações de infração|

<!-- page 145 -->

|||vinculadas às transações subsequentes para as quais não seja possível<br>identificar um caminho conexo desde a transação raiz. Seções alteradas:<br>•<br>Seção 10.1 Notificação de infração para solicitação de<br>devolução.<br>•<br>Seção 20.1.5 Análise.<br>•<br>Seção 20.1.6 Devolução: esclarecimento de que a etapa de<br>devolução acontecerá apenas se a recuperação de valores não<br>tiver sido concluída automaticamente após a etapa de análise.<br>•<br>Seção 20.3 Fluxo de Análise: alteração no passo 9.|
|---|---|---|
|01/07/2026|8.4|Seção 1: Alteração do formato da chave CNPJ para padrão alfanumérico.<br>Seção 17: exclusão da necessidade de monitoramento da conta após<br>devolução parcial ou rejeição de solicitações de devolução com<br>_RefundReason =_ _FRAUD_, pequenos ajustes no texto para fins de<br>esclarecimento.|
|||Seção<br>20:<br>correção<br>da<br>obrigatoriedade<br>do<br>campo<br>_TrackingGraphParameters_.<br>Seção 20.1.1: esclarecimento sobre os tipos de transação pacs.004 que<br>podem ser contestadas.<br>Seção 20.1.4: revisão do texto e esclarecimento sobre o valor total a ser<br>bloqueado em caso de recebimento de várias notificações de infração<br>vinculadas a uma mesma transação.<br>Seção 20.1.5: esclarecimento sobre a possibilidade de recebimento de<br>várias notificações de infração associadas à uma mesma transação e<br>sobre o campo_ReporterParticipant_da Notificação de Infração.<br>Seção 20.1.6: esclarecimento que o DICT finalizará automaticamente as<br>recuperações de valores cuja etapa de devolução não tenha sido iniciada<br>pelo PSP Recuperador dentro do prazo permitido e exclusão da<br>necessidade de monitoramento da conta.<br>Seção 20.1.9:  esclarecimento sobre quais tipos de transação de<br>devolução podem ser contestadas.<br>Seção 20.1.10: esclarecimento que a recuperação de valores pode ser<br>cancelada aqualquer momento.|

<!-- page 146 -->

|||Seção 20.1.11: esclarecimento que a alteração da Recuperação de<br>Valores não é replicada nas Notificações de Infração.<br>Seção 20.3: alteração do texto dopasso 12.|
|---|---|---|
|01/09/2026|8.5|Ampliação do prazo para contestação de transação de devolução para 80<br>dias:<br>•<br>Seção 20.1.1 Instauração;<br>•<br>Seção 20.1.9 Contestação de transação de devolução por<br>fraude;<br>•<br>Seção 20.2 Fluxo de instauração e solicitação de bloqueio:<br>alteração no passo 5.|
|26/10/2026||Inclusão de informação, na notificação de infração, sobre a camada do<br>grafo de rastreamento correspondente à transação sob análise:<br>•<br>Seção 10.1 Notificação de infração para solicitação de<br>devolução: inclusão do atributo “Profundidade no grafo”<br>(_TransactionDepth_);<br>Seção 20.1.5 Análise.|
