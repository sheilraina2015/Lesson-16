def calc(billamnt,tipperc):
    total = billamnt*(1 + 0.01*tipperc)
    total = round(total,2)
    print("please pay $ ",total)

calc(150,20)