class Circulares:

    #Listas circulares-------------------------------------------------------

    #Eliminar cada m-ésimo nodo en una lista circular simple. Si el nodo eliminado es
    # múltiplo de k, se salta el siguiente nodo antes de iniciar el nuevo conteo.
    
    def josephus(n, m, k):
        # crear lista circular
        head = Nodo(1)
        actual = head

        for i in range(2, n+1):
            actual.next = Nodo(i)
            actual = actual.next

        actual.next = head  # cerrar círculo

        actual = head
        prev = None

        while actual.next != actual:
            # avanzar m-1 pasos
            for _ in range(m-1):
                prev = actual
                actual = actual.next

            eliminado = actual.data

            # eliminar nodo
            prev.next = actual.next
            actual = actual.next

            # regla especial
            if eliminado % k == 0:
                prev = actual
                actual = actual.next

        return actual.data
    

    #Objetivo: Eliminar cada m-ésimo nodo. Si el eliminado es par, aumenta m en 1; si es impar,
    #reduce m en 1 (mínimo 2).

    def josephus_dinamico(n, m):
        # crear lista circular
        head = Nodo(1)
        actual = head

        for i in range(2, n + 1):
            actual.next = Nodo(i)
            actual = actual.next

        actual.next = head  # cerrar círculo

        actual = head
        prev = None

        while actual.next != actual:
            # avanzar m-1 pasos
            for _ in range(m - 1):
                prev = actual
                actual = actual.next

            eliminado = actual.data

            # eliminar
            prev.next = actual.next
            actual = actual.next

            # 🔥 actualizar m
            if eliminado % 2 == 0:   # par
                m += 1
            else:                   # impar
                m = max(2, m - 1)

        return actual.data


#Simular el juego de la papa caliente: cada ronda se avanza t pasos. El nodo
#alcanzado acumula un contador. Al llegar a q hits, se elimina.

    def hot_potato(n, t, q):
        # crear lista circular
        head = Nodo(1)
        actual = head

        for i in range(2, n + 1):
            actual.next = Nodo(i)
            actual = actual.next

        actual.next = head  # círculo

        actual = head
        prev = None

        while actual.next != actual:
            # avanzar t-1 pasos
            for _ in range(t - 1):
                prev = actual
                actual = actual.next

            # 🔥 dar hit
            actual.hits += 1

            # eliminar si alcanza q
            if actual.hits == q:
                prev.next = actual.next
                actual = actual.next
            else:
                prev = actual
                actual = actual.next

        return actual.data
    
    #Si el nodo eliminado es primo, el siguiente nodo se marca como infectado,
    #haciendo que cuente doble en el conteo futuro.

    def infeccion(n, m):
        # crear lista circular
        head = Nodo(1)
        actual = head

        for i in range(2, n + 1):
            actual.next = Nodo(i)
            actual = actual.next

        actual.next = head

        actual = head
        prev = None

        while actual.next != actual:
            pasos = 0

            # avanzar acumulando pasos
            while pasos < m:
                prev = actual

                if actual.infectado:
                    pasos += 2
                else:
                    pasos += 1

                if pasos >= m:
                    break

                actual = actual.next

            eliminado = actual.data
            siguiente = actual.next

            # eliminar nodo
            prev.next = siguiente

            # verificar si es primo (inline)
            es_primo = True
            if eliminado < 2:
                es_primo = False
            else:
                for i in range(2, int(eliminado**0.5) + 1):
                    if eliminado % i == 0:
                        es_primo = False
                        break

            # infectar siguiente si era primo
            if es_primo:
                siguiente.infectado = True

            actual = siguiente

        return actual.data
    

    #Eliminar cada m-ésimo nodo. Si el eliminado es múltiplo de a, invierte el sentido
    #de recorrido (hacia atrás)

    def cambioDireccion(n, m, a):
        # crear lista circular
        head = Nodo(1)
        actual = head

        for i in range(2, n + 1):
            actual.next = Nodo(i)
            actual = actual.next

        actual.next = head

        actual = head
        prev = None
        dir = 1  # 1 = adelante, -1 = atrás

        while actual.next != actual:

            # avanzar m-1 pasos
            for _ in range(m - 1):
                if dir == 1:
                    prev = actual
                    actual = actual.next
                else:
                    # buscar anterior (recorriendo)
                    temp = actual
                    while temp.next != actual:
                        temp = temp.next
                    prev = temp
                    actual = temp

            eliminado = actual.data

            # eliminar nodo
            if dir == 1:
                prev.next = actual.next
                actual = actual.next
            else:
                # cuando vas "atrás"
                prev.next = actual.next
                actual = prev  # te mueves hacia atrás

            # cambiar dirección si es múltiplo de a
            if eliminado % a == 0:
                dir *= -1

        return actual.data
    

    #Tras eliminar el m-ésimo nodo, salta w nodos sin contarlos antes de continuar.

    def saltos(n, m, w):
        # crear lista circular
        head = Nodo(1)
        actual = head

        for i in range(2, n + 1):
            actual.next = Nodo(i)
            actual = actual.next

        actual.next = head

        actual = head
        prev = None

        while actual.next != actual:
            # 1. avanzar m-1 pasos
            for _ in range(m - 1):
                prev = actual
                actual = actual.next

            # 2. eliminar
            prev.next = actual.next
            actual = actual.next

            # 3. saltar w nodos (sin contar)
            for _ in range(w):
                prev = actual
                actual = actual.next

        return actual.data



