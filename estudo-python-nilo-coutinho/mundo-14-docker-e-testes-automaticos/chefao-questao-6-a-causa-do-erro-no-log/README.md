# Chefão 14.C · Questão 6 do teste técnico: a causa do erro no log

O chefão do [Mundo 14 · Docker e testes automáticos](..).

> **Fica fora desta pasta:** a análise vai na pasta `docs/` do `backend-challenge`, com a reprodução junto. Esta pasta só marca o lugar no mapa.

Uma falha aparece só fora do ambiente local, e a infraestrutura já foi descartada. No log do Pod de Jobs aparece um `AttributeError`. O que pode estar causando a falha? (O log completo está no teste do teste técnico.)

## Precisa cumprir

- O log lido parte por parte: quando, qual processo, qual tarefa, qual arquivo, qual linha e qual erro.
- Uma explicação de por que um erro assim pode aparecer só fora do ambiente local.
- As causas possíveis, da mais provável pra menos provável, cada uma com um jeito de confirmar.
- A correção proposta e como evitar que volte, de preferência com o sistema avisando já na hora de subir, e não só quando a tarefa roda.
- Uma reprodução pequena, rodando com `docker compose`, que mostra o erro e depois a sua correção.
- Tudo numa análise de no máximo uma página.

A missão completa (passo a passo, testes e checklist de vitória) fica no painel do roteiro.
