def tarik_tunai(saldo, nominal):
    if nominal <= saldo:
        return saldo - nominal, True
    return saldo, False

def setor_tunai(saldo, nominal):
    return saldo + nominal
