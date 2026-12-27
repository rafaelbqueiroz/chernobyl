# Chernobyl e câncer | O que os registros permitem detectar?

**Versão 0.1 · 27 de dezembro de 2026 · Protocolo em discussão.** O único resultado próprio é um cálculo estatístico com cenários inteiramente sintéticos. Nenhum registro de paciente foi processado. Não há estimativa própria de casos ou mortes atribuíveis ao acidente.

## Primeiro resultado

Em dois grupos hipotéticos com o mesmo tempo total de acompanhamento e 100 mil eventos somados, um aumento de 1% na taxa de um grupo teria cerca de 35% de chance de ser detectado. Mesmo se esse aumento existisse, o teste deixaria de detectá-lo em cerca de 65% das repetições sob essas condições.

| Eventos nos dois grupos | Menor aumento relativo detectável com 80% de poder | Poder para aumento de 1% |
|---:|---:|---:|
| 1.000 | 19,66% | 4,90% |
| 10.000 | 5,79% | 7,72% |
| 100.000 | 1,79% | 34,83% |
| 1.000.000 | 0,56% | 99,87% |
| 10.000.000 | 0,18% | >99,99% |

Eventos são casos **ou** óbitos de um mesmo desfecho, nunca somados entre si. A tabela pressupõe condições ideais. Ela não mede o poder dos registros europeus. Mais eventos reduzem o erro aleatório, mas não corrigem diferenças de rastreamento, migração ou exposição mal medida.

## Como conferir

Leia o [protocolo e plano de análise](PROTOCOL.md) e consulte os [30 cenários em CSV](power.csv). Com Python 3.12 em ambiente virtual, execute na raiz do repositório os comandos abaixo.

```sh
python -m pip install -r requirements.txt
python -m unittest -v
python power.py
```

O [cálculo](power.py) é determinístico e substitui power.csv. A coluna rejection_probability representa a probabilidade de rejeitar a hipótese de taxas iguais. Quando rate_ratio vale 1, ela mede o erro de tipo I. O [teste independente por enumeração](test_power.py) verifica um exemplo pequeno.

## Próximo marco

Verificar quais registros têm território, denominadores e cobertura temporal comparáveis antes de estimar qualquer associação. A versão 0.1 não constitui pré-registro formal nem revisão por pares.
