# Fixação adicional: Permita frete grátis se cliente premium ou total de pelo menos 100.

cliente_premium = False
total = 100.0

frete_gratis = cliente_premium or total >= 100
print(frete_gratis)