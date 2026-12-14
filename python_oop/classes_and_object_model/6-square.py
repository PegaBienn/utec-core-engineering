#!/usr/bin/env python3
"""Módulo que define una clase Square con posición y representación str."""


class Square:
    """Representa un cuadrado."""

    def __init__(self, size=0, position=(0, 0)):
        """Inicializa una nueva instancia de Square.

        Args:
            size (int): El tamaño del lado del cuadrado (por defecto 0).
            position (tuple): Coordenadas (x, y) de desplazamiento.
        """
        self.size = size
        self.position = position

    @property
    def size(self):
        """Obtiene el tamaño actual del cuadrado."""
        return self.__size

    @size.setter
    def size(self, value):
        """Establece el tamaño del cuadrado con validación.

        Args:
            value (int): Nuevo tamaño del lado del cuadrado.

        Raises:
            TypeError: Si value no es un número entero.
            ValueError: Si value es menor que 0.
        """
        if type(value) is not int:
            raise TypeError("size must be an integer")
        if value < 0:
            raise ValueError("size must be >= 0")
        self.__size = value

    @property
    def position(self):
        """Obtiene la posición actual del cuadrado."""
        return self.__position

    @position.setter
    def position(self, value):
        """Establece la posición del cuadrado con validación.

        Args:
            value (tuple): Tupla de 2 enteros positivos (x, y).

        Raises:
            TypeError: Si value no es una tupla de 2 enteros >= 0.
        """
        if (not isinstance(value, tuple) or len(value) != 2 or
                type(value[0]) is not int or type(value[1]) is not int or
                value[0] < 0 or value[1] < 0):
            raise TypeError("position must be a tuple of 2 positive integer")
        self.__position = value

    def area(self):
        """Calcula y devuelve el área actual del cuadrado."""
        return self.__size ** 2

    def my_print(self):
        """Imprime el cuadrado en stdout usando el carácter #."""
        print(self.__str__())

    def __str__(self):
        """Devuelve la representación en cadena del cuadrado."""
        if self.__size == 0:
            return ""
        offset_y = "\n" * self.__position[1]
        row = (" " * self.__position[0]) + ("#" * self.__size)
        square = "\n".join(row for _ in range(self.__size))
        return offset_y + square
