class Simples:

    #Invertir grupos de tamaño k
    def invertir_en_grupos(self, k):
        dummy = Nodo(0)
        dummy.next = self.head
        grupo_prev = dummy

        while True:
            # 1. Verificar si hay k nodos
            nodo = grupo_prev
            for i in range(k):
                nodo = nodo.next
                if not nodo:
                    self.head = dummy.next
                    return

            # 2. Definir inicio y fin del grupo
            inicio = grupo_prev.next
            siguiente_grupo = nodo.next

            # 3. Invertir el grupo
            prev = siguiente_grupo
            actual = inicio

            while actual != siguiente_grupo:
                temp = actual.next
                actual.next = prev
                prev = actual
                actual = temp

            # 4. Conectar con el resto
            grupo_prev.next = prev
            grupo_prev = inicio

    #Unir dos listas 
    def fusionar(l1, l2):
        dummy = Nodo(0)   # nodo auxiliar
        actual = dummy

        a = l1.head
        b = l2.head

        while a and b:
            if a.data < b.data:
                actual.next = a
                a = a.next
            else:
                actual.next = b
                b = b.next
            actual = actual.next

        # si sobra algo en alguna lista
        if a:
            actual.next = a
        else:
            actual.next = b

        nueva_lista = ListaEnlazada()
        nueva_lista.head = dummy.next
        return nueva_lista
    
    #zigzag
    def zigzag(self):
        actual = self.head

        while actual and actual.next and actual.next.next:
            primero = actual
            segundo = actual.next
            tercero = actual.next.next

            # 🔁 cambiar enlaces
            primero.next = tercero
            segundo.next = tercero.next
            tercero.next = segundo

            # avanzar al siguiente bloque
            actual = segundo.next

    #Mover pares
    def mover_pares_al_final(self):
        if not self.head or not self.head.next:
            return

        impares = self.head
        pares = self.head.next
        inicio_pares = pares  # guardamos inicio de pares

        while pares and pares.next:
            impares.next = pares.next
            impares = impares.next

            pares.next = impares.next
            pares = pares.next

        # conectar impares con pares
        impares.next = inicio_pares

    
    def dividir_e_invertir(lista):
        if not lista.head or not lista.head.next:
            return lista.head, None

        # 1. encontrar la mitad (lento/rápido)
        lento = lista.head
        rapido = lista.head

        while rapido.next and rapido.next.next:
            lento = lento.next
            rapido = rapido.next.next

        # ahora lento está en el final de la primera mitad
        segunda = lento.next
        lento.next = None  # cortar la lista

        # 2. invertir la segunda mitad
        prev = None
        actual = segunda

        while actual:
            siguiente = actual.next
            actual.next = prev
            prev = actual
            actual = siguiente

        # prev es la nueva cabeza de la segunda mitad invertida
        return lista.head, prev




