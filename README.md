# Pedro Catapano

**Desenvolvimento Full Stack · Análise de Negócios e Requisitos**  
[Portfólio](https://pedrocatapano.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/pedrocatapano/) · Rio de Janeiro, Brasil

Sou formado em Análise e Desenvolvimento de Sistemas e busco uma oportunidade júnior em engenharia de software ou análise de negócios (BA). Tenho interesse especial em levantamento de requisitos, definição de regras de negócio e desenvolvimento de APIs.

## [4lytics](https://github.com/pedrocatapano/4lytics) — análise de tráfego e conversões

Desenvolvi o SDK de coleta e as APIs em **TypeScript**, o painel em **React** e os relatórios em **PostgreSQL**. No painel, dá para comparar campanhas e ver em que etapa de um funil as visitas param.

**Quando o início de um período de teste conta como conversão?**

| Do requisito ao teste | Exemplo no projeto |
| --- | --- |
| [Regra de negócio](https://github.com/pedrocatapano/4lytics/blob/25d5309de731216936be65edcee6dc34b35d94d8/docs/metas.md#contagem) | O site informa que o período de teste começou. A sessão só conta como conversão depois que o proprietário verifica e confirma o resultado. |
| [Critério de aceitação](https://github.com/pedrocatapano/4lytics/blob/25d5309de731216936be65edcee6dc34b35d94d8/tests/goals.test.ts#L90-L101) | Um usuário com acesso de leitura pode consultar o funil. Se tentar confirmar um resultado, a API deve responder com HTTP 403. |
| [Implementação](https://github.com/pedrocatapano/4lytics/blob/25d5309de731216936be65edcee6dc34b35d94d8/services/admin/goals.ts#L95-L130) | A API verifica a permissão, valida o recibo e registra a confirmação na auditoria. |

[Abrir o funil sem cadastro](https://pedrocatapano.github.io/4lytics/#metas) · [Ver teste com Playwright](https://github.com/pedrocatapano/4lytics/blob/25d5309de731216936be65edcee6dc34b35d94d8/tests/dashboard/goals.e2e.ts)

## Outros projetos

| Projeto | O que desenvolvi | Experimentar |
| --- | --- | --- |
| [PixelVetor](https://github.com/pedrocatapano/PixelVetor) | Conversão e vetorização de imagens no navegador com JavaScript, Canvas e SVG. | [Abrir ferramenta](https://pedrocatapano.github.io/PixelVetor/) |
| [Recicla.Rio](https://github.com/pedrocatapano/Project-PCA_Recycle) | Busca de pontos de coleta de recicláveis na Região Metropolitana do Rio de Janeiro. | [Buscar pontos](https://pedrocatapano.github.io/Project-PCA_Recycle/colect.html) |
| [Conta Comigo](https://github.com/pedrocatapano/Project-Conta-Comigo) | Jogo de matemática em Python e Pygame para praticar as quatro operações. | [Ver versão web](https://pedrocatapano.vercel.app/#projetos/conta-comigo) |
| [LeetLab](https://github.com/pedrocatapano/LEET-Converter) | Conversor de texto em JavaScript com tabelas de substituição personalizáveis. | [Converter texto](https://pedrocatapano.github.io/LEET-Converter/coder.html) |

<details>
<summary>Linguagens nos repositórios públicos</summary>

<img width="496" src="assets/linguagens.svg" alt="Distribuição do código: TypeScript 67,0%; Python 14,2%; CSS 7,3%; PLpgSQL 6,4%; HTML 3,3%; JavaScript 1,8%." />

</details>
