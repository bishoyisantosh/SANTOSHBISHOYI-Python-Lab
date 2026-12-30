from decimal import Decimal, ROUND_HALF_UP
p,q,t=Decimal("125.50"),Decimal("2"),Decimal("18")
sub=p*q
tax=(sub*t/Decimal("100")).quantize(Decimal("0.01"),rounding=ROUND_HALF_UP)
print("Subtotal",sub,"Tax",tax,"Total",sub+tax)
