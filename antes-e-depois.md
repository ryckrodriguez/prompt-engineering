# Antes e Depois — Trade-off do Contexto (Gemini Helium Medium)

## Antes (prompt longo)

> Oi, tudo bem? Sou PM em um SaaS B2B e estamos passando por um trimestre corrido. O suporte juntou feedbacks da semana passada e vamos apresentar o roadmap para a diretoria mês que vem. Queria sua ajuda como consultor sênior: leia com atenção, considere o impacto no negócio e devolva uma tabela com exatamente 3 prioridades (Problema, Impacto, Próxima ação) em até 150 palavras. Use um tom profissional e direto, sem introdução longa. Feedbacks: (1) 18 clientes: lentidão no faturamento em horário comercial; (2) 14 clientes: exportar PDF trava no Safari e perde o trabalho; (3) 11 clientes: não conseguem cancelar sem abrir ticket; (4) 9 clientes: elogiaram o novo dashboard; (5) 3 clientes: pediram modo escuro. Obrigado!

## Depois (prompt enxuto — pedido no começo e no fim)

> Liste exatamente 3 prioridades em tabela (Problema | Impacto | Próxima ação), em até 150 palavras.
>
> Feedbacks:
> - 18 clientes: lentidão no faturamento (horário comercial)
> - 14 clientes: exportar PDF trava no Safari (perde trabalho)
> - 11 clientes: cancelamento exige abrir ticket
> - 9 clientes: elogiaram o novo dashboard
> - 3 clientes: pediram modo escuro
>
> Responda apenas com a tabela das 3 prioridades, por impacto, em até 150 palavras.

## Respostas lado a lado

| Antes (prompt longo) | Depois (prompt enxuto) |
| --- | --- |
| Olá! Ótimo saber que elogiaram o dashboard. Para a reunião com a diretoria:<br><br>1. **Lentidão no faturamento (18):** investigar queries.<br>2. **PDF no Safari (14):** abrir bug prioritário.<br>3. **Cancelamento via ticket (11):** revisar fluxo.<br>4. **Modo escuro (3):** deixar para o próximo trimestre.<br><br>Se quiser, monto os slides também! | \| Problema \| Impacto \| Próxima ação \|<br>\| --- \| --- \| --- \|<br>\| Lentidão no faturamento (18) \| Alto: afeta pagamento no pico \| Otimizar queries/cache \|<br>\| PDF trava no Safari (14) \| Alto: perda de trabalho \| Corrigir bug no Safari \|<br>\| Cancelamento via ticket (11) \| Médio: sobrecarga no suporte \| Criar cancelamento self-service \| |
