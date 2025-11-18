"""
decision_tree.py
Árbol de decisión minimalista (1 nodo umbral, 2 hojas).
"""

class DecisionTreeThreshold:
    """
    Árbol de decisión con un único nodo: si el valor es mayor o igual al umbral, clasificará como "Alto", de lo contrario "Bajo".

    Attributes
    ----------
    threshold : int
        Valor umbral para clasificación.
    """

    def __init__(self, threshold=50):
        """
        Inicializa el árbol con el umbral dado.

        Parameters
        ----------
        threshold : int
            Valor umbral para clasificación.
        """
        self.threshold = threshold

    def classify(self, value):
        """
        Clasifica el valor con base en el umbral.

        Parameters
        ----------
        value : int
            Número a clasificar.

        Returns
        -------
        str
            "Alto" si value >= threshold, "Bajo" si value < threshold.
        """
        return "Alto" if value >= self.threshold else "Bajo"