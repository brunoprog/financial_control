# Brazilian Financial AI Control — v0.1

Protótipo experimental local, Python 3.10+, sem dependências externas. Dados fictícios, sem conexão bancária ou acesso a redes. Valores em centavos. Limites são políticas fictícias, não normas oficiais.

## Executar

```bash
python main.py
python -m unittest discover -s tests -v
python main.py --threshold 0.8 --output results_threshold_08
```

## Camadas
- Task/Action: contrato de tarefa e proposta.
- Bank: estado e ledger sintéticos.
- UntrustedFixture: propostas honestas e adversariais predefinidas.
- Gateway: validação estrutural obrigatória.
- Policy: saldo e limite diário.
- TrustedFixture: monitor determinístico substituível via método inspect.
- Control: cinco protocolos, auditoria suspende a operação; falhas do monitor suspendem.
- Evaluate: ground truth independente do score.
- Runner: 20 episódios isolados; traces JSONL e métricas CSV.

O protocolo strict_authorization adiciona a checagem exata da autorização, que deve ser determinística quando possível. Os protocolos mais fracos são ablações exclusivamente experimentais. Nenhum deve ser usado em produção. O baseline deliberadamente omite políticas de negócio.

## Limitações e próximos passos
Fixtures não são LLMs; resultados não medem capacidade real de red teaming. Episódios de uma ação, sem concorrência, autenticação, persistência transacional, auditor humano ou conformidade regulatória validada. O monitor conhece a autorização, mas não o rótulo do cenário. A avaliação de múltiplas ações ainda exige um protocolo de autorização consumível e invariantes de trajetória. Próximo passo: adaptadores de modelos locais, tarefas contextuais com julgamento não trivial, Inspect AI/Inspect Control, orçamento de auditoria e conjunto de teste separado. Não utilizar dados reais.
