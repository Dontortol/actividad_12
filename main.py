from logging import exception
notess = []
while True:
    try:
        students = int(input("Ingrese cuantos estudiantes quiere registrar: "))
    except ValueError:
        print("El valor ingresado no es valido")
    except Exception as e:
        print("Ocurrio un errror inesperado", e)
    else:
        while True:
            for i in range(students):
                name = input("Ingrese el nombre del estudiante: ")
                try:
                    notes = int(input("Ingrese cuantas notas queire colocar: "))
                except ValueError:
                    print("Debe ser un numero entero")
                except Exception as e:
                    print("Ocurrio un errror inesperado", e)
                else:
                    while True:
                            try:
                                for note in range(notes):
                                    note_st = float(input("Ingrese la nota del estudiante: "))
                                    notess.append(note_st)
                            except ValueError:
                                print("Debe ser un numero")
                            except Exception as e:
                                print("Ocurrio un errror inesperado", e)
                            else:
                                print("--Resultados--")
                                try:
                                    print(f"el estudiantes {name} tiene un promedio de {sum(notess)/len(notess):.2f}")
                                except ZeroDivisionError:
                                    print("No se puede dividir entre 0")
                                except Exception as e:
                                    print("Ocurrio un errror inesperado", e)
                                finally:
                                    print("Fin del proceso")

