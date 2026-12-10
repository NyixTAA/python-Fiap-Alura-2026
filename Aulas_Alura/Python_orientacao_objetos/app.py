from modelos.restaurante import Restaurante
from modelos.cardapio.bebida import Bebida
from modelos.cardapio.prato import Prato
from modelos.cardapio.sobremesa import Sobremesa

restaurante_praca = Restaurante('Praça', 'Gourmet')
bebida_suco = Bebida('Suco de Melancia', 5, 'Grande')
bebida_suco.aplicar_desconto()
prato_paozinho = Prato('Paozinho', 2, 'O melhor pão da cidade')
prato_paozinho.aplicar_desconto()
sobremesa_sorvete = Sobremesa('Sorvete de creme', 8, 'O melhor refresco para um dia quente')
sobremesa_sorvete.aplicar_desconto()

restaurante_pizza_planet = Restaurante('Pizza Planet', 'Pizzaria')
prato_pizza = Prato('Pizza', 50, 'Uma pizza com 8 fatias do sabor que preferir')
bebida_refrigerante = Bebida('Coca Cola', 8, '350 ml')

restaurante_praca.adicionar_no_cardapio(bebida_suco)
restaurante_praca.adicionar_no_cardapio(prato_paozinho)
restaurante_praca.adicionar_no_cardapio(sobremesa_sorvete)

restaurante_pizza_planet.adicionar_no_cardapio(prato_pizza)
restaurante_pizza_planet.adicionar_no_cardapio(bebida_refrigerante)

def main():
    restaurante_praca.exibir_cardapio
    restaurante_pizza_planet.exibir_cardapio

if __name__ == '__main__':
    main()