#!/usr/bin/env python3
"""Módulo que define una clase Square con impresión en pantalla."""


class Square:
    """Representa un cuadrado."""

    def __init__(self, size=0):
        """Inicializa una nueva instancia de Square.

        Args:
            size (int): El tamaño del lado del cuadrado (por defecto 0).
        """
        self.size = size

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

    def area(self):
        """Calcula y devuelve el área actual del cuadrado."""
        return self.__size ** 2

    def my_print(self):
        """Imprime el cuadrado en stdout usando el carácter #."""
        if self.__size == 0:
            print()
            return
        for _ in range(self.__size):
            print("#" * self.__size)
