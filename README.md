# Trabalho de Encerramento — Resolvendo Códigos

Este repositório contém exercícios simples em Python, cada arquivo resolve uma tarefa específica. Abaixo há uma descrição direta e didática de cada arquivo, como executar e quais variáveis/símbolos principais observar.

Arquivos do repositório
- [calculo_media_notas.py](calculo_media_notas.py)  
  - O que faz: lê três notas, calcula e imprime a média.  
  - Entradas: [`calculo_media_notas.note1`](calculo_media_notas.py), [`calculo_media_notas.note2`](calculo_media_notas.py), [`calculo_media_notas.note3`](calculo_media_notas.py).  
  - Saída: [`calculo_media_notas.average`](calculo_media_notas.py).  
  - Fórmula usada: $average = \dfrac{note1 + note2 + note3}{3}$.  
  - Exemplo de execução: `python calculo_media_notas.py`

- [ope_mat.py](ope_mat.py)  
  - O que faz: realiza uma operação matemática básica entre dois inteiros (soma, subtração, multiplicação, divisão).  
  - Entradas: [`ope_mat.number1`](ope_mat.py), [`ope_mat.number2`](ope_mat.py), [`ope_mat.operacao`](ope_mat.py).  
  - Saída: [`ope_mat.resultado`](ope_mat.py) (ou mensagem de erro para divisão por zero / operação inválida).  
  - Observação: valida divisão por zero antes de executar.  
  - Exemplo de execução: `python ope_mat.py`

- [impa_par.py](impa_par.py)  
  - O que faz: verifica se um número inteiro é par ou ímpar.  
  - Entrada: [`impa_par.number`](impa_par.py).  
  - Saída: mensagem informando "par" ou "impar".  
  - Regra: número é par se `number % 2 == 0`.  
  - Exemplo de execução: `python impa_par.py`

- [concat_dados.py](concat_dados.py)  
  - O que faz: solicita duas entradas de texto e imprime a concatenação com espaço entre elas.  
  - Entradas: [`concat_dados.info1`](concat_dados.py), [`concat_dados.info2`](concat_dados.py).  
  - Saída: [`concat_dados.concat`](concat_dados.py).  
  - Exemplo de execução: `python concat_dados.py`

- [repete_txt.py](repete_txt.py)  
  - O que faz: repete uma frase um número especificado de vezes.  
  - Entradas: [`repete_txt.phrase`](repete_txt.py), [`repete_txt.number`](repete_txt.py).  
  - Saída: impressão da frase repetida em linhas separadas (ou pode usar a alternativa comentada para repetir em uma única linha).  
  - Exemplo de execução: `python repete_txt.py`

- [verificando_palindromo.py](verificando_palindromo.py)  
  - O que faz: verifica se a palavra digitada é palíndromo (ignora caixa alta/minúscula).  
  - Entradas: [`verificando_palindromo.word`](verificando_palindromo.py).  
  - Lógica chave: compara `word` com [`verificando_palindromo.reversed_word`](verificando_palindromo.py) usando slicing reverso `word[::-1]`.  
  - Saída: mensagem indicando se é palíndromo.  
  - Exemplo de execução: `python verificando_palindromo.py`

Como rodar (resumo)
- Abra um terminal no diretório do projeto e execute: `python <nome_do_arquivo>.py` (por exemplo `python calculo_media_notas.py`).
