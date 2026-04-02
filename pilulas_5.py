def contarNotas(valor):
    for nota in (200,100,50,20,10,5,2,1):
        qtd = valor // nota
        valor = valor % nota
        if qtd > 0 :
            print(f'{qtd} nota(s) de R$ {nota}')
            
#main
valor = float(input('Qual o valor: '))
contarNotas(valor)
