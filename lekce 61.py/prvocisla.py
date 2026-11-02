for i in range (2, 1000):
    for x in range (2, i):
        print(f"Kontroluji číslo {i} dělitelné číslem {x}.")
        if i % x == 0:    # modulo, zbytek po dělení
            print(f"{i} se rovná {x} * {i//x} ==========NENÍ PRVOČÍSLO.===========")
            break
    else:
        print(f"{i} ==========JE PRVOČÍSLO.===========")