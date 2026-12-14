#!/usr/bin/env python3
"""Módulo que define una clase Rectangle con área y perímetro."""


class Rectangle:
    """Representa un rectángulo."""

    def __init__(self, width=0, height=0):
        """Inicializa una nueva instancia de Rectangle.

        Args:
            width (int): El ancho del rectángulo (por defecto 0).
            height (int): El alto del rectángulo (por defecto 0).
        """
        self.width = width
        self.height = height

    @property
    def width(self):
        """Obtiene el ancho actual del rectángulo."""
        return self.__width

    @width.setter
    def width(self, value):
        """Establece el ancho del rectángulo con validación.

        Args:
            value (int): Nuevo ancho del rectángulo.

        Raises:
            TypeError: Si value no es un número entero.
            ValueError: Si value es menor que 0.
        """
        if type(value) is not int:
            raise TypeError("width must be an integer")
        if value < 0:
            raise ValueError("width must be >= 0")
        self.__width = value

    @property
    def height(self):
        """Obtiene el alto actual del rectángulo."""
        return self.__height

    @height.setter
    def height(self, value):
        """Establece el alto del rectángulo con validación.

        Args:
            value (int): Nuevo alto del rectángulo.

        Raises:
            TypeError: Si value no es un número entero.
            ValueError: Si value es menor que 0.
        """
        if type(value) is not int:
            raise TypeError("height must be an integer")
        if value < 0:
            raise ValueError("height must be >= 0")
        self.__height = value

    def area(self):
        """Calcula y devuelve el área actual del rectángulo."""
        return self.__width * self.__height

    def perimeter(self):
        """Calcula y devuelve el perímetro actual del rectángulo."""
        if self.__width == 0 or self.__height == 0:
            return 0
        return 2 * (self.__width + self.__height)
