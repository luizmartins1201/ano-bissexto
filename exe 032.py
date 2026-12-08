from datetime import date

ano = int(input('Digite o ano: '))

if ano == 0:
    ano_atual = date.today().year
    ano = ano_atual

divisivel_por_4 = (ano % 4 == 0)
nao_divisivel_por_100 = (ano % 100 != 0)
divisivel_por_400 = (ano % 400 == 0)

ano_bissexto = (divisivel_por_4 and nao_divisivel_por_100) or divisivel_por_400

if ano_bissexto:
    print('O ano {} é bissexto'.format(ano))
else:
    print('O ano {} não é bissexto'.format(ano))
