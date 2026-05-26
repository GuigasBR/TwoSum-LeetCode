def two_sum(nums, target):
    # dicionário para guardar números já vistos
    numeros_vistos = {}

    # percorre a lista
    for i, num in enumerate(nums):
         # calcula o valor que falta
        complemento = target - num

        # verifica se o complemento já existe
        if complemento in numeros_vistos:
            return [numeros_vistos[complemento], i]
        
        # guarda o número atual e seu índice
        numeros_vistos[num] = i


# Testes
print(two_sum([2,7,11,15], 9))
print(two_sum([3,2,4], 6))
print(two_sum([3,3], 6))
