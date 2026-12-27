# Protocolo preliminar e plano de análise · v0.1

27 de dezembro de 2026. Documento para revisão pública. A análise de poder idealizada já foi executada. As etapas com registros históricos permanecem propostas. Antes de examinar associações, depositar a versão final datada em registro público com identificador persistente, arquivar os parâmetros e documentar emendas com motivo e data.

## 1. Pergunta e escopo

Que diferenças entre taxas de câncer seriam detectáveis nos registros disponíveis após o acidente de 26 de abril de 1986? A cobertura ambiental será investigada mundialmente, com piloto europeu pela disponibilidade de medições. Não extrapolar resultados europeus para o restante do mundo.

A quantidade primária por enquanto é o menor aumento relativo detectável com 80% de poder em dois grupos hipotéticos. A etapa epidemiológica proposta compara taxas agregadas de incidência de câncer de tireoide em coortes expostas em idades jovens. Mortalidade pela mesma causa será analisada separadamente. Outros tumores ficam para protocolos posteriores. Não existe pressuposto de excesso.

## 2. Cálculo reproduzível

Se duas contagens independentes seguem distribuições de Poisson com igual pessoa-tempo, condicionando ao total n, a contagem do segundo grupo segue uma binomial com probabilidade p = RR/(1+RR), onde RR é a razão entre as taxas do segundo e do primeiro grupo. Sob igualdade, p = 0,5.

Para cada n, escolher o maior k com P(X ≤ k | p = 0,5) ≤ 0,025. Rejeitar se X ≤ k ou X ≥ n − k. A soma dessas probabilidades sob outra razão fornece o poder condicional bilateral. A discrição pode produzir tamanho efetivo inferior a 5%. Resolver numericamente para RR > 1 com poder 0,80. O aumento relativo é 100 × (RR − 1) em porcentagem.

A grade usa cinco totais de mil a dez milhões e seis razões de 1 a 1,10. São exemplos matemáticos, sem ajuste aos dados de Chernobyl. Em particular, 1,0001 é um cenário arbitrário. Uma fração de casos atribuíveis numa população não determina a razão de taxas entre duas regiões.

## 3. Inventário e critérios de entrada

| Fonte | Uso planejado | Limite a verificar |
|---|---|---|
| [ERA5 em superfície](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels) e [em altitude](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels) | Descrever chuva e circulação de 26/04 a 30/06/1986 | Reanálise meteorológica não mede radioatividade |
| [Evangeliou et al., 2016](https://pubmed.ncbi.nlm.nih.gov/27376994/) | Inventariar medições europeias de ar e deposição | Confirmar acesso aos arquivos originais e distinguir pontos medidos de superfícies interpoladas |
| [CI5plus](https://ci5.iarc.who.int/CI5plus/) | Casos e denominadores por registro, sexo, idade e período | A versão consultada chega no máximo a 2017. Conferir ano inicial e lacunas por registro |
| [OMS](https://platform.who.int/mortality) | Óbitos por causa básica | Estatísticas nacionais podem não coincidir com territórios dos registros de incidência |
| [Brenner et al., 2011](https://pubmed.ncbi.nlm.nih.gov/21406336/) | Evidência de dose individual e rastreamento repetido | Não inferir dose individual a partir do município |
| [Cardis et al., 2006](https://pubmed.ncbi.nlm.nih.gov/16628547/) e [síntese da IARC](https://www.iarc.who.int/wp-content/uploads/2018/07/IARCBriefingChernobyl.pdf) | Examinar projeções europeias | A projeção até 2065 continua incompleta |

Para cada arquivo registrar origem, data, versão, licença, unidade, cobertura, identificador geográfico, integridade e transformações. Guardar contagens suprimidas e anos ausentes como ausentes. Não publicar microdados nem redistribuir arquivos sem licença compatível.

## 4. Exposição ambiental e validação

Começar com medições históricas documentadas. Separar concentração no ar (Bq/m³), deposição (Bq/m²) e dose absorvida na tireoide (Gy). Registrar nuclídeo, janela de coleta, data de referência da correção por decaimento, incerteza e limite de detecção. Identificar duplicatas entre compilações. Não substituir dose de iodo-131 por deposição de césio-137.

Comparar mapas históricos com estações independentes por blocos geográficos. Relatar cobertura, erros absolutos medianos e viés por país e matriz. Se os pontos já contribuíram para o mapa, rotular a comparação como verificação interna. Sem dados ambientais independentes, limitar a entrega a inventário e descrição. Não inferir exposição humana apenas pela passagem de uma massa de ar.

## 5. Etapa epidemiológica condicionada à viabilidade

- Selecionar registros pela qualidade dos metadados antes de consultar diferenças nas taxas. Exigir limites territoriais harmonizáveis, contagens e pessoas-tempo por sexo e idade, histórico de classificação e informação sobre rastreamento. Registrar exclusões.
- Priorizar pessoas com menos de 18 anos em 26/04/1986. Se houver apenas anos de nascimento, usar 1969–1985 como aproximação conservadora e excluir anos ambíguos. Não reconstruir coorte individual de faixas etárias largas. Verificar residência em 1986 e migração. Com residência apenas ao diagnóstico, limitar a interpretação à área de registro.
- Avaliar 1976–1985 para tendências históricas por idade, 1986–1990 como transição e 1991 até o último ano comum como seguimento. A tendência histórica por idade não é seguimento das mesmas pessoas. Não presumir que as bases cobrem todas as janelas.
- Se houver doses médias de tireoide defensáveis, estimar a razão de taxas por 0,1 Gy de diferença na média regional. Usar contagens anuais, log de pessoas-tempo como offset, ajuste por idade, sexo, ano, país e intensidade de rastreamento, com incerteza agrupada por região. Verificar variação de dose dentro de país, sobreposição de covariáveis e dependência espacial. Não ajustar simultaneamente efeitos fixos regionais e uma exposição constante por região.
- Comparar estratos com rastreamento semelhante, restringir a períodos com protocolo de exame estável e examinar tumores por tamanho ou estágio quando disponíveis. Investigar mudanças de codificação, acesso ao diagnóstico e disponibilidade de iodo alimentar. Usar coortes nascidas a partir de 1988 como comparação exploratória para exposição aguda, considerando diferenças de período e idade.
- Se exposição e rastreamento forem inseparáveis, faltar denominador ou não houver contrastes comparáveis, publicar a limitação e interromper a inferência correspondente. Sem dados individuais, qualquer associação estimada permanece ecológica.

## 6. Poder real e confronto com projeções

Antes do ajuste epidemiológico, simular sob o desenho observado com denominadores desiguais, sobredispersão, correlação regional, erro de exposição e mudanças de diagnóstico. Fixar parâmetros com fontes externas e registrar a grade antes de examinar o contraste principal. Usar ao menos 5.000 repetições por cenário e relatar erro Monte Carlo, falsos positivos, poder e cobertura dos intervalos. Não calcular poder retrospectivo a partir do efeito encontrado.

Conferir a população, o cenário sem acidente, os períodos e as incertezas de Cardis et al. Separar as estimativas até 2005 das projeções posteriores. Só comparar horizontes intermediários quando houver previsão correspondente reproduzível e uma estimativa independente do excesso com incerteza. Não interpolar linearmente até 2065 nem comparar excesso projetado com total bruto observado. Na ausência de contrafactual defensável, publicar uma auditoria de comparabilidade.

Apresentar efeitos absolutos e relativos, intervalos de 95%, decisões de exclusão e resultados inconclusivos. Não converter ausência de significância em prova de ausência de efeito. Não atribuir mortes individuais nem somar populações sobrepostas.
