import json, logging
logging.disable(logging.CRITICAL)
from verbecc import CompleteConjugator as C
c = C(lang='es')
V = """hablar trabajar estudiar cantar bailar escuchar mirar comprar cocinar viajar llegar llevar tomar nadar ayudar visitar preguntar terminar necesitar desayunar cenar pasear caminar dibujar ganar jugar pensar empezar cerrar despertar comenzar entender querer perder encontrar contar volver poder dormir morir costar recordar soñar pedir servir repetir seguir vestir sentir preferir mentir comer beber leer aprender comprender correr vender creer vivir escribir abrir recibir subir decidir compartir describir ser estar ir tener hacer decir venir poner salir saber conocer dar ver oír traer caer conducir traducir producir construir destruir huir andar caber valer haber mantener obtener proponer descubrir resolver romper morder  gritar fumar tocar olvidar esperar llamar limpiar lavar usar cambiar dejar pagar buscar sacar explicar practicar celebrar participar luchar defender proteger elegir corregir reír sonreír conseguir convertir divertir sugerir medir reducir ofrecer parecer nacer crecer agradecer merecer obedecer desaparecer aparecer pertenecer mover devolver envolver oler escoger coger recoger exigir dirigir distinguir enviar confiar continuar actuar apagar encender preocupar ocurrir existir permitir prohibir sufrir cumplir unir añadir respetar votar denunciar emigrar descansar viajar enseñar ahorrar reciclar contaminar salvar crear inventar pintar escribir publicar compartir mentir negar acostar despertar sentar probar mostrar rogar colgar tender atender ofender comprometer reunir huir incluir influir destruir atribuir sustituir""".split()
P = ["yo","tú","él","nosotros","vosotros","ellos"]
out = {}
for v in V:
    try: r = c.conjugate(v)
    except Exception as ex: print("ERR", v, ex); continue
    r = r if isinstance(r, dict) else json.loads(str(r)) if not hasattr(r,'to_dict') else r.to_dict()
    if isinstance(r, str): r = json.loads(r)
    d = {}
    for m, ts in r["moods"].items():
        for t, L in ts.items():
            if not isinstance(L, list): continue
            row = {}
            for e in L:
                pr = e.get("pr"); f = e["c"][0]
                if pr in P and pr not in row:
                    row[pr] = f[len(pr)+1:] if f.startswith(pr+" ") else f
            if len(row) == 6: d[m+"/"+t] = [row[p] for p in P]
    out[v] = d
json.dump(out, open("conj.json","w"), ensure_ascii=False)
print(len(out), sorted(out["tener"].keys()))
print(out["tener"]["indicativo/pretérito-perfecto-simple"], out["ir"]["subjuntivo/pretérito-imperfecto-1"] if "subjuntivo/pretérito-imperfecto-1" in out["ir"] else "")
