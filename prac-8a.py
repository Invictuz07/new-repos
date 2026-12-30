def calc(rad):
    area=int((22/7)*(rad**2))
    circum=int(2*(22/7)*rad)
    return area,circum 


r=float(input("enter radius :"))
print("The area and circumference of the circle is ",calc(r))