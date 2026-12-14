#!/usr/bin/env python3
"""Módulo que define una clase Square con tamaño privado."""


class Square:
    """Representa un cuadrado."""

    def __init__(self, size):
        """Inicializa una nueva instancia de Square.

        Args:
            size: El tamaño del lado del cuadrado.
        """
        self.__size = size
