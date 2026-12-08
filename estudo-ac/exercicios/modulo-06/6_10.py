#Fixação adicional: Conte ocorrências de "cafe" em ["cafe","suco","cafe"].

lista = ["cafe","suco","cafe"]
contador = 0

for palavra in lista:
    if palavra == "cafe":
        contador += 1
        
print (contador)